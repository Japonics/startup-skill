#!/usr/bin/env python3
"""Twelve-month cost of an employee compared with a contractor, and the runway after the hire.

Arithmetic only. There are no built-in tax or contribution rates: you pass the current
rate for the country, taken from the source named in references/hiring-law-by-country.md.
Reads nothing, writes nothing, sends nothing anywhere.

Example (made-up figures):
    python3 scripts/hire_cost.py --gross 3000 --employer-rate 33.8 --monthly-extras 150 \
        --one-off 1800 --contractor-day-rate 280 --contractor-days 18 --cash 60000 --burn 6500
"""
import argparse
import re
import sys


def number(raw):
    """1500, 1500.50, 1500,50, 1 500,50 and 1.500,50 are clear. 1,500 and 1.500 are not, so they are refused."""
    clean = re.sub(r"[\s\u00a0\u202f_']", "", raw)
    if not isinstance(raw, (int, float)) and re.fullmatch(r"[-+]?[1-9]\d{0,2}[.,]\d{3}", clean):
        raise argparse.ArgumentTypeError(f"'{raw}' can mean two numbers. Write 1500 or 1500.50, without a thousands separator.")
    if re.fullmatch(r"[-+]?\d*\.?\d+", clean):
        return float(clean)
    if re.fullmatch(r"[-+]?\d+,(\d{1,2}|\d{4,})", clean) or re.fullmatch(r"[-+]?0,\d+", clean):
        return float(clean.replace(",", "."))
    if re.fullmatch(r"[-+]?\d{1,3}(\.\d{3})+,\d+", clean):
        return float(clean.replace(".", "").replace(",", "."))
    if re.fullmatch(r"[-+]?\d{1,3}(,\d{3})+\.\d+", clean):
        return float(clean.replace(",", ""))
    raise argparse.ArgumentTypeError(f"'{raw}' is not a clear number. Write 1500 or 1500.50, without a thousands separator.")


def money(n, cur):
    return f"{cur}{n:,.0f}"


def nonneg(name, value):
    if value is not None and value < 0:
        sys.exit(f"--{name} cannot be negative.")


def main():
    p = argparse.ArgumentParser(
        description="Compare the cost of an employee and a contractor over a period, and show the runway after the hire.",
        epilog="No rates are built in. A lower contractor cost is not a reason to choose a contractor: "
               "if the work is a job in practice, the risk of back payments stays with the company.",
    )
    p.add_argument("--gross", type=number, help="employee's gross pay per month")
    p.add_argument("--employer-rate", type=number, default=None,
                   help="what the employer pays on top of gross, in percent (country and year specific; required with --gross)")
    p.add_argument("--extra-pay-rate", type=number, default=0.0,
                   help="pay on top of gross that itself carries employer contributions, in percent (for example a holiday allowance); default 0")
    p.add_argument("--monthly-extras", type=number, default=0.0, help="other monthly costs: tools, payroll accounting, insurance; default 0")
    p.add_argument("--one-off", type=number, default=0.0, help="one-off costs: laptop, recruiting, paid work samples; default 0")
    p.add_argument("--contractor-day-rate", type=number, help="contractor's day rate, net of VAT")
    p.add_argument("--contractor-days", type=number, help="contractor days per month")
    p.add_argument("--contractor-monthly", type=number, help="or: contractor's monthly invoice, net of VAT")
    p.add_argument("--months", type=int, default=12, help="period in months; default 12")
    p.add_argument("--cash", type=number, help="cash in the bank today (optional, for runway)")
    p.add_argument("--burn", type=number, help="net monthly burn today, costs minus income (optional, for runway)")
    p.add_argument("--currency", default="€", help="currency symbol; default €")
    a = p.parse_args()

    for name in ("gross", "employer_rate", "extra_pay_rate", "monthly_extras", "one_off",
                 "contractor_day_rate", "contractor_days", "contractor_monthly", "cash"):
        nonneg(name.replace("_", "-"), getattr(a, name))
    if a.gross == 0:
        sys.exit("--gross must be more than 0. Leave it out to look at the contractor alone.")
    if a.months < 1:
        sys.exit("--months must be at least 1.")
    cur = a.currency

    have_emp = a.gross is not None
    if have_emp and a.employer_rate is None:
        sys.exit("--employer-rate is required with --gross. Look up the current rate for the country; this script has none built in.")
    con_month = None
    if a.contractor_monthly is not None:
        con_month = a.contractor_monthly
    elif a.contractor_day_rate is not None or a.contractor_days is not None:
        if a.contractor_day_rate is None or a.contractor_days is None:
            sys.exit("Give both --contractor-day-rate and --contractor-days, or use --contractor-monthly.")
        con_month = a.contractor_day_rate * a.contractor_days
    if not have_emp and con_month is None:
        sys.exit("Nothing to calculate. Give --gross and --employer-rate, or contractor figures, or both. See --help.")

    print(f"# Cost over {a.months} months")
    print()
    print("| | Per month | Over the period |")
    print("|---|---|---|")
    emp_month = None
    if have_emp:
        pay = a.gross * (1 + a.extra_pay_rate / 100)
        contrib = pay * a.employer_rate / 100
        emp_month = pay + contrib + a.monthly_extras
        emp_total = emp_month * a.months + a.one_off
        print(f"| Employee: gross pay | {money(a.gross, cur)} | {money(a.gross * a.months, cur)} |")
        if a.extra_pay_rate:
            extra = a.gross * a.extra_pay_rate / 100
            print(f"| Employee: extra pay at {a.extra_pay_rate:g}% | {money(extra, cur)} | {money(extra * a.months, cur)} |")
        print(f"| Employee: employer's share at {a.employer_rate:g}% | {money(contrib, cur)} | {money(contrib * a.months, cur)} |")
        print(f"| Employee: other monthly costs | {money(a.monthly_extras, cur)} | {money(a.monthly_extras * a.months, cur)} |")
        print(f"| Employee: one-off costs | | {money(a.one_off, cur)} |")
        print(f"| **Employee: full cost** | **{money(emp_month, cur)}** | **{money(emp_total, cur)}** |")
    if con_month is not None:
        con_total = con_month * a.months
        print(f"| **Contractor: invoices, net of VAT** | **{money(con_month, cur)}** | **{money(con_total, cur)}** |")
    print()

    if have_emp:
        print(f"The full monthly cost is {emp_month / a.gross * 100 - 100:.0f}% above gross pay with the figures given.")
    if have_emp and con_month is not None:
        diff = emp_total - con_total
        if abs(diff) < 1:
            print("The two cost the same over the period.")
        elif diff > 0:
            print(f"The contractor costs {money(diff, cur)} less over the period.")
        else:
            print(f"The employee costs {money(-diff, cur)} less over the period.")
        print("Cost does not decide the contract type. How the work is done does: see references/contractor-or-employee.md.")
    print()

    if a.cash is not None and a.burn is not None:
        print("## Runway")
        print()

        def runway(burn):
            if burn <= 0:
                return None
            return a.cash / burn

        now = runway(a.burn)
        print(f"- Today: {'not burning cash' if now is None else f'{now:.1f} months'} (cash {money(a.cash, cur)}, net burn {money(a.burn, cur)} a month).")
        for label, month, one in (("employee", emp_month, a.one_off if have_emp else 0.0), ("contractor", con_month, 0.0)):
            if month is None:
                continue
            new_burn = a.burn + month
            if new_burn <= 0:
                print(f"- With the {label}: still not burning cash.")
                continue
            r = (a.cash - one) / new_burn
            print(f"- With the {label}: {r:.1f} months (net burn {money(new_burn, cur)} a month).")
            if r < 12:
                print(f"  Under 12 months. Say what revenue or funding has to arrive, and by when, for this hire to be safe.")
        print("- This assumes income stays as it is and the hire brings in nothing. Change that only with evidence.")
    elif (a.cash is None) != (a.burn is None):
        print("Give both --cash and --burn to see the runway.")
    print()
    print("Not included: your own hours for onboarding, sick-pay exposure, severance and notice if it does not work out, VAT you cannot recover.")
    print("Every rate above was supplied by you. Write the official page and the day you read it next to it in cost-comparison.md.")
    print("A draft for a payroll accountant to check before you promise or pay anything.")


if __name__ == "__main__":
    main()
