#!/usr/bin/env python3
"""Delaware franchise tax for a stock corporation, by both official methods.

Follows the Delaware Division of Corporations' published calculation
(https://corp.delaware.gov/frtaxcalc/): the authorised shares method and the assumed
par value capital method. A corporation pays the lower result, plus the annual report
fee. Due by 1 March for the previous calendar year.

The amounts are set by the state and change. Read them on that page and on
https://corp.delaware.gov/paytaxes/ and pass them with the rate options. The script has
none of its own: when one is missing it prints the share counts and the capital the
method needs, marks the result "unchecked" and names the missing options.

Standard library only, no network access, nothing is written.

Examples:
  delaware_franchise_tax.py --authorized 10000000 --issued 8000000 --assets 500000      # what to read
  delaware_franchise_tax.py --authorized 10000000 --step2 R2 --per-10k R3 --max-tax R6   # shares method only
  delaware_franchise_tax.py --authorized 1250000 --issued 485000 --assets 1000000 \\
      --par 1.0 --class2 250000:5.0                                # the shares of the state's own example

Numbers may have a decimal comma: 4200,50 and 4200.50 are the same. 1,500 is refused, because it can mean two numbers.

Limits: one or two classes of stock, no proration for a mid-year change of capital,
no large corporate filer rules. An estimate to check a bill against, not tax advice:
a US accountant confirms it before anything is filed or paid.
"""
import argparse
import math
import re

RATES = {
    "step1": "shares method: tax up to 5,000 shares, also its minimum",
    "step2": "shares method: tax for 5,001 to 10,000 shares",
    "per_10k": "shares method: addition per further 10,000 shares or part",
    "per_million": "assumed par method: tax per million of capital or part",
    "apv_min": "assumed par method: minimum tax",
    "max_tax": "maximum tax under either method",
    "report_fee": "annual report fee",
}
PAGE = "corp.delaware.gov/frtaxcalc/"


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


def missing(rates, names):
    return ["--" + n.replace("_", "-") for n in names if rates[n] is None]


def shares_method(authorized, r):
    """(tax or None, names of missing rates)"""
    step = "step1" if authorized <= 5000 else "step2"
    names = [step, "max_tax"] + (["per_10k"] if authorized > 10000 else [])
    gap = missing(r, names)
    if gap:
        return None, gap
    tax = r[step] + (r["per_10k"] * math.ceil((authorized - 10000) / 10000) if authorized > 10000 else 0)
    return min(tax, r["max_tax"]), []


def assumed_capital(classes, issued, assets):
    """classes: list of (authorised shares, par value)."""
    assumed_par = round(assets / issued, 6)
    return assumed_par, sum(n * (assumed_par if par < assumed_par else par) for n, par in classes)


def apv_method(capital, r):
    gap = missing(r, ["per_million", "apv_min", "max_tax"])
    if gap:
        return None, gap
    millions = capital / 1_000_000
    tax = (math.ceil(millions) if millions > 1 else millions) * r["per_million"]
    return max(r["apv_min"], min(tax, r["max_tax"])), []


def show(name, tax, gap):
    if tax is None:
        print(f"{name}: unchecked. Read at {PAGE} and pass: {', '.join(gap)}")
    else:
        print(f"{name}: USD {tax:,.2f}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--authorized", type=int, required=True, help="total authorised shares, all classes")
    p.add_argument("--issued", type=int, help="total issued shares, including treasury shares")
    p.add_argument("--assets", type=number, help="total gross assets in USD (Form 1120, Schedule L)")
    p.add_argument("--par", type=number, default=0.00001, help="par value of the main class in USD (default 0.00001)")
    p.add_argument("--class2", help="a second class as SHARES:PAR, counted inside --authorized")
    g = p.add_argument_group("rates in USD, read today at corp.delaware.gov")
    for name, text in RATES.items():
        g.add_argument("--" + name.replace("_", "-"), type=number, metavar="USD", help=text)
    a = p.parse_args()
    if a.authorized <= 0:
        p.error("--authorized must be positive")
    if a.issued is not None and a.issued <= 0:
        p.error("--issued must be positive")
    rates = {name: getattr(a, name) for name in RATES}

    by_shares, gap = shares_method(a.authorized, rates)
    if a.authorized > 10000:
        print(f"Authorised shares: {a.authorized:,}, of which {math.ceil((a.authorized - 10000) / 10000):,} further blocks of 10,000 above the first 10,000")
    show("Authorised shares method", by_shares, gap)
    results = [by_shares]
    if a.issued is not None and a.assets is not None:
        classes = [(a.authorized, a.par)]
        if a.class2:
            try:
                n, par = a.class2.split(":")
                n, par = int(n), number(par)
            except (ValueError, argparse.ArgumentTypeError):
                p.error("--class2 must look like 250000:5.0")
            if not 0 < n < a.authorized:
                p.error("--class2 shares must be positive and fewer than --authorized")
            classes = [(a.authorized - n, a.par), (n, par)]
        assumed_par, capital = assumed_capital(classes, a.issued, a.assets)
        print(f"Assumed par {assumed_par:.6f}, assumed par value capital USD {capital:,.0f}")
        by_apv, gap = apv_method(capital, rates)
        show("Assumed par value capital method", by_apv, gap)
        results.append(by_apv)
        if None in results:
            print("Lower of the two: unchecked until both methods have their rates")
        else:
            best = min(results)
            print(f"Lower of the two: USD {best:,.2f}")
            if rates["report_fee"] is None:
                print("Plus the annual report fee: unchecked, --report-fee")
            else:
                print(f"Plus annual report fee: USD {rates['report_fee']:,.2f}. Total due by 1 March: USD {best + rates['report_fee']:,.2f}")
    else:
        print("Assumed par value capital method: not computed (needs --issued and --assets). "
              "For a company with no-par stock only the shares method applies.")
    print(f"Rates were given by you: write next to the result the day you read {PAGE}")
    print("Late filing adds a penalty and monthly interest (corp.delaware.gov/paytaxes/).")
    print("An estimate, not tax advice. A US accountant confirms it before you file or pay.")


if __name__ == "__main__":
    main()
