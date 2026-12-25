#!/usr/bin/env python3
"""Running total against the EU's EUR 10,000 cross-border consumer threshold.

For a seller established in one EU Member State. Reads a CSV of sales and reports:
  - cross-border sales of digital services and shipped goods to EU consumers, for the
    chosen year and the year before, against the EUR 10,000 threshold (VAT Directive
    2006/112/EC, Art. 59c) and the date the threshold was crossed;
  - totals per customer country, as an OSS return would need them;
  - sales to businesses in other EU countries (reverse charge) and outside the EU;
  - total EU turnover against the EUR 100,000 limit of the cross-border small-business scheme.

CSV columns (header required, extra columns are ignored and never read):
  date            YYYY-MM-DD
  customer_country two-letter code, e.g. DE, FR, PL (EL or GR for Greece; XI = Northern Ireland is not handled)
  customer_type   b2b or b2c
  kind            digital | goods | service   (service = performed by a person)
  net_eur         amount without VAT, in euro (a dot or a comma as decimal sign)

Do not put customer names, emails or addresses in the file. Standard library only, no network
access, prints to stdout unless --out is given.

Example:
  oss_threshold.py sales.csv --home PL --year 2027

The two limits are amounts written into the VAT Directive (Art. 59c(1)(c) and Art. 284(2)(a)),
read on EUR-Lex on 2026-12-25. Confirm them in the current consolidated text before you rely on
the report; if they have changed, pass the new ones with --threshold and --scheme-limit. A country
outside the euro writes its own currency amount into national law. Orientation, not tax advice:
classification of what you sell and the treatment of each sale are for an accountant.
"""
import argparse
import csv
import datetime as dt
import sys
from collections import defaultdict

EU = {"AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "EL", "HU", "IE", "IT", "LV",
      "LT", "LU", "MT", "NL", "PL", "PT", "RO", "SK", "SI", "ES", "SE"}
THRESHOLD = 10000.0   # VAT Directive 2006/112/EC, Art. 59c(1)(c)
SME_UNION = 100000.0  # VAT Directive 2006/112/EC, Art. 284(2)(a)
REQUIRED = ["date", "customer_country", "customer_type", "kind", "net_eur"]


def norm_country(c):
    c = c.strip().upper()
    return "EL" if c == "GR" else c


def read(path):
    rows, errors = [], []
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        missing = [c for c in REQUIRED if c not in (reader.fieldnames or [])]
        if missing:
            sys.exit(f"missing column(s): {', '.join(missing)}. Required: {', '.join(REQUIRED)}")
        for n, r in enumerate(reader, start=2):
            try:
                d = dt.date.fromisoformat(r["date"].strip())
                amount = float(r["net_eur"].strip().replace(" ", "").replace(",", "."))
                ctype, kind = r["customer_type"].strip().lower(), r["kind"].strip().lower()
                country = norm_country(r["customer_country"])
                if ctype not in ("b2b", "b2c") or kind not in ("digital", "goods", "service") or len(country) != 2:
                    raise ValueError("unknown customer_type, kind or country")
                rows.append((d, country, ctype, kind, amount))
            except (ValueError, AttributeError) as e:
                errors.append(f"line {n}: {e}")
    return sorted(rows), errors


def eur(x):
    return f"EUR {x:,.2f}"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("csv", help="sales file")
    p.add_argument("--home", required=True, help="seller's country code, e.g. PL")
    p.add_argument("--year", type=int, default=dt.date.today().year, help="calendar year to report (default: this year)")
    p.add_argument("--threshold", type=float, default=THRESHOLD, help="cross-border consumer threshold in euro, Art. 59c (default: %(default)s)")
    p.add_argument("--scheme-limit", type=float, default=SME_UNION, help="EU turnover limit of the small-business scheme in euro, Art. 284(2) (default: %(default)s)")
    p.add_argument("--out", help="write the report to this file")
    a = p.parse_args()
    home = norm_country(a.home)
    if home not in EU:
        sys.exit(f"--home {home} is not an EU Member State. This script is for a seller established in the EU; "
                 "a seller outside the EU has no EUR 10,000 threshold.")
    rows, errors = read(a.csv)
    limit, scheme = a.threshold, a.scheme_limit
    if limit <= 0 or scheme <= 0:
        sys.exit("--threshold and --scheme-limit must be above zero")

    def cross_b2c(r):
        return r[2] == "b2c" and r[3] in ("digital", "goods") and r[1] in EU and r[1] != home

    out = [f"# Cross-border consumer sales against the {eur(limit)} threshold ({home}, {a.year})", ""]
    out.append("Orientation, not tax advice. An accountant confirms the classification and the treatment before you invoice or file.")
    out.append(f"Limits used: {eur(limit)} (VAT Directive, Art. 59c) and {eur(scheme)} (Art. 284(2)). Confirm both in the current consolidated text on EUR-Lex.")
    out.append("")

    totals = {}
    crossed = {}
    for year in (a.year - 1, a.year):
        run = 0.0
        for r in rows:
            if r[0].year == year and cross_b2c(r):
                run += r[4]
                if run > limit and year not in crossed:
                    crossed[year] = r[0]
        totals[year] = run

    out += ["## Threshold", "", "| Year | Cross-border B2C digital services and shipped goods, net | Threshold | Crossed on |", "|---|---|---|---|"]
    for year in (a.year - 1, a.year):
        out.append(f"| {year} | {eur(totals[year])} | {eur(limit)} | {crossed.get(year, 'not crossed')} |")
    out.append("")
    if a.year - 1 in crossed:
        out.append(f"Result: the threshold was exceeded in {a.year - 1}, so in {a.year} these sales are taxed in the customer's country from the first sale.")
    elif a.year in crossed:
        out.append(f"Result: the threshold was crossed on {crossed[a.year]}. The sale that crossed it and every later one is taxed in the customer's country. Register for OSS if not yet done and tell the accountant today.")
    else:
        left = limit - totals[a.year]
        out.append(f"Result: under the threshold in both years. {eur(left)} left in {a.year}. Domestic VAT may still be applied to these sales, if the seller is established in one Member State only.")
        if left < 0.2 * limit:
            out.append("Less than a fifth of the threshold is left: prepare OSS registration now.")
    if not any(r[0].year == a.year - 1 for r in rows):
        out.append(f"Note: the file has no sales dated {a.year - 1}. If there were any, add them: the previous year counts.")
    out.append("")

    per_country = defaultdict(float)
    b2b_eu = defaultdict(float)
    outside = {"b2b": 0.0, "b2c": 0.0}
    home_total = human_cross = eu_total = 0.0
    for d, country, ctype, kind, amount in rows:
        if d.year != a.year:
            continue
        if country in EU:
            eu_total += amount
        if country == home:
            home_total += amount
        elif country in EU and ctype == "b2c" and kind in ("digital", "goods"):
            per_country[country] += amount
        elif country in EU and ctype == "b2c":
            human_cross += amount
        elif country in EU:
            b2b_eu[country] += amount
        else:
            outside[ctype] += amount

    out += [f"## {a.year} by route", ""]
    out.append(f"- Domestic sales ({home}): {eur(home_total)}")
    out.append(f"- Consumers in other EU countries, digital services and shipped goods: {eur(sum(per_country.values()))}")
    for c in sorted(per_country):
        out.append(f"  - {c}: {eur(per_country[c])}")
    out.append(f"- Consumers in other EU countries, services performed by a person (usually taxed in {home}; confirm the type of service): {eur(human_cross)}")
    out.append(f"- Businesses in other EU countries (reverse charge, EU sales list): {eur(sum(b2b_eu.values()))}")
    for c in sorted(b2b_eu):
        out.append(f"  - {c}: {eur(b2b_eu[c])}")
    out.append(f"- Outside the EU: businesses {eur(outside['b2b'])}, consumers {eur(outside['b2c'])} (check the rules of the customer's country)")
    out += ["", "## EU small-business scheme", ""]
    state = "over" if eu_total > scheme else "within"
    out.append(f"Total turnover in the EU in {a.year}: {eur(eu_total)}, {state} the {eur(scheme)} limit of the cross-border scheme. "
               "Each country's own limit applies as well.")
    if errors:
        out += ["", "## Lines skipped", ""] + [f"- {e}" for e in errors[:50]]
        if len(errors) > 50:
            out.append(f"- and {len(errors) - 50} more")
    text = "\n".join(out) + "\n"
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"wrote {a.out}", file=sys.stderr)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
