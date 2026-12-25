#!/usr/bin/env python3
"""Delaware franchise tax for a stock corporation, by both official methods.

Follows the Delaware Division of Corporations' published calculation
(https://corp.delaware.gov/frtaxcalc/): the authorised shares method and the assumed
par value capital method. A corporation pays the lower result, plus the annual report
fee. Due by 1 March for the previous calendar year.

The amounts are set by the state and change. Read them on that page and on
https://corp.delaware.gov/paytaxes/ and pass them with the rate options. Any option
you leave out falls back to a historical rate (December 2026, not current), and the
output says which ones did.

Standard library only, no network access, nothing is written.

Examples:
  delaware_franchise_tax.py --authorized 10000000 --issued 8000000 --assets 500000
  delaware_franchise_tax.py --authorized 10000000                  # shares method only
  delaware_franchise_tax.py --authorized 1250000 --issued 485000 --assets 1000000 \\
      --par 1.0 --class2 250000:5.0                                # the state's own example

Limits: one or two classes of stock, no proration for a mid-year change of capital,
no large corporate filer rules. An estimate to check a bill against, not tax advice:
a US accountant confirms it before anything is filed or paid.
"""
import argparse
import math

# option name: (historical value, December 2026, help)
RATES = {
    "step1": (175.0, "shares method: tax up to 5,000 shares, also its minimum"),
    "step2": (250.0, "shares method: tax for 5,001 to 10,000 shares"),
    "per_10k": (85.0, "shares method: addition per further 10,000 shares or part"),
    "per_million": (400.0, "assumed par method: tax per million of capital or part"),
    "apv_min": (400.0, "assumed par method: minimum tax"),
    "max_tax": (200000.0, "maximum tax under either method"),
    "report_fee": (50.0, "annual report fee"),
}


def shares_method(authorized, r):
    if authorized <= 5000:
        tax = r["step1"]
    elif authorized <= 10000:
        tax = r["step2"]
    else:
        tax = r["step2"] + r["per_10k"] * math.ceil((authorized - 10000) / 10000)
    return min(tax, r["max_tax"])


def apv_method(classes, issued, assets, r):
    """classes: list of (authorized shares, par value)."""
    assumed_par = round(assets / issued, 6)
    capital = sum(n * (assumed_par if par < assumed_par else par) for n, par in classes)
    if capital > 1_000_000:
        tax = math.ceil(capital / 1_000_000) * r["per_million"]
    else:
        tax = capital / 1_000_000 * r["per_million"]
    return max(r["apv_min"], min(tax, r["max_tax"])), assumed_par, capital


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--authorized", type=int, required=True, help="total authorised shares, all classes")
    p.add_argument("--issued", type=int, help="total issued shares, including treasury shares")
    p.add_argument("--assets", type=float, help="total gross assets in USD (Form 1120, Schedule L)")
    p.add_argument("--par", type=float, default=0.00001, help="par value of the main class in USD (default 0.00001)")
    p.add_argument("--class2", help="a second class as SHARES:PAR, counted inside --authorized")
    g = p.add_argument_group("rates in USD, read today at corp.delaware.gov")
    for name, (_, text) in RATES.items():
        g.add_argument("--" + name.replace("_", "-"), type=float, help=text)
    a = p.parse_args()
    if a.authorized <= 0:
        p.error("--authorized must be positive")
    rates, old = {}, []
    for name, (value, _) in RATES.items():
        given = getattr(a, name)
        if given is None:
            old.append("--" + name.replace("_", "-"))
        elif given < 0:
            p.error("rates must not be negative")
        rates[name] = value if given is None else given
    if old:
        print(f"HISTORICAL RATES, December 2026, not current, used for: {', '.join(old)}. "
              "Read today's at corp.delaware.gov/frtaxcalc/ and pass them.")

    by_shares = shares_method(a.authorized, rates)
    print(f"Authorised shares method: USD {by_shares:,.2f}")
    best = by_shares
    if a.issued is not None and a.assets is not None:
        if a.issued <= 0 or a.assets < 0:
            p.error("--issued must be positive and --assets not negative")
        classes = [(a.authorized, a.par)]
        if a.class2:
            try:
                n, par = a.class2.split(":")
                n, par = int(n), float(par)
            except ValueError:
                p.error("--class2 must look like 250000:5.0")
            if n >= a.authorized:
                p.error("--class2 shares must be fewer than --authorized")
            classes = [(a.authorized - n, a.par), (n, par)]
        by_apv, assumed_par, capital = apv_method(classes, a.issued, a.assets, rates)
        print(f"Assumed par value capital method: USD {by_apv:,.2f} "
              f"(assumed par {assumed_par:.6f}, assumed par value capital USD {capital:,.0f})")
        best = min(by_shares, by_apv)
    else:
        print("Assumed par value capital method: not computed (needs --issued and --assets). "
              "For a company with no-par stock only the shares method applies.")
    print(f"Lower of the two: USD {best:,.2f}")
    print(f"Plus annual report fee: USD {rates['report_fee']:,.2f}. "
          f"Total due by 1 March: USD {best + rates['report_fee']:,.2f}")
    print("Late filing adds a fixed penalty and monthly interest (corp.delaware.gov/paytaxes/).")
    print("An estimate, not tax advice. A US accountant confirms it before you file or pay.")


if __name__ == "__main__":
    main()
