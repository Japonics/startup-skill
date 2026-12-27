#!/usr/bin/env python3
"""Which documents this company needs, which it has, and what is wrong with the set.

    python3 scripts/documents.py questions                         the facts it needs
    python3 scripts/documents.py start startup/documents/register.json --country ee
    python3 scripts/documents.py report startup/documents/register.json [--root startup] [--lang pl] [--out startup/documents/register.md]

Facts are yes, planned, no or unknown. "planned" means within about three months.
A document is needed NOW when all its facts are yes, BEFORE an event when one of them is planned,
and NOT NEEDED when one is no. The script reads the register and checks that files exist.
It does not read contracts and does not say that a document is valid. Local files only, standard library only.
Exit code 1 when a document that is needed now is missing or a serious problem was found, 2 for bad input.
"""
import argparse
import datetime
import json
import sys
from pathlib import Path

DATA = json.loads((Path(__file__).resolve().parent.parent / "assets/documents.json").read_text(encoding="utf-8"))
DOCUMENTS = {d["id"]: d for d in DATA["documents"]}
RANK = {"no": 0, "unknown": 1, "planned": 2, "yes": 3}
LEVEL = {0: "not needed", 1: "ask first", 2: "before", 3: "now"}
STATES = ["missing", "draft", "reviewed", "signed", "filed", "published", "in use"]
DONE = {"signed", "filed", "published", "in use"}
TEXT = {
    "en": {"title": "Company documents", "status": "Working list. General information, not legal advice. A lawyer or accountant in the country of the company checks each document before it is signed, filed or published.",
           "now": "Needed now", "before": "Needed before the planned step", "ask first": "Cannot say yet", "not needed": "Not needed today",
           "problems": "Problems in the set", "head": "| Document | State | Made with | Who checks | Form | Why |", "cut": "because the answer is no",
           "planned": "planned", "unknown": "unknown", "none": "None found by the script. That is not a review."},
    "pl": {"title": "Dokumenty spółki", "status": "Lista robocza. Informacja ogólna, nie porada prawna. Każdy dokument przed podpisaniem, złożeniem lub publikacją sprawdza prawnik albo księgowy w kraju spółki.",
           "now": "Potrzebne teraz", "before": "Potrzebne przed planowanym krokiem", "ask first": "Nie wiadomo, brakuje odpowiedzi", "not needed": "Dziś niepotrzebne",
           "problems": "Problemy w zestawie", "head": "| Dokument | Stan | Skill | Kto sprawdza | Forma (en) | Dlaczego (en) |", "cut": "bo odpowiedź brzmi: nie",
           "planned": "planowane", "unknown": "brak odpowiedzi", "none": "Skrypt nic nie znalazł. To nie zastępuje sprawdzenia przez prawnika."},
}


class Problem(Exception):
    pass


def level(document, facts):
    """Strongest state that all its facts allow, and the facts that hold it back."""
    values = [(RANK[facts[name]], name) for name in document["all"]]
    if document.get("any"):
        values.append(max((RANK[facts[name]], name) for name in document["any"]))
    lowest = min(rank for rank, _ in values)
    return LEVEL[lowest], [name for rank, name in values if rank == lowest and rank < 3]


def day(value, where):
    if not value:
        return None
    try:
        return datetime.date.fromisoformat(value)
    except (TypeError, ValueError):
        raise Problem(f"{where}: '{value}' is not a date like 2027-01-31") from None


def load(path):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise Problem(f"cannot read {path}: {error}") from None
    if not isinstance(data, dict) or not isinstance(data.get("facts"), dict):
        raise Problem("the register needs an object with 'facts' and 'documents'")
    facts = {name: "unknown" for name in DATA["facts"]}
    for name, value in data["facts"].items():
        if name not in facts:
            raise Problem(f"unknown fact '{name}'. Known: {', '.join(facts)}")
        if value not in RANK:
            raise Problem(f"fact '{name}' is '{value}', use yes, planned, no or unknown")
        facts[name] = value
    entries = {}
    for entry in data.get("documents", []):
        name = entry.get("id")
        if name not in DOCUMENTS:
            raise Problem(f"unknown document '{name}'. Known: {', '.join(DOCUMENTS)}")
        if name in entries:
            raise Problem(f"document '{name}' is listed twice. Several signed copies: put the oldest open one here and list the people in the file")
        if entry.get("state") not in STATES:
            raise Problem(f"document '{name}': state '{entry.get('state')}', use one of {', '.join(STATES)}")
        entries[name] = entry
    return data, facts, entries


def problems(entries, facts, levels, root, today):
    serious, notes = [], []
    state = lambda name: entries.get(name, {}).get("state", "missing")
    for name, entry in entries.items():
        title = DOCUMENTS[name]["en"]
        if state(name) in DONE and not (entry.get("reviewed_by") and entry.get("reviewed_on")):
            serious.append(f"{title}: {state(name)}, but nobody is named as the reviewer. Who must check it: {DOCUMENTS[name]['check']}.")
        if state(name) == "reviewed" and not entry.get("reviewed_by"):
            serious.append(f"{title}: marked reviewed without a name.")
        signed, checked = day(entry.get("date"), title), day(entry.get("reviewed_on"), title)
        if state(name) in DONE and signed and checked and checked > signed:
            notes.append(f"{title}: reviewed on {checked}, after it was {state(name)} on {signed}. Ask whether an amendment is needed.")
        due = day(entry.get("next_check"), title)
        if due and due <= today:
            notes.append(f"{title}: the check planned for {due} is due.")
        if state(name) != "missing":
            if not entry.get("file"):
                notes.append(f"{title}: no file named. A document nobody can find does not help in due diligence.")
            elif root and not (root / entry["file"]).exists():
                serious.append(f"{title}: file {entry['file']} not found under {root}.")
        if state(name) in DONE:
            for earlier in DOCUMENTS[name]["after"]:
                if levels[earlier][0] == "now" and state(earlier) not in DONE:
                    serious.append(f"{title} is {state(name)}, but {DOCUMENTS[earlier]['en']} should come first and is {state(earlier)}.")
    if facts["investors"] == "yes" and facts["company"] == "no":
        serious.append("Somebody besides the founders holds shares, but there is no company. Clear up what was promised and paid.")
    if facts["employees"] == "yes" and facts["company"] == "no":
        notes.append("There are employees but no company: a founder is the employer personally, with their own property at risk.")
    if facts["terms_discussed"] in ("yes", "planned") and facts["fundraising"] == "no":
        notes.append("An investor discusses terms, but fundraising says no. Correct one of the two answers.")
    return serious, notes


def cell(text):
    return str(text).replace("|", "/").replace("\n", " ")


def report(path, root, lang, today):
    data, facts, entries = load(path)
    levels = {name: level(d, facts) for name, d in DOCUMENTS.items()}
    serious, notes = problems(entries, facts, levels, root, today)
    t, company = TEXT[lang], data.get("company", {})
    lines = [f"# {t['title']}: {company.get('name') or '?'}", "", t["status"], "", f"{today} · {company.get('country') or '?'} · {company.get('form') or '?'}", ""]
    lines += [f"## {t['problems']}", ""]
    lines += [f"{i}. **{line}**" for i, line in enumerate(serious, 1)] + [f"{i}. {line}" for i, line in enumerate(notes, len(serious) + 1)]
    lines += [] if serious or notes else [t["none"]]
    missing = 0
    for want in ("now", "before", "ask first", "not needed"):
        names = [name for name in DOCUMENTS if levels[name][0] == want]
        if not names:
            continue
        lines += ["", f"## {t[want]}", ""]
        if want in ("now", "before"):
            lines += [t["head"], "|---|---|---|---|---|---|"]
        for name in names:
            d, state = DOCUMENTS[name], entries.get(name, {}).get("state", "missing")
            if want in ("now", "before"):
                missing += want == "now" and state == "missing"
                held = f" ({t['planned']}: {', '.join(levels[name][1])})" if levels[name][1] else ""
                lines.append(f"| {cell(d[lang])}{held} | {state} | `{d['skill']}` | {d['check']} | {cell(d['form'])} | {cell(d['why'])} |")
            else:
                reason = f"{t['unknown']}: " if want == "ask first" else f"{t['cut']}: "
                asked = " ".join(DATA["facts"][fact] for fact in levels[name][1])
                lines.append(f"- {d[lang]}, {reason}{asked}")
    return "\n".join(lines) + "\n", bool(serious or missing)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("questions", help="print the facts and the questions")
    start = sub.add_parser("start", help="write an empty register")
    start.add_argument("path", type=Path)
    start.add_argument("--country", default="")
    start.add_argument("--name", default="")
    show = sub.add_parser("report", help="what is needed, what is missing, what is wrong")
    show.add_argument("path", type=Path)
    show.add_argument("--root", type=Path, help="folder the file paths start from; without it files are not looked for")
    show.add_argument("--lang", choices=sorted(TEXT), default="en")
    show.add_argument("--out", type=Path)
    show.add_argument("--today", help="date for the check, today by default")
    args = parser.parse_args()
    if args.command == "questions":
        for name, question in DATA["facts"].items():
            print(f"{name:20} {question}")
        return 0
    if args.command == "start":
        if args.path.exists():
            raise Problem(f"{args.path} exists already, nothing written")
        args.path.parent.mkdir(parents=True, exist_ok=True)
        args.path.write_text(json.dumps({"company": {"name": args.name, "country": args.country, "form": ""},
                                         "facts": {name: "unknown" for name in DATA["facts"]}, "documents": []}, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {args.path}")
        return 0
    text, bad = report(args.path, args.root, args.lang, day(args.today, "--today") or datetime.date.today())
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text, encoding="utf-8")
        print(f"wrote {args.out}")
    else:
        print(text, end="")
    return 1 if bad else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Problem as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(2)
