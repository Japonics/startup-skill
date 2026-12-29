#!/usr/bin/env python3
"""Vesting schedule for several founders, with credit for months already worked and a leaver scenario.

Uses the same arithmetic as the Japonics Startup Cookbook vesting calculator:
earned share of a founder's stake = 0 before the cliff, else months worked / period, capped at 100%.
"Months worked" counts whole months completed since the start date, plus any credit.

Standard library only. Reads nothing, sends nothing, writes only if you pass --out.
It knows nothing about law, price or tax: the result is a table for a conversation and for a lawyer.

Examples:
  vesting_schedule.py --founder Ana:55 --founder Ben:45 --start 2027-02-01
  vesting_schedule.py --founder Ana:55 --founder Ben:45:6 --period 48 --cliff 12 \\
      --start 2027-02-01 --leave Ben:2028-04-01
  vesting_schedule.py --founder Ana:50 --founder Ben:50 --start 2027-02-01 --every 3 --format csv
"""
import argparse
import sys
from datetime import date


def parse_founder(text):
    parts = text.split(":")
    if len(parts) not in (2, 3) or not parts[0].strip():
        raise argparse.ArgumentTypeError(f"'{text}': use NAME:STAKE or NAME:STAKE:CREDIT_MONTHS")
    try:
        stake = float(parts[1].strip().rstrip("%").replace(",", "."))
        credit = int(parts[2]) if len(parts) == 3 else 0
    except ValueError:
        raise argparse.ArgumentTypeError(f"'{text}': stake must be a number, credit a whole number of months")
    if not 0 < stake <= 100:
        raise argparse.ArgumentTypeError(f"'{text}': stake must be above 0 and at most 100")
    if credit < 0:
        raise argparse.ArgumentTypeError(f"'{text}': credit cannot be negative")
    return {"name": parts[0].strip(), "stake": stake, "credit": credit}


def parse_date(text):
    try:
        return date.fromisoformat(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"'{text}': use a date like 2027-02-01")


def parse_leave(text):
    name, _, when = text.partition(":")
    if not name.strip() or not when:
        raise argparse.ArgumentTypeError(f"'{text}': use NAME:YYYY-MM-DD or NAME:MONTHS")
    when = when.strip()
    if when.isdigit():
        return {"name": name.strip(), "months": int(when), "date": None}
    return {"name": name.strip(), "months": None, "date": parse_date(when)}


def whole_months(start, end):
    """Whole months completed from start to end (0 if end is before start)."""
    if end < start:
        return 0
    months = (end.year - start.year) * 12 + (end.month - start.month)
    # A start on the 29th to the 31st ends a month on its last day, as add_months does.
    return months if add_months(start, months) <= end else max(0, months - 1)


def add_months(start, months):
    year = start.year + (start.month - 1 + months) // 12
    month = (start.month - 1 + months) % 12 + 1
    day = start.day
    while True:
        try:
            return date(year, month, day)
        except ValueError:
            day -= 1


def earned_fraction(worked, period, cliff):
    if worked < cliff:
        return 0.0
    return min(1.0, worked / period)


def pct(value):
    text = f"{value:.1f}"
    return text[:-2] if text.endswith(".0") else text


def build(args):
    founders = args.founder
    names = [f["name"] for f in founders]
    if len(set(names)) != len(names):
        raise SystemExit("Founder names must be different.")
    total = sum(f["stake"] for f in founders)
    notes = []
    if abs(total - 100) > 0.01:
        notes.append(f"Stakes add up to {pct(total)}%, not 100%. The rest is assumed to be held by others "
                     "or reserved (for example a team pool) and is not vested here.")
    if args.cliff > args.period:
        raise SystemExit("The cliff cannot be longer than the vesting period.")
    for f in founders:
        if f["credit"] >= args.cliff and f["credit"] > 0:
            notes.append(f"{f['name']} has {f['credit']} months of credit, which is at or past the cliff: "
                         f"{pct(100 * earned_fraction(f['credit'], args.period, args.cliff))}% of that stake "
                         "is earned on the start date. Check that this is what you mean.")

    checkpoints = sorted(set(
        [0, args.cliff] + list(range(args.every, args.period + 1, args.every)) + [args.period]))
    rows = []
    for month in checkpoints:
        row = {"month": month, "date": add_months(args.start, month).isoformat()}
        for f in founders:
            fraction = earned_fraction(month + f["credit"], args.period, args.cliff)
            row[f["name"]] = f["stake"] * fraction
        rows.append(row)

    scenario = None
    if args.leave:
        leaver = next((f for f in founders if f["name"] == args.leave["name"]), None)
        if leaver is None:
            raise SystemExit(f"--leave names '{args.leave['name']}', who is not among the founders.")
        if args.leave["date"] is not None:
            months = whole_months(args.start, args.leave["date"])
            when = args.leave["date"].isoformat()
        else:
            months = args.leave["months"]
            when = add_months(args.start, months).isoformat()
        worked = months + leaver["credit"]
        fraction = earned_fraction(worked, args.period, args.cliff)
        keeps = leaver["stake"] * fraction
        back = leaver["stake"] - keeps
        others = [f for f in founders if f is not leaver]
        others_total = sum(f["stake"] for f in others)
        after = []
        for f in others:
            share = back * f["stake"] / others_total if others_total else 0.0
            after.append((f["name"], f["stake"], f["stake"] + share))
        scenario = {"name": leaver["name"], "when": when, "months": months, "credit": leaver["credit"],
                    "worked": worked, "fraction": fraction, "keeps": keeps, "back": back,
                    "before_cliff": worked < args.cliff, "after": after}
    return founders, rows, scenario, notes


def render_markdown(args, founders, rows, scenario, notes):
    out = ["# Vesting schedule", ""]
    out.append(f"Period {args.period} months, cliff {args.cliff} months, start {args.start.isoformat()}. "
               "Figures are percentages of the whole company that each founder has earned.")
    out.append("")
    out.append("| Founder | Stake | Credit for earlier work |")
    out.append("|---|---|---|")
    for f in founders:
        out.append(f"| {f['name']} | {pct(f['stake'])}% | {f['credit']} months |")
    out.append("")
    header = "| Month | Date | " + " | ".join(f"{f['name']} earned" for f in founders) + " |"
    out.append(header)
    out.append("|---|---|" + "---|" * len(founders))
    for row in rows:
        cells = " | ".join(f"{pct(row[f['name']])}%" for f in founders)
        mark = " (cliff)" if row["month"] == args.cliff and args.cliff > 0 else ""
        out.append(f"| {row['month']}{mark} | {row['date']} | {cells} |")
    if scenario:
        s = scenario
        out += ["", f"## If {s['name']} leaves on {s['when']}", ""]
        credit = f" plus {s['credit']} months of credit" if s["credit"] else ""
        out.append(f"- Whole months worked since the start: {s['months']}{credit}.")
        if s["before_cliff"]:
            out.append(f"- This is before the {args.cliff}-month cliff: nothing is earned. "
                       "Check whether that is fair in case of illness or a joint decision.")
        out.append(f"- Earned part of the stake: {pct(100 * s['fraction'])}%.")
        out.append(f"- {s['name']} keeps {pct(s['keeps'])}% of the company; {pct(s['back'])}% goes to buyback.")
        if s["after"]:
            out += ["", "If the remaining founders buy the returned shares in proportion to their stakes:", "",
                    "| Founder | Before | After |", "|---|---|---|"]
            for name, before, after in s["after"]:
                out.append(f"| {name} | {pct(before)}% | {pct(after)}% |")
            out.append(f"| {s['name']} | {pct(s['keeps'] + s['back'])}% | {pct(s['keeps'])}% |")
        if s["keeps"] >= 20:
            out += ["", "Someone outside the company would keep a large stake. Agree in advance how they vote "
                        "and whether the others can buy it at a valuation."]
    if notes:
        out += ["", "## Notes", ""] + [f"- {note}" for note in notes]
    out += ["", "Arithmetic only: who may buy, at what price, in what legal form and with what tax is for the "
                "founders' agreement and the lawyer. Dilution by later share issues is left out."]
    return "\n".join(out) + "\n"


def render_csv(founders, rows):
    lines = ["month,date," + ",".join(f["name"] for f in founders)]
    for row in rows:
        lines.append(f"{row['month']},{row['date']}," + ",".join(f"{row[f['name']]:.2f}" for f in founders))
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--founder", action="append", type=parse_founder, required=True,
                        metavar="NAME:STAKE[:CREDIT]",
                        help="a founder, the stake in per cent of the company, and optional months of credit "
                             "for work before the start date; repeat for each founder")
    parser.add_argument("--period", type=int, default=48, help="vesting period in months (default 48)")
    parser.add_argument("--cliff", type=int, default=12, help="cliff in months, 0 for none (default 12)")
    parser.add_argument("--start", type=parse_date, default=date.today(), metavar="YYYY-MM-DD",
                        help="start date of the vesting clock (default today)")
    parser.add_argument("--every", type=int, default=6,
                        help="months between rows of the table (default 6; use 1 for monthly)")
    parser.add_argument("--leave", type=parse_leave, metavar="NAME:DATE_OR_MONTHS",
                        help="show what happens if this founder leaves on a date (YYYY-MM-DD) "
                             "or after a number of whole months")
    parser.add_argument("--format", choices=["md", "csv"], default="md", help="output format (default md)")
    parser.add_argument("--out", metavar="FILE", help="write to this file instead of the screen")
    args = parser.parse_args()
    if args.period <= 0 or args.cliff < 0 or args.every <= 0:
        parser.error("period and every must be positive, cliff zero or more")

    founders, rows, scenario, notes = build(args)
    text = render_csv(founders, rows) if args.format == "csv" else render_markdown(
        args, founders, rows, scenario, notes)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as handle:
            handle.write(text)
        print(f"Written to {args.out}")
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
