#!/usr/bin/env python3
"""Filing dates after a founder leaves: board change, share transfer, beneficial owner.

Holds the periods from references/country-filings.md for pl, de, fr, nl, ee and uk, prints the
provision or official page next to each, and turns them into calendar dates. It holds no duty
rates and no fees. Where the law
gives no number of days ("without delay", "immediately") it says so and gives no date. Polish
beneficial-owner days are counted without Saturdays, Sundays and public holidays, as the act says.

Standard library only. Reads nothing, sends nothing, writes only if you pass --out.
General information, not legal advice: confirm every period in the current text of the provision
printed, and have a company lawyer check the list before anything is signed or filed.

  exit_deadlines.py --country uk --board 2027-01-15
  exit_deadlines.py --country fr --board 2027-01-15 --shares 2027-02-01
  exit_deadlines.py --country pl --board 2027-01-15 --shares 2027-02-01 --owner 2027-02-01
  exit_deadlines.py --list

--board   the date the board member's or director's role ends
--shares  the date the share transfer takes effect
--owner   the date the beneficial owner changes (default: the --shares date)
"""
import argparse
import sys
from datetime import date, timedelta

# Periods written into law, each with its provision. No duty rates and no fees: those change.
# kind: board | shares | owner. days / months: the period; None for both means no fixed period.
# WORKING marks periods in which Saturdays and public holidays do not count.
WORKING = {("pl", "owner")}
RULES = {
    "pl": [
        ("board", "Report the board change to the court register (KRS)", 7, None,
         "KRS Act, Art. 22(1)"),
        ("shares", "Board enters the change in the share register and files the new list of shareholders", None, None,
         "Commercial Companies Code (KSH), Art. 188 § 1 and § 3"),
        ("shares", "Buyer declares and pays the tax on civil-law transactions (PCC)", 14, None,
         "PCC Act, Art. 10(1): from the day the tax arises. Rate: podatki.gov.pl"),
        ("owner", "Update the beneficial-owner register (CRBR)", 14, None,
         "Anti-money-laundering act, Art. 60(1a) and (2): Saturdays and public holidays do not count; from the entry in KRS if the change needs one to take effect, otherwise from the change"),
    ],
    "de": [
        ("board", "Application to the Handelsregister for the change of managing director", None, None,
         "GmbHG § 39: no number of days; file without delay, through a notary"),
        ("shares", "Updated list of shareholders to the Handelsregister (the notary files it where a notary took part)",
         None, None, "GmbHG § 40(1) and (2): without delay"),
        ("owner", "Report to the Transparenzregister", None, None,
         "GwG § 20(1): without undue delay"),
    ],
    "fr": [
        ("board", "Publish the legal notice of the change of dirigeant", None, 1,
         "Entreprendre Service Public, sheet F36173"),
        ("board", "File the change on the Guichet des formalités des entreprises", None, 1,
         "Entreprendre Service Public, sheet F36173"),
        ("shares", "Report the share sale to the tax office and pay registration duty", None, 1,
         "Entreprendre Service Public, sheet F37366: from the date of the deed or of the sale. Duty: impots.gouv.fr"),
        ("owner", "Amended declaration of beneficial owners on the Guichet", 30, None,
         "Entreprendre Service Public, sheet F36703"),
    ],
    "nl": [
        ("board", "Report the change of officials to the business register (KVK)", 7, None,
         "Handelsregisterwet 2007, Art. 20(2): at the latest one week after the event"),
        ("shares", "Board updates the shareholder register after the notarial deed", None, None,
         "Dutch Civil Code Art. 2:194 and 2:196; ask the notary what they file and whether a sole shareholder has to be registered"),
        ("owner", "Report the UBO change", 7, None, "Handelsregisterwet 2007, Art. 20(2); business.gov.nl, UBO register"),
    ],
    "ee": [
        ("board", "File the board change in the e-Business Register", None, None,
         "Commercial Register Act (äriregistri seadus) § 37(1): immediately"),
        ("shares", "Notary informs the commercial register of the transfer", 2, None,
         "Commercial Code § 149(4): the notary's duty; the share passes on entry"),
        ("owner", "Update beneficial-owner data in the e-Business Register", 30, None,
         "Money Laundering and Terrorist Financing Prevention Act (RahaPTS) § 77(5): from learning of the change"),
    ],
    "uk": [
        ("board", "Tell Companies House about the director's departure", 14, None,
         "GOV.UK, Make changes to your private limited company"),
        ("shares", "Buyer sends the stock transfer form to HMRC and pays Stamp Duty, if any is due", 30, None,
         "GOV.UK, Completing a stock transfer form: from signing. Rate and limit: gov.uk/tax-buy-shares"),
        ("owner", "Tell Companies House about the change of person with significant control", 14, None,
         "GOV.UK guidance on PSCs: within 14 days of the change being confirmed"),
    ],
}
NAMES = {"pl": "Poland", "de": "Germany", "fr": "France", "nl": "Netherlands", "ee": "Estonia",
         "uk": "United Kingdom"}
LABELS = {"board": "Board or director", "shares": "Shares", "owner": "Beneficial owner"}


def parse_date(text):
    try:
        return date.fromisoformat(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"'{text}': use a date like 2027-01-15")


def add_months(start, months):
    year = start.year + (start.month - 1 + months) // 12
    month = (start.month - 1 + months) % 12 + 1
    day = start.day
    while True:
        try:
            return date(year, month, day)
        except ValueError:
            day -= 1


def easter(year):
    """Easter Sunday, Gregorian calendar (the anonymous algorithm)."""
    a, b, c = year % 19, year // 100, year % 100
    d, e, f = b // 4, b % 4, (b + 8) // 25
    h = (19 * a + b - d - (b - f + 1) // 3 + 15) % 30
    k = (32 + 2 * e + 2 * (c // 4) - h - c % 4) % 7
    m = (a + 11 * h + 22 * k) // 451
    month, day = divmod(h + k - 7 * m + 114, 31)
    return date(year, month, day + 1)


def polish_holidays(year):
    """The act of 18 January 1951 on days free from work, Art. 1. Sundays are handled apart. Check it for changes."""
    fixed = [(1, 1), (1, 6), (5, 1), (5, 3), (8, 15), (11, 1), (11, 11), (12, 24), (12, 25), (12, 26)]
    return {date(year, m, d) for m, d in fixed} | {easter(year) + timedelta(days=n) for n in (1, 60)}


def add_working_days(start, days):
    day = start
    while days:
        day += timedelta(days=1)
        if day.weekday() < 5 and day not in polish_holidays(day.year):
            days -= 1
    return day


def period(days, months, working=False):
    if days is not None:
        return f"{days} days" + (" without Saturdays and public holidays" if working else "")
    if months is not None:
        return f"{months} month" + ("s" if months != 1 else "")
    return "no fixed period"


def render(country, events, today):
    out = [f"# Filings after a founder leaves: {NAMES[country]}", ""]
    out += ["Status: draft. Not reviewed by a lawyer. Do not file or sign before review. Reviewed by: ______ on ______", "",
            "Open the provision or page in the last column and confirm the period in the current text before you use a date.", ""]
    out += ["| Event | What to do | Period | Due | Provision or page |", "|---|---|---|---|---|"]
    skipped = []
    for kind, what, days, months, source in RULES[country]:
        when = events.get(kind)
        if when is None:
            skipped.append(LABELS[kind])
            continue
        if days is not None:
            due = (add_working_days(when, days) if (country, kind) in WORKING else when + timedelta(days=days)).isoformat()
        elif months is not None:
            due = add_months(when, months).isoformat()
        else:
            due = "as soon as possible"
        if due != "as soon as possible" and date.fromisoformat(due) < today:
            due += " (passed: file now and tell the lawyer)"
        out.append(f"| {LABELS[kind]}, {when.isoformat()} | {what} | {period(days, months, (country, kind) in WORKING)} | {due} | {source} |")
    out.append("")
    if skipped:
        out.append("No date given for: " + ", ".join(sorted(set(skipped))) + ". Pass --board, --shares or --owner to add them.")
    if any((country, kind) in WORKING and events.get(kind) for kind in events):
        out.append("CRBR: counted without Saturdays, Sundays and the public holidays in the act on days free from work. "
                   "If the change takes effect only on entry in KRS, count from the entry: pass that day as --owner.")
    out += ["All other dates count calendar days from the event. The law may count differently (from notice, "
            "or moving a deadline that falls on a holiday): confirm on the register's own page.",
            "General information, not legal advice. A company lawyer or notary confirms the filings, a tax adviser the duty."]
    return "\n".join(out) + "\n"


def render_list():
    out = ["Periods held. Confirm each in the current text of the source named:", ""]
    for country, rules in RULES.items():
        out.append(f"{country}  {NAMES[country]}")
        for kind, what, days, months, source in rules:
            out.append(f"    {LABELS[kind]}: {what}: {period(days, months, (country, kind) in WORKING)}. {source}")
    out.append("")
    out.append("Any other country: look up the three deadlines on the company register's website.")
    return "\n".join(out) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--country", choices=sorted(RULES), help="country of the company")
    parser.add_argument("--board", type=parse_date, metavar="YYYY-MM-DD", help="date the board role ends")
    parser.add_argument("--shares", type=parse_date, metavar="YYYY-MM-DD", help="date the share transfer takes effect")
    parser.add_argument("--owner", type=parse_date, metavar="YYYY-MM-DD",
                        help="date the beneficial owner changes (default: the --shares date)")
    parser.add_argument("--today", type=parse_date, default=date.today(), metavar="YYYY-MM-DD",
                        help="override today's date (for testing)")
    parser.add_argument("--list", action="store_true", help="show every deadline held and its source")
    parser.add_argument("--out", metavar="FILE", help="write to this file instead of the screen")
    args = parser.parse_args()

    if args.list:
        text = render_list()
    else:
        if not args.country:
            parser.error("--country is required (or use --list)")
        if not (args.board or args.shares or args.owner):
            parser.error("give at least one of --board, --shares, --owner")
        events = {"board": args.board, "shares": args.shares, "owner": args.owner or args.shares}
        text = render(args.country, events, args.today)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as handle:
            handle.write(text)
        print(f"Written to {args.out}")
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
