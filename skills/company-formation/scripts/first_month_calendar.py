#!/usr/bin/env python3
"""Dated first-month calendar for a newly formed limited company in Europe.

Computes only the deadlines that this skill's reference (references/first-30-days.md)
supports with a legal source, adds a reminder three days before each, and lists the
remaining first-month tasks by week without inventing dates for them.

Standard library only. No network access. Prints to stdout unless --out is given.

Examples:
  first_month_calendar.py --country pl --signed 2027-01-11 --registered 2027-01-14 --online-template
  first_month_calendar.py --country pl --form psa --signed 2027-01-11 --registered 2027-01-14 --online-template
  first_month_calendar.py --country de --signed 2027-02-01 --registered 2027-02-19
  first_month_calendar.py --country uk --registered 2027-03-02 --format ics --out company.ics
  first_month_calendar.py --country pl --registered 2027-01-14 --us-parent

Dates are not shifted for weekends or public holidays: a deadline on such a day is
flagged, and the safe reading is the working day before. Each period is printed with the
provision it comes from: confirm it in the current text of the act, and have the accountant
or lawyer confirm the list, before you rely on it. General information, not legal or tax advice.
"""
import argparse
import calendar
import datetime as dt
import sys

# (label, base: "signed" | "registered", days or "month", source, only_if flag or None)
RULES = {
    "pl": [
        ("Report beneficial owners to CRBR", "registered", 14,
         "AML act (ustawa o przeciwdziałaniu praniu pieniędzy), art. 60(1); Saturdays and public holidays are not counted (art. 60(2)), so this calendar-day date is early and safe; fine for missing it, art. 153", None),
        ("File NIP-8 with bank account and address", "registered", 21, "ustawa o NIP, art. 5(2c)", None),
        ("File PCC-3 and pay the tax on the articles (sp. z o.o. formed from the S24 online template)",
         "signed", 14, "ustawa o PCC, art. 10(1); with a notarial deed the notary collects the tax, art. 10(2)", "pcc"),
    ],
    "de": [
        ("Notify the Finanzamt and the municipality of the new company", "signed", "month",
         "Abgabenordnung s. 137; confirm the start date with the notary", None),
    ],
    "fr": [], "nl": [], "ee": [], "uk": [], "other": [],
}

UNDATED = {
    "pl": ["Address for electronic delivery (e-Doręczenia, ADE) in the national database, mailbox read every week by two people: a letter nobody opens counts as delivered after 14 days (Electronic Delivery Act, art. 9(1)(8) and 42(2))",
           "VAT-R before the first sale with VAT",
           "KSeF access set up before the first invoice to a business",
           "Contract between the company and a board member: proxy or supervisory board signs (KSH art. 210; PSA art. 300-67 or 300-79)"],
    "de": ["Notify the Gewerbeamt before business starts",
           "Enter beneficial owners in the Transparenzregister without delay (GwG s. 20)",
           "Ask the Steuerberater how and when the tax questionnaire and VAT number are handled"],
    "fr": ["Beneficial owners are declared with the registration filing; later changes within 30 days (Service Public, F36703)",
           "Agree the VAT scheme with the accountant before the registration filing"],
    "nl": ["Get written confirmation from the notary of what was registered with KVK, including the UBOs",
           "Report every later change of registered data, beneficial owners included, within one week (Handelsregisterwet 2007, art. 20(2))",
           "Wait for the Tax Administration's letter with the tax and VAT numbers",
           "Settle the customary salary for a director with 5% or more before the first payroll month"],
    "ee": ["Beneficial owners are given at formation in the e-Business Register: check the entry; a later change within 30 days after the company learns of it (Money Laundering and Terrorist Financing Prevention Act, s. 77(5))",
           "Register paid board members and employees in the employment register",
           "If the company is run from another country, settle where it pays tax before the first invoice"],
    "uk": ["Add Corporation Tax to the business tax account when the UTR arrives",
           "Check that every director and PSC has verified their identity: who, by when and what follows is on gov.uk, Verifying your identity for Companies House",
           "Register for VAT once taxable turnover of the last 12 months passes the threshold on gov.uk/register-for-vat, or at once if based outside the UK and supplying the UK",
           "Confirmation statement at least once a year (a fee applies): take the due date from the Companies House account",
           "Register for PAYE before paying the director a salary"],
    "other": ["Find the deadline for reporting beneficial owners",
              "Find the VAT threshold and whether early registration is allowed",
              "Find how a director is registered for social insurance"],
}

WEEKS = [
    (7, "The first week", [
        "Company number and a current register extract saved in one place",
        "Business account opened, with access for a second person",
        "Accountant chosen, contract signed, monthly document day agreed",
        "Beneficial owners reported, or written confirmation that the notary or register did it"]),
    (None, "Before the first invoice", [
        "Tax number issued and tax office registration filed",
        "VAT decision made with the accountant, including sales abroad",
        "Invoice template ready and the country's e-invoicing rules checked",
        "Director's pay settled together with social contributions"]),
    (30, "By the end of the month", [
        "Rights to code, name and designs transferred to the company in writing",
        "Domain, server, email and app store accounts moved to the company",
        "Shareholder list and cap table opened",
        "Yearly deadlines in the calendar: accounts, tax return, confirming register data"]),
]


def add_month(d):
    y, m = (d.year + 1, 1) if d.month == 12 else (d.year, d.month + 1)
    return dt.date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def parse_date(s):
    try:
        return dt.date.fromisoformat(s)
    except ValueError:
        raise argparse.ArgumentTypeError(f"not a date in YYYY-MM-DD form: {s}")


def build(args):
    items, notes = [], []
    args.pcc = args.online_template and args.form == "sp-zoo"
    if args.country == "pl" and args.form == "psa":
        notes.append("No PCC-3 for a PSA: it is not among the companies the tax covers (ustawa o PCC, art. 1a(2)). The accountant confirms.")
    for label, base, span, source, flag in RULES[args.country]:
        if flag and not getattr(args, flag):
            continue
        start = getattr(args, base)
        if start is None:
            notes.append(f"Skipped '{label}': needs --{base}.")
            continue
        due = add_month(start) if span == "month" else start + dt.timedelta(days=span)
        how = "one month" if span == "month" else f"{span} days"
        items.append((due, label, f"{how} from the date {base} ({start.isoformat()})", source))
    if args.us_parent:
        ref = args.registered or args.signed
        due = dt.date(ref.year + 1, 3, 1)
        items.append((due, "Delaware annual report and franchise tax for the previous year",
                      "1 March every year", "Delaware Division of Corporations; late: penalty and monthly interest"))
    items.sort()
    return items, notes


def weekday_flag(d):
    return " (falls on a weekend: treat the working day before as the deadline)" if d.weekday() >= 5 else ""


def as_markdown(args, items, notes):
    out = [f"# First-month calendar ({args.country})", ""]
    out.append(f"Articles signed: {args.signed or 'not given'}. Register entry: {args.registered or 'not given'}.")
    out.append("Status: draft. Not reviewed by an accountant or a lawyer. Confirm each deadline in the current text of the "
               "provision named beside it before you rely on it. General information, not legal or tax advice.")
    out += ["", "## Dated deadlines", ""]
    if items:
        out.append("| Due | Remind on | What | Counted as | Source |")
        out.append("|---|---|---|---|---|")
        for due, label, how, source in items:
            remind = due - dt.timedelta(days=3)
            out.append(f"| {due.isoformat()} {due.strftime('%a')}{weekday_flag(due)} | {remind.isoformat()} | {label} | {how} | {source} |")
    else:
        out.append("No statutory deadline with a confirmed source can be computed for this country. Use the list below and ask the accountant or notary for dates.")
    out += ["", "## To do without a computed date (country-specific)", ""]
    out += [f"- [ ] {t}" for t in UNDATED[args.country]]
    ref = args.registered or args.signed
    for offset, title, tasks in WEEKS:
        target = f" (target {(ref + dt.timedelta(days=offset)).isoformat()})" if offset and ref else ""
        out += ["", f"## {title}{target}", ""]
        out += [f"- [ ] {t}" for t in tasks]
    out += ["", "Targets for the weekly groups are working targets, not legal deadlines."]
    if notes:
        out += ["", "## Notes", ""] + [f"- {n}" for n in notes]
    return "\n".join(out) + "\n"


def as_ics(args, items):
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Japonics//company-formation//EN"]
    for i, (due, label, how, source) in enumerate(items):
        for kind, day in (("Deadline", due), ("Reminder", due - dt.timedelta(days=3))):
            out += ["BEGIN:VEVENT", f"UID:{args.country}-{i}-{kind.lower()}-{day.isoformat()}@company-formation",
                    f"DTSTAMP:{stamp}", f"DTSTART;VALUE=DATE:{day.strftime('%Y%m%d')}",
                    f"SUMMARY:{kind}: {label}".replace(",", "\\,"),
                    f"DESCRIPTION:{how}. Source: {source}. Confirm in the current text.".replace(",", "\\,").replace(";", "\\;"),
                    "END:VEVENT"]
    out.append("END:VCALENDAR")
    return "\r\n".join(out) + "\r\n"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--country", required=True, choices=sorted(RULES), help="pl de fr nl ee uk other")
    p.add_argument("--signed", type=parse_date, help="date the articles were signed, YYYY-MM-DD")
    p.add_argument("--registered", type=parse_date, help="date of the register entry, YYYY-MM-DD")
    p.add_argument("--online-template", action="store_true", help="pl: company formed from the S24 online template")
    p.add_argument("--form", choices=["sp-zoo", "psa"], default="sp-zoo", help="pl: legal form; a PSA files no PCC-3")
    p.add_argument("--us-parent", action="store_true", help="add the Delaware 1 March deadline for a US parent")
    p.add_argument("--format", choices=["md", "ics"], default="md")
    p.add_argument("--out", help="write to this file instead of stdout")
    args = p.parse_args()
    if not args.signed and not args.registered:
        p.error("give --signed, --registered or both")
    if args.signed and args.registered and args.registered < args.signed:
        p.error("--registered is earlier than --signed")
    items, notes = build(args)
    text = as_ics(args, items) if args.format == "ics" else as_markdown(args, items, notes)
    if args.out:
        with open(args.out, "w", encoding="utf-8", newline="") as f:
            f.write(text)
        print(f"wrote {args.out}", file=sys.stderr)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
