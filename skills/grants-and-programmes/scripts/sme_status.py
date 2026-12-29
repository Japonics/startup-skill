#!/usr/bin/env python3
"""Works out the EU size class of a company for grant purposes: micro, small, medium or large.

Follows the Annex to Commission Recommendation 2003/361/EC: ceilings in Art. 2, partner and linked
enterprises in Art. 3, aggregation in Art. 6. Standard library only, no network access, nothing is
written to disk. The ceilings are not built in: open Art. 2 at the address the script prints and pass
them. Without them the script adds up the figures and leaves the class unchecked.

    sme_status.py --staff 6 --turnover 300000 --balance 250000 \\
        --micro <staff,turnover,balance> --small <...> --medium <...>
    sme_status.py --staff 6 --turnover 300000 --balance 250000 --linked 400,90000000,60000000
    sme_status.py --staff 12 --turnover 1200000 --balance 900000 --partner 30,80,12000000,9000000 \\
        --partner-linked 1,500,70000000,40000000

--staff     annual work units (full-time equivalents, owner-managers included) of the company
--turnover  annual turnover in euro, last closed accounts (or a good-faith estimate for a new company)
--balance   balance sheet total in euro
--micro, --small, --medium
            STAFF,TURNOVER,BALANCE ceilings of the class, read in Art. 2 today. Staff must be below the
            first number; turnover or balance sheet may reach the second or the third.
--linked    STAFF,TURNOVER,BALANCE of an enterprise that controls this one or is controlled by it
            (majority of votes, right to appoint the board, dominant influence), directly or through
            another. Counted in full. Repeat the option for each one.
--partner   PERCENT,STAFF,TURNOVER,BALANCE of an enterprise holding 25% to 50% of capital or votes
            (or held by this company, or by a linked enterprise, at that level). Counted at PERCENT,
            the higher of the capital share and the voting share. Repeat for each partner.
--partner-linked
            N,STAFF,TURNOVER,BALANCE of an enterprise linked to partner number N (first --partner is 1).
            Art. 6(3): it is added in full to that partner before the percentage is applied. Leave it
            out if the partner's consolidated accounts already contain it. Repeat for each one.
--public-25 public bodies control 25% or more of capital or votes, directly or indirectly, jointly or
            alone (Art. 3(4)): not an SME, unless every one of them is on the list in Art. 3(2)

A field with a decimal comma needs semicolons between the fields: --partner "33,4;80;12000000;9000000".
Exit code 0 when a result was printed, 2 when an input cannot be used.

The result is a first screen, not a declaration. Art. 3(2) lets some investors hold 25% to 50% without
becoming partners (venture capital companies, business angels below an investment ceiling, universities,
institutional investors, small local authorities): leave those out of --partner, and write down why.
"""
import argparse
import re
import sys

SOURCE = "https://eur-lex.europa.eu/eli/reco/2003/361/oj/eng"
CLASSES = ("micro", "small", "medium")


def fail(message):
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


def number(value):
    try:
        result = parse_number(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError(str(error))
    if result < 0:
        raise argparse.ArgumentTypeError("cannot be negative")
    return result


def numbers(value, count, option):
    parts = [part.strip() for part in value.split(";" if ";" in value else ",")]
    if len(parts) != count:
        fail(f"{option} needs {count} numbers, got {len(parts)} in '{value}'. Write amounts without thousands "
             "separators; with a decimal comma put semicolons between the fields")
    try:
        result = [parse_number(part) for part in parts]
    except ValueError as error:
        fail(f"{option}: {error}")
    if min(result) < 0:
        fail(f"{option} cannot hold a negative number: '{value}'")
    return result


def size_class(figures, ceilings):
    """The first class whose ceilings hold the figures; None when a class that was not given could decide."""
    staff, turnover, balance = figures
    unknown = False
    for name in CLASSES:
        if ceilings[name] is None:
            unknown = True
            continue
        top_staff, top_turnover, top_balance = ceilings[name]
        if staff < top_staff and (turnover <= top_turnover or balance <= top_balance):
            return f"{name} or smaller" if unknown else name
    return None if ceilings["medium"] is None else "large"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--staff", type=number, required=True)
    parser.add_argument("--turnover", type=number, required=True)
    parser.add_argument("--balance", type=number, required=True)
    for name in CLASSES:
        parser.add_argument(f"--{name}")
    parser.add_argument("--linked", action="append", default=[])
    parser.add_argument("--partner", action="append", default=[])
    parser.add_argument("--partner-linked", action="append", default=[])
    parser.add_argument("--public-25", action="store_true")
    options = parser.parse_args()

    ceilings = {name: numbers(getattr(options, name), 3, f"--{name}") if getattr(options, name) else None
                for name in CLASSES}
    given = [ceilings[name] for name in CLASSES if ceilings[name]]
    if any(low >= high for one, two in zip(given, given[1:]) for low, high in zip(one, two)):
        fail("the ceilings must rise from micro to small to medium: check them against Art. 2")

    own = [options.staff, options.turnover, options.balance]
    rows = [("the company itself", 100.0, own)]
    for item in options.linked:
        rows.append(("linked enterprise", 100.0, numbers(item, 3, "--linked")))
    partners = []
    for item in options.partner:
        percent, *figures = numbers(item, 4, "--partner")
        if not 25 <= percent <= 50:
            fail(f"a partner holds 25 to 50 percent, got {percent:g}. Above 50 it is linked; below 25 it is not counted")
        partners.append((percent, figures))
    behind = {}
    for item in options.partner_linked:
        index, *figures = numbers(item, 4, "--partner-linked")
        if index != int(index) or not 1 <= index <= len(partners):
            fail(f"--partner-linked starts with the number of a partner, 1 to {len(partners)}, got {index:g}"
                 if partners else "--partner-linked needs a --partner to belong to")
        behind.setdefault(int(index), []).append(figures)
    for index, (percent, figures) in enumerate(partners, 1):
        rows.append((f"partner {index}", percent, [value * percent / 100 for value in figures]))
        for extra in behind.get(index, []):
            rows.append((f"linked to partner {index}", percent, [value * percent / 100 for value in extra]))
    total = [sum(row[2][column] for row in rows) for column in range(3)]

    print("| Counted | Share | Staff (AWU) | Turnover EUR | Balance sheet EUR |")
    print("|---|---|---|---|---|")
    for label, percent, (s, t, b) in rows:
        print(f"| {label} | {percent:g}% | {s:,.1f} | {t:,.0f} | {b:,.0f} |")
    print(f"| **total for the size test** | | **{total[0]:,.1f}** | **{total[1]:,.0f}** | **{total[2]:,.0f}** |")
    print()
    alone, together = size_class(own, ceilings), size_class(total, ceilings)
    missing = [f"--{name}" for name in CLASSES if ceilings[name] is None]
    if missing:
        print(f"Ceilings not given: {', '.join(missing)}. Read them in Art. 2 of the Annex, {SOURCE}, and run again.")
    print(f"Size class on the company's own figures: {alone or 'unchecked'}")
    print(f"Size class with partner and linked enterprises: {together or 'unchecked'}")
    if options.public_25:
        print("SME for grant purposes: NO. Public bodies control 25% or more (Art. 3(4)), whatever the size. The exception:")
        print("the public investors listed in Art. 3(2), such as universities, public investment corporations or small local")
        print("authorities. If every public holder is one of them, run again without --public-25 and write down which.")
    elif together is None:
        print("SME for grant purposes: unchecked")
    else:
        print("SME for grant purposes: " + ("yes" if together != "large" else "NO, most SME programmes are closed to this company"))
    if alone != together:
        print("The ownership structure changes the result. Check it before every application and before every investment round.")
    if partners and not options.partner_linked:
        print("No company linked to a partner was given. Ask each partner for its group: a parent or subsidiary of the partner")
        print("is added in full before the percentage (Art. 6(3)), unless its consolidated accounts already contain it.")
    print()
    print("Check before relying on this (Recommendation 2003/361/EC, Annex):")
    print("- Art. 4(2): a size class changes only after the ceilings are crossed in two consecutive accounting periods.")
    print("  A change of ownership, such as a takeover by a large company, is a different question: ask the funder.")
    print("- Art. 3(2): venture capital, business angels up to the ceiling in the article, universities and institutional")
    print("  investors holding 25% to 50% do not make a partner, as long as they are not linked to the company.")
    print("- Art. 3(3): enterprises linked through a person or group of persons acting jointly count as linked when")
    print("  they work in the same or adjacent markets. A founder's other company can fall under this.")
    print("- For block-exempted aid the same definition is in Annex I of the General Block Exemption Regulation.")
    print("- The declaration is signed by the company and has legal consequences. An accountant checks it first;")
    print("  in doubt, ask the funder in writing.")


if __name__ == "__main__":
    main()
