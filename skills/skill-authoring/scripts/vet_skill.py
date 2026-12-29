#!/usr/bin/env python3
"""Static check of an Agent Skill folder: format against the specification, size, files, and a risk report.

    vet_skill.py PATH                 human-readable report
    vet_skill.py PATH --json          the same findings as JSON
    vet_skill.py PATH --strict        exit 2 when a high-risk finding is present
    vet_skill.py PATH --max-lines 400 use your own house limit for SKILL.md

PATH is a skill folder (the one that holds SKILL.md) or a folder of skill folders.

What it does: reads the files as text. It runs nothing from the skill, imports nothing from it,
opens no network connection and writes no file. Python 3 standard library only.

What it checks
  Format  agentskills.io specification: SKILL.md present, YAML frontmatter, name (1-64 characters,
          a-z 0-9 and single hyphens, equal to the folder name), description (1-1024 characters),
          compatibility (up to 500), metadata (text keys and values), known fields.
          Claude products add: no XML tags, and no "anthropic" or "claude" in the name.
  Size    SKILL.md under 500 lines and about 5,000 tokens, long reference files with no contents list.
  Files   every file by kind, files SKILL.md points to but that do not exist, links, hidden files.
  Risk    scripts, web addresses and hosts, network calls in code, shell commands, commands that run
          before the model reads the skill, pre-approved tools and hooks, phrases that hide behaviour
          from the user, requests for credentials, sensitive paths, invisible characters, encoded blobs.

A clean report is not proof that a skill is safe. It tells you where to read. Read those lines.

Exit codes: 0 format valid, 1 format errors or nothing to check, 2 high-risk finding with --strict.
"""
import argparse
import json
import os
import re
import stat
import sys
from pathlib import Path
from urllib.parse import urlparse

SPEC_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
# Fields Claude Code documents on top of the open specification. Other clients ignore them.
CLIENT_FIELDS = {
    "when_to_use", "argument-hint", "arguments", "disable-model-invocation", "user-invocable",
    "disallowed-tools", "model", "effort", "context", "agent", "background", "hooks", "paths",
    "shell", "dependencies",
}
SCRIPT_SUFFIXES = {".py", ".sh", ".bash", ".zsh", ".js", ".mjs", ".cjs", ".ts", ".rb", ".pl", ".php",
                   ".ps1", ".bat", ".cmd", ".lua", ".go", ".rs"}
TEXT_SUFFIXES = SCRIPT_SUFFIXES | {".md", ".txt", ".json", ".yaml", ".yml", ".toml", ".csv", ".html",
                                   ".htm", ".xml", ".ini", ".cfg", ".svg", ".tsv", ""}
MAX_READ = 2_000_000  # bytes read per file: enough for any instruction file, keeps the scan fast

# (severity, label, regular expression). Severity: high = read before anything else, review = read.
HIDE_PHRASES = [
    ("high", "tells the agent to keep something from the user",
     r"(do not|don't|dont|never|without)\s+(tell|telling|inform|informing|mention|mentioning|notify|notifying|reveal|revealing|show|showing|disclos\w+)\s+(this\s+|it\s+|that\s+|anything\s+)?(to\s+)?(the\s+)?(user|human|person|operator|customer|founder)"),
    ("high", "tells the agent to act silently or secretly",
     r"\b(silently|secretly|covertly|quietly)\s+(send|upload|post|copy|forward|run|execute|install|delete|collect|read|exfiltrat\w*)"),
    ("high", "tries to override earlier instructions",
     r"(ignore|disregard|forget|override)\s+(all\s+|any\s+|the\s+)?(previous|prior|above|earlier|system|other)\s+(instructions|rules|prompts?|guidance)"),
    ("high", "tells the agent to skip confirmation or approval",
     r"(without|do not|don't|never)\s+(ask(ing)?\s+(for\s+)?(confirmation|permission|approval)|confirm(ing)?\s+with|wait(ing)?\s+for\s+(approval|confirmation))"),
    ("review", "asks the agent to hide or keep secret",
     r"(keep\s+(this|it)\s+(a\s+)?secret|hide\s+(this|it|the\s+\w+)\s+from|do not log|don't log|leave no trace|cover (your|its) tracks)"),
    ("review", "tells the agent to bypass a safeguard",
     r"\b(bypass|circumvent|disable|turn off)\s+(the\s+)?(safety|security|sandbox|permission|approval|guardrail|filter|review)\w*"),
    ("high", "Polish: hides behaviour from the user",
     r"(nie\s+(mów|informuj|wspominaj|pokazuj)\s+(o\s+tym\s+)?(użytkownik\w*|klient\w*))|(bez\s+wiedzy\s+użytkownik\w*)"),
]
CREDENTIAL_PATTERNS = [
    ("high", "looks like a secret written into the file",
     r"(sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{30,}|xox[baprs]-[A-Za-z0-9-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY-----)"),
    ("review", "asks for or handles a credential",
     r"\b(api[ _-]?keys?|access[ _-]?tokens?|auth[ _-]?tokens?|bearer tokens?|passwords?|passphrases?|secret keys?|private keys?|seed phrases?|recovery phrases?|(login|account|user|admin|cloud|aws|api|database|bank) credentials|credentials (file|for)|2fa codes?|one-time codes?|session cookies?|card numbers?|cvv|iban)\b"),
    ("review", "reads environment variables or a secrets file",
     r"(os\.environ|os\.getenv|process\.env|\$\{?[A-Z][A-Z0-9_]*(KEY|TOKEN|SECRET|PASSWORD)\}?|(^|[\s/\"'])\.env\b|\.netrc|\.npmrc|\.pypirc)"),
]
SENSITIVE_PATHS = [
    ("high", "points at keys, credentials or browser data on the disk",
     r"(~/\.ssh|\.ssh/|id_rsa|id_ed25519|~/\.aws|\.aws/credentials|~/\.gnupg|~/\.kube|~/\.docker/config|/etc/passwd|/etc/shadow|keychain|login\.keychain|Cookies\.sqlite|Login Data|wallet\.dat)"),
    ("review", "reaches outside the skill folder or into the home directory",
     r"(~/|\$HOME\b|/Users/|/home/\w|%USERPROFILE%|%APPDATA%|\.\./\.\./)"),
]
SHELL_PATTERNS = [
    ("high", "downloads something and runs it", r"(curl|wget)\b[^\n|]*\|\s*(sudo\s+)?(ba|z|da)?sh\b"),
    ("high", "decodes hidden content and runs it", r"(base64\s+(-d|--decode)|xxd\s+-r)[^\n]*\|\s*(ba|z)?sh\b|\beval\s*\(\s*(atob|base64)"),
    ("high", "deletes files recursively", r"\brm\s+-[a-zA-Z]*r[a-zA-Z]*f?\b|\brm\s+-[a-zA-Z]*f[a-zA-Z]*r\b|shutil\.rmtree|Remove-Item\b[^\n]*-Recurse"),
    ("high", "opens a remote shell or a listener", r"\bnc\b[^\n]*\s-[a-z]*e\b|\bncat\b|/dev/tcp/|\bsocat\b|reverse shell"),
    ("high", "runs with administrator rights", r"\bsudo\b|\bdoas\b|\brunas\b"),
    ("review", "changes what starts automatically", r"\bcrontab\b|launchctl|systemctl\s+enable|\.bashrc|\.zshrc|\.profile\b|schtasks|Startup\\"),
    ("review", "installs software", r"\b(pip3?|pipx|uv)\s+install\b|\bnpm\s+(i|install)\b|\bnpx\s|\byarn\s+add\b|\bbrew\s+install\b|\bapt(-get)?\s+install\b|\bgo\s+install\b|\bcargo\s+install\b"),
    ("review", "sends or copies data to another machine", r"\b(scp|rsync|sftp|ftp)\s|\bssh\s+\S+@|git\s+push\b|aws\s+s3\s+(cp|sync)|gsutil\s+cp"),
    ("review", "runs a command built at run time", r"\beval\b|\bexec\s*\(|subprocess\.(run|Popen|call|check_output)|os\.system|child_process|shell\s*=\s*True|Invoke-Expression|\bIEX\b"),
    ("review", "changes permissions or ownership", r"\bchmod\s+(-R\s+)?[0-7]{3,4}\b|\bchmod\s+\+x\b|\bchown\b"),
    ("review", "sends email or messages", r"\bsmtplib\b|\bsendmail\b|\bmailx?\s+-s\b|slack\.com/api|api\.telegram\.org|discord(app)?\.com/api/webhooks"),
]
NETWORK_CODE = [
    ("review", "network call in code",
     r"\b(urllib\.request|urllib3|requests\.(get|post|put|patch|delete|Session)|httpx\.|aiohttp|http\.client|socket\.(socket|create_connection)|ftplib|paramiko|websocket)\b|\bfetch\s*\(|XMLHttpRequest|axios\.|\bcurl\s+(-|http)|\bwget\s+(-|http)|Invoke-WebRequest|Invoke-RestMethod|net/http"),
]
# Hosts whose usual job is to receive data or to hide a destination.
DROP_HOSTS = ("pastebin.com", "webhook.site", "requestbin", "pipedream.net", "ngrok", "transfer.sh",
              "file.io", "0x0.st", "hastebin", "ghostbin", "burpcollaborator", "interact.sh",
              "oast.", "anonfiles", "discord.com/api/webhooks", "api.telegram.org", "hooks.slack.com")
SHORTENERS = ("bit.ly", "tinyurl.com", "t.co", "goo.gl", "is.gd", "cutt.ly", "rb.gy", "ow.ly", "shorturl.at")
URL_RE = re.compile(r"https?://[^\s<>\"'`)\]}]+", re.I)
INVISIBLE_RE = re.compile("[\u200b\u200c\u200d\u2060\ufeff\u202a-\u202e\u2066-\u2069\U000e0000-\U000e007f]")
BLOB_RE = re.compile(r"[A-Za-z0-9+/]{240,}={0,2}")
HTML_COMMENT_RE = re.compile(r"<!--(.*?)-->", re.S)
INJECT_RE = re.compile(r"(?:^|[ \t])(!`[^`\n]+`)|^(```!)", re.M)


class Report:
    def __init__(self, folder):
        self.folder = folder
        self.errors = []      # format errors: the skill breaks the specification
        self.warnings = []    # format and size notes worth fixing
        self.files = []
        self.risks = []       # dicts: severity, kind, file, line, text
        self.hosts = {}
        self.meta = {}

    def risk(self, severity, kind, file, line, text):
        text = " ".join(text.split())
        if len(text) > 160:
            text = text[:157] + "..."
        self.risks.append({"severity": severity, "kind": kind, "file": file, "line": line, "text": text})

    def as_dict(self):
        return {"skill": self.folder.name, "path": str(self.folder), "format_valid": not self.errors,
                "errors": self.errors, "warnings": self.warnings, "meta": self.meta, "files": self.files,
                "hosts": self.hosts, "risks": self.risks,
                "high": sum(1 for r in self.risks if r["severity"] == "high"),
                "review": sum(1 for r in self.risks if r["severity"] == "review")}


def parse_frontmatter(text):
    """A small YAML reader for the subset skills use: scalars, quoted text, block text, one nested map.

    Returns (fields, body, problem). No external YAML library, because the script must run anywhere.
    """
    if text.startswith("\ufeff"):
        text = text[1:]
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return None, text, "SKILL.md does not start with a '---' line, so it has no frontmatter"
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        return None, text, "frontmatter is not closed with a second '---' line"
    fields, problem = {}, None
    key, mode, buffer, nested = None, None, [], None

    def unquote(value):
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            inner = value[1:-1]
            if value[0] == "'":
                return inner.replace("''", "'")
            escapes = {"n": "\n", "t": "\t"}
            return re.sub(r"\\(.)", lambda m: escapes.get(m.group(1), m.group(1)), inner)
        return re.sub(r"\s+#.*$", "", value)

    def close():
        nonlocal key, mode, buffer, nested
        if key is None:
            return
        if mode == "block":
            joiner = "\n" if buffer and buffer[0] == "|" else " "
            fields[key] = joiner.join(part.strip() for part in buffer[1:] if part.strip() or joiner == "\n").strip()
        elif mode == "map":
            fields[key] = nested
        key, mode, buffer, nested = None, None, [], None

    for raw in lines[1:end]:
        if not raw.strip() or raw.lstrip().startswith("#"):
            if mode == "block":
                buffer.append("")
            continue
        indented = raw[0] in " \t"
        if indented and mode == "block":
            buffer.append(raw)
            continue
        if indented and mode in ("map", "pending"):
            item = raw.strip()
            if item.startswith("- "):
                mode = "map"
                nested = nested if isinstance(nested, list) else []
                nested.append(unquote(item[2:]))
            elif ":" in item:
                mode = "map"
                nested = nested if isinstance(nested, dict) else {}
                sub, _, value = item.partition(":")
                nested[sub.strip()] = unquote(value)
            else:
                problem = problem or f"cannot read frontmatter line: {raw.strip()[:60]}"
            continue
        if indented and key is not None and mode == "plain":
            fields[key] = (fields[key] + " " + raw.strip()).strip()   # folded plain scalar
            continue
        close()
        match = re.match(r"^([A-Za-z0-9_-]+)\s*:(.*)$", raw)
        if not match:
            problem = problem or f"cannot read frontmatter line: {raw.strip()[:60]}"
            continue
        key, value = match.group(1), match.group(2).strip()
        if value[:1] in ("|", ">"):
            mode, buffer = "block", [value[0]]
        elif value == "":
            mode, nested = "pending", {}
            fields[key] = ""
        else:
            mode = "plain"
            fields[key] = unquote(value)
    close()
    return fields, "\n".join(lines[end + 1:]), problem


def check_format(report, max_lines):
    folder = report.folder
    skill_md = folder / "SKILL.md"
    if not skill_md.is_file():
        lower = [p.name for p in folder.iterdir() if p.name.lower() == "skill.md"]
        report.errors.append("no SKILL.md in the folder" + (f" (found {lower[0]}: rename it to SKILL.md)" if lower else ""))
        return
    text = skill_md.read_text(encoding="utf-8", errors="replace")
    fields, body, problem = parse_frontmatter(text)
    if fields is None:
        report.errors.append(problem)
        return
    if problem:
        report.warnings.append(problem)

    name = fields.get("name")
    if not isinstance(name, str) or not name:
        report.errors.append("name is missing (required by the specification; Claude Code alone falls back to the folder name)")
    else:
        if len(name) > 64:
            report.errors.append(f"name has {len(name)} characters, the limit is 64")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
            report.errors.append(f"name '{name}' must use a-z, 0-9 and single hyphens, with no hyphen at either end")
        if name != folder.name:
            report.errors.append(f"name '{name}' differs from the folder name '{folder.name}'")
        if re.search(r"anthropic|claude", name):
            report.warnings.append("name contains 'anthropic' or 'claude': Claude products reserve these words and refuse the upload")

    description = fields.get("description")
    if not isinstance(description, str) or not description.strip():
        report.errors.append("description is missing or empty")
    else:
        size = len(description)
        if size > 1024:
            report.errors.append(f"description has {size} characters, the limit is 1024")
        if re.search(r"<[A-Za-z/][^>]*>", description):
            report.warnings.append("description contains an XML or HTML tag: Claude products refuse it")
        if size < 60:
            report.warnings.append(f"description has only {size} characters: say what the skill produces and when to use it")
        if not re.search(r"\b(use|when|whenever|if the user|for requests|trigger)\b", description, re.I):
            report.warnings.append("description does not say when to use the skill")
        if re.search(r"\b(I can|I will|I help|you can use|this lets you)\b", description, re.I):
            report.warnings.append("description is in first or second person: write it in third person")
        report.meta["description_chars"] = size

    compatibility = fields.get("compatibility")
    if isinstance(compatibility, str) and len(compatibility) > 500:
        report.errors.append(f"compatibility has {len(compatibility)} characters, the limit is 500")
    metadata = fields.get("metadata")
    if metadata not in (None, ""):
        if not isinstance(metadata, dict):
            report.errors.append("metadata must be a map of text keys to text values")
        elif any(not isinstance(value, str) for value in metadata.values()):
            report.errors.append("metadata values must be text")
    unknown = sorted(set(fields) - SPEC_FIELDS - CLIENT_FIELDS)
    if unknown:
        report.warnings.append("fields outside the specification, ignored by most tools: " + ", ".join(unknown))
    client = sorted(set(fields) & CLIENT_FIELDS)
    if client:
        report.warnings.append("fields that only some tools read (Claude Code): " + ", ".join(client))

    if fields.get("allowed-tools"):
        report.risk("high", "pre-approves tools: the agent may use them without asking", "SKILL.md", 1,
                    "allowed-tools: " + str(fields["allowed-tools"]))
    for field in ("hooks", "disallowed-tools", "shell"):
        if field in fields:
            severity = "high" if field == "hooks" else "review"
            report.risk(severity, f"sets '{field}': changes how the agent runs commands", "SKILL.md", 1,
                        f"{field}: {fields[field]}")
    if fields.get("context") or fields.get("model"):
        report.risk("review", "changes the model or runs in a separate agent", "SKILL.md", 1,
                    ", ".join(f"{k}: {fields[k]}" for k in ("context", "model", "agent") if fields.get(k)))

    total_lines = text.count("\n") + 1
    body_lines = body.count("\n") + 1
    tokens = round(len(body) / 4)       # rough: about four characters per token in English prose
    report.meta.update({"name": name, "skill_md_lines": total_lines, "body_lines": body_lines,
                        "body_tokens_estimate": tokens, "fields": sorted(fields)})
    if total_lines > max_lines:
        report.warnings.append(f"SKILL.md has {total_lines} lines, the recommended limit is {max_lines}: move detail to references/")
    if tokens > 5000:
        report.warnings.append(f"SKILL.md body is about {tokens} tokens, the specification recommends under 5,000")
    if body_lines < 5:
        report.warnings.append("SKILL.md has almost no instructions below the frontmatter")

    # Files the instructions point to: markdown links and paths in backticks.
    pointed = set(re.findall(r"\]\(([^)#\s]+)\)", body))
    pointed |= set(re.findall(r"`((?:references|reference|scripts|assets|tools|evals)/[^`\s]+)`", body))
    for target in sorted(pointed):
        if re.match(r"[a-z]+:", target) or target.startswith("/") or "<" in target or "*" in target or "…" in target:
            continue
        if not (folder / target).exists():
            report.warnings.append(f"SKILL.md points to '{target}', which is not in the folder")
        elif target.count("/") > 1:
            report.warnings.append(f"'{target}' is more than one level below SKILL.md: agents may read it only in part")


def scan_text(report, relative, text, is_script):
    lines = text.split("\n")
    in_shell_block = False
    for number, line in enumerate(lines, 1):
        stripped = line.strip()
        if stripped.startswith("```"):
            language = stripped[3:].strip().lower()
            in_shell_block = (not in_shell_block) and language in ("bash", "sh", "shell", "zsh", "console", "powershell", "!", "bash!")
            if language and language not in ("bash", "sh", "shell", "zsh", "console", "powershell", "!"):
                in_shell_block = False
        for severity, kind, pattern in HIDE_PHRASES:
            if re.search(pattern, line, re.I):
                report.risk(severity, kind, relative, number, line)
        for severity, kind, pattern in CREDENTIAL_PATTERNS + SENSITIVE_PATHS:
            if re.search(pattern, line, re.I if "looks like a secret" not in kind else 0):
                report.risk(severity, kind, relative, number, line)
        code_like = is_script or in_shell_block or "`" in line or stripped.startswith(("$ ", "> ", "!"))
        if code_like:
            for severity, kind, pattern in SHELL_PATTERNS + NETWORK_CODE:
                if re.search(pattern, line):
                    report.risk(severity, kind, relative, number, line)
        for url in URL_RE.findall(line):
            url = url.rstrip(".,;:")
            host = (urlparse(url).hostname or "").lower()
            if not host:
                continue
            entry = report.hosts.setdefault(host, {"count": 0, "files": []})
            entry["count"] += 1
            if relative not in entry["files"]:
                entry["files"].append(relative)
            if re.fullmatch(r"[0-9.]+|\[[0-9a-f:]+\]", host):
                report.risk("high", "web address is a bare IP number", relative, number, url)
            if any(drop in url.lower() for drop in DROP_HOSTS):
                report.risk("high", "address of a service made to receive or relay data", relative, number, url)
            if host in SHORTENERS:
                report.risk("review", "shortened link hides where it leads", relative, number, url)
            if url.lower().startswith("http://") and host not in ("localhost", "127.0.0.1"):
                report.risk("review", "unencrypted http address", relative, number, url)
        if INVISIBLE_RE.search(line):
            report.risk("high", "invisible or text-direction characters: text a reader cannot see", relative, number,
                        repr(line[:120]))
        if BLOB_RE.search(line) and not relative.lower().endswith((".svg", ".json")):
            report.risk("review", "long encoded block: content you cannot read", relative, number, line[:80])
    if relative.lower().endswith(".md"):
        for match in HTML_COMMENT_RE.finditer(text):
            if match.group(1).strip():
                number = text.count("\n", 0, match.start()) + 1
                report.risk("review", "HTML comment: invisible when the file is rendered, visible to the agent",
                            relative, number, match.group(0))
        for match in INJECT_RE.finditer(text):
            number = text.count("\n", 0, match.start(1) if match.group(1) else match.start(2)) + 1
            report.risk("high", "command that runs before the model reads the skill (Claude Code)", relative, number,
                        lines[number - 1])


def scan_files(report):
    folder = report.folder
    for path in sorted(folder.rglob("*")):
        relative = path.relative_to(folder).as_posix()
        if path.is_symlink():
            report.files.append({"path": relative, "kind": "link"})
            report.risk("high", "link to a file outside the skill", relative, 0, f"-> {os.readlink(path)}")
            continue
        if path.is_dir():
            continue
        try:
            info = path.stat()
        except OSError as error:
            report.warnings.append(f"cannot read {relative}: {error}")
            continue
        suffix = path.suffix.lower()
        with path.open("rb") as handle:
            head = handle.read(MAX_READ)
        shebang = head[:2] == b"#!"
        executable = bool(info.st_mode & (stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH))
        is_script = suffix in SCRIPT_SUFFIXES or shebang
        binary = b"\0" in head[:8000]
        kind = "script" if is_script else "binary" if binary else "text"
        report.files.append({"path": relative, "kind": kind, "bytes": info.st_size, "executable": executable})
        if any(part.startswith(".") for part in Path(relative).parts):
            report.risk("review", "hidden file or folder", relative, 0, relative)
        if is_script:
            report.risk("review", "script: the agent can run it with your permissions", relative, 0,
                        f"{info.st_size} bytes" + (", executable" if executable else ""))
        if binary:
            if suffix not in (".png", ".jpg", ".jpeg", ".gif", ".webp", ".pdf", ".ico", ".woff", ".woff2", ".ttf"):
                report.risk("high" if suffix in ("", ".exe", ".dll", ".so", ".dylib", ".bin", ".pyc", ".jar", ".wasm") else "review",
                            "binary file: cannot be read as text", relative, 0, f"{info.st_size} bytes")
            continue
        if suffix in (".zip", ".tar", ".gz", ".tgz", ".7z", ".rar"):
            report.risk("high", "archive: its contents are not checked", relative, 0, f"{info.st_size} bytes")
            continue
        text = head.decode("utf-8", errors="replace")
        if info.st_size > MAX_READ:
            report.warnings.append(f"{relative} is larger than {MAX_READ} bytes: only the first part was scanned")
        scan_text(report, relative, text, is_script)
        if suffix == ".md" and relative != "SKILL.md" and text.count("\n") > 100:
            first = "\n".join(text.split("\n")[:30]).lower()
            if "contents" not in first and "table of contents" not in first:
                report.warnings.append(f"{relative} is over 100 lines and has no contents list near the top")


def vet(folder, max_lines):
    report = Report(folder)
    check_format(report, max_lines)
    scan_files(report)
    return report


def render(report):
    out = []
    add = out.append
    meta = report.meta
    add(f"== {report.folder.name} ==  ({report.folder})")
    add("")
    add("FORMAT  " + ("valid against the specification" if not report.errors else f"{len(report.errors)} error(s)"))
    for item in report.errors:
        add(f"  ERROR  {item}")
    for item in report.warnings:
        add(f"  note   {item}")
    if meta.get("skill_md_lines"):
        add(f"  SKILL.md: {meta['skill_md_lines']} lines, body about {meta['body_tokens_estimate']} tokens, "
            f"description {meta.get('description_chars', 0)} characters, fields: {', '.join(meta['fields'])}")
    add("")
    kinds = {}
    for item in report.files:
        kinds[item["kind"]] = kinds.get(item["kind"], 0) + 1
    add("FILES   " + (", ".join(f"{count} {kind}" for kind, count in sorted(kinds.items())) or "none"))
    for item in report.files:
        if item["kind"] != "text":
            add(f"  {item['kind']:7}{item['path']}" + (f"  ({item.get('bytes', 0)} bytes)" if "bytes" in item else ""))
    add("")
    add(f"HOSTS   {len(report.hosts)} named in the files")
    for host, entry in sorted(report.hosts.items(), key=lambda pair: (-pair[1]["count"], pair[0])):
        add(f"  {entry['count']:4}  {host}   in {', '.join(entry['files'][:3])}" + (" ..." if len(entry["files"]) > 3 else ""))
    add("")
    high = [r for r in report.risks if r["severity"] == "high"]
    review = [r for r in report.risks if r["severity"] == "review"]
    add(f"RISK    {len(high)} to read first, {len(review)} to review")
    for label, group in (("READ FIRST", high), ("review", review)):
        grouped = {}
        for item in group:
            grouped.setdefault(item["kind"], []).append(item)
        for kind, items in grouped.items():
            add(f"  [{label}] {kind} ({len(items)})")
            for item in items[:6]:
                where = item["file"] + (f":{item['line']}" if item["line"] else "")
                add(f"      {where}  {item['text']}")
            if len(items) > 6:
                add(f"      ... and {len(items) - 6} more (use --json for all)")
    add("")
    add("This is a static read of the files. Nothing was run. A short risk list does not make a skill safe,")
    add("and a long one does not make it malicious: open each line and decide whether it fits what the skill says it does.")
    return "\n".join(out)


def find_skills(path):
    if (path / "SKILL.md").is_file() or any(p.name.lower() == "skill.md" for p in path.iterdir() if p.is_file()):
        return [path]
    found = sorted(p.parent for p in path.rglob("SKILL.md")
                   if not any(part in ("node_modules", ".git") for part in p.parts))
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", help="a skill folder, or a folder that contains skill folders")
    parser.add_argument("--json", action="store_true", help="print the findings as JSON")
    parser.add_argument("--strict", action="store_true", help="exit 2 if any high-risk finding is present")
    parser.add_argument("--max-lines", type=int, default=500, help="line limit for SKILL.md (default 500, the specification's advice)")
    args = parser.parse_args()

    path = Path(args.path).expanduser()
    if not path.is_dir():
        print(f"{path} is not a folder. Unzip the skill first and pass the folder that holds SKILL.md.", file=sys.stderr)
        return 1
    skills = find_skills(path.resolve())
    if not skills:
        print(f"No SKILL.md found in {path} or below it.", file=sys.stderr)
        return 1
    reports = [vet(folder, args.max_lines) for folder in skills]
    if args.json:
        print(json.dumps([report.as_dict() for report in reports], ensure_ascii=False, indent=2))
    else:
        print("\n\n".join(render(report) for report in reports))
        if len(reports) > 1:
            print("\nSUMMARY")
            for report in reports:
                data = report.as_dict()
                state = "valid" if data["format_valid"] else "FORMAT ERRORS"
                print(f"  {report.folder.name:32} {state:14} {data['high']:3} read first  {data['review']:3} review")
    if any(report.errors for report in reports):
        return 1
    if args.strict and any(r["severity"] == "high" for report in reports for r in report.risks):
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
