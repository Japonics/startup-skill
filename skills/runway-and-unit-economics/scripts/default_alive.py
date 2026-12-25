#!/usr/bin/env python3
"""Default alive or default dead: a month-by-month cash projection.

Applies Paul Graham's test (https://paulgraham.com/aord.html): with costs held as they
are and revenue growing as it has recently, does the company reach profit before the
money runs out? The cookbook's runway calculator assumes flat income; this script adds
growth, which is what the test is about.

Give the growth rate directly, or give recent monthly revenue and the script works out
the compounded monthly rate (not the average of monthly rates, which flatters).

Examples:
  default_alive.py --cash 40000 --owed 5000 --costs 8000 --revenue 3000 --growth 8
  default_alive.py --cash 40000 --costs 8000 --history 1900,2300,2600,3000
  default_alive.py --cash 90000 --costs 12000 --revenue 4000 --growth 6 --margin 80 --cost-growth 1 --start 2027-01

Inputs are monthly, in one currency, without VAT:
  --cash         bank balance today
  --owed         part of it that is VAT, tax and contributions already owed (default 0)
  --costs        all monthly costs including founders' pay and its tax
  --revenue      money received from customers last month
  --growth       monthly revenue growth in percent
  --history      recent monthly revenue, oldest first, comma-separated (alternative to --revenue and --growth)
  --margin       share of revenue left after the cost of serving customers, in percent (default 100:
                 use it when --costs holds only fixed costs)
  --cost-growth  monthly growth of costs in percent (default 0, as in the test)
  --months       horizon (default 60)
  --start        first projected month as YYYY-MM, to print calendar months

Standard library only, no network access, nothing is written. A projection of today's
trajectory, not a forecast and not financial advice. The model has no seasonality, no
churn curve and no late payers: treat a narrow pass as a fail.
"""
import argparse
import sys


def compounded_growth(history):
    first, last, n = history[0], history[-1], len(history) - 1
    if first <= 0 or n < 1:
        return None
    return ((last / first) ** (1 / n) - 1) * 100


def project(cash, costs, revenue, growth, margin, cost_growth, months):
    rows, profit_month, out_month, low = [], None, None, (cash, 0)
    for m in range(1, months + 1):
        revenue *= 1 + growth / 100
        costs *= 1 + cost_growth / 100
        net = revenue * margin / 100 - costs
        cash += net
        if cash < low[0]:
            low = (cash, m)
        if net >= 0 and profit_month is None:
            profit_month = m
        if cash < 0 and out_month is None:
            out_month = m
        rows.append((m, revenue, costs, net, cash))
        if profit_month is not None and out_month is None and m >= profit_month + 2:
            break
    alive = profit_month is not None and (out_month is None or out_month > profit_month)
    return alive, profit_month, out_month, low, rows


def label(m, start):
    if not start:
        return f"month {m}"
    y, mo = start
    idx = (mo - 1) + (m - 1)
    return f"{y + idx // 12}-{idx % 12 + 1:02d}"


def money(x):
    return f"{x:,.0f}"


def solve(test, lo, hi, increasing_is_better=True):
    """Smallest value in [lo, hi] (or largest, if decreasing is better) for which test is true."""
    if not test(hi if increasing_is_better else lo):
        return None
    for _ in range(50):
        mid = (lo + hi) / 2
        ok = test(mid)
        if increasing_is_better:
            lo, hi = (lo, mid) if ok else (mid, hi)
        else:
            lo, hi = (mid, hi) if ok else (lo, mid)
    return hi if increasing_is_better else lo


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--cash", type=float, required=True)
    p.add_argument("--owed", type=float, default=0.0)
    p.add_argument("--costs", type=float, required=True)
    p.add_argument("--revenue", type=float)
    p.add_argument("--growth", type=float)
    p.add_argument("--history")
    p.add_argument("--margin", type=float, default=100.0)
    p.add_argument("--cost-growth", type=float, default=0.0)
    p.add_argument("--months", type=int, default=60)
    p.add_argument("--start")
    a = p.parse_args()

    notes = []
    if a.history:
        try:
            hist = [float(x) for x in a.history.split(",") if x.strip()]
        except ValueError:
            p.error("--history must be numbers separated by commas")
        if len(hist) < 2:
            p.error("--history needs at least two months")
        g = compounded_growth(hist)
        if g is None:
            p.error("--history must start with a positive amount")
        if a.revenue is None:
            a.revenue = hist[-1]
        if a.growth is None:
            a.growth = g
        notes.append(f"Growth taken from {len(hist)} months of revenue: {g:.1f}% a month, compounded.")
        if len(hist) < 4:
            notes.append("Fewer than four months of history: the growth rate is an assumption, not a measurement.")
    if a.revenue is None or a.growth is None:
        p.error("give --revenue and --growth, or --history")
    if a.cash < 0 or a.costs < 0 or a.revenue < 0 or not 0 < a.margin <= 100 or a.months < 1:
        p.error("amounts must not be negative, --margin must be above 0 and at most 100, --months at least 1")
    start = None
    if a.start:
        try:
            y, mo = a.start.split("-")
            start = (int(y), int(mo))
            assert 1 <= start[1] <= 12
        except (ValueError, AssertionError):
            p.error("--start must look like 2027-01")

    cash0 = a.cash - a.owed
    if cash0 < 0:
        sys.exit("More is owed in VAT, tax and contributions than is in the bank. That is not a runway question: "
                 "see an accountant and a lawyer this week.")
    alive, pm, om, low, rows = project(cash0, a.costs, a.revenue, a.growth, a.margin, a.cost_growth, a.months)
    burn = a.costs - a.revenue * a.margin / 100

    print("# Default alive or default dead")
    print()
    print(f"Cash that is the company's: {money(cash0)} ({money(a.cash)} in the bank minus {money(a.owed)} owed).")
    print(f"Costs {money(a.costs)} a month, revenue {money(a.revenue)} a month growing {a.growth:.1f}% a month, "
          f"margin {a.margin:.0f}%, cost growth {a.cost_growth:.1f}% a month.")
    if burn > 0:
        print(f"Net burn today: {money(burn)} a month. With no growth at all the money lasts {cash0 / burn:.1f} months.")
    else:
        print("The company already covers its costs at these numbers.")
    print()
    if alive:
        verdict = f"DEFAULT ALIVE: profit is reached in {label(pm, start)}"
        verdict += f", with the lowest balance of {money(low[0])} in {label(low[1], start)}." if low[1] else "."
        print(verdict)
        if low[1] and low[0] < 2 * a.costs:
            print("The margin of safety is thin: at the low point less than two months of costs are left. Treat this as default dead "
                  "until growth has held for three more months.")
    elif om is not None:
        print(f"DEFAULT DEAD: the money runs out in {label(om, start)}"
              + (f", before profit would be reached in {label(pm, start)}." if pm else ", and profit is not reached within the horizon."))
    else:
        print(f"NOT ALIVE WITHIN {a.months} MONTHS: profit is not reached in the horizon, though cash lasts that long.")
    print()

    if not alive:
        def with_growth(g):
            return project(cash0, a.costs, a.revenue, g, a.margin, a.cost_growth, a.months)[0]

        def with_costs(c):
            return project(cash0, c, a.revenue, a.growth, a.margin, a.cost_growth, a.months)[0]

        g_needed = solve(with_growth, a.growth, 100.0)
        c_needed = solve(with_costs, 0.0, a.costs, increasing_is_better=False)
        print("## What would change the answer")
        print()
        if g_needed is not None:
            print(f"- Growth of at least {g_needed:.1f}% a month with costs unchanged (now {a.growth:.1f}%).")
        else:
            print("- No growth rate up to 100% a month is enough with these costs.")
        if c_needed is not None and c_needed > 0:
            print(f"- Costs of at most {money(c_needed)} a month with growth unchanged: a cut of {money(a.costs - c_needed)} "
                  f"({(a.costs - c_needed) / a.costs * 100:.0f}%).")
        else:
            print("- No cost level above zero is enough with this growth.")
        print("- Or money that is already in the bank. A round or a grant that is not signed and paid does not count.")
        print()

    print("## Projection")
    print()
    print("| Month | Revenue | Costs | Net | Cash at month end |")
    print("|---|---|---|---|---|")
    shown = [r for r in rows if r[0] <= 12 or r[0] % 6 == 0 or r[0] in (pm, om) or r is rows[-1]]
    for m, rev, costs, net, cash in shown:
        print(f"| {label(m, start)} | {money(rev)} | {money(costs)} | {money(net)} | {money(cash)} |")
        if om is not None and m >= om:
            break
    print()
    for n in notes:
        print(f"Note: {n}")
    print("Note: a projection of today's trajectory with costs held as given. It is not a forecast. "
          "Recheck every month with real numbers.")


if __name__ == "__main__":
    main()
