#!/usr/bin/env python3
"""Build a cohort retention table from a list of activity rows.

Input: a CSV with one row each time a customer was active (paid an invoice,
completed the key action). Two columns are needed:

  customer   any identifier (use an internal id, not a name or an email)
  date       YYYY-MM-DD or YYYY-MM

A cohort is everyone whose first row falls in the same period. The table
shows, for each cohort, how many of its members were active again in each
later period, as counts and as a share of the cohort. A customer counts once
per period. The script then says, for each cohort with enough history,
whether the curve has flattened, and warns where cohorts are too small for
percentages to mean much.

Read-only, offline, standard library only. Nothing is sent anywhere.

Examples:
  python3 scripts/cohorts.py activity.csv
  python3 scripts/cohorts.py activity.csv --period week
  python3 scripts/cohorts.py activity.csv --customer-col account_id --date-col paid_on
  python3 scripts/cohorts.py activity.csv --until 2026-11 --json

Options worth knowing:
  --until   last complete period (YYYY-MM, or a date inside the last complete
            week). Leave out the current, unfinished period or the newest
            column will look like a drop.
  --flat    how many percentage points two neighbouring periods may differ
            and still count as flat (default 5).
"""
import argparse
import csv
import datetime as dt
import json
import sys


def parse_date(value):
    value = (value or "").strip()
    if not value:
        return None
    try:
        if len(value) == 7:
            return dt.date.fromisoformat(value + "-01")
        return dt.date.fromisoformat(value[:10])
    except ValueError:
        return None


def period_index(date, period):
    if period == "month":
        return date.year * 12 + (date.month - 1)
    # ISO weeks, counted from a fixed Monday
    monday = date - dt.timedelta(days=date.weekday())
    return (monday - dt.date(2000, 1, 3)).days // 7


def period_label(index, period):
    if period == "month":
        return "%04d-%02d" % (index // 12, index % 12 + 1)
    monday = dt.date(2000, 1, 3) + dt.timedelta(weeks=index)
    return monday.isoformat()


def load(path, customer_col, date_col, period):
    try:
        handle = open(path, newline="", encoding="utf-8-sig")
    except FileNotFoundError:
        sys.exit("File not found: %s" % path)
    with handle:
        sample = handle.read(4096)
        handle.seek(0)
        try:
            dialect = csv.Sniffer().sniff(sample, delimiters=",;\t")
        except csv.Error:
            dialect = csv.excel
        reader = csv.DictReader(handle, dialect=dialect)
        if not reader.fieldnames:
            sys.exit("The file is empty: %s" % path)
        names = {f.strip().lower(): f for f in reader.fieldnames}
        if customer_col.lower() not in names or date_col.lower() not in names:
            sys.exit("Columns '%s' and '%s' are needed. Found: %s"
                     % (customer_col, date_col, ", ".join(reader.fieldnames)))
        ccol, dcol = names[customer_col.lower()], names[date_col.lower()]
        active = {}
        skipped = 0
        for row in reader:
            customer = (row.get(ccol) or "").strip()
            date = parse_date(row.get(dcol))
            if not customer or date is None:
                skipped += 1
                continue
            active.setdefault(customer, set()).add(period_index(date, period))
    return active, skipped


def build(active, last_period):
    cohorts = {}
    for customer, periods in active.items():
        periods = {p for p in periods if p <= last_period}
        if not periods:
            continue
        first = min(periods)
        cohort = cohorts.setdefault(first, {"size": 0, "counts": {}})
        cohort["size"] += 1
        for p in periods:
            offset = p - first
            cohort["counts"][offset] = cohort["counts"].get(offset, 0) + 1
    table = []
    for first in sorted(cohorts):
        size = cohorts[first]["size"]
        length = last_period - first + 1
        counts = [cohorts[first]["counts"].get(i, 0) for i in range(length)]
        table.append({"cohort": first, "size": size, "counts": counts,
                      "shares": [round(100.0 * c / size, 1) for c in counts]})
    return table


def verdict(row, flat_points, min_size):
    shares = row["shares"]
    if len(shares) < 4:
        return "too young: fewer than three periods after the first"
    last3 = shares[-3:]
    spread = max(last3) - min(last3)
    falling = last3[0] - last3[2]
    note = ""
    if row["size"] < min_size:
        note = " (only %d customers: one person is %.0f points)" % (row["size"], 100.0 / row["size"])
    if last3[2] == 0:
        return "gone to zero" + note
    if spread <= flat_points:
        return "flat at about %.0f%% over the last three periods%s" % (sum(last3) / 3, note)
    if last3[0] < last3[1] <= last3[2] or last3[0] <= last3[1] < last3[2]:
        return "rising: %.0f%% -> %.0f%% -> %.0f%%%s" % (last3[0], last3[1], last3[2], note)
    if falling > flat_points and last3[1] >= last3[2]:
        return "still falling: %.0f%% -> %.0f%% -> %.0f%%%s" % (last3[0], last3[1], last3[2], note)
    return "uneven: %.0f%% -> %.0f%% -> %.0f%%%s" % (last3[0], last3[1], last3[2], note)


def points(text):
    try:
        return float(text.strip().replace(",", "."))
    except ValueError:
        raise argparse.ArgumentTypeError("must be a number of percentage points, such as 5 or 2.5")


def main():
    parser = argparse.ArgumentParser(
        description="Cohort retention table from activity rows. Read-only, offline.",
        epilog=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file", help="CSV with one row per customer per activity date")
    parser.add_argument("--period", choices=["month", "week"], default="month", help="cohort period (default month)")
    parser.add_argument("--customer-col", default="customer", help="name of the customer column (default customer)")
    parser.add_argument("--date-col", default="date", help="name of the date column (default date)")
    parser.add_argument("--until", help="last complete period: YYYY-MM for months, any date in the last complete week for weeks")
    parser.add_argument("--flat", type=points, default=5.0, help="points of difference still counted as flat (default 5)")
    parser.add_argument("--min-size", type=int, default=20, help="cohort size below which a warning is added (default 20)")
    parser.add_argument("--json", action="store_true", help="print JSON")
    args = parser.parse_args()

    active, skipped = load(args.file, args.customer_col, args.date_col, args.period)
    if not active:
        sys.exit("No usable rows. Dates must be YYYY-MM-DD or YYYY-MM.")
    newest = max(max(p) for p in active.values())
    if args.until:
        until = parse_date(args.until)
        if until is None:
            sys.exit("--until must be YYYY-MM or YYYY-MM-DD")
        last_period = period_index(until, args.period)
    else:
        last_period = newest
    table = build(active, last_period)
    if not table:
        sys.exit("No activity on or before the --until period.")
    for row in table:
        row["label"] = period_label(row["cohort"], args.period)
        row["verdict"] = verdict(row, args.flat, args.min_size)

    width = max(len(r["counts"]) for r in table)
    totals = []
    for column in range(width):
        # active customers in calendar period = sum along the diagonal
        calendar = table[0]["cohort"] + column
        total = 0
        for row in table:
            offset = calendar - row["cohort"]
            if 0 <= offset < len(row["counts"]):
                total += row["counts"][offset]
        totals.append({"period": period_label(calendar, args.period), "active": total})

    result = {
        "period": args.period,
        "last_period": period_label(last_period, args.period),
        "customers": sum(r["size"] for r in table),
        "rows_skipped": skipped,
        "cohorts": [{k: r[k] for k in ("label", "size", "counts", "shares", "verdict")} for r in table],
        "active_by_period": totals,
    }
    if args.json:
        print(json.dumps(result, indent=2))
        return 0

    unit = "M" if args.period == "month" else "W"
    head = "| Cohort | Size | " + " | ".join("%s+%d" % (unit, i) for i in range(width)) + " |"
    rule = "|---|---|" + "---|" * width
    print("Cohort retention by %s, up to %s (%d customers)" % (args.period, result["last_period"], result["customers"]))
    if not args.until:
        print("No --until given: the newest period may be incomplete and look like a drop.")
    if skipped:
        print("%d rows skipped (no customer or unreadable date)." % skipped)
    print()
    print("Counts: customers of each cohort active in each period since they started")
    print(head)
    print(rule)
    for row in table:
        cells = [str(c) for c in row["counts"]] + [""] * (width - len(row["counts"]))
        print("| %s | %d | %s |" % (row["label"], row["size"], " | ".join(cells)))
    print()
    print("Share of the cohort, %")
    print(head)
    print(rule)
    for row in table:
        cells = ["%.0f" % s for s in row["shares"]] + [""] * (width - len(row["shares"]))
        print("| %s | %d | %s |" % (row["label"], row["size"], " | ".join(cells)))
    print()
    print("Reading each cohort")
    for row in table:
        print("  %s (%d): %s" % (row["label"], row["size"], row["verdict"]))
    print()
    print("Active customers by calendar period")
    print("  " + ", ".join("%s: %d" % (t["period"], t["active"]) for t in totals))
    print()
    print("What matters is whether the lines go flat, and at what level, not how high they start.")
    print("Small cohorts: read the counts, not the percentages.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
