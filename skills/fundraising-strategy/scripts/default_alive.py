#!/usr/bin/env python3
"""Default alive or default dead: will revenue reach costs before the cash runs out?

The question comes from Paul Graham's essay "Default Alive or Default Dead?"
(https://paulgraham.com/aord.html). This script only does the arithmetic.
Standard library only. Reads nothing, sends nothing.

Examples:
  default_alive.py --cash 60000 --costs 16000 --revenue 6000 --growth 1500
  default_alive.py --cash 60000 --costs 16000 --revenue 6000 --growth-pct 8
  default_alive.py --cash 40000 --costs 9000 --revenue 0 --growth 0 --table

Month 1 uses today's revenue. From month 2 revenue grows by --growth (a fixed
amount per month) or by --growth-pct (per cent per month, compounding).
Costs stay flat unless you pass --cost-growth-pct. The whole horizon is run: a company
that covers its costs once and then falls behind them again is not called alive.
Numbers may have a decimal comma: 4200,50. 1,500 is refused, because it can mean two numbers.
"""
import argparse
import re
import sys


def number(raw):
    """1500, 1500.50, 1500,50, 1 500,50, 1.500,50 and 1,500.50 are clear. 1,500 and 1.500 are not, so they are refused."""
    clean = re.sub(r"[\s\u00a0\u202f_']", "", raw)
    if re.fullmatch(r"[1-9]\d{0,2}[.,]\d{3}", clean):
        raise argparse.ArgumentTypeError(f"'{raw}' can mean two numbers. Write {re.sub('[.,]', '', clean)} or {float(clean.replace(',', '.'))}.")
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
    raise argparse.ArgumentTypeError(f"not a number of zero or more: {raw}")


def simulate(cash, costs, revenue, growth, growth_pct, cost_growth_pct, horizon):
    """alive True: costs are covered from some month to the end of the horizon and the cash never runs out."""
    rows, covered, relapse, left = [], None, None, cash
    for month in range(1, horizon + 1):
        gap = revenue - costs
        if gap >= 0 and covered is None:
            covered, relapse, left = month, None, cash
        elif gap < 0 and covered is not None:
            relapse, covered = month, None
        cash += gap
        rows.append((month, revenue, costs, gap, cash))
        if cash < 0:
            return {"alive": False, "month": month, "short": -cash, "rows": rows, "relapse": relapse}
        revenue = revenue + growth if growth_pct is None else revenue * (1 + growth_pct / 100.0)
        costs = costs * (1 + cost_growth_pct / 100.0)
    if covered is not None:
        return {"alive": True, "month": covered, "cash_left": left, "rows": rows[:covered - 1], "relapse": None}
    return {"alive": None, "month": horizon, "cash_left": cash, "rows": rows, "relapse": relapse}


def needed_growth(cash, costs, revenue, cost_growth_pct, horizon, pct):
    """Smallest growth that reaches break-even before cash runs out (bisection)."""
    lo, hi = 0.0, (200.0 if pct else max(costs, 1.0) * 2)
    def ok(g):
        r = simulate(cash, costs, revenue, 0 if pct else g, g if pct else None, cost_growth_pct, horizon)
        return r["alive"] is True
    if pct and revenue <= 0:
        return None
    if not ok(hi):
        return None
    for _ in range(60):
        mid = (lo + hi) / 2
        if ok(mid):
            hi = mid
        else:
            lo = mid
    return hi


def money(x):
    return f"{x:,.0f}"


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--cash", type=number, required=True, help="money in the bank today")
    p.add_argument("--costs", type=number, required=True, help="total monthly costs, founders' pay included")
    p.add_argument("--revenue", type=number, required=True, help="revenue this month (money received, not promised)")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--growth", type=number, help="revenue growth per month as a fixed amount")
    g.add_argument("--growth-pct", type=number, help="revenue growth per month in per cent, compounding")
    p.add_argument("--cost-growth-pct", type=number, default=0.0, help="monthly cost growth in per cent (default 0)")
    p.add_argument("--horizon", type=int, default=60, help="months to look ahead (default 60)")
    p.add_argument("--table", action="store_true", help="print the month by month table")
    a = p.parse_args(argv)
    if a.horizon < 1:
        p.error("--horizon must be at least 1")
    if a.cash < 0 or a.costs < 0 or a.revenue < 0:
        p.error("cash, costs and revenue cannot be negative")

    growth = a.growth if a.growth is not None else 0.0
    r = simulate(a.cash, a.costs, a.revenue, growth, a.growth_pct, a.cost_growth_pct, a.horizon)

    burn = a.costs - a.revenue
    print("Default alive or default dead")
    print(f"  cash {money(a.cash)}, costs {money(a.costs)} a month, revenue {money(a.revenue)} a month")
    if a.growth_pct is None:
        print(f"  revenue grows by {money(growth)} a month; costs grow {a.cost_growth_pct:g}% a month")
    else:
        print(f"  revenue grows {a.growth_pct:g}% a month; costs grow {a.cost_growth_pct:g}% a month")
    if burn > 0:
        print(f"  runway with no growth at all: {a.cash / burn:.1f} months")
    print()
    if a.table and r["rows"]:
        print("  month   revenue     costs       gap      cash at month end")
        for m, rev, c, gap, cash in r["rows"]:
            print(f"  {m:>5} {money(rev):>9} {money(c):>9} {money(gap):>9} {money(cash):>12}")
        print()
    if r["alive"] is True:
        spent = sum(-gap for _, _, _, gap, _ in r["rows"] if gap < 0)
        print(f"RESULT: default alive. Revenue covers costs from month {r['month']} to the end of the {a.horizon} months.")
        print(f"  The shortfalls before that add up to {money(spent)}; {money(r['cash_left'])} is in the bank at that point.")
        if r["cash_left"] < 2 * a.costs:
            print("  The margin is under two months of costs. One slow month changes the answer.")
    elif r["alive"] is False:
        print(f"RESULT: default dead. The cash runs out in month {r['month']}, {money(r['short'])} short.")
        need = needed_growth(a.cash, a.costs, a.revenue, a.cost_growth_pct, a.horizon, a.growth_pct is not None)
        if need is None:
            print("  No growth rate in the tested range fixes this. Costs have to come down or money has to come in.")
        elif a.growth_pct is None:
            print(f"  To break even in time, revenue would have to grow by about {money(need)} a month.")
        else:
            print(f"  To break even in time, revenue would have to grow about {need:.1f}% a month.")
        if r["relapse"]:
            print(f"  Revenue covered costs for a time, then costs overtook it in month {r['relapse']}.")
        print("  Write the plan B before the first investor meeting: which costs go, and on which date.")
    else:
        what = f"Costs overtake revenue in month {r['relapse']}" if r["relapse"] else "Revenue never reaches costs in that time"
        print(f"RESULT: not settled within {a.horizon} months. {what},")
        print(f"  and {money(r['cash_left'])} is still in the bank. Treat this as default dead with a long fuse.")
    print()
    print("These are your inputs projected forward, not a forecast. Growth rarely stays constant.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
