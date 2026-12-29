#!/usr/bin/env python3
"""Find the drafts in a startup/ folder, say who must review them, and notice changes after a review.

  scan    list every document that carries a draft status, with specialist, urgency, gaps and age,
          compare it with the review record, and write an index for the review pack
  record  write down a review that has really taken place: who, when, which version, what remains
  hash    print the SHA-256 of files, whole and without the status line

Files with the same name in one folder (nda.json, nda.html, nda.pdf) count as one document.
The status line and "_status" are left out of the content hash, so filling them in after a
review is not reported as a change. Everything else is.

The script reads and writes local files only. It never writes to your documents and never decides
that a document is good: it repeats what a person told it. Python 3.9 or newer, no packages.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import sys
from pathlib import Path

SOURCES = (".json", ".md", ".html")
OUTPUTS = (".pdf", ".docx")
SKIP_DIRS = {"node_modules", "reviews", "__pycache__"}
MAX_BYTES = 10_000_000
STATUS_LINE = re.compile(r"^\W*status\W*\s*draft.*$", re.I | re.M)
REVIEWED_LINE = re.compile(r"^\W*(?:status\W*\s*)?reviewed by\W+(?!_)\S.*$", re.I | re.M)
HANDOFF = re.compile(r"(lawyer|accountant|adviser|advisor|notary|specialist).*(brief|question|handoff|hand-off)|"
                     r"(brief|question|handoff|hand-off).*(lawyer|accountant|adviser|advisor)|^review-(list|brief)$", re.I)
URGENCY = {1: "never without review", 2: "before it goes out or live", 3: "may wait, risk written down"}
OUTCOMES = ("approved", "approved-with-changes", "changes-needed", "rejected")
STATES = ("changed after review", "changes asked", "marked reviewed, no record", "review due", "draft", "reviewed")

# First match wins. (pattern on the path, field, specialists, urgency, why)
RULES = [
    (r"incident|breach", "incident", "data protection lawyer; insurance broker", 1, "short legal deadlines"),
    (r"regulated", "regulated activity", "regulatory lawyer for the field", 1, "working without a licence can be an offence"),
    (r"^founders?/|founders-agreement|shareholder|vesting", "founders and shares", "company lawyer; notary where the law asks for one", 1,
     "shares and founder rights are hard to correct later"),
    (r"^exit/|insolven|closure", "sale or closure", "company or insolvency lawyer; tax adviser", 1, "personal liability of directors, deadlines"),
    (r"^funding/pitch", "statements to investors", "investment lawyer", 3, "statements can be relied on, final check before the round"),
    (r"^funding/(programmes|grants)|grant", "public funding", "lawyer; accountant", 2, "money may have to be paid back"),
    (r"^funding/|term-sheet|cap-table|safe\b|convertible", "investment", "investment lawyer; tax adviser", 1, "control and shares change hands"),
    (r"^(team|hire|hiring|people)/|employ|option-plan|contractor", "employment", "employment lawyer; accountant for payroll", 1,
     "mandatory law, back payments"),
    (r"^company/|articles-of-association|incorporation", "company formation", "company lawyer or notary; tax adviser", 1, "form requirements"),
    (r"^taxes/|\bvat\b|\btax", "tax", "tax adviser", 1, "back tax and interest"),
    (r"^legal/(terms|returns|consent)|refund|withdrawal", "terms and consumers", "IT and consumer lawyer", 1, "void terms, warning letters"),
    (r"^legal/(privacy|cookies|data-map|dpa)|privacy", "data protection", "data protection lawyer", 2, "duties start with the first user"),
    (r"^legal/ai-agent", "AI agent", "IT and contract lawyer; insurance broker", 2, "acts for customers"),
    (r"^legal/ai-act", "AI Act", "IT and regulatory lawyer", 2, "prohibited and high-risk uses"),
    (r"^legal/ip|trade-?mark|patent", "intellectual property", "IP lawyer; patent or trade mark attorney for filings", 2, "deadlines and lost novelty"),
    (r"^legal/claims|testimonial|advertis", "advertising claims", "competition lawyer", 2, "warning letters"),
    (r"^contracts/|agreement|contract", "customer contracts", "contract lawyer", 2, "binding once signed"),
    (r"^payments/", "payments", "lawyer; accountant", 2, "licences and tax"),
    (r"^(partnerships|expansion)/", "partners and new markets", "contract lawyer in the target country; tax adviser", 2, "foreign mandatory law"),
    (r"^legal/", "legal, other", "lawyer", 2, "legal effect"),
    (r"^(pricing|numbers|metrics)/", "numbers", "accountant", 3, "check before it is shown to an investor or bank"),
]
FALLBACK = ("other", "lawyer", 3, "carries a draft status")


def fail(message):
    sys.exit(f"error: {message}")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    if path.stat().st_size > MAX_BYTES:
        raise ValueError("larger than 10 MB, not read")
    return path.read_bytes()


def content_hash(path, raw):
    """Hash of what a reviewer judges: without status line, _status, _note, _help and page styling."""
    suffix = path.suffix.lower()
    text = raw.decode("utf-8", "replace").replace("\r\n", "\n")
    if suffix == ".json":
        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            return sha(raw)
        if isinstance(data, dict):
            data = {k: v for k, v in data.items() if not k.startswith("_")}
        return sha(json.dumps(data, sort_keys=True, ensure_ascii=False).encode())
    if suffix == ".md":
        text = REVIEWED_LINE.sub("", STATUS_LINE.sub("", text))
        return sha(re.sub(r"\n{2,}", "\n\n", text).strip().encode())
    if suffix == ".html":
        text = re.sub(r"(?is)<style\b.*?</style>|<div class=\"watermark\".*?</div>|<p class=\"status\">.*?</p>", "", text)
        text = re.sub(r"(?is)<p>\W*status\W*\s*draft.*?</p>", "", text)
        return sha(re.sub(r"\s+", " ", text).strip().encode())
    return sha(raw)


def json_gaps(value, path=""):
    if isinstance(value, dict):
        return [g for k, v in value.items() if not k.startswith("_") for g in json_gaps(v, f"{path}.{k}" if path else k)]
    if isinstance(value, list):
        return [g for i, v in enumerate(value) for g in json_gaps(v, f"{path}[{i}]")]
    empty = value is None or (isinstance(value, str) and (not value.strip() or re.fullmatch(r"\[.*\]", value.strip())))
    return [path] if empty else []


def text_gaps(text):
    text = re.sub(r"(?s)```.*?```|`[^`\n]*`|<!--.*?-->", "", text)
    found = [m.group(1).split("|")[0].strip() for m in re.finditer(r"\{\{([^}]+)\}\}", text)]
    text = re.sub(r"\{\{[^}]+\}\}", "", text)
    for match in re.finditer(r"\[([^\[\]\n]{2,160})\](?![(\[:])", text):
        found.append(match.group(1).strip())
    for match in re.finditer(r"<(\.{2,3}|[a-z][^<>=\n\"/]*[ .][^<>=\n\"/]*)>", text, re.I):
        found.append(match.group(1).strip())
    if re.search(r"_{5,}", STATUS_LINE.sub("", text)):
        found.append("empty line to fill in")
    return list(dict.fromkeys(found))


def classify(relative):
    path = relative.lower()
    for pattern, field, who, urgency, why in RULES:
        if re.search(pattern, path):
            return field, who, urgency, why
    return FALLBACK


def collect(folder):
    """Group files by folder and name without ending. Returns {key: [Path, ...]}."""
    groups = {}
    for base, dirs, files in os.walk(folder, followlinks=False):
        dirs[:] = sorted(d for d in dirs if not d.startswith(".") and d not in SKIP_DIRS)
        for name in sorted(files):
            path = Path(base) / name
            if name.startswith(".") or path.is_symlink() or path.suffix.lower() not in SOURCES + OUTPUTS:
                continue
            key = path.relative_to(folder).with_suffix("").as_posix()
            groups.setdefault(key, []).append(path)
    return groups


def examine(folder, key, paths, today):
    doc = {"document": key, "files": [], "gaps": [], "problems": [], "draft": False, "marked": None, "tracked": False}
    newest, wording = 0.0, ""
    for path in paths:
        relative = path.relative_to(folder).as_posix()
        try:
            raw = read(path)
        except (OSError, ValueError) as error:
            doc["problems"].append(f"{relative}: {error}")
            continue
        newest = max(newest, path.stat().st_mtime)
        suffix = path.suffix.lower()
        doc["files"].append({"file": relative, "sha256": sha(raw), "content_sha256": content_hash(path, raw)})
        text = raw.decode("utf-8", "replace") if suffix in SOURCES else ""
        if suffix == ".json":
            try:
                data = json.loads(text)
            except json.JSONDecodeError as error:
                doc["problems"].append(f"{relative}: not valid JSON, line {error.lineno}")
                continue
            if isinstance(data, dict) and isinstance(data.get("_status"), dict):
                doc["tracked"] = True
                status = data["_status"]
                if status.get("reviewed_by") and status.get("reviewed_on"):
                    doc["marked"] = f"{status['reviewed_by']}, {status['reviewed_on']}"
                else:
                    doc["draft"] = True
                doc["gaps"] += json_gaps(data)
        elif suffix == ".md":
            line = STATUS_LINE.search(text)
            if line:
                doc["tracked"] = doc["draft"] = True
                wording += " " + line.group(0)
                doc["gaps"] += text_gaps(text)
            elif REVIEWED_LINE.search(text):
                doc["tracked"] = True
                doc["marked"] = REVIEWED_LINE.search(text).group(0).strip()[:120]
        elif suffix == ".html":
            if 'class="watermark"' in text:
                doc["tracked"] = doc["draft"] = True
                found = re.search(r'<p class="status">(.*?)</p>', text, re.S)
                wording += " " + (found.group(1) if found else "")
            elif "{{" in text and "data-if" in text:
                doc["tracked"] = True
    field, who, urgency, why = classify(key)
    wording = wording.lower()
    for word, role in (("accountant", "accountant"), ("tax adviser", "tax adviser"), ("trade mark attorney", "trade mark attorney")):
        if word in wording and role not in who:
            who += f"; {role}"
    age = max(0, (today - datetime.date.fromtimestamp(newest)).days) if newest else None
    doc.update(field=field, specialist=who, urgency=urgency, why=why, age_days=age, gaps=list(dict.fromkeys(doc["gaps"])),
               handoff=bool(HANDOFF.search(Path(key).name)))
    return doc


def load_record(path):
    if not path.is_file():
        return {"reviews": []}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as error:
        fail(f"cannot read the review record {path}: {error}")
    reviews = data.get("reviews") if isinstance(data, dict) else None
    if not isinstance(reviews, list):
        fail(f'{path} must hold an object with a list "reviews"')
    for number, item in enumerate(reviews, 1):
        if not isinstance(item, dict) or not isinstance(item.get("document"), str) or not isinstance(item.get("files"), list):
            fail(f'{path}: review {number} needs "document" and "files"')
    return data


def settle(doc, reviews, today):
    """Compare a document with its latest review and set its state."""
    mine = [r for r in reviews if r["document"] == doc["document"]]
    doc["review"], doc["changed_files"] = None, []
    if not mine:
        doc["state"] = "marked reviewed, no record" if doc["marked"] else "draft"
        return
    # two reviews on one day: the one written down later counts
    last = max(enumerate(mine), key=lambda pair: (str(pair[1].get("reviewed_on", "")), pair[0]))[1]
    doc["review"] = {k: last.get(k) for k in ("reviewer", "role", "reviewed_on", "outcome", "next_review", "remaining_risks")}
    now = {f["file"]: f for f in doc["files"]}
    for old in last["files"]:
        name = str(old.get("file", ""))
        if Path(name).suffix.lower() in OUTPUTS:
            continue
        new = now.get(name)
        if new is None:
            doc["changed_files"].append(f"{name} (missing)")
        elif new["sha256"] != old.get("sha256") and new["content_sha256"] != old.get("content_sha256"):
            doc["changed_files"].append(name)
    known = {str(f.get("file")) for f in last["files"]}
    doc["changed_files"] += [f"{n} (added)" for n in now if n not in known and Path(n).suffix.lower() in SOURCES]
    if doc["changed_files"]:
        doc["state"] = "changed after review"
    elif last.get("outcome") in ("changes-needed", "rejected"):
        doc["state"] = "changes asked"
    elif last.get("next_review") and str(last["next_review"]) <= today.isoformat():
        doc["state"] = "review due"
    else:
        doc["state"] = "reviewed"


def cell(value):
    return str(value).replace("|", "\\|").replace("\n", " ")


def index(folder, docs, loose, today, record_path):
    drafts = [d for d in docs if not d["handoff"]]
    briefs = [d for d in docs if d["handoff"]]
    open_docs = [d for d in drafts if d["state"] != "reviewed"]
    lines = [f"# Index of the review pack", "", f"Made on {today.isoformat()} from `{folder.name}/`. "
             f"{len(drafts)} documents, {len(open_docs)} open, {sum(bool(d['gaps']) for d in open_docs)} with gaps.", ""]
    alarms = [d for d in drafts if d["state"] in ("changed after review", "marked reviewed, no record")]
    if alarms:
        lines += ["## Look at these first", ""]
        for d in alarms:
            if d["state"] == "changed after review":
                lines.append(f"- `{d['document']}`: changed since {cell(d['review']['reviewer'])} reviewed it on {d['review']['reviewed_on']}: "
                             f"{', '.join(d['changed_files'])}. The review does not cover this version.")
            else:
                lines.append(f"- `{d['document']}`: says \"{cell(d['marked'])}\", but the record has no such review. Ask who checked which version.")
        lines.append("")
    lines += ["## Documents, most harmful first", "", "| # | Document | State | Urgency | Specialist | Gaps | Days since change |",
              "|---|---|---|---|---|---|---|"]
    for number, d in enumerate(drafts, 1):
        lines.append(f"| {number} | `{cell(d['document'])}` | {d['state']} | {d['urgency']}: {URGENCY[d['urgency']]} | {cell(d['specialist'])} | "
                     f"{len(d['gaps'])} | {'' if d['age_days'] is None else d['age_days']} |")
    if not drafts:
        lines.append("| | no document with a draft status found | | | | | |")
    by_field = {}
    for d in open_docs:
        by_field.setdefault(d["specialist"], []).append(d)
    lines += ["", "## One visit for each kind of specialist", ""]
    for who, group in by_field.items():
        lines.append(f"- **{who}:** " + ", ".join(f"`{d['document']}`" for d in group))
    lines += ["", "## Close the gaps before you pay anyone to read", ""]
    for d in open_docs:
        if d["gaps"]:
            shown = "; ".join(cell(g)[:80] for g in d["gaps"][:8])
            lines.append(f"- `{d['document']}` ({len(d['gaps'])}): {shown}{' and more' if len(d['gaps']) > 8 else ''}")
    lines += ["", "## Briefs and question lists that already exist", ""]
    lines += [f"- `{d['document']}`: {d['specialist']}" for d in briefs] or ["- none found"]
    if loose:
        lines += ["", "## Files in sensitive folders without a status line", "",
                  "Nobody can see whether these were checked. Add a status line or confirm that they are only working notes.", ""]
        lines += [f"- `{name}`" for name in loose[:40]] + ([f"- and {len(loose) - 40} more"] if len(loose) > 40 else [])
    problems = [p for d in docs for p in d["problems"]]
    if problems:
        lines += ["", "## Could not be read", ""] + [f"- {cell(p)}" for p in problems]
    lines += ["", "## Versions in this pack", "", "| File | SHA-256 |", "|---|---|"]
    lines += [f"| `{cell(f['file'])}` | `{f['sha256']}` |" for d in open_docs for f in d["files"]]
    lines += ["", f"Review record: `{record_path}`. The urgency and the specialist come from fixed rules about folder names. "
              "Correct them where the facts are different."]
    return "\n".join(lines) + "\n"


def do_scan(args):
    folder = Path(args.folder)
    if not folder.is_dir():
        fail(f"{folder} is not a folder")
    today = datetime.date.today()
    record_path = Path(args.record) if args.record else folder / "legal/reviews/review-record.json"
    reviews = load_record(record_path)["reviews"]
    recorded = {r["document"] for r in reviews}
    docs, loose, problems = [], [], []
    for key, paths in collect(folder).items():
        doc = examine(folder, key, paths, today)
        if args.only and args.only.lower() not in key.lower():
            continue
        if doc["tracked"] or key in recorded or doc["handoff"] or doc["problems"]:
            settle(doc, reviews, today)
            docs.append(doc)
        elif doc["urgency"] == 1 and any(p.suffix.lower() in (".md",) + OUTPUTS for p in paths):
            loose.append(key)
    for missing in sorted(recorded - {d["document"] for d in docs}):
        if not args.only or args.only.lower() in missing.lower():
            problems.append(f"{missing}: in the review record, but the files are gone or renamed")
    docs.sort(key=lambda d: (d["state"] == "reviewed", d["urgency"], STATES.index(d["state"]), d["document"]))
    text = index(folder, docs, loose, today, record_path)
    if problems:
        text += "\n" + "\n".join(f"- {p}" for p in problems) + "\n"
    if args.json:
        payload = {"made_on": today.isoformat(), "folder": folder.name, "documents": docs, "without_status": loose, "missing": problems}
        write(Path(args.json), json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
    if args.out:
        write(Path(args.out), text)
        print(f"wrote {args.out}: {len([d for d in docs if not d['handoff']])} documents, "
              f"{sum(d['state'] == 'changed after review' for d in docs)} changed after review")
    else:
        print(text, end="")
    if args.fail_on_changed and any(d["state"] == "changed after review" for d in docs):
        sys.exit(1)


def write(path, text):
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    except OSError as error:
        fail(f"cannot write {path}: {error.strerror}")


def day(text, name, future=False):
    try:
        value = datetime.date.fromisoformat(text)
    except ValueError:
        fail(f"{name} must be a date such as 2027-01-31, not {text!r}")
    if not future and value > datetime.date.today():
        fail(f"{name} lies in the future. Record a review only after it has happened")
    return value.isoformat()


def do_record(args):
    folder, target = Path(args.folder).resolve(), Path(args.file).resolve()
    if not folder.is_dir():
        fail(f"{args.folder} is not a folder")
    try:
        key = target.relative_to(folder).with_suffix("").as_posix()
    except ValueError:
        fail(f"{args.file} is not inside {args.folder}")
    paths = collect(folder).get(key)
    if not paths:
        fail(f"no document found at {args.file}")
    reviewer = " ".join(args.reviewer.split())
    if len(reviewer) < 4 or re.search(r"\b(ai|gpt|chatgpt|claude|gemini|copilot|assistant|agent|bot|tbd|todo|unknown|n/a)\b", reviewer, re.I):
        fail("--reviewer must be the name of the person who checked the document. An AI tool is not a reviewer")
    reviewed_on = day(args.date, "--date")
    next_review = day(args.next_review, "--next-review", future=True) if args.next_review else None
    if next_review and next_review <= reviewed_on:
        fail("--next-review must be later than --date")
    doc = examine(folder, key, paths, datetime.date.today())
    if doc["problems"]:
        fail("; ".join(doc["problems"]))
    if args.pack:
        try:
            pack = json.loads(Path(args.pack).read_text(encoding="utf-8"))
            sent = {f["file"]: f["content_sha256"] for d in pack["documents"] if d["document"] == key for f in d["files"]}
        except (OSError, ValueError, KeyError, TypeError) as error:
            fail(f"cannot use the pack {args.pack}: {error}")
        differ = [f["file"] for f in doc["files"] if Path(f["file"]).suffix.lower() in SOURCES and sent.get(f["file"]) != f["content_sha256"]]
        if differ and not args.changes:
            fail("these files differ from the version you sent: " + ", ".join(differ) +
                 ".\nIf the reviewer has seen and accepted the new version, say what changed with --changes")
    record_path = Path(args.record) if args.record else folder / "legal/reviews/review-record.json"
    data = load_record(record_path)
    data["reviews"].append({
        "document": key, "reviewer": reviewer, "role": args.role, "registration": args.registration, "country": args.country,
        "reviewed_on": reviewed_on, "outcome": args.outcome, "scope": args.scope, "changes": args.changes,
        "remaining_risks": args.risk or [], "next_review": next_review, "files": doc["files"]})
    write(record_path, json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print(f"recorded in {record_path}: {key}, {args.outcome}, {len(doc['files'])} files")
    if args.outcome.startswith("approved"):
        print("Now the founder, not a tool, fills in the status of the document:")
        if any(f["file"].endswith(".json") for f in doc["files"]):
            print(f'  "_status": {{"reviewed_by": "{reviewer}, {args.role}", "reviewed_on": "{reviewed_on}"}}   then render with --final')
        if any(f["file"].endswith(".md") for f in doc["files"]):
            print(f"  first line: Reviewed by: {reviewer}, {args.role}, on {reviewed_on}. Scope: {args.scope}")
    if doc["gaps"]:
        print(f"note: the document still has {len(doc['gaps'])} gaps, for example: {'; '.join(doc['gaps'][:3])}")


def do_hash(args):
    for name in args.files:
        path = Path(name)
        try:
            raw = read(path)
        except (OSError, ValueError) as error:
            fail(f"{name}: {error}")
        print(f"{sha(raw)}  {name}\n{content_hash(path, raw)}  {name} (without status)")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    scan = sub.add_parser("scan", help="list drafts, gaps and changes, write the index")
    scan.add_argument("folder", help="usually startup")
    scan.add_argument("--out", help="write the index as Markdown to this file")
    scan.add_argument("--json", help="also write everything as JSON; keep it as proof of what you sent")
    scan.add_argument("--record", help="review record (default: FOLDER/legal/reviews/review-record.json)")
    scan.add_argument("--only", metavar="TEXT", help="only documents whose path contains this text")
    scan.add_argument("--fail-on-changed", action="store_true", help="exit code 1 if a document changed after its review")
    rec = sub.add_parser("record", help="write down a finished review")
    rec.add_argument("folder", help="usually startup")
    rec.add_argument("file", help="one file of the document, in the version the reviewer accepted")
    rec.add_argument("--reviewer", required=True, help="name of the person")
    rec.add_argument("--role", required=True, help="for example: advocate, tax adviser, notary")
    rec.add_argument("--country", required=True, help="country whose law was checked")
    rec.add_argument("--registration", default="", help="register and number, as you checked it")
    rec.add_argument("--date", required=True, help="day of the review, YYYY-MM-DD")
    rec.add_argument("--outcome", required=True, choices=OUTCOMES)
    rec.add_argument("--scope", required=True, help="what was checked and what was not")
    rec.add_argument("--changes", default="", help="what was changed because of the review")
    rec.add_argument("--risk", action="append", help="a remaining risk; may be used several times")
    rec.add_argument("--next-review", help="YYYY-MM-DD")
    rec.add_argument("--pack", help="JSON written by scan when you sent the pack: refuses files changed since then")
    rec.add_argument("--record", help="review record (default: FOLDER/legal/reviews/review-record.json)")
    hashes = sub.add_parser("hash", help="print SHA-256 of files")
    hashes.add_argument("files", nargs="+")
    args = parser.parse_args()
    {"scan": do_scan, "record": do_record, "hash": do_hash}[args.command](args)


if __name__ == "__main__":
    main()
