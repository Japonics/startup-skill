#!/usr/bin/env python3
"""Checks every skill against docs/AUTHORING.md.

    python3 scripts/validate.py [skill ...]

Frontmatter, length, the Ground rules block, links to files and to other skills, tool ids,
banned words, stale figures in funding skills, evals, sources and whether generated files are up to date. Standard library only.
"""
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIELDS = {"name", "description", "license", "metadata", "compatibility"}
SECTIONS = ["Ground rules", "Before you start", "Workflow", "Output", "Quality bar", "When to bring in a specialist",
            "Related skills", "Sources"]
MONEY = r"(?:€|£|\$|EUR|PLN|USD|GBP|CHF|DKK|SEK|CZK)\s?\d|\d[\d., ]*\s?(?:€|£|zł|PLN|EUR|USD|GBP|euro)\b"
YEAR = r"\b20(?:2[4-9]|3\d)\b"
MONTH = "January|February|March|April|May|June|July|August|September|October|November|December"
MONTH_PL = "stycznia|lutego|marca|kwietnia|maja|czerwca|lipca|sierpnia|września|października|listopada|grudnia"
STATE = re.compile(rf"\b(?:\d{{1,2}} )?(?:{MONTH}) 20[2-3]\d\b|\b20[2-3]\d-\d\d-\d\d\b|\b\d{{1,2}} (?:{MONTH_PL}) 20[2-3]\d\b|"
                   r"\b(?:in|since|from|until|by|before|after|as of|od|do|w) 20[2-3]\d\b|"
                   r"\b(?:recently|currently|as of today|at the moment|is due to|not yet in force|will apply from|came into force|has been in force)\b", re.I)
STATE_OK = re.compile(r"\bexample|invented|made[- ]up|historical|\bopened\b|zmyślon|przykład|histor|knowledge-date", re.I)
MIRRORS = ("gdpr-info.eu", "artificialintelligenceact.eu", "wetboekplus.nl", "lexetius.com", "codes.droit.org", "legalstart.fr", "hlc.com",
           "dirittobancario.it", "cyberresilienceact.eu", "axl.cefan.ulaval.ca", "legislation.gov.uk/eudr", "legislation.gov.uk/eudn")
FIGURE_OK = re.compile(r"historical|example|invented|opened|checked|rule of thumb|https?://", re.I)
NO_FIGURES = {"grants-and-programmes", "accelerator-selection", "yc-application", "fundraising-strategy", "community-and-support"}
BANNED = r"—| – |\bcrucial\b|\bleverag|\bseamless|\bjourney\b|\bdelve\b|\brobust\b|\bcomprehensive\b|!(\s|$)"
MAX_LINES = 400


def ground_rules():
    text = (ROOT / "docs/AUTHORING.md").read_text(encoding="utf-8")
    block = re.search(r"```markdown\n## Ground rules\n\n(.*?)```", text, re.S).group(1)
    return [line.strip() for line in block.strip().splitlines() if line.strip()]


def frontmatter(text):
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        return None, text
    fields, parent = {}, None
    for line in match.group(1).splitlines():
        if not line.strip():
            continue
        if line.startswith("  ") and parent:
            key, _, value = line.strip().partition(":")
            fields[parent][key.strip()] = value.strip().strip('"')
        else:
            key, _, value = line.partition(":")
            parent = key.strip()
            value = value.strip()
            if value[:1] == '"' and value[-1:] == '"' and len(value) > 1:
                value = value[1:-1].replace('\\"', '"').replace('\\\\', '\\')
            elif ": " in value or " #" in value:
                fields.setdefault("_problems", []).append(f"'{parent}' needs double quotes: it contains ': ' or ' #'")
            fields[parent] = value if value else {}
    return fields, text[match.end():]


def stale(path):
    """Lines that carry a date or the state of the law, which AUTHORING.md sends to the official page."""
    found, heading, fenced = [], "", False
    lines = path.read_text(encoding="utf-8").splitlines()
    if path.name.endswith(".example.md") and lines and re.search(r"invented|zmyślon", lines[0], re.I):
        return found  # an example that says so may carry the dates of its invented company
    for count, line in enumerate(lines, 1):
        if line.startswith("```"):
            fenced = not fenced
        if line.startswith("#"):
            heading = line
        if fenced or STATE_OK.search(line) or STATE_OK.search(heading):
            continue
        hit = STATE.search(re.sub(r"\]\([^)]*\)|https?://\S+|`[^`]*`", "", line))
        if hit:
            found.append((count, hit.group(0)))
    return found


def strict_yaml(text):
    """Double-quoted scalars must end where the line ends: a real YAML parser refuses \\\\" in the middle."""
    problems = []
    for line in re.match(r"---\n(.*?)\n---\n", text, re.S).group(1).splitlines():
        value = line.partition(":")[2].strip()
        if value.startswith('"') and not re.fullmatch(r'"(?:[^"\\]|\\["\\/nt])*"', value):
            problems.append(f"'{line.partition(':')[0].strip()}' is not a valid quoted YAML string")
    return problems


def prose(text):
    """Text without code blocks, inline code and quoted examples, where banned words are fine."""
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    return re.sub(r"`[^`\n]*`", "", text)


def document_tool():
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("document", ROOT / "scripts/document.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def check_templates(folder, ships):
    """Contract templates (assets/*.html with <meta name="review">) must parse, and their example must fill every field."""
    errors, tool = [], document_tool()
    for path in sorted((folder / "assets").glob("**/*.html")) if (folder / "assets").is_dir() else []:
        if '<meta name="review"' not in path.read_text(encoding="utf-8"):
            continue
        name = path.relative_to(folder)
        if not ships:
            errors.append(f'{name}: the skill has templates but no "documents": true in the catalogue')
        example = path.with_suffix(".example.json")
        try:
            tool.skeleton(tool.load(path))
            if not example.is_file():
                errors.append(f"{name}: no {example.name} with invented data")
                continue
            data = json.loads(example.read_text(encoding="utf-8"))
            if any((data.get("_status") or {}).get(key) for key in ("reviewed_by", "reviewed_on")):
                errors.append(f"{example.name}: _status says somebody reviewed it; only a founder may write that")
            document = tool.prepare(path, data)
            errors += [f"{name} with its example: {line.replace('warning: ', '')}" for line in tool.report(document, path, data)]
            tool.docx(document, False)
            tool.md(document, False)
        except (tool.Problem, ValueError) as error:
            errors.append(f"{name}: {error}")
    return errors


def check(skill, names, rules, tool_ids):
    errors, warnings = [], []
    folder = ROOT / "skills" / skill["name"]
    path = folder / "SKILL.md"
    if not path.is_file():
        return [f"no SKILL.md"], warnings
    text = path.read_text(encoding="utf-8")
    fields, body = frontmatter(text)
    if fields is None:
        return ["no frontmatter"], warnings
    errors += fields.pop("_problems", []) + strict_yaml(text)
    if set(fields) - FIELDS:
        errors.append(f"frontmatter fields outside the standard: {sorted(set(fields) - FIELDS)}")
    if fields.get("name") != skill["name"]:
        errors.append(f"name '{fields.get('name')}' differs from the folder")
    description = fields.get("description") or ""
    if not isinstance(description, str) or not 80 <= len(description) <= 1024:
        errors.append(f"description has {len(description)} characters, needs 80 to 1024")
    metadata = fields.get("metadata") if isinstance(fields.get("metadata"), dict) else {}
    for key in ("author", "version", "knowledge-date", "stage"):
        if not metadata.get(key):
            errors.append(f"metadata.{key} missing")
    if metadata.get("stage") and metadata["stage"] != skill["stage"]:
        errors.append(f"metadata.stage '{metadata['stage']}' differs from the catalogue '{skill['stage']}'")
    lines = text.count("\n") + 1
    if lines > MAX_LINES:
        errors.append(f"SKILL.md has {lines} lines, limit {MAX_LINES}")
    for section in SECTIONS:
        if not re.search(rf"^## {re.escape(section)}", body, re.M):
            errors.append(f"section '{section}' missing")
    flat = " ".join(line.strip() for line in body.splitlines())
    for rule in rules:
        if rule not in flat:
            errors.append(f"Ground rules differ from AUTHORING.md near: {rule[:60]}")
            break

    documents = [path] + sorted((folder / "references").glob("*.md")) if (folder / "references").is_dir() else [path]
    for document in documents:
        content = document.read_text(encoding="utf-8")
        name = document.relative_to(folder)
        if document.name != "sources.md":
            for match in re.finditer(BANNED, prose(content)):
                line = prose(content)[:match.start()].count("\n") + 1
                warnings.append(f"{name}: banned wording '{match.group(0).strip()}' (about line {line})")
        if document.name in ("sources.md", "official-sources.md"):
            continue
        for target in re.findall(r"\]\((?!https?:|mailto:|#)([^)#\s]+)", content):
            if not (document.parent / target).exists() and not (folder / target).exists():
                errors.append(f"{name}: link to missing file {target}")
        for target in set(re.findall(r"`((?:references|assets|scripts|tools)/[A-Za-z0-9_./-]+\.[a-z]+)`", content)):
            if not (folder / target).exists() and "<" not in target:
                errors.append(f"{name}: mentions missing file {target}")
        for tool in set(re.findall(r"cookbook_tool\.py (?:run|show) ([a-z0-9-]+)", content)):
            if tool not in tool_ids:
                errors.append(f"{name}: unknown tool '{tool}'")
            elif not (folder / "tools" / f"{tool}.json").is_file():
                errors.append(f"{name}: tool '{tool}' is not shipped with this skill (add its article to the catalogue)")
    for other in set(re.findall(r"`([a-z][a-z0-9]+(?:-[a-z0-9]+)+)`", body)):
        if other.startswith(("startup-", "founder")) and other not in names and other not in tool_ids:
            warnings.append(f"mentions `{other}`, which is not a skill")
    related = re.search(r"^## Related skills\n(.*?)(?=^## |\Z)", body, re.M | re.S)
    for other in set(re.findall(r"`([a-z0-9-]+)`", related.group(1))) if related else []:
        if other not in names:
            errors.append(f"Related skills: `{other}` does not exist")

    for document in [path, *sorted((folder / "references").glob("*.md")), *sorted((folder / "assets").glob("**/*.md")), *sorted((folder / "assets").glob("**/*.html"))]:
        if document.name not in ("sources.md", "official-sources.md"):
            warnings += [f"{document.relative_to(folder)}:{count}: date or state of the law '{what}'" for count, what in stale(document)]
    for document in sorted((folder / "references").glob("*.md")) + [path]:
        content = document.read_text(encoding="utf-8")
        if document.name != "sources.md":
            errors += [f"{document.relative_to(folder)}: private copy of a law, {host}" for host in MIRRORS if host in content]
    if skill.get("consult") not in (None, "doctor"):
        for document in sorted((folder / "assets").glob("*.md")):
            if document.name.startswith("example") or ".example" in document.name:
                continue
            if not re.search(r"^\W*status\W", document.read_text(encoding="utf-8"), re.I | re.M):
                warnings.append(f"{document.relative_to(folder)}: no status line; add it if anybody outside the company will see the document")

    if skill["name"] in NO_FIGURES:
        for document in [path, *sorted((folder / "references").glob("*.md")), *sorted((folder / "assets").glob("*.md"))]:
            if document.name == "sources.md":
                continue
            heading = ""
            for count, line in enumerate(document.read_text(encoding="utf-8").splitlines(), 1):
                if line.startswith("#"):
                    heading = line
                if "knowledge-date" in line or FIGURE_OK.search(line) or FIGURE_OK.search(heading):
                    continue
                if re.search(MONEY, line) or re.search(YEAR, line):
                    warnings.append(f"{document.relative_to(folder)}:{count}: figure or year that will go stale")

    evals = folder / "evals/evals.json"
    if not evals.is_file():
        errors.append("evals/evals.json missing")
    else:
        try:
            data = json.loads(evals.read_text(encoding="utf-8"))
            if len(data["triggers"]["should"]) < 3 or len(data["triggers"]["should_not"]) < 3:
                errors.append("evals: at least three triggers each way")
            if len(data["cases"]) < 4:
                errors.append("evals: at least four cases")
            if any(not case.get("pass_if") for case in data["cases"]):
                errors.append("evals: a case without pass_if")
        except (ValueError, KeyError, TypeError) as error:
            errors.append(f"evals: {error!r}")
    extra = folder / "sources.extra.json"
    if extra.is_file():
        try:
            groups = json.loads(extra.read_text(encoding="utf-8"))
            count = sum(len(group["sources"]) for group in groups)
            for source in (s for g in groups for s in g["sources"]):
                if source.get("url", "").startswith("http://"):
                    errors.append(f"sources.extra.json: not encrypted: {source['url']}")
                errors += [f"sources.extra.json: private or foreign copy of a law: {source['url']}" for host in MIRRORS if host in source.get("url", "")]
                if not source.get("opened"):
                    warnings.append(f"sources.extra.json: no \"opened\" for {source.get('url')}")
            if any(not s.get("url", "").startswith("http") or not s.get("title") for g in groups for s in g["sources"]):
                errors.append("sources.extra.json: a source without title or url")
            if count < 5:
                warnings.append(f"only {count} sources opened for this skill")
        except (ValueError, KeyError, TypeError) as error:
            errors.append(f"sources.extra.json: {error!r}")
    else:
        warnings.append("no sources.extra.json")
    errors += check_templates(folder, skill.get("documents"))
    for script in sorted((folder / "scripts").glob("*.py")) if (folder / "scripts").is_dir() else []:
        try:
            compile(script.read_text(encoding="utf-8"), str(script), "exec")
        except SyntaxError:
            errors.append(f"scripts/{script.name} does not compile")
    return errors, warnings


def main():
    catalog = json.loads((ROOT / "catalog/skills.json").read_text(encoding="utf-8"))
    names = {skill["name"] for skill in catalog["skills"]}
    tool_ids = {path.stem for path in (ROOT / "tools").glob("*.json")} - {"catalog"}
    chosen = set(sys.argv[1:])
    rules, failed, noted = ground_rules(), 0, 0
    folders = {path.name for path in (ROOT / "skills").iterdir() if path.is_dir()}
    for stray in sorted(folders - names):
        print(f"FAIL {stray}: folder is not in catalog/skills.json")
        failed += 1
    listed = {Path(entry).name for plugin in json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))["plugins"]
              for entry in plugin.get("skills", [])}
    if listed != names:
        print(f"FAIL .claude-plugin/marketplace.json differs from the catalogue: {sorted(listed ^ names)}")
        failed += 1
    for skill in catalog["skills"]:
        if chosen and skill["name"] not in chosen:
            continue
        errors, warnings = check(skill, names, rules, tool_ids)
        failed += bool(errors)
        noted += len(warnings)
        print(f"{'FAIL' if errors else 'ok  '} {skill['name']}")
        for line in errors:
            print(f"      error: {line}")
        for line in warnings:
            print(f"      note:  {line}")
    drift = subprocess.run([sys.executable, str(ROOT / "scripts/build.py"), "--check"], capture_output=True, text=True)
    if drift.returncode:
        print("FAIL generated files are out of date: run python3 scripts/build.py")
        failed += 1
    print(f"\n{len(catalog['skills'])} skills, {failed} failing, {noted} notes")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
