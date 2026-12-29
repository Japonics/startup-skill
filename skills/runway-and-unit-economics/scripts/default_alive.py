#!/usr/bin/env python3
"""Default alive or default dead: a month-by-month cash projection.

Applies Paul Graham's test (https://paulgraham.com/aord.html): with costs held as they
are and revenue growing as it has so far, does the company reach profit before the
money runs out? The whole horizon is run: a company that is in profit today and whose
costs grow faster than its revenue is not alive. The cookbook's runway calculator assumes flat income; this script adds
growth, which is what the test is about.

Give the growth rate directly, or give recent monthly revenue and the script works out
the compounded monthly rate (not the average of monthly rates, which flatters).

Examples:
  default_alive.py --cash 40000 --owed 5000 --costs 8000 --revenue 3000 --growth 8
  default_alive.py --cash 40000 --costs 8000 --history 1900,2300,2600,3000
  default_alive.py --cash 90000 --costs 12000 --revenue 4000 --growth 6 --margin 80 --cost-growth 1 --start 2031-01

Inputs are monthly, in one currency, without VAT:
  --cash         bank balance today
  --owed         part of it that is VAT, tax and contributions already owed (default 0)
  --costs        all monthly costs including founders' pay and its tax
  --revenue      money received from customers last month
  --growth       monthly revenue growth in percent
  --history      recent monthly revenue, oldest first, comma-separated (alternative to --revenue and --growth);
                 with decimal commas put semicolons between the months: "1900,50;2300;2600"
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
import re
import sys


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


def number_arg(raw):
    try:
        return parse_number(raw)
    except ValueError as error:
        raise argparse.ArgumentTypeError(str(error))


def compounded_growth(history):
    first, last, n = history[0], history[-1], len(history) - 1
    if first <= 0 or n < 1:
        return None
    return ((last / first) ** (1 / n) - 1) * 100


def project(cash, costs, revenue, growth, margin, cost_growth, months):
    """Run the whole horizon. Alive means: cash never below zero, and still in profit at the end.

    profit_month is the first month of the profit that lasts to the end of the horizon; loss_month is the
    first month that loses money again after a profitable one."""
    rows, out_month, loss_month, low = [], None, None, (cash, 0, costs)
    profit_month = 0 if revenue * margin / 100 >= costs else None
    for m in range(1, months + 1):
        revenue *= 1 + growth / 100
        costs *= 1 + cost_growth / 100
        net = revenue * margin / 100 - costs
        cash += net
        if cash < low[0]:
            low = (cash, m, costs)
        if net >= 0:
            profit_month = m if profit_month is None else profit_month
        else:
            if profit_month is not None and loss_month is None:
                loss_month = m
            profit_month = None
        if cash < 0 and out_month is None:
            out_month = m
        rows.append((m, revenue, costs, net, cash))
    alive = profit_month is not None and out_month is None
    return alive, profit_month, loss_month, out_month, low, rows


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
    p.add_argument("--cash", type=number_arg, required=True)
    p.add_argument("--owed", type=number_arg, default=0.0)
    p.add_argument("--costs", type=number_arg, required=True)
    p.add_argument("--revenue", type=number_arg)
    p.add_argument("--growth", type=number_arg)
    p.add_argument("--history")
    p.add_argument("--margin", type=number_arg, default=100.0)
    p.add_argument("--cost-growth", type=number_arg, default=0.0)
    p.add_argument("--months", type=int, default=60)
    p.add_argument("--start")
    a = p.parse_args()

    notes = []
    if a.history:
        try:
            hist = [parse_number(x) for x in a.history.split(";" if ";" in a.history else ",") if x.strip()]
        except ValueError as error:
            p.error(f"--history must be numbers separated by commas, or by semicolons with decimal commas: {error}")
        if any(x < 0 for x in hist):
            p.error("--history cannot hold a negative month: enter money received, refunds taken off")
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
    if a.cash < 0 or a.owed < 0 or a.growth < -100 or a.cost_growth < -100 or a.costs < 0 or a.revenue < 0 or not 0 < a.margin <= 100 or a.months < 1:
        p.error("amounts must not be negative, growth not below -100, --margin must be above 0 and at most 100, --months at least 1")
    start = None
    if a.start:
        try:
            y, mo = a.start.split("-")
            start = (int(y), int(mo))
            assert 1 <= start[1] <= 12
        except (ValueError, AssertionError):
            p.error("--start must look like 2031-01")

    cash0 = a.cash - a.owed
    if cash0 < 0:
        sys.exit("More is owed in VAT, tax and contributions than is in the bank. That is not a runway question: "
                 "see an accountant and a lawyer this week.")
    alive, pm, lm, om, low, rows = project(cash0, a.costs, a.revenue, a.growth, a.margin, a.cost_growth, a.months)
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
        verdict = "DEFAULT ALIVE: the company is in profit today and stays there" if pm == 0 else f"DEFAULT ALIVE: profit is reached in {label(pm, start)}"
        verdict += f", with the lowest balance of {money(low[0])} in {label(low[1], start)}." if low[1] else f", and the balance never falls below today's {money(low[0])}."
        print(verdict)
        if low[0] < 2 * low[2]:
            print("The margin of safety is thin: at the low point less than two months of that month's costs are left. Treat this as "
                  "default dead until growth has held for three more months.")
        if a.cost_growth > a.growth:
            print(f"Costs grow faster than revenue. Within {a.months} months the profit holds; keep both rates and it will not last. "
                  "Run it again with a longer --months.")
    elif om is not None:
        print(f"DEFAULT DEAD: the money runs out in {label(om, start)}"
              + (f", before profit would be reached in {label(pm, start)}." if pm is not None else
                 f". It is or becomes profitable, but costs outgrow revenue and it loses money again from {label(lm, start)}." if lm else
                 ", and profit is not reached within the horizon."))
    elif lm:
        print(f"NOT ALIVE WITHIN {a.months} MONTHS: the company is or becomes profitable, but costs outgrow revenue and it loses money "
              f"again from {label(lm, start)}. Cash lasts to the end of the horizon and then keeps falling.")
    else:
        print(f"NOT ALIVE WITHIN {a.months} MONTHS: profit is not reached in the horizon, though cash lasts that long.")
    print()

    if not alive:
        def with_growth(g):
            return project(cash0, a.costs, a.revenue, g, a.margin, a.cost_growth, a.months)[0]

        def with_costs(c):
            return project(cash0, c, a.revenue, a.growth, a.margin, a.cost_growth, a.months)[0]

        top = max(100.0, a.growth)
        g_needed = solve(with_growth, a.growth, top)
        c_needed = solve(with_costs, 0.0, a.costs, increasing_is_better=False)
        print("## What would change the answer")
        print()
        if g_needed is not None:
            print(f"- Growth of at least {g_needed:.1f}% a month with costs unchanged (now {a.growth:.1f}%).")
        else:
            print(f"- No growth rate up to {top:.0f}% a month is enough with these costs.")
        if c_needed is not None and c_needed > 0:
            print(f"- Costs of at most {money(c_needed)} a month with growth unchanged: a cut of {money(a.costs - c_needed)} "
                  f"({(a.costs - c_needed) / a.costs * 100:.0f}%)."
                  + (" Costs still grow at the rate given." if a.cost_growth else ""))
        else:
            print("- No cost level above zero is enough with this growth.")
        print("- Or money that is already in the bank. A round or a grant that is not signed and paid does not count.")
        print()

    print("## Projection")
    print()
    print("| Month | Revenue | Costs | Net | Cash at month end |")
    print("|---|---|---|---|---|")
    shown = [r for r in rows if r[0] <= 12 or r[0] % 6 == 0 or r[0] in (pm, lm, om, low[1]) or r is rows[-1]]
    for m, rev, costs, net, cash in shown:
        print(f"| {label(m, start)} | {money(rev)} | {money(costs)} | {money(net)} | {money(cash)} |")
        if om is not None and m >= om:
            break
        if alive and a.cost_growth <= a.growth and m >= max(12, pm + 2):
            break
    print()
    for n in notes:
        print(f"Note: {n}")
    print("Note: a projection of today's trajectory with costs held as given. It is not a forecast. "
          "Recheck every month with real numbers.")


if __name__ == "__main__":
    main()
