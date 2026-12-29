#!/usr/bin/env python3
"""Bottom-up market size from a file of counted units and marked assumptions.

    market_size.py --template > assumptions.json     write an example to fill in
    market_size.py assumptions.json                  funnel, totals, checks, as Markdown
    market_size.py assumptions.json --json           the same as JSON

The file lists, for each segment (usually a country), the number of units that exist and
the steps that narrow them down to paying customers. Every number carries a status:
"known" (counted, with a source), "assumed" (a guess with a reason) or "unknown".
The last step of each segment is the share that buys once reached: the script warns when more
than one in five of the units before it would have to buy to meet the goal.
The script multiplies low, base and high values separately, so a range goes in and a range
comes out. It refuses numbers without a status, and it lists every assumption that has no
source, because a market size is only as good as its weakest line.

Standard library only. No network access. Nothing is written unless you redirect the output.
"""
import argparse
import json
import sys

TEMPLATE = {
    "_how_to": "Replace every value. Fractions are between 0 and 1. The last step is always the share that buys once reached. All figures here are made up.",
    "unit": "dental practices with two or more chairs",
    "currency": "EUR",
    "years": 3,
    "price_per_unit_per_year": {"low": 480, "base": 720, "high": 960, "status": "assumed",
                                "source": "two interviewees named what they pay today for reminders"},
    "goal_revenue_per_year": 120000,
    "segments": [
        {
            "name": "Poland",
            "units": {"value": 20000, "status": "known", "year": 2020,
                      "source": "table code, activity code and the day you read it (made-up figure)"},
            "steps": [
                {"name": "has two or more chairs", "low": 0.25, "base": 0.35, "high": 0.45,
                 "status": "assumed", "source": "chamber of dentists report, to confirm"},
                {"name": "books by phone or paper today", "low": 0.4, "base": 0.55, "high": 0.7,
                 "status": "assumed", "source": "6 of 10 interviews"},
                {"name": "we can reach within the period", "low": 0.1, "base": 0.2, "high": 0.3,
                 "status": "assumed", "source": ""},
                {"name": "buys once reached", "low": 0.03, "base": 0.06, "high": 0.1,
                 "status": "unknown", "source": ""}
            ]
        }
    ]
}

STATUSES = ("known", "assumed", "unknown")


def fail(message):
    print("Cannot size this market yet: " + message, file=sys.stderr)
    sys.exit(2)


def triple(item, where):
    if "value" in item:
        low = base = high = item["value"]
    else:
        try:
            low, base, high = item["low"], item["base"], item["high"]
        except KeyError:
            fail(f"{where} needs either 'value' or 'low', 'base' and 'high'.")
    for number in (low, base, high):
        if not isinstance(number, (int, float)) or isinstance(number, bool) or number < 0:
            fail(f"{where} has a value that is not a number of zero or more.")
    if not low <= base <= high:
        fail(f"{where} must have low <= base <= high.")
    if item.get("status") not in STATUSES:
        fail(f"{where} needs \"status\": known, assumed or unknown. An unmarked number is not allowed.")
    return low, base, high


def money(value, currency):
    return f"{value:,.0f} {currency}".replace(",", " ")


def count(value):
    return f"{value:,.0f}".replace(",", " ")


def compute(data):
    currency = data.get("currency", "EUR")
    price = triple(data.get("price_per_unit_per_year") or fail("price_per_unit_per_year is missing."),
                   "price_per_unit_per_year")
    segments, weak = [], []
    if data["price_per_unit_per_year"]["status"] != "known":
        weak.append(("price per unit per year", data["price_per_unit_per_year"]["status"],
                     data["price_per_unit_per_year"].get("source", "")))
    for segment in data.get("segments") or fail("there are no segments."):
        name = segment.get("name") or fail("a segment has no name.")
        units = triple(segment.get("units") or fail(f"segment {name} has no 'units'."), f"units of {name}")
        if segment["units"]["status"] != "known" or not segment["units"].get("source"):
            weak.append((f"{name}: number of units", segment["units"]["status"], segment["units"].get("source", "")))
        rows, current = [("all units that exist", segment["units"]["status"], units, None)], units
        spread = price[2] / price[0] if price[0] > 0 else float("inf")
        widest = ("price per unit per year", spread)
        for step in segment.get("steps", []):
            label = step.get("name") or fail(f"a step in {name} has no name.")
            share = triple(step, f"step '{label}' of {name}")
            if share[2] > 1:
                fail(f"step '{label}' of {name} is a share and cannot be above 1.")
            current = tuple(current[i] * share[i] for i in range(3))
            rows.append((label, step["status"], current, share))
            if step["status"] != "known" or not step.get("source"):
                weak.append((f"{name}: {label}", step["status"], step.get("source", "")))
            spread = share[2] / share[0] if share[0] > 0 else float("inf")
            if spread > widest[1]:
                widest = (label, spread)
        revenue = tuple(current[i] * price[i] for i in range(3))
        segments.append({"name": name, "rows": rows, "customers": current, "revenue": revenue,
                         "addressable_revenue": tuple(units[i] * price[i] for i in range(3)),
                         "widest": widest})
    total_customers = tuple(sum(s["customers"][i] for s in segments) for i in range(3))
    total_revenue = tuple(sum(s["revenue"][i] for s in segments) for i in range(3))
    return {"unit": data.get("unit", "units"), "currency": currency, "years": data.get("years"),
            "price": price, "segments": segments, "customers": total_customers,
            "revenue": total_revenue, "weak": weak, "goal": data.get("goal_revenue_per_year")}


def report(result):
    cur = result["currency"]
    out = [f"# Bottom-up market size: {result['unit']}", "",
           "Low, base and high are multiplied separately. A share is the fraction of the line above.", ""]
    for segment in result["segments"]:
        out += [f"## {segment['name']}", "",
                "| Step | Status | Share (low / base / high) | Units left (low / base / high) |", "|---|---|---|---|"]
        for label, status, units, share in segment["rows"]:
            shares = "" if share is None else " / ".join(f"{s:.0%}" if s >= 0.1 else f"{s:.1%}" for s in share)
            out.append(f"| {label} | {status} | {shares} | " + " / ".join(count(u) for u in units) + " |")
        out += ["",
                f"Paying customers at the end of the period: {count(segment['customers'][0])} to "
                f"{count(segment['customers'][2])}, base {count(segment['customers'][1])}.",
                f"Yearly revenue at that point: {money(segment['revenue'][0], cur)} to "
                f"{money(segment['revenue'][2], cur)}, base {money(segment['revenue'][1], cur)}.",
                f"Ceiling if every unit that exists bought: {money(segment['addressable_revenue'][1], cur)} a year at the base price."]
        if segment["widest"] and segment["widest"][1] > 1:
            spread = "unbounded" if segment["widest"][1] == float("inf") else f"{segment['widest'][1]:.1f}x"
            out.append(f"Widest range: '{segment['widest'][0]}' ({spread} between low and high). "
                       "Better evidence on this line narrows the result most.")
        out.append("")
    out += ["## Total", "",
            f"Customers: {count(result['customers'][0])} to {count(result['customers'][2])}, base {count(result['customers'][1])}.",
            f"Yearly revenue: {money(result['revenue'][0], cur)} to {money(result['revenue'][2], cur)}, "
            f"base {money(result['revenue'][1], cur)}.", ""]
    out += ["## Checks", ""]
    goal = result["goal"]
    if goal:
        if result["revenue"][2] < goal:
            out.append(f"- **Too small for the goal.** Even the high case ({money(result['revenue'][2], cur)}) is below "
                       f"the goal of {money(goal, cur)} a year. Change the price, the segment or the goal before building.")
        elif result["revenue"][1] < goal:
            out.append(f"- **Reaches the goal only in the high case.** Base {money(result['revenue'][1], cur)} against a goal of "
                       f"{money(goal, cur)}. Name which assumption has to land at its high value.")
        elif result["revenue"][0] < goal:
            out.append(f"- **Reaches the goal in the base case, not in the low case.** Goal {money(goal, cur)} a year.")
        else:
            out.append(f"- Reaches the goal of {money(goal, cur)} a year even in the low case. Recheck the low values: are they low enough?")
        base_price = result["price"][1]
        all_units = sum(s["rows"][0][2][1] for s in result["segments"])
        if base_price > 0 and all_units > 0:
            needed = goal / base_price / all_units
            out.append(f"- The goal needs {count(goal / base_price)} customers at the base price: {needed:.1%} of all units that exist.")
            # The last step is "buys once reached", so the line before it is the people who will see the offer.
            asked = sum((s["rows"][-2] if len(s["rows"]) > 1 else s["rows"][0])[2][1] for s in result["segments"])
            if asked > 0:
                share = goal / base_price / asked
                flag = " **More than one in five would have to buy, which is not a plan.** Raise the price, reach more units or lower the goal." if share > 0.2 else ""
                out.append(f"- Of the {count(asked)} units left before the last step (base case), {share:.1%} would have to buy.{flag}")
    else:
        out.append("- No goal_revenue_per_year in the file, so the size cannot be judged against what the founder needs.")
    if result["weak"]:
        out += ["", "Lines that are not a counted, sourced fact (fix the ones with the widest range first):", "",
                "| Line | Status | Source given |", "|---|---|---|"]
        out += [f"| {line} | {status} | {source or 'none'} |" for line, status, source in result["weak"]]
    else:
        out.append("- Every line is marked known and has a source.")
    out += ["", "This is arithmetic on the numbers in the file. It does not make an assumption true."]
    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file", nargs="?", help="JSON file with units, steps and price")
    parser.add_argument("--template", action="store_true", help="print an example file with made-up figures")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    args = parser.parse_args()
    if args.template:
        print(json.dumps(TEMPLATE, indent=2, ensure_ascii=False))
        return
    if not args.file:
        parser.error("give a file, or --template")
    try:
        with open(args.file, encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, json.JSONDecodeError) as error:
        fail(f"could not read {args.file}: {error}")
    result = compute(data)
    if args.json:
        for segment in result["segments"]:
            segment["rows"] = [{"step": r[0], "status": r[1], "units": r[2], "share": r[3]} for r in segment["rows"]]
            if segment["widest"]:
                segment["widest"] = {"step": segment["widest"][0],
                                     "spread": None if segment["widest"][1] == float("inf") else segment["widest"][1]}
        result["weak"] = [{"line": w[0], "status": w[1], "source": w[2]} for w in result["weak"]]
        print(json.dumps(result, indent=1, ensure_ascii=False))
    else:
        print(report(result))


if __name__ == "__main__":
    main()
