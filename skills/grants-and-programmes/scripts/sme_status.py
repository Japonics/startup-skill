#!/usr/bin/env python3
"""Works out the EU size class of a company for grant purposes: micro, small, medium or large.

Follows the Annex to Commission Recommendation 2003/361/EC: thresholds in Art. 2, partner and
linked enterprises in Art. 3, aggregation in Art. 6. Standard library only, no network access,
nothing is written to disk. The thresholds are legal constants: confirm them at the address the
script prints before a declaration is signed.

    sme_status.py --staff 6 --turnover 300000 --balance 250000
    sme_status.py --staff 6 --turnover 300000 --balance 250000 --linked 400,90000000,60000000
    sme_status.py --staff 12 --turnover 1.2e6 --balance 9e5 --partner 30,80,12000000,9000000

--staff     annual work units (full-time equivalents, owner-managers included) of the company
--turnover  annual turnover in euro, last closed accounts (or a good-faith estimate for a new company)
--balance   balance sheet total in euro
--linked    STAFF,TURNOVER,BALANCE of an enterprise that controls this one or is controlled by it
            (majority of votes, right to appoint the board, dominant influence). Counted in full.
            Repeat the option for each linked enterprise.
--partner   PERCENT,STAFF,TURNOVER,BALANCE of an enterprise holding 25% to 50% of capital or votes
            (or held by this company at that level). Counted at PERCENT, the higher of the capital
            share and the voting share. Repeat for each partner.

The result is a first screen, not a declaration. Art. 3(2) lets some investors hold 25% to 50%
without becoming partners (venture capital companies, business angels below EUR 1.25m in total,
universities, institutional investors, small local authorities): leave those out of --partner,
and write down why. A company in which public bodies hold 25% or more is not an SME (Art. 3(4)).
"""
import argparse
import sys

SOURCE = "https://eur-lex.europa.eu/eli/reco/2003/361/oj/eng"


def numbers(value, count, option):
    parts = [part.strip() for part in value.split(",")]
    if len(parts) != count:
        sys.exit(f"error: {option} needs {count} comma-separated numbers, got '{value}'")
    try:
        return [float(part) for part in parts]
    except ValueError:
        sys.exit(f"error: {option} has a value that is not a number: '{value}'")


def size_class(staff, turnover, balance):
    if staff < 10 and (turnover <= 2e6 or balance <= 2e6):
        return "micro"
    if staff < 50 and (turnover <= 10e6 or balance <= 10e6):
        return "small"
    if staff < 250 and (turnover <= 50e6 or balance <= 43e6):
        return "medium"
    return "large"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--staff", type=float, required=True)
    parser.add_argument("--turnover", type=float, required=True)
    parser.add_argument("--balance", type=float, required=True)
    parser.add_argument("--linked", action="append", default=[])
    parser.add_argument("--partner", action="append", default=[])
    options = parser.parse_args()
    if min(options.staff, options.turnover, options.balance) < 0:
        sys.exit("error: staff, turnover and balance cannot be negative")

    staff, turnover, balance = options.staff, options.turnover, options.balance
    rows = [("the company itself", 100.0, staff, turnover, balance)]
    for item in options.linked:
        s, t, b = numbers(item, 3, "--linked")
        rows.append(("linked enterprise", 100.0, s, t, b))
        staff, turnover, balance = staff + s, turnover + t, balance + b
    for item in options.partner:
        percent, s, t, b = numbers(item, 4, "--partner")
        if not 25 <= percent <= 50:
            sys.exit(f"error: a partner holds 25 to 50 percent, got {percent:g}. Above 50 it is linked; "
                     "below 25 it is not counted.")
        share = percent / 100
        rows.append(("partner enterprise", percent, s * share, t * share, b * share))
        staff, turnover, balance = staff + s * share, turnover + t * share, balance + b * share

    alone = size_class(options.staff, options.turnover, options.balance)
    together = size_class(staff, turnover, balance)
    print("| Counted | Share | Staff (AWU) | Turnover EUR | Balance sheet EUR |")
    print("|---|---|---|---|---|")
    for label, percent, s, t, b in rows:
        print(f"| {label} | {percent:g}% | {s:,.1f} | {t:,.0f} | {b:,.0f} |")
    print(f"| **total for the size test** | | **{staff:,.1f}** | **{turnover:,.0f}** | **{balance:,.0f}** |")
    print()
    print(f"Size class on the company's own figures: {alone}")
    print(f"Size class with partner and linked enterprises: {together}")
    print("SME for grant purposes: " + ("yes" if together != "large" else "NO, most SME programmes are closed to this company"))
    if alone != together:
        print("The ownership structure changes the result. Check it before every application and before every investment round.")
    print()
    print("Thresholds (Annex, Art. 2), staff and then turnover or balance sheet in million euro:")
    print("micro under 10 and 2 or 2; small under 50 and 10 or 10; medium under 250 and 50 or 43.")
    print(f"Source: Commission Recommendation 2003/361/EC, {SOURCE}")
    print("Confirm them there. For block-exempted aid the same definition is in Annex I of the GBER.")
    print()
    print("Check before relying on this (Recommendation 2003/361/EC, Annex):")
    print("- Art. 4(2): a size class changes only after the thresholds are crossed in two consecutive accounting periods;")
    print("  a change of ownership (a takeover by a large company) counts at once.")
    print("- Art. 3(2): venture capital, angels under EUR 1.25m in total, universities and institutional investors")
    print("  holding 25% to 50% do not make a partner, as long as they are not linked to the company.")
    print("- Art. 3(3): enterprises linked through a person or group of persons acting jointly count as linked when")
    print("  they work in the same or adjacent markets. A founder's other company can fall under this.")
    print("- Art. 3(4): 25% or more held by public bodies means the company is not an SME.")
    print("- The declaration is signed by the company and has legal consequences. An accountant checks it first;")
    print("  in doubt, ask the funder in writing.")


if __name__ == "__main__":
    main()
