#!/usr/bin/env python3
"""Running total of cross-border consumer sales against the EU thresholds.

For a seller established in one EU Member State. Reads a CSV of sales and reports:
  - cross-border sales of digital services and shipped goods to EU consumers, for the chosen
    year and the year before, against the threshold of VAT Directive 2006/112/EC, Art. 59c(1)(c),
    and the date the threshold was crossed;
  - the sales taxed in the customers' countries, per country and quarter, as an OSS return needs them:
    only those from the sale that crossed the threshold on, or all of them after a year that crossed it;
  - sales to businesses in other EU countries (reverse charge) and outside the EU;
  - turnover in the EU for the chosen year and the year before, against the limit of the
    cross-border small-business scheme (Art. 284(2)(a); both years count, Art. 288a(2)).

The amounts of both limits are in the directive and can be amended, so the script does not know
them. Read them in the current consolidated text on EUR-Lex and pass --threshold and
--scheme-limit. A country outside the euro writes its own currency amount into national law:
convert the sales and the limit in the way that law says. Without a limit the script still adds
everything up and marks the comparison "unchecked".

CSV columns (header required, extra columns are ignored and never read):
  date            YYYY-MM-DD
  customer_country two-letter code, e.g. DE, FR, PL (EL or GR for Greece; XI = Northern Ireland is not handled)
  customer_type   b2b or b2c
  kind            digital | goods | service   (service = performed by a person)
  net_eur         amount without VAT, in euro: 4200.50 or 4200,50. "1,500" is refused as unclear

Keep the rows of one day in the order of the sales: the sale that crosses the threshold matters.
Do not put customer names, emails or addresses in the file. Standard library only, no network
access, prints to stdout unless --out is given.

Example (the limits are invented, read the real ones):
  oss_threshold.py sales.csv --home PL --year 2031 --threshold 12345 --scheme-limit 123456

Orientation, not tax advice: the classification of what you sell and the treatment of each sale
are for an accountant.
"""
import argparse
import csv
import datetime as dt
import re
import sys
from collections import defaultdict

EU = {"AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "EL", "HU", "IE", "IT", "LV",
      "LT", "LU", "MT", "NL", "PL", "PT", "RO", "SK", "SI", "ES", "SE"}
REQUIRED = ["date", "customer_country", "customer_type", "kind", "net_eur"]
DIRECTIVE = "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32006L0112"


def norm_country(c):
    c = c.strip().upper()
    return "EL" if c == "GR" else c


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


def limit_arg(raw):
    try:
        value = parse_number(raw)
    except ValueError as e:
        raise argparse.ArgumentTypeError(str(e))
    if value <= 0:
        raise argparse.ArgumentTypeError("must be above zero")
    return value


def read(path):
    rows, errors = [], []
    try:
        f = open(path, newline="", encoding="utf-8-sig")
    except OSError as e:
        sys.exit(f"cannot read {path}: {e.strerror}")
    with f:
        head = f.readline()
        f.seek(0)
        reader = csv.DictReader(f, delimiter=";" if head.count(";") > head.count(",") else ",")
        missing = [c for c in REQUIRED if c not in (reader.fieldnames or [])]
        if missing:
            sys.exit(f"missing column(s): {', '.join(missing)}. Required: {', '.join(REQUIRED)}")
        for n, r in enumerate(reader, start=2):
            try:
                if r.get(None):
                    raise ValueError("too many columns: put an amount with a decimal comma in quotes, or separate columns with semicolons")
                d = dt.date.fromisoformat(r["date"].strip())
                amount = parse_number(r["net_eur"])
                ctype, kind = r["customer_type"].strip().lower(), r["kind"].strip().lower()
                country = norm_country(r["customer_country"])
                if ctype not in ("b2b", "b2c") or kind not in ("digital", "goods", "service") or not re.fullmatch("[A-Z]{2}", country):
                    raise ValueError("unknown customer_type, kind or country")
                rows.append((d, country, ctype, kind, amount))
            except (ValueError, AttributeError, TypeError) as e:
                errors.append(f"line {n}: {e}")
    return sorted(rows, key=lambda r: r[0]), errors


def eur(x):
    return f"EUR {x:,.2f}"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("csv", help="sales file")
    p.add_argument("--home", required=True, help="seller's country code, e.g. PL")
    p.add_argument("--year", type=int, default=dt.date.today().year, help="calendar year to report (default: this year)")
    p.add_argument("--threshold", type=limit_arg, help="cross-border consumer threshold in euro, read today in VAT Directive Art. 59c(1)(c)")
    p.add_argument("--scheme-limit", type=limit_arg, help="EU turnover limit of the small-business scheme in euro, read today in Art. 284(2)(a)")
    p.add_argument("--opted", action="store_true", help="the seller has chosen taxation in the customer's country below the threshold (Art. 59c(3))")
    p.add_argument("--out", help="write the report to this file")
    a = p.parse_args()
    home = norm_country(a.home)
    if home not in EU:
        sys.exit(f"--home {home} is not an EU Member State. This script is for a seller established in the EU; "
                 "a seller established outside the EU cannot use the threshold in Art. 59c.")
    rows, errors = read(a.csv)
    limit, scheme = a.threshold, a.scheme_limit
    years = (a.year - 1, a.year)

    def cross_b2c(r):
        return r[2] == "b2c" and r[3] in ("digital", "goods") and r[1] in EU and r[1] != home

    def in_union(r):
        """Is the place of supply in the EU, so that the sale counts as Union annual turnover (Art. 280a and 288)?"""
        if r[1] in EU or r[3] == "goods":  # goods exported from the EU are exempt supplies that count, Art. 288(1)(c)
            return True
        return r[2] == "b2c" and r[3] == "service"  # Art. 45: where the supplier is. Digital goes to the customer, Art. 58

    out = [f"# Cross-border consumer sales against the EU thresholds ({home}, {a.year})", ""]
    out.append("Orientation, not tax advice. An accountant confirms the classification and the treatment before you invoice or file.")
    out.append("")
    if limit:
        out.append(f"- Consumer threshold passed in: {eur(limit)} (VAT Directive, Art. 59c(1)(c)). Note the page and the day it was read.")
    else:
        out.append(f"- Consumer threshold: **unchecked**. Read the amount in Art. 59c(1)(c) of the VAT Directive ({DIRECTIVE}, current consolidated version) and run again with `--threshold`.")
    if scheme:
        out.append(f"- Small-business scheme limit passed in: {eur(scheme)} (Art. 284(2)(a)). Note the page and the day it was read.")
    else:
        out.append(f"- Small-business scheme limit: **unchecked**. Read the amount in Art. 284(2)(a) of the same directive and run again with `--scheme-limit`.")
    out.append("")

    totals, crossed, abroad = {}, {}, []
    for year in years:
        run = 0.0
        for r in rows:
            if r[0].year == year and cross_b2c(r):
                run += r[4]
                if limit and run > limit and year not in crossed:
                    crossed[year] = r[0]
                if year == a.year and (a.opted or years[0] in crossed or a.year in crossed):
                    abroad.append(r)
        totals[year] = run

    out += ["## Threshold", "", "| Year | Cross-border B2C digital services and shipped goods, net | Threshold | Crossed on |", "|---|---|---|---|"]
    for year in years:
        when = crossed.get(year, "not crossed") if limit else "unchecked"
        out.append(f"| {year} | {eur(totals[year])} | {eur(limit) if limit else 'unchecked'} | {when} |")
    out.append("")
    if a.opted:
        out.append(f"Result: the seller has chosen taxation in the customer's country, so all these sales of {a.year} are taxed there. The choice binds for two calendar years (Art. 59c(3)).")
    elif not limit:
        out.append("Result: unchecked. Compare both totals with the amount in Art. 59c(1)(c): below it in both years, domestic VAT may apply; above it, the customer's country's VAT.")
    elif years[0] in crossed:
        out.append(f"Result: the threshold was exceeded in {years[0]}, so in {a.year} these sales are taxed in the customer's country from the first sale.")
    elif a.year in crossed:
        out.append(f"Result: the threshold was crossed on {crossed[a.year]}. The sale that crossed it and every later one is taxed in the customer's country. Register for OSS if not yet done and tell the accountant today.")
    else:
        left = limit - totals[a.year]
        out.append(f"Result: under the threshold in both years. {eur(left)} left in {a.year}. Domestic VAT may still be applied to these sales, if the seller is established in one Member State only.")
        if left < 0.2 * limit:
            out.append("Less than a fifth of the threshold is left: prepare OSS registration now.")
    if not any(r[0].year == years[0] for r in rows):
        out.append(f"Note: the file has no sales dated {years[0]}. If there were any, add them: the previous year counts.")
    out.append("")

    if abroad:
        quarters = defaultdict(lambda: [0.0] * 4)
        for r in abroad:
            quarters[r[1]][(r[0].month - 1) // 3] += r[4]
        out += [f"## Taxed in the customer's country in {a.year}, net, for the OSS returns", "",
                "| Country | Q1 | Q2 | Q3 | Q4 | Year |", "|---|---|---|---|---|---|"]
        for c in sorted(quarters):
            out.append(f"| {c} | " + " | ".join(eur(q) for q in quarters[c]) + f" | {eur(sum(quarters[c]))} |")
        before = totals[a.year] - sum(r[4] for r in abroad)
        out += ["", f"Sales of {a.year} before the crossing, taxed in {home}: {eur(before)}. They do not belong in the OSS return.",
                "OSS covers them only from the date the registration takes effect: ask the accountant about sales between the crossing and that date.", ""]

    per_country, b2b_eu = defaultdict(float), defaultdict(float)
    outside = {"b2b": 0.0, "b2c": 0.0}
    home_total = human_cross = 0.0
    union = {y: sum(r[4] for r in rows if r[0].year == y and in_union(r)) for y in years}
    for d, country, ctype, kind, amount in rows:
        if d.year != a.year:
            continue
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
    out.append(f"- Consumers in other EU countries, digital services and shipped goods, whole year: {eur(sum(per_country.values()))}")
    for c in sorted(per_country):
        out.append(f"  - {c}: {eur(per_country[c])}")
    out.append(f"- Consumers in other EU countries, services performed by a person (usually taxed in {home}; confirm the type of service): {eur(human_cross)}")
    out.append(f"- Businesses in other EU countries (reverse charge, EU sales list): {eur(sum(b2b_eu.values()))}")
    for c in sorted(b2b_eu):
        out.append(f"  - {c}: {eur(b2b_eu[c])}")
    out.append(f"- Outside the EU: businesses {eur(outside['b2b'])}, consumers {eur(outside['b2c'])} (check the rules of the customer's country)")

    out += ["", "## EU small-business scheme", "", "| Year | Turnover in the EU, net | Limit | State |", "|---|---|---|---|"]
    for y in years:
        state = "unchecked" if not scheme else "over" if union[y] > scheme else "within"
        out.append(f"| {y} | {eur(union[y])} | {eur(scheme) if scheme else 'unchecked'} | {state} |")
    out.append("")
    if scheme:
        if union[years[0]] > scheme:
            out.append(f"Over the limit in {years[0]}: no exemption in other Member States in {a.year} (Art. 288a(2)).")
        elif union[a.year] > scheme:
            out.append(f"Over the limit in {a.year}: the exemption in other Member States ends at the sale that passed it (Art. 288a(2)), and the home tax office must be told within 15 working days (Art. 284b(3)).")
        else:
            out.append("Within the limit in both years. Each country's own limit applies as well (Art. 284(2)(b)).")
    out.append("Counted: every sale whose place of supply is in the EU, including goods shipped out of the EU and services performed by a person for consumers outside it. "
               "Not counted: digital services to customers outside the EU and services to businesses there. Some services to consumers outside the EU are taxed where the customer is (Art. 59), "
               "and property, events and transport have their own rules: ask the accountant to confirm the total.")
    if errors:
        out += ["", "## Lines skipped", "", "The totals above leave these lines out. Correct them and run again.", ""] + [f"- {e}" for e in errors[:50]]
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
