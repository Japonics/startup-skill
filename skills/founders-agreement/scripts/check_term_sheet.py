#!/usr/bin/env python3
"""Checks the data of a founders' term sheet (made from assets/founders-heads-of-terms.html) before it goes to a lawyer.

document.py finds empty fields. This script finds what it cannot see: a point without a valid status, stakes
that do not add up to 100, a split without a reason, a cliff longer than the vesting period, an open point
without an owner or a date, a leaver event without a category or a price, a list of events that is not closed, a
symbolic price for shares. It does not judge whether the terms are wise or lawful.

Standard library only. Reads one file, changes nothing, sends nothing.

  check_term_sheet.py startup/founders/term-sheet.json
  check_term_sheet.py term-sheet.json --json

Exit code 0: no gaps. 1: gaps found. 2: the file could not be read.
"""
import argparse
import json
import re
import sys

POINTS = ["goals", "roles", "time", "pay", "equity", "vesting", "leaving", "rights", "decisions", "deadlock",
          "outside", "sale", "life", "review"]
AGREED, OPEN = ("agreed", "uzgodnion"), ("open", "otwart")
ALLOWED = AGREED + OPEN + ("for the lawyer", "dla prawnika")
SYMBOLIC = re.compile(r"\b(one|1)\s+(euro|zloty|złoty|zł|pound)\b|(€|EUR|PLN|GBP|£)\s*1(?![\d.,]*\d)", re.IGNORECASE)


KINDS = {"good": ("good", "dobr"), "neutral": ("neutral", "neutraln"), "bad": ("bad", "zł", "zl")}
OPEN_ENDED = re.compile(r"\b(any other|other harmful|and similar|among others|inne szkodliwe|w szczególności|między innymi|itp\.|itd\.|etc\.?)", re.IGNORECASE)


def group(data, key):
    value = data.get(key)
    return value if isinstance(value, dict) else {}


def rows(data, key):
    value = data.get(key)
    return [row for row in value if isinstance(row, dict)] if isinstance(value, list) else []


def number(value):
    """A number typed as 45, "45", "45%" or "45,5"; None for anything else."""
    if isinstance(value, bool) or value is None:
        return None
    match = re.fullmatch(r"\s*(\d+(?:[.,]\d+)?)\s*%?\s*", str(value))
    return float(match.group(1).replace(",", ".")) if match else None


def check(data):
    problems, notes = [], []
    status = group(data, "status")
    for count, point in enumerate(POINTS, 1):
        value = str(status.get(point) or "").strip().lower()
        if not value.startswith(ALLOWED):
            problems.append(f"Point {count} ({point}): status must start with agreed, open or for the lawyer (Polish: uzgodnione, otwarte, dla prawnika); found '{value or 'nothing'}'.")
        elif not value.startswith(AGREED):
            notes.append(f"Point {count} ({point}): {value}.")

    stakes = [number(row.get("stake")) for row in rows(data, "equity")]
    if not stakes:
        problems.append("Point 5: no stakes in the equity table.")
    elif None in stakes:
        problems.append("Point 5: a stake is not a number.")
    elif abs(sum(stakes) - 100) > 0.01:
        problems.append(f"Point 5: stakes add up to {sum(stakes):g}%, not 100%. If a pool or another holder has the rest, add a row for it.")
    if not group(data, "split").get("reason"):
        problems.append("Point 5: the one-sentence reason for the split is missing.")

    vesting = group(data, "vesting")
    period, cliff = number(vesting.get("period")), number(vesting.get("cliff"))
    if not period or cliff is None:
        problems.append("Point 6: period and cliff must be numbers of months.")
    elif cliff > period:
        problems.append("Point 6: the cliff is longer than the vesting period.")
    if not vesting.get("start"):
        problems.append("Point 6: the start date is missing.")

    events = rows(data, "leaver_events")
    if not events:
        problems.append("Point 7: no leaver events.")
    found = set()
    for row in events:
        name = str(row.get("event") or "?")
        kind = next((k for k, starts in KINDS.items() if str(row.get("kind") or "").strip().lower().startswith(starts)), None)
        found.add(kind)
        if not kind:
            problems.append(f"Point 7, '{name}': the category must be good, neutral or bad (Polish: dobre, neutralne, złe).")
        missing = [label for key, label in (("unearned", "unearned shares"), ("earned", "earned shares")) if not row.get(key)]
        if missing:
            problems.append(f"Point 7, '{name}': no price or outcome for {' and '.join(missing)}.")
        if OPEN_ENDED.search(name):
            problems.append(f"Point 7, '{name}': the list is not closed. Name the event.")
    for kind in ("good", "bad"):
        if events and kind not in found:
            problems.append(f"Point 7: no event in the category {kind}.")
    if events and number(group(data, "leaving").get("window")) in (None, 0):
        problems.append("Point 7: the time to use the right must be a number of days.")
    if any(SYMBOLIC.search(f"{row.get('unearned')} {row.get('earned')}") for row in events):
        notes.append("Point 7 mentions a symbolic price. A court may not uphold it, and some countries set a minimum by "
                     "statute: make sure this is a question for the lawyer.")

    points = rows(data, "open_points")
    for row in points:
        missing = [label for key, label in (("question", "what is open"), ("who", "who resolves it"), ("by", "by when")) if not row.get(key)]
        if missing:
            problems.append(f"Open point '{row.get('point') or '?'}': missing {', '.join(missing)}.")
    if any(str(value or "").strip().lower().startswith(OPEN) for value in status.values()) and not (data.get("has_open") and points):
        problems.append("Some points are open, but the table of open points is empty or switched off (has_open).")
    return problems, notes


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file", help="the JSON file with the founders' answers")
    parser.add_argument("--json", action="store_true", help="print the result as JSON")
    args = parser.parse_args()
    try:
        with open(args.file, encoding="utf-8") as handle:
            data = json.load(handle)
        if not isinstance(data, dict):
            raise ValueError("it must hold a JSON object")
    except (OSError, ValueError) as error:
        print(f"Cannot read {args.file}: {error}", file=sys.stderr)
        return 2
    problems, notes = check(data)
    if args.json:
        print(json.dumps({"file": args.file, "gaps": problems, "notes": notes}, indent=2, ensure_ascii=False))
    else:
        print(f"{len(problems)} gap(s) in {args.file}:" if problems else f"No gaps found in {args.file}.")
        for problem in problems:
            print(f"  - {problem}")
        if notes:
            print("To take to the lawyer or resolve:")
        for note in notes:
            print(f"  - {note}")
        print("This check covers completeness only. It says nothing about whether the terms are fair or lawful.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
