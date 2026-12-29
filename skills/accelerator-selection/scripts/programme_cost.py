#!/usr/bin/env python3
"""Like-for-like cost of accelerator, fellowship and studio offers.

No programme's terms are built in. Enter what you read yourself on the programme's own page or in
the written offer. The cookbook calculator `what-you-give-up` does the basic sum for one offer; this
script takes any number of offers and counts what the headline leaves out: cash fees, equity fees and warrants, the second tranche that is
priced by the next round, and the founder's own costs of taking part.

    programme_cost.py --file assets/programmes.example.json --cap 5,10,15 --sold 20
    programme_cost.py --file my-offers.json --only "Accelerator,Studio" --cap 8
    programme_cost.py --name "Local accelerator" --currency EUR --fixed-cash 50000 --fixed-pct 6 \
        --fee-cash 15000 --own-costs 4000 --cap 4,8
    programme_cost.py --template            print an empty offers file to fill in

Each offer (JSON object or flags):
    name          programme name
    currency      currency of all amounts for this offer (no conversion is done)
    fixed_cash    money paid for a fixed percentage
    fixed_pct     that percentage (null if negotiated: the offer is listed but not computed)
    mfn_cash      money on an uncapped note or SAFE that takes the price of the next round
    fee_cash      fees the company pays the programme (programme fee, tuition, "services")
    fee_pct       equity taken as a fee or warrant on top of the investment
    own_costs     the team's own costs of taking part: relocation, travel, lawyers for a flip
    later_cash    money promised in the next round on that round's terms (shown, not priced)
    weeks         weeks of full-time presence the programme requires
    read_on, source, note   the day you read the terms, the page or document, remarks

--cap is the valuation cap or post-money valuation of the NEXT round, in millions of the offer's
currency; it is your estimate, so there is no default: give several separated by commas (4,8.5,15), or by
semicolons when you write decimal commas ("4;8,5;15"). --sold is the percentage new investors buy in
that round. An amount such as 1,500 can mean two numbers and is refused.

Simplifications, same as the cookbook calculator: the cap is treated as post-money, percentages are
added, option pools are ignored. Use the result to compare offers, not to fill in a cap table.
Standard library only. No network access. Nothing is written to disk.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date, datetime

TEMPLATE = [{
    "name": "Programme name",
    "currency": "EUR",
    "fixed_cash": 0,
    "fixed_pct": None,
    "mfn_cash": 0,
    "fee_cash": 0,
    "fee_pct": 0,
    "own_costs": 0,
    "later_cash": 0,
    "weeks": 0,
    "read_on": "YYYY-MM-DD",
    "source": "https://",
    "note": "",
}]

NUMERIC = ("fixed_cash", "mfn_cash", "fee_cash", "fee_pct", "own_costs", "later_cash", "weeks")


def fail(message: str) -> "NoReturn":
    print(f"error: {message}", file=sys.stderr)
    sys.exit(2)


def parse_number(raw):
    """1500, 1500.50, 1500,50, 1 500,50, 1.500,50 and 1,500.50 are clear. 1,500 and 1.500 are not, so they are refused."""
    clean = re.sub(r"[\s\u00a0\u202f_']", "", raw)
    if re.fullmatch(r"[-+]?[1-9]\d{0,2}[.,]\d{3}", clean):
        raise ValueError(f"'{raw}' can mean two numbers: write {re.sub('[.,]', '', clean)} or {float(clean.replace(',', '.'))}")
    if re.fullmatch(r"[-+]?\d*\.?\d+", clean) or re.fullmatch(r"[-+]?\d+\.", clean):
        return float(clean)
    if re.fullmatch(r"[-+]?\d+,(\d{1,2}|\d{4,})", clean) or re.fullmatch(r"[-+]?0,\d+", clean):
        return float(clean.replace(",", "."))
    if re.fullmatch(r"[-+]?\d{1,3}(\.\d{3})+,\d+", clean):
        return float(clean.replace(".", "").replace(",", "."))
    if re.fullmatch(r"[-+]?\d{1,3}(,\d{3})+\.\d+", clean) or re.fullmatch(r"[-+]?\d{1,3}(,\d{3}){2,}", clean):
        return float(clean.replace(",", ""))
    if re.fullmatch(r"[-+]?\d{1,3}(\.\d{3}){2,}", clean):
        return float(clean.replace(".", ""))
    raise ValueError(f"'{raw}' is not a number")


def number_arg(raw: str) -> float:
    try:
        return parse_number(raw)
    except ValueError as error:
        raise argparse.ArgumentTypeError(str(error))


def number_list(raw: str) -> list:
    """Several numbers: commas between them, or semicolons when the numbers have decimal commas."""
    return [parse_number(part) for part in raw.split(";" if ";" in raw else ",") if part.strip()]


def number(value, field: str, name: str) -> float:
    if value is None or value == "":
        return 0.0
    try:
        result = parse_number(value) if isinstance(value, str) else float(value)
    except (TypeError, ValueError) as error:
        fail(f'"{field}" of "{name}": {error}')
    if not 0 <= result < float("inf"):
        fail(f'"{field}" of "{name}" must be zero or more')
    return result


def load_offers(args) -> list:
    offers = []
    if args.file:
        try:
            with open(args.file, encoding="utf-8") as handle:
                data = json.load(handle)
        except OSError as error:
            fail(f"cannot read {args.file}: {error}")
        except json.JSONDecodeError as error:
            fail(f"{args.file} is not valid JSON: {error}")
        if isinstance(data, dict):
            data = data.get("offers", [])
        if not isinstance(data, list):
            fail("the file must hold a list of offers, or an object with an \"offers\" list")
        offers.extend(data)
    if args.name:
        offers.append({
            "name": args.name, "currency": args.currency, "fixed_cash": args.fixed_cash,
            "fixed_pct": args.fixed_pct, "mfn_cash": args.mfn_cash, "fee_cash": args.fee_cash,
            "fee_pct": args.fee_pct, "own_costs": args.own_costs, "later_cash": args.later_cash,
            "weeks": args.weeks, "read_on": args.read_on, "source": args.source,
        })
    if args.only:
        wanted = [w.strip().lower() for w in args.only.split(",") if w.strip()]
        offers = [o for o in offers if any(w in str(o.get("name", "")).lower() for w in wanted)]
    if not offers:
        fail("no offers to compare. Use --file, or --name with the terms, or --template to start a file.")
    return offers


def money(value: float, currency: str) -> str:
    return f"{currency} {value:,.0f}"


def compute(offer: dict, cap_m: float, sold: float):
    name = str(offer.get("name", "unnamed"))
    values = {field: number(offer.get(field), field, name) for field in NUMERIC}
    fixed_pct = offer.get("fixed_pct")
    if fixed_pct is None:
        return None
    fixed_pct = number(fixed_pct, "fixed_pct", name)
    if fixed_pct >= 100 or values["fee_pct"] >= 100:
        fail(f'percentages of "{name}" must be below 100')
    later_pct = values["mfn_cash"] / (cap_m * 1_000_000) * 100 if cap_m else 0.0
    total_pct = fixed_pct + later_pct + values["fee_pct"]
    cash_in = values["fixed_cash"] + values["mfn_cash"]
    net_cash = cash_in - values["fee_cash"] - values["own_costs"]
    per_point = net_cash / total_pct if total_pct else None
    implied = net_cash / (total_pct / 100) if total_pct else None
    left = (100 - total_pct) * (1 - sold / 100)
    return {
        "fixed_pct": fixed_pct, "later_pct": later_pct, "fee_pct": values["fee_pct"], "total_pct": total_pct,
        "cash_in": cash_in, "fee_cash": values["fee_cash"], "own_costs": values["own_costs"], "net_cash": net_cash,
        "per_point": per_point, "implied": implied, "left": left, "later_cash": values["later_cash"],
        "weeks": values["weeks"],
    }


def reading(offer: dict, today: date) -> str:
    if not str(offer.get("source", "") or "").strip(" /").replace("https:", ""):
        return "no source given: open the programme's own page or the written offer and enter it"
    read_on = str(offer.get("read_on", "") or "")
    try:
        when = datetime.strptime(read_on, "%Y-%m-%d").date()
    except ValueError:
        return "no reading day given: read the terms at the source and enter the day"
    if when > today:
        return f"reading day {read_on} is in the future: correct it"
    if when < today:
        return f"terms read on {read_on}: read them again on the day you decide"
    return f"terms read today, {read_on}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--file", help="JSON file with a list of offers")
    parser.add_argument("--only", help="comma-separated parts of names to keep from the file")
    parser.add_argument("--cap", help="next-round valuation cap(s) in millions, comma-separated: your own estimates, required")
    parser.add_argument("--sold", type=number_arg, default=20.0, help="percent bought by new investors in the next round (default 20, an example value)")
    parser.add_argument("--today", help="date to compare read_on with, YYYY-MM-DD (default: today)")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    parser.add_argument("--template", action="store_true", help="print an empty offers file and exit")
    single = parser.add_argument_group("one offer from flags")
    single.add_argument("--name")
    single.add_argument("--currency", default="EUR")
    single.add_argument("--fixed-cash", type=number_arg, default=0)
    single.add_argument("--fixed-pct", type=number_arg)
    single.add_argument("--mfn-cash", type=number_arg, default=0)
    single.add_argument("--fee-cash", type=number_arg, default=0)
    single.add_argument("--fee-pct", type=number_arg, default=0)
    single.add_argument("--own-costs", type=number_arg, default=0)
    single.add_argument("--later-cash", type=number_arg, default=0)
    single.add_argument("--weeks", type=number_arg, default=0)
    single.add_argument("--read-on", default="", help="day the terms were read, YYYY-MM-DD")
    single.add_argument("--source", default="", help="page or document the terms come from")
    args = parser.parse_args()

    if args.template:
        print(json.dumps(TEMPLATE, indent=2))
        return 0

    if not args.cap:
        fail("--cap is required: the valuation cap(s) you expect in the next round, in millions, for example --cap 4,8,15")
    try:
        caps = number_list(args.cap)
    except ValueError as error:
        fail(f"--cap takes numbers in millions, for example --cap 4,8,15 or --cap '4,5;8': {error}")
    if not caps or any(not 0 < c < float("inf") for c in caps):
        fail("--cap values must be above zero")
    if not 0 <= args.sold < 100:
        fail("--sold must be between 0 and 100")
    try:
        today = datetime.strptime(args.today, "%Y-%m-%d").date() if args.today else date.today()
    except ValueError:
        fail("--today must be YYYY-MM-DD")

    offers = load_offers(args)
    results = []
    for offer in offers:
        name = str(offer.get("name", "unnamed"))
        currency = str(offer.get("currency", "") or "?")
        rows = []
        for cap in caps:
            rows.append((cap, compute(offer, cap, args.sold)))
        results.append({"name": name, "currency": currency, "rows": rows, "offer": offer,
                        "freshness": reading(offer, today)})

    if args.json:
        out = []
        for item in results:
            out.append({
                "name": item["name"], "currency": item["currency"], "freshness": item["freshness"],
                "source": item["offer"].get("source"), "note": item["offer"].get("note"),
                "scenarios": [{"cap_millions": cap, **row} if row else {"cap_millions": cap, "computed": False}
                              for cap, row in item["rows"]],
            })
        print(json.dumps(out, indent=2))
        return 0

    print(f"# Offers compared (next round: investors buy {args.sold:g}%)")
    print()
    print("Amounts stay in each offer's own currency. Caps are in millions of that currency.")
    print()
    for item in results:
        currency = item["currency"]
        offer = item["offer"]
        print(f"## {item['name']}")
        print()
        print(f"- {item['freshness']}" + (f", {offer['source']}" if offer.get("source") else ""))
        if offer.get("note"):
            print(f"- Note: {offer['note']}")
        first = item["rows"][0][1]
        if first is None:
            print("- Equity is negotiated or not published: put the percentage from the written offer into `fixed_pct` to compute this one.")
            print()
            continue
        print(f"- Cash in: {money(first['cash_in'], currency)}. Fees to the programme: {money(first['fee_cash'], currency)}. "
              f"Own costs of taking part: {money(first['own_costs'], currency)}. **Stays in the company: {money(first['net_cash'], currency)}.**")
        if first["later_cash"]:
            print(f"- Promised later, on the next round's terms: up to {money(first['later_cash'], currency)} (not priced here; it buys shares at the same price as the new investors).")
        if first["weeks"]:
            print(f"- Full-time presence required: {first['weeks']:g} weeks.")
        if first["net_cash"] <= 0:
            print("- **After fees and costs no money is left. This offer is equity for services.**")
        print()
        print("| Next-round cap (m) | Fixed % | Second part % | Fee or warrant % | **Total %** | Net cash per 1% | Valuation implied by net cash | Team keeps after next round |")
        print("|---|---|---|---|---|---|---|---|")
        for cap, row in item["rows"]:
            per_point = money(row["per_point"], currency) if row["per_point"] is not None and row["net_cash"] > 0 else "none"
            implied = money(row["implied"], currency) if row["implied"] is not None and row["net_cash"] > 0 else "none"
            print(f"| {cap:g} | {row['fixed_pct']:.1f} | {row['later_pct']:.1f} | {row['fee_pct']:.1f} | **{row['total_pct']:.1f}** | "
                  f"{per_point} | {implied} | {row['left']:.1f}% |")
        print()
    print("Simplified: the cap is treated as a post-money valuation, percentages are added, option pools are left out.")
    print("A low implied valuation is not bad in itself: it is the price of everything the programme gives besides money. Ask alumni what that was worth.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
