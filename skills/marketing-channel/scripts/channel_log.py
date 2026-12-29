#!/usr/bin/env python3
"""Read a weekly marketing log and compare it with the thresholds of a 90-day channel bet.

Reads a local CSV file. Sends nothing anywhere. Writes nothing unless you redirect the output.

CSV columns (header row required):
    week,date,hours,money,attempts,enquiries,customers,note
One row per week. `date` is YYYY-MM-DD (the Monday or any fixed day of that week).
`enquiries` are enquiries from the right people as defined in the bet; this script cannot judge that.

Example:
    python3 scripts/channel_log.py startup/marketing/weekly-log.csv \
        --day30 4 --day60 11 --day90 24 --customers90 6 --rate 30 --margin 70
"""
import argparse
import csv
import re
import sys
from datetime import date, timedelta

REQUIRED = ["week", "date", "hours", "money", "attempts", "enquiries", "customers"]


def parse_number(raw):
    """1500, 1500.50, 1500,50, 1.500,50 and 1,500.50 are clear. 1,500 and 1.500 are not, so they are refused."""
    clean = re.sub(r"[\s\u00a0\u202f_']", "", raw or "")
    if re.fullmatch(r"[-+]?[1-9]\d{0,2}[.,]\d{3}", clean):
        raise ValueError(f"'{raw}' can mean two numbers: write {re.sub('[.,]', '', clean)} or {float(clean.replace(',', '.'))}")
    if re.fullmatch(r"\d*\.?\d+|\d+\.", clean):
        return float(clean)
    if re.fullmatch(r"\d+,(\d{1,2}|\d{4,})|0,\d+", clean):
        return float(clean.replace(",", "."))
    if re.fullmatch(r"\d{1,3}(\.\d{3})+,\d+", clean):
        return float(clean.replace(".", "").replace(",", "."))
    if re.fullmatch(r"\d{1,3}(,\d{3})+\.\d+|\d{1,3}(,\d{3}){2,}", clean):
        return float(clean.replace(",", ""))
    if re.fullmatch(r"\d{1,3}(\.\d{3}){2,}", clean):
        return float(clean.replace(".", ""))
    raise ValueError(f"'{raw}' is not a number of zero or more")


def amount(raw):
    try:
        return parse_number(raw)
    except ValueError as error:
        raise argparse.ArgumentTypeError(str(error))


def num(value, field, line):
    if not (value or "").strip():
        return 0.0
    try:
        return parse_number(value)
    except ValueError as error:
        sys.exit(f"Row {line}, column '{field}': {error}.")


def load(path):
    try:
        handle = open(path, newline="", encoding="utf-8-sig")
    except OSError as err:
        sys.exit(f"Cannot open {path}: {err.strerror}")
    with handle:
        reader = csv.DictReader(handle)
        missing = [c for c in REQUIRED if c not in (reader.fieldnames or [])]
        if missing:
            sys.exit("Missing column(s): " + ", ".join(missing) + ". Expected header: " + ",".join(REQUIRED) + ",note")
        rows = []
        for line, raw in enumerate(reader, start=2):
            if not any((v or "").strip() for v in raw.values()):
                continue
            try:
                day = date.fromisoformat((raw["date"] or "").strip())
            except ValueError:
                sys.exit(f"Row {line}: date '{raw['date']}' is not YYYY-MM-DD.")
            rows.append({
                "date": day,
                "hours": num(raw["hours"], "hours", line),
                "money": num(raw["money"], "money", line),
                "attempts": num(raw["attempts"], "attempts", line),
                "enquiries": num(raw["enquiries"], "enquiries", line),
                "customers": num(raw["customers"], "customers", line),
                "note": (raw.get("note") or "").strip(),
            })
    if not rows:
        sys.exit("The log has no rows yet. Add one row per week.")
    rows.sort(key=lambda r: r["date"])
    return rows


def euro(n):
    return "€{:,.0f}".format(n)


def main():
    p = argparse.ArgumentParser(
        description="Compare a weekly marketing log with the thresholds of a 90-day channel bet.",
        epilog="Thresholds are cumulative enquiries from the right people. The script reads one local file and sends nothing anywhere.",
    )
    p.add_argument("log", help="path to weekly-log.csv")
    p.add_argument("--day30", type=amount, required=True, help="enquiries the bet requires by day 30")
    p.add_argument("--day60", type=amount, required=True, help="enquiries the bet requires by day 60")
    p.add_argument("--day90", type=amount, required=True, help="enquiries the bet requires by day 90")
    p.add_argument("--customers90", type=amount, default=None, help="paying customers the bet requires by day 90 (optional)")
    p.add_argument("--rate", type=amount, default=None, help="what one hour of this work costs, in euro (optional; without it time is not priced)")
    p.add_argument("--margin", type=amount, default=None, help="what a customer leaves per month after the cost of serving them, in euro (optional)")
    p.add_argument("--start", default=None, help="first day of the bet, YYYY-MM-DD (default: date of the first row)")
    p.add_argument("--today", default=None, help="evaluate as of this date, YYYY-MM-DD (default: today)")
    a = p.parse_args()

    if not (a.day30 <= a.day60 <= a.day90):
        sys.exit("Thresholds are cumulative, so they must not decrease: day30 <= day60 <= day90.")

    rows = load(a.log)
    try:
        start = date.fromisoformat(a.start) if a.start else rows[0]["date"]
        today = date.fromisoformat(a.today) if a.today else date.today()
    except ValueError:
        sys.exit("--start and --today must be YYYY-MM-DD.")
    day_no = (today - start).days + 1
    if day_no < 1:
        sys.exit("The evaluation date is before the start of the bet.")

    def upto(day):
        limit = start + timedelta(days=day - 1)
        part = [r for r in rows if r["date"] <= limit]
        return (sum(r["enquiries"] for r in part), sum(r["customers"] for r in part))

    seen = [r for r in rows if r["date"] <= today]
    hours = sum(r["hours"] for r in seen)
    money = sum(r["money"] for r in seen)
    enquiries = sum(r["enquiries"] for r in seen)
    customers = sum(r["customers"] for r in seen)
    attempts = sum(r["attempts"] for r in seen)

    print(f"# Channel log as of {today.isoformat()} (day {day_no} of the bet, started {start.isoformat()})")
    print()
    print(f"Weeks logged: {len(seen)}. Attempts: {attempts:g}. Hours: {hours:g}. Money: {euro(money)}.")
    print(f"Enquiries from the right people: {enquiries:g}. Paying customers: {customers:g}.")
    print()
    print("| Checkpoint | Threshold | Actual | Status |")
    print("|---|---|---|---|")
    verdict_point = None
    for label, day, need in (("Day 30", 30, a.day30), ("Day 60", 60, a.day60), ("Day 90", 90, a.day90)):
        if day_no >= day:
            got, _ = upto(day)
            status = "met" if got >= need else "missed"
            verdict_point = (label, need, got, status)
            print(f"| {label} | {need:g} | {got:g} | {status} |")
        else:
            left = max(0, need - enquiries)
            print(f"| {label} | {need:g} | {enquiries:g} so far | not reached yet, {left:g} to go in {day - day_no + 1} days |")
    if a.customers90 is not None and day_no >= 90:
        _, c90 = upto(90)
        print(f"| Day 90 customers | {a.customers90:g} | {c90:g} | {'met' if c90 >= a.customers90 else 'missed'} |")
    print()

    if a.rate is not None:
        full = money + hours * a.rate
        print(f"Full cost so far, time included at {euro(a.rate)} an hour: {euro(full)}.")
        if enquiries:
            print(f"Cost per enquiry: {euro(full / enquiries)}.")
        if customers:
            per = full / customers
            print(f"Cost per customer: {euro(per)}.")
            if a.margin:
                print(f"Months until a customer pays that back at {euro(a.margin)} a month: {per / a.margin:.1f}.")
        else:
            print("No paying customer yet, so there is no cost per customer.")
        if customers and customers < 5:
            print("Fewer than five customers: too small a sample to rely on these averages.")
    else:
        print("No --rate given: the founder's time is not priced, so the channel looks cheaper than it is.")
    print()

    print("## What the log says")
    silent_weeks = 0
    for r in reversed(seen):
        if r["enquiries"] == 0:
            silent_weeks += 1
        else:
            break
    if verdict_point is None:
        if len(seen) <= 3 and enquiries == 0:
            print("- Silence in the first three weeks is normal. Not a reason to switch. Check only one thing: are the right people present in this channel at all?")
        else:
            print("- The first checkpoint has not been reached. Keep to the plan of four different attempts in the first month.")
    else:
        label, need, got, status = verdict_point
        if status == "met":
            print(f"- {label} threshold met. Continue, and repeat the attempt that drew the response.")
        else:
            print(f"- {label} threshold missed ({got:g} of {need:g}). Apply the stop rule written in the bet, or the decision table in references/ninety-day-run.md: did the right people respond to any attempt?")
    if enquiries >= 8 and customers == 0:
        print("- Enquiries arrive but nobody buys. The problem is after the channel: offer, price or the sales conversation.")
    if silent_weeks >= 4 and enquiries > 0:
        print(f"- No enquiry in the last {silent_weeks} weeks. Something that worked has stopped; look at what changed.")
    if seen and any(r["attempts"] == 0 for r in seen):
        skipped = sum(1 for r in seen if r["attempts"] == 0)
        print(f"- {skipped} week(s) with no attempt. A channel that is not worked cannot be judged; the bet needs every week.")
    expected_weeks = min(13, day_no // 7)
    if len(seen) < expected_weeks:
        print(f"- {expected_weeks - len(seen)} week(s) are missing from the log. Fill them in before reading the numbers.")
    print()
    print("This script counts. It does not judge whether an enquiry came from the right people or whether a claim is true: the founder does.")


if __name__ == "__main__":
    main()
