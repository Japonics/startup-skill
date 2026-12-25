#!/usr/bin/env python3
"""Works out what an availability promise means in minutes and money.

    python3 scripts/sla_calc.py allowed 99.5
    python3 scripts/sla_calc.py credits outages.csv --month 2027-03 --sla sla.json --fee 900
    python3 scripts/sla_calc.py credits outages.csv --month 2027-03 --promise 99.5 --tier 99.5:5 --tier 99:10 --fee 900
    python3 scripts/sla_calc.py history outages.csv --from 2026-07 --to 2026-12 --promise 99.5

allowed  minutes of outage that a percentage leaves per day, week, month and year
credits  availability and service credit for one month, from a list of outages
history  availability for each month, and whether the promise would have been kept

The outage list is a CSV file with the columns start, end and, if you like, kind and note:

    start,end,kind,note
    2027-03-04T09:10,2027-03-04T10:40,outage,database full
    2027-03-14T06:00,2027-03-14T08:00,maintenance,announced on 11 March

kind is outage (the default), maintenance (announced and inside the window) or excluded (another reason that
the contract names). Overlapping outages count once. Minutes that are both excluded and outage count as excluded.
--maintenance-hours sets the monthly ceiling: maintenance above it counts as outage. All times must be in one
time zone: either all without an offset or all with one. Reads the promise, the credits and the ceiling from the
JSON file of the SLA with --sla. Offline, Python 3.9+, standard library only. This is arithmetic, not legal advice.
"""
import argparse
import csv
import json
import sys
from datetime import datetime, timedelta, timezone
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from pathlib import Path

KINDS = ("outage", "maintenance", "excluded")


class Problem(Exception):
    pass


def number(text, what, low=None, high=None):
    try:
        value = Decimal(str(text).replace("%", "").replace(",", ".").strip())
    except InvalidOperation:
        raise Problem(f"{what}: '{text}' is not a number")
    if not value.is_finite() or (low is not None and value < low) or (high is not None and value > high):
        raise Problem(f"{what}: {text} is outside {low} to {high}")
    return value


def month_of(text):
    try:
        return datetime.strptime(text, "%Y-%m")
    except ValueError:
        raise Problem(f"month '{text}' must look like 2027-03")


def following(month):
    return (month.replace(day=28) + timedelta(days=4)).replace(day=1)


def moment(text, line):
    text = (text or "").strip()
    if len(text) < 16:
        raise Problem(f"line {line}: '{text}' needs a date and a time, such as 2027-03-04T09:10")
    try:
        value = datetime.fromisoformat(text.replace("Z", "+00:00"))
    except ValueError:
        raise Problem(f"line {line}: cannot read the time '{text}', use 2027-03-04T09:10")
    return value


def read_outages(path):
    path = Path(path)
    if not path.is_file():
        raise Problem(f"no such file: {path}")
    rows, zones = [], set()
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames or not {"start", "end"} <= {(n or "").strip().lower() for n in reader.fieldnames}:
            raise Problem(f"{path} needs the columns start and end in its first line")
        for line, raw in enumerate(reader, 2):
            row = {(k or "").strip().lower(): (v if isinstance(v, str) else "") for k, v in raw.items()}
            if not any(v.strip() for v in row.values()):
                continue
            start, end = moment(row["start"], line), moment(row["end"], line)
            zones |= {start.tzinfo is None, end.tzinfo is None}
            kind = (row.get("kind") or "outage").strip().lower()
            if kind not in KINDS:
                raise Problem(f"line {line}: kind '{kind}' must be one of {', '.join(KINDS)}")
            if len(zones) == 2:
                raise Problem("some times have a time zone and some do not; use one way for all")
            if end <= start:
                raise Problem(f"line {line}: the end is not after the start")
            if start.tzinfo:
                start, end = (t.astimezone(timezone.utc).replace(tzinfo=None) for t in (start, end))
            rows.append((start, end, kind))
    return sorted(rows), zones == {False}


def merge(spans):
    out = []
    for start, end in sorted(spans):
        if out and start <= out[-1][1]:
            out[-1][1] = max(out[-1][1], end)
        else:
            out.append([start, end])
    return out


def subtract(spans, holes):
    out = []
    for start, end in merge(spans):
        for left, right in merge(holes):
            if right <= start or left >= end:
                continue
            if left > start:
                out.append([start, left])
            start = max(start, right)
        if start < end:
            out.append([start, end])
    return out


def minutes(spans):
    return sum((Decimal((end - start).total_seconds()) / 60 for start, end in merge(spans)), Decimal(0))


def measure(rows, month, ceiling=None):
    """Availability of one month as the SLA template defines it."""
    first, last = month, following(month)
    parts = {kind: [] for kind in KINDS}
    for start, end, kind in rows:
        start, end = max(start, first), min(end, last)
        if start < end:
            parts[kind].append([start, end])
    # A maintenance ceiling is used up in the order of time. What goes beyond it is an outage.
    allowed, extra = [], []
    left = None if ceiling is None else ceiling * 60
    for start, end in subtract(parts["maintenance"], parts["excluded"]):
        length = Decimal((end - start).total_seconds()) / 60
        if left is None or length <= left:
            allowed.append([start, end])
            left = None if left is None else left - length
        else:
            cut = start + timedelta(seconds=float(left * 60))
            if cut > start:
                allowed.append([start, cut])
            extra.append([cut, end])
            left = Decimal(0)
    excluded = parts["excluded"] + allowed
    outage = subtract(parts["outage"] + extra, excluded)
    total = Decimal((last - first).total_seconds()) / 60
    base = total - minutes(excluded)
    down = minutes(outage)
    return {"month": month.strftime("%Y-%m"), "total": total, "excluded": minutes(excluded), "outage": down,
            "outages": len(merge(outage)), "availability": None if base <= 0 else (base - down) / base * 100}


def percent(value, places="0.001"):
    # Rounded down, so that 99.4996 is never shown as a kept 99.5
    return "no measurement" if value is None else f"{value.quantize(Decimal(places), rounding='ROUND_FLOOR')}%"


def duration(value):
    value = Decimal(value)
    if value < 60:
        return f"{value.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)} minutes"
    whole = int(value.to_integral_value(rounding=ROUND_HALF_UP))
    return f"{whole // 60} h {whole % 60:02d} min"


def tiers_of(args, sla):
    tiers = [t.split(":", 1) for t in args.tier] if args.tier else [[c.get("below"), c.get("credit")] for c in sla.get("credits") or []]
    if any(len(t) != 2 for t in tiers):
        raise Problem("a tier looks like 99.5:10, availability below 99.5 gives 10 percent")
    tiers = sorted((number(a, "tier", 0, 100), number(b, "credit", 0, 100)) for a, b in tiers)
    if any(low[1] < high[1] for low, high in zip(tiers, tiers[1:])):
        raise Problem("a lower availability must not give a lower credit: check the credit table")
    return tiers


def credit_for(value, tiers):
    # tiers go up from the lowest threshold, so the first match is the highest credit
    return next((credit for below, credit in tiers if value is not None and value < below), Decimal(0))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    allowed = commands.add_parser("allowed", help="percentage to minutes")
    allowed.add_argument("promise")
    for name in ("credits", "history"):
        sub = commands.add_parser(name)
        sub.add_argument("outages", help="CSV file with start, end, kind")
        sub.add_argument("--sla", help="JSON file of the SLA: reads availability, credits and maintenance_hours")
        sub.add_argument("--promise", help="promised availability in percent")
        sub.add_argument("--maintenance-hours", help="hours of maintenance a month that do not count")
        sub.add_argument("--tier", action="append", help="99.5:10 means below 99.5 percent, 10 percent credit; repeat it")
        sub.add_argument("--fee", help="fee for one month")
        if name == "credits":
            sub.add_argument("--month", required=True, help="2027-03")
        else:
            sub.add_argument("--from", dest="first", required=True, help="first month, 2026-07. Only months you really measured")
            sub.add_argument("--to", dest="last", required=True, help="last month")
    for sub in commands.choices.values():
        sub.add_argument("--json", action="store_true", help="machine-readable output")
    args = parser.parse_args()

    if args.command == "allowed":
        promise = number(args.promise, "percentage", 0, 100)
        share = (100 - promise) / 100
        table = {name: share * days * 1440 for name, days in (("day", 1), ("week", 7), ("30-day month", 30), ("31-day month", 31), ("year of 365 days", 365))}
        if args.json:
            print(json.dumps({"promise": str(promise), "minutes": {k: float(v) for k, v in table.items()}}, indent=2))
        else:
            print(f"{promise}% leaves this much unplanned outage:")
            for name, value in table.items():
                print(f"  per {name:<17} {duration(value)}")
            print("Day and night, weekends included. Announced maintenance comes on top only if the contract excludes it.")
        return 0

    sla = {}
    if args.sla:
        try:
            sla = json.loads(Path(args.sla).read_text(encoding="utf-8"))
        except (OSError, ValueError) as error:
            raise Problem(f"{args.sla}: {error}")
        if not isinstance(sla, dict):
            raise Problem(f"{args.sla} must hold a JSON object")
    promise = args.promise or sla.get("availability")
    if promise is None:
        raise Problem("give --promise or an SLA file with 'availability'")
    promise = number(promise, "promise", 0, 100)
    ceiling = args.maintenance_hours if args.maintenance_hours is not None else sla.get("maintenance_hours")
    ceiling = None if ceiling is None else number(ceiling, "maintenance hours", 0, 744)
    tiers = tiers_of(args, sla)
    if sla.get("promise") == "goal" and tiers and not args.tier:
        tiers = []
    if tiers and tiers[-1][0] > promise:
        raise Problem(f"the credit table starts at {tiers[-1][0]}%, above the promise of {promise}%")
    fee = None if args.fee is None else number(args.fee, "fee", 0)
    rows, utc = read_outages(args.outages)
    notes = []
    if utc:
        notes.append("Times had an offset, so months are counted in UTC. The contract should name the time zone of the month.")
    if ceiling is None and any(kind == "maintenance" for _, _, kind in rows):
        notes.append("No ceiling for maintenance was given, so all of it was left out. Give --maintenance-hours.")

    if args.command == "credits":
        months = [month_of(args.month)]
    else:
        months, last = [month_of(args.first)], month_of(args.last)
        if last < months[0]:
            raise Problem("--to is before --from")
        while months[-1] < last:
            months.append(following(months[-1]))
            if len(months) > 120:
                raise Problem("more than ten years: check --from and --to")
    outside = [r for r in rows if r[1] <= months[0] or r[0] >= following(months[-1])]
    if outside:
        notes.append(f"{len(outside)} entries lie outside this period and were not used.")
    results = [measure(rows, month, ceiling) for month in months]
    for result in results:
        value = result["availability"]
        result["kept"] = None if value is None else value >= promise
        result["credit_percent"] = credit_for(value, tiers)
        result["credit"] = None if fee is None else (fee * result["credit_percent"] / 100).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    if args.json:
        plain = [{k: (float(v) if isinstance(v, Decimal) else v) for k, v in r.items()} for r in results]
        print(json.dumps({"promise": float(promise), "months": plain, "notes": notes}, indent=2))
        return 0
    print(f"Promise: {promise}% of each calendar month" + (f", maintenance up to {ceiling} hours left out" if ceiling is not None else ""))
    for result in results:
        line = f"  {result['month']}  {percent(result['availability']):>9}  outage {duration(result['outage'])} in {result['outages']} incident(s), left out {duration(result['excluded'])}"
        line += "" if result["kept"] is None else ("  kept" if result["kept"] else "  MISSED")
        if tiers:
            line += f"  credit {result['credit_percent']}%" + (f" = {result['credit']}" if result["credit"] is not None else "")
        print(line)
    if args.command == "history":
        measured = [r for r in results if r["availability"] is not None]
        missed = [r for r in measured if not r["kept"]]
        print()
        if missed:
            worst = min(measured, key=lambda r: r["availability"])
            print(f"The promise of {promise}% would have been broken in {len(missed)} of {len(measured)} months. Worst month: {worst['month']} with {percent(worst['availability'])}.")
            print("Do not sign this percentage. Promise less than the worst month, or call it a goal.")
        else:
            print(f"The promise of {promise}% would have been kept in all {len(measured)} months.")
            if len(measured) < 6:
                print("That is a short record. Six months or more is a safer base (rule of thumb).")
        print("This is only as good as the list. Outages that nobody wrote down are missing: compare with the monitoring tool.")
        if tiers and fee is not None:
            print(f"Credits for the whole period: {sum(r['credit'] for r in results)}")
    for note in notes:
        print(f"Note: {note}")
    if args.command == "credits" and sla.get("claim_days"):
        print(f"The customer has to ask within {sla['claim_days']} days after the end of the month.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Problem as problem:
        print(f"sla_calc.py: {problem}", file=sys.stderr)
        sys.exit(2)
