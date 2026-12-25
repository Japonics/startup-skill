#!/usr/bin/env python3
"""Works back from grant deadlines you have just read on the official pages to dated tasks.

The catalogue of this skill holds no deadlines, because they change. You open each programme's
official page, read the deadline there, and give it to this planner together with the day you
read it. Standard library only, no network access, nothing is written unless you pass --out.

    grant_calendar.py women-techeu=2031-04-01,read=2031-01-10,weeks=5,url=https://womentecheurope.eu/active-calls/
    grant_calendar.py "nlnet=2031-02-01,read=2031-01-10,weeks=2,time=12:00 CET" my-city-grant=rolling,read=2031-01-10
    grant_calendar.py --csv deadlines.csv --out calendar.md

Each argument is ID=DEADLINE followed by comma-separated details, in any order (url last):

  DEADLINE   YYYY-MM-DD, or "rolling" for a call without a closing date
  read=      the day you read that deadline on the official page, YYYY-MM-DD
  url=       the page you read it on. Everything after "url=" belongs to the address
  weeks=     your team's preparation time in weeks (default: --weeks)
  time=      closing hour and time zone, as printed on the page
  name=      name to show; without it the catalogue name is used when the id is known

--csv FILE has a header line with the columns id, deadline, read, url, weeks, time, name.
Only id and deadline are required. Arguments and --csv can be combined.

--weeks    default preparation time in weeks (default 6)
--buffer   days kept free before the deadline for signatures, portal trouble and a last read (default 7)
--max-age  a reading older than this many days gets a warning (default 14)
--today    date to plan from (default: today)
--data     path to programmes.json if it is not in ../tools. Used for names and addresses only
--out      also write the calendar to this file

Exit code 0 when the calendar was made, warnings included; 2 when an input cannot be used.
The dates in the examples above are invented.
"""
import argparse
import csv
import json
import sys
from datetime import date, timedelta
from pathlib import Path

FIELDS = ("read", "url", "weeks", "time", "name")
# Task, and the point in the preparation time (0 = start, 1 = end) by which it is done.
TASKS = (
    ("Call sheet filled from the call text; formal conditions checked; portal account requested", 0.15),
    ("Letters, signatures and statements requested (customers, partners, university, accountant)", 0.25),
    ("First full draft with budget", 0.60),
    ("Blind review against the published criteria", 0.75),
    ("Fixes done, second outside reader, text final", 1.0),
)


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(2)


def parse_day(value, what):
    try:
        return date.fromisoformat(value)
    except ValueError:
        fail(f"{what} needs a date as YYYY-MM-DD, got '{value}'")


def catalogue(explicit):
    """Names and addresses by id. The planner works without the catalogue."""
    here = Path(__file__).resolve().parent
    paths = [Path(explicit)] if explicit else [here.parent / "tools" / "programmes.json", here / "programmes.json"]
    for path in paths:
        if path.is_file():
            try:
                return {entry["id"]: entry for entry in json.loads(path.read_text(encoding="utf-8"))}
            except (ValueError, KeyError, TypeError):
                fail(f"{path} is not a programme catalogue")
    if explicit:
        fail(f"{explicit} not found")
    return {}


def from_argument(text):
    head, marker, url = text.partition(",url=")
    first, *details = head.split(",")
    name, equals, deadline = first.partition("=")
    if not equals or not name.strip() or not deadline.strip():
        fail(f"'{text}' should look like id=YYYY-MM-DD,read=YYYY-MM-DD,url=https://...")
    item = {"id": name.strip(), "deadline": deadline.strip()}
    if marker:
        item["url"] = url.strip()
    for detail in details:
        key, equals, value = detail.partition("=")
        if not equals or key.strip() not in FIELDS:
            fail(f"'{detail.strip()}' in '{text}' is not one of: " + ", ".join(f"{field}=" for field in FIELDS))
        item[key.strip()] = value.strip()
    return item


def from_csv(path):
    try:
        with open(path, encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            columns = [(column or "").strip() for column in reader.fieldnames or []]
            if "id" not in columns or "deadline" not in columns:
                fail(f"{path} needs a header with at least the columns id and deadline")
            items = [{(key or "").strip(): value.strip() for key, value in row.items() if isinstance(value, str)}
                     for row in reader]
    except (OSError, UnicodeDecodeError) as error:
        fail(f"cannot read {path}: {error}")
    items = [item for item in items if any(item.values())]
    for number, item in enumerate(items, 1):
        if not item.get("id") or not item.get("deadline"):
            fail(f"{path}, entry {number}: id and deadline are both needed")
    return items


def cell(text):
    return str(text).replace("|", "/").replace("\n", " ")


def plan(item, known, options, today):
    entry = known.get(item["id"], {})
    name = item.get("name") or entry.get("name") or item["id"]
    try:
        weeks = float(item["weeks"]) if item.get("weeks") else options.weeks
    except ValueError:
        fail(f"{item['id']}: weeks is not a number: '{item['weeks']}'")
    if not 0 < weeks <= 104:
        fail(f"{item['id']}: weeks must be above 0 and at most 104")

    warnings = []
    read = parse_day(item["read"], f"{item['id']}: read") if item.get("read") else None
    if read is None:
        warnings.append(f"{name}: no reading date. Open the official page now, confirm the deadline and add read=.")
    elif read > today:
        fail(f"{item['id']}: the reading date {read} is in the future")
    elif (today - read).days > options.max_age:
        warnings.append(f"{name}: the page was read {(today - read).days} days ago. Open it again before you rely on this plan.")
    url = item.get("url", "")
    if not url:
        hint = f" The catalogue points to {entry['url']}" if entry.get("url") else ""
        warnings.append(f"{name}: no address of the page where the deadline was read.{hint}")

    result = {"name": name, "weeks": weeks, "read": read.isoformat() if read else "NOT RECORDED",
              "url": url or "NOT RECORDED", "warnings": warnings, "tasks": [], "deadline": None}
    if item["deadline"].lower() == "rolling":
        result.update(shown="rolling", left="no closing date", start="your choice",
                      verdict="set your own submission date and run again with it")
        return result

    deadline = parse_day(item["deadline"], f"{item['id']}: deadline")
    result["deadline"] = deadline
    result["shown"] = f"{deadline.isoformat()} {item.get('time', '')}".strip()
    days = (deadline - today).days
    if days < 0:
        result.update(left="closed", start="n/a", verdict="closed: look for the next round on the official page")
        return result
    if not item.get("time"):
        warnings.append(f"{name}: no closing hour and time zone. Many portals close at noon or 17:00, not at midnight.")
    work = round(weeks * 7)
    ready = deadline - timedelta(days=options.buffer)
    start = ready - timedelta(days=work)
    behind = (today - start).days
    result.update(left=f"{days} days", start=start.isoformat())
    if behind <= 0:
        result["verdict"] = "enough time"
    elif (ready - today).days >= work * 0.6:
        result["verdict"] = f"tight: {behind} days behind the plan, only with most of the material ready"
    else:
        result["verdict"] = "too late for a good application: aim for the next round"
        return result
    begin = max(start, today)
    span = (ready - begin).days
    result["tasks"] = [(begin, "Start")] + [(begin + timedelta(days=round(span * share)), task) for task, share in TASKS]
    result["tasks"].append((deadline - timedelta(days=min(2, options.buffer)), "Submit, and save the confirmation"))
    if options.max_age < (deadline - today).days:
        result["tasks"].append((max(today, deadline - timedelta(days=14)), "Open the official page again: deadline and call text unchanged?"))
    result["tasks"].sort(key=lambda pair: pair[0])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("items", nargs="*", metavar="ID=DEADLINE,...")
    parser.add_argument("--csv")
    parser.add_argument("--weeks", type=float, default=6)
    parser.add_argument("--buffer", type=int, default=7)
    parser.add_argument("--max-age", type=int, default=14)
    parser.add_argument("--today")
    parser.add_argument("--data")
    parser.add_argument("--out")
    options = parser.parse_args()
    today = parse_day(options.today, "--today") if options.today else date.today()
    if options.buffer < 0 or options.max_age < 0:
        fail("--buffer and --max-age cannot be negative")
    items = [from_argument(text) for text in options.items] + (from_csv(options.csv) if options.csv else [])
    if not items:
        fail("give at least one ID=YYYY-MM-DD, or --csv FILE. See --help")

    known = catalogue(options.data)
    plans = [plan(item, known, options, today) for item in items]
    plans.sort(key=lambda entry: entry["deadline"] or date.max)

    lines = [f"Planned from {today.isoformat()}. Buffer before each deadline: {options.buffer} days.", "",
             "| Programme | Deadline | Read on | At | Time left | Preparation | Start by | Verdict |",
             "|---|---|---|---|---|---|---|---|"]
    lines += ["| " + " | ".join(cell(value) for value in (
        entry["name"], entry["shown"], entry["read"], entry["url"], entry["left"], f"{entry['weeks']:g} weeks",
        entry["start"], entry["verdict"])) + " |" for entry in plans]
    tasks = sorted(((day, entry["name"], task) for entry in plans for day, task in entry["tasks"]), key=lambda row: row[0])
    if tasks:
        lines += ["", "| Date | Programme | Task |", "|---|---|---|"]
        lines += [f"| {day.isoformat()} | {cell(name)} | {task} |" for day, name, task in tasks]
    warnings = [warning for entry in plans for warning in entry["warnings"]]
    active = sum(1 for entry in plans if entry["tasks"])
    if active > 2:
        warnings.append(f"{active} applications in preparation. A team under five people should carry two at most.")
    if warnings:
        lines += ["", "Warnings:", ""] + [f"- {warning}" for warning in warnings]
    text = "\n".join(lines)
    print(text)
    if options.out:
        try:
            out = Path(options.out)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(text + "\n", encoding="utf-8")
        except OSError as error:
            fail(f"cannot write {options.out}: {error}")
        print(f"\nWritten to {options.out}")


if __name__ == "__main__":
    main()
