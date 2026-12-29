#!/usr/bin/env python3
"""Looks through a code repository for secrets and risky patterns before real users arrive.

High-signal checks only: keys and passwords in files (and, on request, in git history),
secrets given a browser-visible name, database tables without row-level security, open
Firebase rules, switched-off TLS checks, payment webhooks without a signature check, and
missing basics such as a lockfile. It is a first pass for a founder or an agent, not a
security review: it cannot know who should be allowed to see what in your product.

    repo_scan.py PATH                  scan the working tree (tracked and unignored files)
    repo_scan.py PATH --history        also scan lines ever added in git history, for secrets
    repo_scan.py PATH --licences       also check licences of installed npm packages, with what they pull in
    repo_scan.py PATH --json           machine-readable output
    repo_scan.py PATH --fail-on high   exit code 1 if a finding at that level or above exists

Safe by default: read-only, no network access, standard library only. A secret is never
printed: findings show the kind of secret, the file, the line and a masked preview.
A line containing "repo-scan: ignore" is skipped.
"""
import argparse
import base64
import json
import os
import re
import subprocess
import sys
from pathlib import Path

LEVELS = ["low", "medium", "high", "critical"]
SKIP_DIRS = {".git", "node_modules", "vendor", "dist", "build", "out", ".next", ".nuxt", ".svelte-kit",
             ".venv", "venv", "__pycache__", ".tox", "target", "coverage", ".turbo", ".cache",
             ".idea", ".vscode", "Pods", ".gradle"}
SKIP_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".pdf", ".zip", ".gz", ".tar", ".woff",
                 ".woff2", ".ttf", ".eot", ".mp4", ".mov", ".mp3", ".wasm", ".jar", ".class", ".so",
                 ".dll", ".exe", ".bin", ".lock", ".map", ".min.js", ".svg", ".pyc"}
LOCKFILES = {"package-lock.json", "pnpm-lock.yaml", "yarn.lock", "bun.lockb", "bun.lock", "poetry.lock",
             "uv.lock", "Pipfile.lock", "composer.lock", "Gemfile.lock", "go.sum", "Cargo.lock",
             "packages.lock.json"}
MANIFESTS = {"package.json": {"package-lock.json", "pnpm-lock.yaml", "yarn.lock", "bun.lockb", "bun.lock"},
             "pyproject.toml": {"poetry.lock", "uv.lock", "requirements.txt"},
             "Pipfile": {"Pipfile.lock"}, "composer.json": {"composer.lock"}, "Gemfile": {"Gemfile.lock"},
             "go.mod": {"go.sum"}, "Cargo.toml": {"Cargo.lock"}}
MAX_BYTES = 1_000_000
PLACEHOLDER = re.compile(r"example|placeholder|changeme|change_me|your[_-]|xxxx|<[a-z_ -]+>|dummy|redacted|"
                         r"\*\*\*\*|\.\.\.|000000|123456|abcdef|foobar|fake|sample", re.I)

# kind, level, pattern, advice. Group 1, if present, is the secret itself.
SECRETS = [
    ("Stripe live secret key", "critical", r"\b((?:sk|rk)_live_[0-9A-Za-z]{16,})",
     "Roll the key in the Stripe dashboard now, then move it to the hosting secrets."),
    ("Stripe webhook signing secret", "high", r"\b(whsec_[0-9A-Za-z]{24,})",
     "Roll the signing secret for that endpoint and keep it in the hosting secrets."),
    ("Stripe test secret key", "low", r"\b(sk_test_[0-9A-Za-z]{16,})",
     "Test keys cannot move money, but keep them out of the repository so the habit holds."),
    ("AWS access key id", "critical", r"\b((?:AKIA|ASIA)[0-9A-Z]{16})\b",
     "Deactivate the key in IAM, check CloudTrail for use, create a new one with least privilege."),
    ("GitHub token", "critical", r"\b(gh[pousr]_[0-9A-Za-z]{36,}|github_pat_[0-9A-Za-z_]{50,})",
     "Revoke the token in GitHub settings and check the audit log."),
    ("OpenAI API key", "high", r"\b(sk-(?:proj|svcacct|admin)-[0-9A-Za-z_-]{20,}|sk-[0-9A-Za-z]{40,})\b",
     "Revoke the key, set a spending limit, keep the new one server-side."),
    ("Anthropic API key", "high", r"\b(sk-ant-[0-9A-Za-z_-]{20,})",
     "Revoke the key in the console, set a spending limit, keep the new one server-side."),
    ("Google API key", "medium", r"\b(AIza[0-9A-Za-z_-]{35})\b",
     "Some Google keys are meant for browsers. Check its restrictions; if it is unrestricted, restrict or replace it."),
    ("Slack token", "high", r"\b(xox[baprs]-[0-9A-Za-z-]{10,})",
     "Revoke the token in Slack and reissue it with the smallest scope."),
    ("SendGrid API key", "high", r"\b(SG\.[0-9A-Za-z_-]{22}\.[0-9A-Za-z_-]{43})\b",
     "Delete the key in SendGrid and create a restricted one."),
    ("Supabase secret key", "critical", r"\b(sb_secret_[0-9A-Za-z_-]{20,})",
     "Rotate the key. It bypasses row-level security, so anyone holding it can read every table."),
    ("Private key block", "critical", r"(-----BEGIN (?:RSA |EC |DSA |OPENSSH |PGP |ENCRYPTED )?PRIVATE KEY-----)",
     "Treat the key as compromised: replace it and remove the file from the repository."),
    ("Database URL with a password", "critical",
     r"\b(?:postgres(?:ql)?|mysql|mariadb|mongodb(?:\+srv)?|redis|rediss|amqps?)://[^\s:/@'\"]+:([^\s@'\"]{4,})@"
     r"(?!(?:localhost|127\.0\.0\.1|0\.0\.0\.0|db|database|postgres|mysql|mongo|redis|host\.docker\.internal)(?:[:/?]|$))",
     "Change the database password and keep the connection string in the hosting secrets."),
    ("Password or secret assigned in code", "medium",
     r"(?i)\b(?:password|passwd|secret|api[_-]?key|auth[_-]?token|access[_-]?token|client[_-]?secret)\b"
     r"['\"]?\s*[:=]\s*['\"]([^'\"\s]{12,})['\"]",
     "If this is a real credential, replace it and load it from the environment."),
]
JWT = re.compile(r"\b(eyJ[0-9A-Za-z_-]{8,}\.eyJ[0-9A-Za-z_-]{8,}\.[0-9A-Za-z_-]{8,})")
BROWSER_VISIBLE = re.compile(
    r"\b((?:NEXT_PUBLIC_|VITE_|REACT_APP_|EXPO_PUBLIC_|NUXT_PUBLIC_|GATSBY_|PUBLIC_[A-Z0-9]+_)[A-Z0-9_]*"
    r"(?:SECRET|SERVICE_ROLE|PRIVATE_KEY|ADMIN_KEY|SK_LIVE|DATABASE_URL|DB_PASSWORD)[A-Z0-9_]*)")

# kind, level, pattern, file filter (regex on the path) or None, advice
RISKS = [
    ("TLS certificate check switched off", "high",
     r"rejectUnauthorized\s*:\s*false|NODE_TLS_REJECT_UNAUTHORIZED\s*=\s*['\"]?0|verify\s*=\s*False|"
     r"InsecureSkipVerify\s*:\s*true|CURLOPT_SSL_VERIFYPEER\s*,\s*(?:false|0)", None,
     "Remove it. With the check off, anyone on the network path can read and change the traffic."),
    ("Firebase rule open to everyone", "critical",
     r"allow\s+read\s*,\s*write\s*(?::\s*if\s+true)?\s*;|allow\s+(?:read|write)\s*:\s*if\s+true\s*;|"
     r"\"\.(?:read|write)\"\s*:\s*(?:true|\"true\")", r"(\.rules$|rules\.json$|firebase)",
     "Write rules that check the signed-in user against the owner of each document."),
    ("Firebase rule open to any signed-in user", "high",
     r"allow\s+read\s*,\s*write\s*:\s*if\s+request\.auth(?:\.uid)?\s*!=\s*null\s*;|"
     r"\"\.(?:read|write)\"\s*:\s*\"auth(?:\.uid)?\s*!==?\s*null\"", r"(\.rules$|rules\.json$|firebase)",
     "Any registered user can read or change everyone's data. Check ownership, not only sign-in."),
    ("Row-level security policy that allows everything", "medium",
     r"(?i)\b(?:using|with\s+check)\s*\(\s*true\s*\)", r"\.sql$",
     "A policy with (true) lets every caller through. Fine for public catalogue data, wrong for anything personal."),
    ("Policy trusts auth.uid() being empty", "high", r"(?i)auth\.uid\(\)\s+is\s+null", r"\.sql$",
     "Every signed-out request has an empty user id, so this branch returns rows to anyone."),
    ("Policy trusts user-editable metadata", "high", r"(?i)user_metadata", r"\.sql$",
     "Users can change their own user_metadata. Keep roles in app_metadata or in a table."),
    ("Row-level security switched off", "high", r"(?i)disable\s+row\s+level\s+security", r"\.sql$",
     "Turn it back on and write policies for the table."),
    ("Debug mode on", "medium", r"^\s*DEBUG\s*=\s*True\b", r"settings[^/]*\.py$",
     "Debug pages show settings and code to visitors. Read the value from the environment, default off."),
    ("CORS open to every origin with credentials", "medium",
     r"(?i)credentials\s*:\s*true[^\n]{0,80}origin\s*:\s*(?:true|['\"]\*['\"])|"
     r"origin\s*:\s*(?:true|['\"]\*['\"])[^\n]{0,80}credentials\s*:\s*true|"
     r"CORS_ALLOW_ALL_ORIGINS\s*=\s*True|CORS_ORIGIN_ALLOW_ALL\s*=\s*True", None,
     "List the origins that may call the API."),
    ("Sensitive value written to the log", "low",
     r"(?i)(?:console\.(?:log|info|debug|error)|logger?\.(?:info|debug|warn|warning|error)|print)\s*\("
     r"[^)\n]{0,120}\b(?:password|passwd|secret|token|authorization|api[_-]?key|iban|card[_-]?number|ssn|pesel)\b",
     r"\.(?:js|jsx|ts|tsx|mjs|cjs|py|rb|php|go|java|cs|kt)$",
     "Logs are read by more people and kept longer than the database. Log an identifier, not the value."),
    ("HTML inserted without escaping", "low", r"dangerouslySetInnerHTML|\bv-html\s*=|\.innerHTML\s*=|\{@html\s",
     r"\.(?:js|jsx|ts|tsx|vue|svelte)$",
     "Safe only if the content never comes from a user. Otherwise sanitise it or render it as text."),
    ("Code built from a string at run time", "low", r"(?<![.\w])eval\s*\(|new\s+Function\s*\(",
     r"\.(?:js|jsx|ts|tsx|mjs|cjs)$", "Make sure no user input can reach it."),
]


def run_git(root, *arguments):
    try:
        result = subprocess.run(["git", "-C", str(root), *arguments], capture_output=True, text=True,
                                errors="replace", timeout=120)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return result.stdout if result.returncode == 0 else None


def list_files(root):
    """Tracked and untracked-but-not-ignored files when it is a git repository, else a walk."""
    listed = run_git(root, "ls-files", "--cached", "--others", "--exclude-standard", "-z")
    if listed is not None:
        names = [name for name in listed.split("\0") if name]
        tracked = set((run_git(root, "ls-files", "-z") or "").split("\0"))
        return [(name, name in tracked) for name in names if not set(Path(name).parts) & SKIP_DIRS], True
    found = []
    for folder, folders, files in os.walk(root):
        folders[:] = [name for name in folders if name not in SKIP_DIRS]
        for name in files:
            found.append((str(Path(folder, name).relative_to(root)), False))
    return found, False


def mask(secret):
    secret = secret.strip()
    shown = secret[:4] if len(secret) > 12 else ""
    return f"{shown}… ({len(secret)} characters)"


def jwt_role(token):
    try:
        payload = token.split(".")[1]
        data = json.loads(base64.urlsafe_b64decode(payload + "=" * (-len(payload) % 4)))
        return data.get("role") if isinstance(data, dict) else None
    except (ValueError, IndexError, UnicodeDecodeError):
        return None


ENV_EXAMPLE = re.compile(r"\.(example|sample|template|dist|defaults)$")


def scan_line_for_secrets(line, example_file=False):
    """Yields (kind, level, masked preview, advice) for one line. In a file like .env.example a placeholder is never a finding."""
    if "repo-scan: ignore" in line:
        return
    for kind, level, pattern, advice in SECRETS:
        for match in re.finditer(pattern, line):
            secret = match.group(1) if match.groups() else match.group(0)
            if (level != "critical" or example_file) and PLACEHOLDER.search(secret):
                continue
            if kind == "Password or secret assigned in code" and (
                    re.search(r"process\.env|os\.environ|getenv|\$\{|\{\{|import\.meta", line)
                    or len(set(secret)) < 8 or not re.search(r"\d", secret)
                    or not re.search(r"[A-Za-z]", secret) or re.fullmatch(r"[a-z]+(?:[._-][a-z0-9]+)+", secret)):
                continue
            if kind == "Database URL with a password" and PLACEHOLDER.search(secret):
                continue
            yield kind, level, mask(secret), advice
    for match in JWT.finditer(line):
        role = jwt_role(match.group(1))
        if role == "service_role":
            yield ("Supabase service_role key (legacy JWT)", "critical", mask(match.group(1)),
                   "Rotate it. It bypasses row-level security. It must never be in a repository or a browser.")
        elif role and role not in ("anon",):
            yield ("Signed token committed to the repository", "medium", mask(match.group(1)),
                   "Check what this token grants and whether it is still valid.")
    for match in BROWSER_VISIBLE.finditer(line):
        yield ("Secret given a browser-visible name", "critical", match.group(1),
               "Variables with this prefix are shipped to every visitor's browser. Rename it, move the "
               "call to the server and rotate the value.")


def is_text(path):
    lowered = path.lower()
    return not any(lowered.endswith(suffix) for suffix in SKIP_SUFFIXES)


def read_text(path):
    try:
        if path.stat().st_size > MAX_BYTES:
            return None
        data = path.read_bytes()
    except OSError:
        return None
    if b"\0" in data[:4096]:
        return None
    return data.decode("utf-8", errors="replace")


def sql_tables_without_rls(sql_files):
    """Tables created in the public schema that no SQL file enables row-level security for."""
    name = r"(?:\"?public\"?\.)?\"?([A-Za-z_][A-Za-z0-9_]*)\"?"
    created, enabled = {}, set()
    for path, text in sql_files:
        for match in re.finditer(rf"(?is)create\s+table\s+(?:if\s+not\s+exists\s+)?((?:\"?[A-Za-z_]+\"?\.)?\"?[A-Za-z_][A-Za-z0-9_]*\"?)", text):
            full = match.group(1).replace('"', "")
            schema, _, table = full.rpartition(".")
            if schema in ("", "public"):
                created.setdefault(table.lower(), (path, text[:match.start()].count("\n") + 1))
        for match in re.finditer(rf"(?is)alter\s+table\s+(?:if\s+exists\s+)?(?:only\s+)?{name}\s+enable\s+row\s+level\s+security", text):
            enabled.add(match.group(1).lower())
        for match in re.finditer(rf"(?is)drop\s+table\s+(?:if\s+exists\s+)?{name}", text):
            created.pop(match.group(1).lower(), None)
    return [(table, where) for table, where in sorted(created.items()) if table not in enabled]


def scan_tree(root, with_licences):
    findings, notes = [], []
    files, is_git = list_files(root)
    names = {name for name, _ in files}
    basenames = {Path(name).name for name in names}
    sql_files, supabase = [], False

    for name, tracked in files:
        base = Path(name).name
        if re.fullmatch(r"\.env(\.(?!example|sample|template|dist|defaults)[A-Za-z0-9_.-]+)?", base) and tracked:
            findings.append(finding("critical", "Environment file committed to the repository", name, 0, base,
                                    "Remove it from git, add it to .gitignore and replace every secret it held: "
                                    "it stays in the history and in every copy."))
        if not is_text(name):
            continue
        text = read_text(root / name)
        if text is None:
            continue
        if name.lower().endswith(".sql"):
            sql_files.append((name, text))
        if "supabase" in text[:20000].lower():
            supabase = True
        env_example = bool(ENV_EXAMPLE.search(base))
        for number, line in enumerate(text.splitlines(), 1):
            if len(line) > 5000:
                continue
            for kind, level, preview, advice in scan_line_for_secrets(line, env_example):
                if env_example and level != "critical":
                    continue
                findings.append(finding(level, kind, name, number, preview, advice))
            if "repo-scan: ignore" in line:
                continue
            for kind, level, pattern, where, advice in RISKS:
                if where and not re.search(where, name, re.I):
                    continue
                if re.search(pattern, line):
                    findings.append(finding(level, kind, name, number, "", advice))
        lowered = text.lower()
        if "stripe" in lowered and "webhook" in lowered and re.search(r"\.(js|jsx|ts|tsx|mjs|py|rb|php|go|cs)$", name) \
                and re.search(r"(?i)(req|request)\.(body|json|rawBody|get_data|data)|await\s+\w+\.(text|json)\(\)", text) \
                and not re.search(r"constructEvent|construct_event|Webhook\.construct|ConstructEvent|"
                                  r"verifyHeader|verify_header|Stripe-Signature|stripe-signature", text):
            findings.append(finding("high", "Stripe webhook handler without a signature check", name, 0, "",
                                    "Verify the Stripe-Signature header with the endpoint's signing secret before "
                                    "acting on an event, or anyone can send fake 'payment succeeded' events."))
        if re.search(r"['\"]use client['\"]", text[:300]) and re.search(r"SERVICE_ROLE|sb_secret_|createClient\([^)]*service", text):
            findings.append(finding("critical", "Admin database key used in browser code", name, 0, "",
                                    "Move this call to the server. A key that bypasses row-level security must "
                                    "never reach the browser."))

    for table, (path, line) in sql_tables_without_rls(sql_files):
        level = "high" if supabase else "medium"
        findings.append(finding(level, f"Table '{table}' is created without row-level security", path, line, "",
                                "If the browser talks to the database directly (Supabase and similar), enable row "
                                "level security on the table and add policies. If only your server reads it, say so "
                                "in the report."))

    if is_git:
        ignore = read_text(root / ".gitignore") or ""
        if not re.search(r"(?m)^\s*\*?\.env", ignore):
            findings.append(finding("medium", ".gitignore does not exclude .env files", ".gitignore", 0, "",
                                    "Add .env and .env.* (keep .env.example) before the first secret lands in git."))
    else:
        notes.append("Not a git repository: ignored files could not be excluded and history was not checked.")
    for manifest, locks in MANIFESTS.items():
        for name in sorted(n for n in names if Path(n).name == manifest and len(Path(n).parts) <= 3):
            folder = Path(name).parent
            if not any(str(folder / lock) in names or (root / folder / lock).exists() for lock in locks):
                findings.append(finding("medium", "Dependencies without a lockfile", name, 0, "",
                                        "Commit the lockfile so that every build installs the same versions."))
            if manifest == "package.json":
                findings.extend(check_package_json(root, name, with_licences, notes))
    if not basenames & {"LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING"}:
        notes.append("No licence file in the repository. Fine for private code; needed before publishing it.")
    notes.append(f"Scanned {len(files)} files" + (" (git: tracked and unignored)." if is_git else "."))
    return findings, notes


def installed_packages(folder, wanted):
    """(name, metadata, brought in by) for every package the production dependencies need, found the way Node finds them."""
    queue = [(package, folder, "") for package in sorted(wanted)]
    seen, absent = set(), set()
    result = []
    while queue:
        package, start, parent = queue.pop(0)
        place = next((base / "node_modules" / package for base in (start, *start.parents)
                      if (base / "node_modules" / package / "package.json").is_file()), None)
        if place is None:
            absent.add(package)
            continue
        place = place.resolve()
        if place in seen:
            continue
        seen.add(place)
        try:
            meta = json.loads((place / "package.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            meta = None
        if not isinstance(meta, dict):
            absent.add(package)
            continue
        result.append((package, meta, parent))
        needs = meta.get("dependencies")
        queue += [(name, place, parent or package) for name in sorted(needs if isinstance(needs, dict) else {})]
    return result, absent


def check_package_json(root, name, with_licences, notes):
    found = []
    try:
        data = json.loads((root / name).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return found
    dependencies = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
    for package, version in sorted(dependencies.items()):
        if isinstance(version, str) and version.strip() in ("*", "latest", "x", ""):
            found.append(finding("medium", f"Dependency '{package}' has no pinned version range", name, 0, version,
                                 "Use a version range and a lockfile, so an upstream release cannot change your build unseen."))
    if with_licences:
        modules = (root / name).parent / "node_modules"
        if not modules.is_dir():
            notes.append(f"{name}: node_modules not installed, licences not checked. Install, then run again with --licences.")
            return found
        packages, absent = installed_packages((root / name).parent, data.get("dependencies", {}))
        notes.append(f"{name}: licences of {len(packages)} installed packages read, those pulled in by others included, development packages not.")
        if absent:
            shown = ", ".join(sorted(absent)[:10]) + (" and more" if len(absent) > 10 else "")
            notes.append(f"{name}: {len(absent)} packages are not installed or not readable, licence unchecked: {shown}.")
        for package, meta, parent in packages:
            label = f"'{package}'" + (f" (pulled in by '{parent}')" if parent else "")
            licence = meta.get("license") or meta.get("licenses") or ""
            if isinstance(licence, dict):
                licence = licence.get("type", "")
            if isinstance(licence, list):
                licence = " OR ".join(str(item.get("type", item)) if isinstance(item, dict) else str(item) for item in licence)
            licence = str(licence)
            if not licence or licence.upper() in ("UNLICENSED", "SEE LICENSE IN LICENSE"):
                found.append(finding("medium", f"Dependency {label} states no open-source licence", name, 0,
                                     licence or "none", "Read its terms before shipping. No licence means no permission."))
            elif re.search(r"AGPL|SSPL|BUSL|BSL-1\.1|Commons-Clause|Elastic", licence, re.I):
                found.append(finding("high", f"Dependency {label} has a licence with strong conditions", name, 0,
                                     licence, "Network copyleft or source-available terms can reach a hosted product. "
                                     "Ask a lawyer or replace the dependency. See the ip-and-open-source skill."))
            elif re.search(r"\bL?GPL", licence, re.I):
                found.append(finding("medium", f"Dependency {label} is under a copyleft licence", name, 0, licence,
                                     "Often fine for a hosted service, with conditions when you distribute code. "
                                     "Check how it is used. See the ip-and-open-source skill."))
    return found


def scan_history(root, limit):
    """Secrets in lines ever added, across all branches. Reports the commit, never the value."""
    findings, seen = [], set()
    try:
        process = subprocess.Popen(["git", "-C", str(root), "log", "--all", "-p", "-U0", "--no-color",
                                    "--format=commit %h %ad", "--date=short", f"-n{limit}"],
                                   stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, errors="replace")
    except OSError:
        return findings
    commit, path = "", ""
    for line in process.stdout:
        if line.startswith("commit "):
            commit = line[7:].strip()
        elif line.startswith("+++ b/"):
            path = line[6:].strip()
        elif line.startswith("+") and not line.startswith("+++") and len(line) < 5000:
            if set(Path(path).parts) & SKIP_DIRS or not is_text(path):
                continue
            for kind, level, preview, advice in scan_line_for_secrets(line[1:], bool(ENV_EXAMPLE.search(path))):
                if level == "low" or kind in ("Password or secret assigned in code",
                                              "Secret given a browser-visible name"):
                    continue
                key = (kind, path, preview)
                if key in seen:
                    continue
                seen.add(key)
                findings.append(finding(level, f"{kind} (in git history)", path, 0, f"{preview}, commit {commit}",
                                        "Deleting the line does not remove it from history or from copies. "
                                        "Revoke or rotate the secret first; rewriting history is optional after that."))
    process.wait()
    return findings


def finding(level, kind, path, line, preview, advice):
    return {"level": level, "kind": kind, "file": path, "line": line, "preview": preview, "fix": advice}


def report(findings, notes, as_json, root):
    order = {level: index for index, level in enumerate(reversed(LEVELS))}
    findings.sort(key=lambda item: (order[item["level"]], item["kind"], item["file"], item["line"]))
    if as_json:
        print(json.dumps({"path": str(root), "findings": findings, "notes": notes}, indent=2, ensure_ascii=False))
        return
    counts = {level: sum(1 for item in findings if item["level"] == level) for level in LEVELS}
    print(f"# Repository scan: {root}\n")
    print("Findings: " + ", ".join(f"{counts[level]} {level}" for level in reversed(LEVELS)) + "\n")
    for level in reversed(LEVELS):
        chosen = [item for item in findings if item["level"] == level]
        if not chosen:
            continue
        print(f"## {level.capitalize()}\n")
        for item in chosen:
            place = item["file"] + (f":{item['line']}" if item["line"] else "")
            preview = f" [{item['preview']}]" if item["preview"] else ""
            print(f"- **{item['kind']}** in `{place}`{preview}\n  Fix: {item['fix']}")
        print()
    if not findings:
        print("Nothing matched. That means the common mistakes are absent, not that the app is secure.\n")
    for note in notes:
        print(f"Note: {note}")
    print("\nThis scan does not test who can see whose data. Run the two-account test and have a person "
          "review sign-in, permissions and payments.")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", help="folder of the repository to scan")
    parser.add_argument("--history", action="store_true", help="also scan git history for secrets")
    parser.add_argument("--history-limit", type=int, default=2000, metavar="N", help="commits to read (default 2000)")
    parser.add_argument("--licences", action="store_true", help="check licences of installed npm packages, with what they pull in")
    parser.add_argument("--json", action="store_true", help="print JSON")
    parser.add_argument("--fail-on", choices=LEVELS, help="exit 1 if a finding at this level or above exists")
    arguments = parser.parse_args()
    root = Path(arguments.path).resolve()
    if not root.is_dir():
        parser.error(f"{root} is not a folder")
    findings, notes = scan_tree(root, arguments.licences)
    if arguments.history:
        if run_git(root, "rev-parse", "--git-dir") is None:
            notes.append("--history ignored: not a git repository.")
        else:
            findings.extend(scan_history(root, arguments.history_limit))
    report(findings, notes, arguments.json, root)
    if arguments.fail_on:
        threshold = LEVELS.index(arguments.fail_on)
        if any(LEVELS.index(item["level"]) >= threshold for item in findings):
            sys.exit(1)


if __name__ == "__main__":
    main()
