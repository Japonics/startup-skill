#!/usr/bin/env python3
"""Sorts the standing legal duties of one small company: applies, check, does not apply, each with the reason.

Rules and articles are those of references/. Thresholds are printed only where a statute sets them.
Standard library only. No network access. Prints to stdout unless --out is given.

Examples:
  obligations.py --country pl --employees 3 --shareholders 2 --year-end 2026-12-31
  obligations.py --country de --employees 55 --turnover 6 --assets 3 --saas --exports --year-end 2026-12-31
  obligations.py --country ee --employees 0 --shareholders 1 --ai --consumers --format json
  obligations.py --country nl --employees 12 --year-end 2026-12-31 --format file --company "Example B.V." --out compliance-file.json

--turnover and --assets are in millions of euro. Leave them out if unknown: the script then says what it could not decide.
--employees counts everybody who works for pay, employees and others, in the whole group if there is one.
--format file writes the data for assets/compliance-file.html.
General information, not legal advice: a lawyer and an accountant confirm the list.
"""
import argparse
import calendar
import datetime as dt
import json
import sys

COUNTRIES = ["pl", "de", "fr", "nl", "ee", "uk", "other"]
EU = {"pl", "de", "fr", "nl", "ee", "other"}
A, C, N = "applies", "check", "does not apply"

ACCOUNTS = {
    "pl": ("prepare within 3 months, approve within 6, file with the court register within 15 days of approval", "Accounting Act art. 52, 53, 69; KSH art. 231 (PSA: 300-82)"),
    "de": ("prepare within 3 months (small: up to 6), adopt within 8 months (small: 11), publish within 12", "HGB s. 264(1), 325(1a); GmbHG s. 42a(2)"),
    "fr": ("approve in the time the statuts give (SAS) or within 6 months (SARL), file within 1 month of approval, 2 if online", "Entreprendre Service Public; articles of the Code de commerce to be confirmed"),
    "nl": ("prepare within 5 months unless the shareholders extend by up to 5, file within 8 days of adoption, at the latest 12 months after the year end", "BW 2:210 and 2:394"),
    "ee": ("approve and file the annual report within 6 months", "Commercial Code s. 179(4)"),
    "uk": ("file within 9 months of the year end; the first accounts follow another rule", "Companies Act 2006 s. 442"),
    "other": ("ask the accountant; an EU company publishes within 12 months at the latest", "Directive 2013/34/EU Art. 30(1)"),
}
OWNERS = {
    "pl": ("CRBR within 14 days of the entry or the change, Saturdays and public holidays not counted", "AML act art. 58 to 61, 153"),
    "de": ("Transparenzregister without delay", "GwG s. 19 and 20"),
    "fr": ("with the registration; a change within 30 days", "Entreprendre Service Public"),
    "nl": ("UBO register at KVK at registration and after a change", "business.gov.nl"),
    "ee": ("e-Business Register; confirm the time limit for changes", "confirm with the register"),
    "uk": ("Companies House, a change within 14 days", "GOV.UK, people with significant control"),
    "other": ("national register; ask for the time limit", "Directive (EU) 2024/1640 Art. 10"),
}
KEEP = {
    "pl": "accounts at least 5 years, books and vouchers 5 years, counted as Accounting Act art. 74 says",
    "de": "books and accounts 10 years, vouchers 8, commercial letters 6 (HGB s. 257(4))",
    "nl": "7 years (BW 2:10(3))", "ee": "7 years (Accounting Act s. 12)", "uk": "6 years from the end of the financial year (GOV.UK)",
    "fr": "ask the accountant; the period was not confirmed", "other": "ask the accountant",
}


def size(a):
    """NIS2 and Recommendation 2003/361/EC: small = under 50 people and turnover or balance sheet up to EUR 10 million."""
    if a.employees >= 50:
        return "medium or larger"
    if a.turnover is None or a.assets is None:
        return "small by headcount; money figures missing" if not (a.turnover is not None and a.turnover <= 10 or a.assets is not None and a.assets <= 10) else "small"
    return "medium or larger" if a.turnover > 10 and a.assets > 10 else "small"


def rules(a):
    """(id, group, status, duty, basis, who does it, who checks, when, evidence, reason)"""
    out = []
    def add(*row):
        out.append(dict(zip(("id", "group", "status", "duty", "basis", "owner", "checker", "when", "evidence", "reason"), row)))
    eu, n, big = a.country in EU, a.employees, size(a)
    regulated = a.regulated

    # every company
    when, basis = ACCOUNTS[a.country]
    add("accounts", "every company", A, "Annual accounts: prepare, approve, file", basis, "accountant prepares, board signs, shareholders approve", "accountant", when, "filed accounts and register confirmation", "every company with limited liability, also without sales")
    add("meeting", "every company", A if a.country != "uk" else N, "Annual decision of the shareholders", {"pl": "KSH art. 231 and 227", "de": "GmbHG s. 46 and 48", "nl": "BW 2:218", "ee": "Commercial Code s. 168"}.get(a.country, "national company law"), "board calls, shareholders decide", "lawyer", "with the accounts", "signed resolution in the minute book", "every company" if a.country != "uk" else "a private company holds no annual meeting unless its articles ask for one; the directors approve the accounts")
    when, basis = OWNERS[a.country]
    add("owners", "every company", A, "Beneficial owners: record and filing", basis, "a board member", "lawyer", when, "filing confirmation, declaration of each owner", "every registered company")
    if eu:
        add("owners-2027", "every company", A, "Beneficial owners under the new EU rules: 25 percent or more, yearly check, changes within 28 days", "Regulation (EU) 2024/1624 Art. 52 and 63", "a board member", "lawyer", "from 10 July 2027", "dated yearly check in the file", "applies directly in every EU state")
    add("registers", "every company", A, "Register of shareholders, minute book, resolutions", {"pl": "KSH art. 188, 248", "nl": "BW 2:194", "uk": "Companies Act 2006 s. 113, 248, 355", "de": "GmbHG s. 40, 48", "ee": "Commercial Code s. 182"}.get(a.country, "national company law"), "a board member", "lawyer", "on the day of each change", "register and minutes in the company folder", "every company; an investor reads these first")
    add("register-data", "every company", A, "Report changes to the company register: board, address, shareholders, articles", {"pl": "KRS Act art. 22: 7 days", "de": "GmbHG s. 39 and 40", "nl": "Handelsregisterwet: confirm the time limit", "uk": "Companies Act 2006, by type of change"}.get(a.country, "national register law"), "a board member", "lawyer", "after each change" + (", within 7 days" if a.country == "pl" else ""), "register extract after the change", "every company")
    if a.country == "uk":
        add("confirmation", "every company", A, "Confirmation statement", "Companies Act 2006 s. 853A", "a director", "accountant", "within 14 days after each review period", "Companies House receipt", "every UK company")
    add("retention", "every company", A, "Keep accounting records", KEEP[a.country], "accountant and a board member", "accountant", "rolling", "retention schedule", "every company")
    add("tax", "every company", A, "Tax returns, VAT, e-invoicing, social insurance", "national tax law", "accountant", "accountant", "see the skill startup-taxes-europe", "filing receipts", "every company; dates are not computed here")
    add("related", "every company", A if a.shareholders == 1 or a.related else C, "Contracts between the company and its owners or board members: right signatory, consent, record", {"pl": "KSH art. 15, 210 (PSA: 300-67), 209", "de": "BGB s. 181; GmbHG s. 35(3)", "nl": "BW 2:239(6), 2:247", "ee": "Commercial Code s. 168, 177, 181", "uk": "Companies Act 2006 s. 177, 190, 197, 231"}.get(a.country, "national company law"), "a board member", "lawyer", "before each contract", "resolution and contract kept together", "one shareholder, or such contracts exist" if a.shareholders == 1 or a.related else "applies as soon as a founder lends, sells, rents or works for pay")
    if eu:
        add("ropa", "every company", A, "Record of processing activities", "GDPR Art. 30(1), (2) and (5)", "a named person", "lawyer", "keep current", "the record; skill data-map-and-vendors", "the exemption under 250 people does not cover processing that is regular, risky or of special categories. A change that raises the limit was signed on 16 December 2026 and awaited publication: check the Official Journal")
    else:
        add("ropa", "every company", C, "Record of processing activities" + (", UK GDPR" if a.country == "uk" else ""), "UK GDPR Art. 30: read the current text", "a named person", "lawyer", "keep current", "the record; skill data-map-and-vendors", "UK data law changed on its own; also EU GDPR if you sell to people in the EU")
    add("sanctions", "every company", A, "Check customers and payments against EU sanctions" if eu else "Check customers and payments against sanctions lists", "Council Regulations on restrictive measures, e.g. (EU) No 833/2014 and (EU) No 269/2014; Directive (EU) 2024/1226" if eu else "UK sanctions law: ask", "whoever accepts customers", "lawyer", "before a contract with a new company or a new country", "dated search result", "applies to everyone; a short check is enough for customers in the EU whose owners are known")

    # by size
    if eu:
        if n >= 50:
            s, why = A, f"{n} people, threshold 50"
        elif regulated:
            s, why = C, "under 50 people, but the threshold does not apply in financial services and money laundering prevention"
        else:
            s, why = N, f"{n} people, threshold 50. A short voluntary channel is optional"
        add("whistle", "by size", s, "Internal channel and procedure for reporting breaches", {"pl": "Whistleblower Act art. 23 to 29", "de": "HinSchG s. 12 to 17", "nl": "Wet bescherming klokkenluiders art. 2"}.get(a.country, "Directive (EU) 2019/1937 Art. 8 and 9; national act"), "board, a named receiver", "lawyer", "before the threshold is reached; count on the days the national act names", "procedure, authorisations, register", why)
        add("no-retaliation", "by size", A if n >= 1 else N, "No retaliation against a person who reports a breach", "Directive (EU) 2019/1937 Art. 19 to 21", "board", "lawyer", "always", "none needed", "protects workers at an employer of any size" if n >= 1 else "nobody works for the company yet")
    else:
        add("whistle", "by size", C, "Whistleblowing", "UK Employment Rights Act 1996: ask", "board", "lawyer", "when you hire", "none", "the UK has no general duty to run a channel in the sources read; workers who report are protected")
    top = (15, 7.5) if a.country == "de" else (10, 5)
    big_audit = None if a.turnover is None or a.assets is None else sum((n > 50, a.turnover > top[0], a.assets > top[1])) >= 2
    if a.country == "pl":
        k = None if a.turnover is None or a.assets is None else sum((n >= 50, a.turnover >= 6.25, a.assets >= 3.125)) >= 2
        add("audit", "by size", C if k is None else (A if k else N), "Statutory audit of the accounts", "Accounting Act art. 64(1)(4): two of three in the year before: 50 full-time staff, assets EUR 3.125 million, net revenue EUR 6.25 million", "board chooses, shareholders appoint", "accountant", "contract before the stock-taking at year end", "audit report", "turnover or balance sheet total not given" if k is None else ("two of three thresholds reached" if k else "fewer than two thresholds reached. A joint-stock company (S.A.) is always audited; an investor may ask for one"))
    else:
        add("audit", "by size", C if big_audit is None or big_audit or not eu else N, "Statutory audit of the accounts", "Directive 2013/34/EU Art. 34 and 3; national thresholds differ" if eu else "Companies Act 2006, small company exemption: confirm", "board", "accountant", "ask at each year end", "audit report or a note of the exemption", "the United Kingdom has its own ceilings: ask" if not eu else "turnover or balance sheet total not given" if big_audit is None else ("above the EU ceiling for a small company: read the national rule" if big_audit else "small by the ceilings read for this answer (EUR 10 and 5 million and 50 people in the Directive; EUR 15 and 7.5 million in Germany); an investor, a bank or a grant may ask for an audit"))
    csrd = a.turnover is not None and a.turnover > 450 and n > 1000
    if eu:
        add("csrd", "by size", A if csrd else N, "Sustainability reporting (CSRD)", "Directive 2013/34/EU Art. 19a as changed by Directive (EU) 2026/470", "board", "accountant", "with the accounts", "report", "above both thresholds" if csrd else "needs more than EUR 450 million turnover and more than 1,000 employees. A large customer may still send a questionnaire: answer with the voluntary standard, do not build a report")
        always = a.telecom
        sector = a.saas or a.digital
        if always:
            s, why = A, "public electronic communications, trust services, domain registries and DNS are covered at any size"
        elif sector and big == "medium or larger":
            s, why = A, "a listed sector and medium size or larger"
        elif sector and "missing" in big:
            s, why = C, "a listed sector; give turnover and balance sheet total, and count partner and linked companies"
        elif sector:
            s, why = N, "a listed sector, but a small enterprise. A state can still name a small company, and customers pass the duties on by contract"
        else:
            s, why = N if big != "medium or larger" else C, "no digital sector named" + ("" if big != "medium or larger" else "; read Annexes I and II for the other sectors")
        add("nis2", "by activity", s, "NIS2: registration, security measures, incident reports, board approval", {"pl": "Act on the national cybersecurity system as changed from 3 April 2026", }.get(a.country, "Directive (EU) 2022/2555 Art. 2, 3, 20, 21, 23; national act"), "board", "lawyer", "register in the time the national act gives", "registration, approved measures", why)

    # employees
    if n >= 1:
        add("employ", "with people", A, "Employment papers, health and safety, working time, payroll", "national labour law", "board", "lawyer", "before the first working day", "see the skill employment-documents", f"{n} people work for the company")
    else:
        add("employ", "with people", N, "Employment papers, health and safety, working time", "national labour law", "board", "lawyer", "before the first hire", "none", "no employees. A founder paid by the company may still count: ask the accountant")
    add("conflict", "with people", A if a.investors or n >= 10 else C, "Yearly declaration of interests by board members and buyers", "good practice; the duty to disclose sits in company law" + ({"pl": " (KSH art. 209)", "nl": " (BW 2:239(6))", "uk": " (Companies Act 2006 s. 177)"}.get(a.country, "")), "each board member", "board", "once a year and after a change", "signed declarations", "investors, or ten or more people" if a.investors or n >= 10 else "with a few founders a question at the start of each board meeting is enough")
    if a.public or n >= 50:
        s, why = A, "sales to public bodies" if a.public else "fifty or more people"
    elif a.exports or n >= 10:
        s, why = C, "a one-page rule is worth having when you use agents abroad or ten people can accept a gift"
    else:
        s, why = N, "a small team without public customers. Everyone still obeys the criminal law on bribery"
    add("bribery", "with people", s, "Written rule on bribery and gifts", "Directive (EU) 2026/1021 Art. 13 and 16 (transposition by 1 June 2028); national criminal law" if eu else "Bribery Act 2010 s. 7 (adequate procedures as a defence)", "board", "lawyer", "before the first tender or agent", "signed policy, gift register", why)
    add("authority", "with people", A if n >= 5 or a.investors else C, "Signing authority matrix", "internal order; outsiders rely on the register" + (" (Directive (EU) 2017/1132 Art. 9)" if eu else ""), "board", "lawyer", "when someone other than the founders can bind or pay", "signed matrix, bank mandate that matches it", "five or more people, or investors" if n >= 5 or a.investors else "with a few people the bank's two-person approval is enough")

    # activity
    pointers = [
        ("consumers", a.consumers, "Consumer law: terms, withdrawal, complaints, accessibility", "skills terms-of-service, returns-and-refunds, accessibility-check, launch-compliance-check", "you sell to consumers", "no consumer customers"),
        ("ai", a.ai, "AI Act: role, risk class, transparency", "Regulation (EU) 2024/1689; skill ai-act-check", "the product or the team uses AI", "no AI in the product or at work"),
        ("health", a.health, "Health data: legal basis, impact assessment, contracts, maybe a data protection officer", "GDPR Art. 9, 35, 37; skills data-map-and-vendors, regulated-product-check", "health data is processed", "no health data"),
        ("licence", regulated, "Licence or registration of the activity and, if listed, anti-money-laundering duties", "sector law; skill regulated-product-check", "a regulated activity", "no regulated activity named"),
        ("device", a.hardware, "Cyber Resilience Act for products with digital elements", "Regulation (EU) 2024/2847; skill cyber-resilience-act", "you place software or devices on the market as a product", "a pure online service"),
    ]
    for id_, on, duty, basis, yes, no in pointers:
        add(id_, "by activity", A if on else N, duty, basis, "product owner", "lawyer", "before launch and after each change", "output of the named skill", yes if on else no + ": say so if this is wrong")
    if a.exports or a.crypto:
        add("export", "by activity", C, "Export control: is the software a dual-use item, who receives it", "Regulation (EU) 2021/821 Art. 2 to 4, 27 and Annex I category 5 part 2" if eu else "UK strategic export controls: ask", "technical lead with a lawyer", "lawyer", "before the first customer outside the EU or a new encryption feature", "classification note, end-use question", "sales outside the EU or own encryption. Ordinary mass-market software is usually outside the list through the cryptography note: write down why")
    else:
        add("export", "by activity", N, "Export control for software", "Regulation (EU) 2021/821" if eu else "UK rules", "technical lead", "lawyer", "ask again before the first customer outside the EU", "none", "no customers outside the EU and no own encryption named")
    add("insurance", "with people", C, "Insurance: compulsory policies and the ones contracts ask for", "national law; customer contracts", "board", "broker or lawyer", "yearly, and before each large contract", "policy list", "compulsory cover depends on the activity and the country")
    if a.investors:
        add("investor", "by activity", A, "Duties from the investment agreement: reports, budget, consents", "the agreement itself", "chief executive", "lawyer", "dates in the agreement", "list in the contract register", "the company has investors")
    return out


def add_months(d, m):
    y, mo = divmod(d.month - 1 + m, 12)
    y, mo = d.year + y, mo + 1
    last = d.day == calendar.monthrange(d.year, d.month)[1]
    return dt.date(y, mo, calendar.monthrange(y, mo)[1] if last else min(d.day, calendar.monthrange(y, mo)[1]))


def dates(a):
    """Dates that follow from the year end by a rule of law."""
    if not a.year_end:
        return []
    e, m = a.year_end, lambda k: add_months(a.year_end, k)
    small = a.employees <= 50 and (a.turnover is None or a.turnover <= 15) and (a.assets is None or a.assets <= 7.5)
    if a.country == "pl":
        appr = m(6)
        out = [(m(3), "Annual accounts prepared and signed", "Accounting Act art. 52(1)"), (appr, "Last day for the annual meeting to approve", "Accounting Act art. 53(1), KSH art. 231"),
               (appr + dt.timedelta(15), "Last day to file with the court register if approved on the last day; otherwise 15 days from approval", "Accounting Act art. 69(1)")]
    elif a.country == "de":
        out = [(m(6) if small else m(3), "Annual accounts prepared" + (" (small company, if ordinary business allows)" if small else ""), "HGB s. 264(1)"), (m(11) if small else m(8), "Accounts adopted by the shareholders", "GmbHG s. 42a(2)"), (m(12), "Accounts published in the Unternehmensregister", "HGB s. 325(1a)")]
    elif a.country == "fr":
        out = [(m(6), "Accounts approved: fixed for a SARL, usual for an SAS (read the statuts)", "Entreprendre Service Public"), (m(7), "Accounts filed if approved on the last day, on paper; one month more if online", "Entreprendre Service Public")]
    elif a.country == "nl":
        out = [(m(5), "Accounts prepared, unless the shareholders extended the time", "BW 2:210(1)"), (m(12), "Last day to file with KVK, or 8 days after adoption if earlier", "BW 2:394")]
    elif a.country == "ee":
        out = [(m(6), "Annual report approved and filed", "Commercial Code s. 179(4)")]
    elif a.country == "uk":
        out = [(m(9), "Accounts filed with Companies House (not for the first accounts: take the date from the Companies House account)", "Companies Act 2006 s. 442")]
    else:
        out = [(m(12), "Accounts published at the latest; the national limit may be earlier", "Directive 2013/34/EU Art. 30(1)")]
    if a.country in EU and e <= dt.date(2028, 12, 31):
        out.append((dt.date(2027, 7, 10), "New EU rules on beneficial owners start: check everyone with 25 percent or more", "Regulation (EU) 2024/1624 Art. 52, 63, 90"))
    return sorted(out)


def nice(d, flag=True):
    return f"{d.day} {d.strftime('%B %Y')}" + (" (weekend)" if flag and d.weekday() > 4 else "")


def as_file(a, items, cal):
    pick = lambda s: [i for i in items if i["status"] == s]
    row = lambda i: {k: i[k] for k in ("duty", "basis", "owner", "checker", "when", "evidence")}
    return {"_status": {"reviewed_by": None, "reviewed_on": None}, "company": {"name": a.company or "", "country": a.country, "register": ""}, "as_of": "",
            "facts": {"employees": a.employees, "turnover": "" if a.turnover is None else f"EUR {a.turnover:g} million", "size": size(a), "activity": ", ".join(flags(a)) or "none of the flags"},
            "has_checks": bool(pick(C)), "has_calendar": bool(cal),
            "applies": [row(i) for i in pick(A)], "checks": [{"duty": i["duty"], "reason": i["reason"], "who": i["checker"], "by": ""} for i in pick(C)],
            "not_applicable": [{"duty": i["duty"], "reason": i["reason"]} for i in pick(N)],
            "calendar": [{"date": nice(d), "what": w, "basis": b, "owner": ""} for d, w, b in cal],
            "retention": [{"what": "Annual accounts, books, vouchers", "how_long": KEEP[a.country], "where": "", "owner": ""}],
            # open decisions: the founder says whether there is anything to list
            "has_contracts": None, "contracts": [], "has_insurance": None, "insurance": []}


def flags(a):
    names = ["consumers", "ai", "health", "regulated", "investors", "saas", "digital", "telecom", "hardware", "exports", "crypto", "public", "related"]
    return [n for n in names if getattr(a, n)]


def day(s):
    try:
        return dt.date.fromisoformat(s)
    except ValueError:
        raise argparse.ArgumentTypeError(f"not a date in YYYY-MM-DD form: {s}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--country", required=True, choices=COUNTRIES)
    p.add_argument("--employees", required=True, type=int, help="people who work for pay, group included")
    p.add_argument("--shareholders", type=int, default=2)
    p.add_argument("--turnover", type=float, help="million euro")
    p.add_argument("--assets", type=float, help="balance sheet total, million euro")
    p.add_argument("--year-end", type=day, help="end of the financial year, YYYY-MM-DD")
    p.add_argument("--company", help="name for --format file")
    for name, text in [("consumers", "sells to consumers"), ("ai", "AI in the product or at work"), ("health", "processes health data"), ("regulated", "finance, health care or another licensed activity"),
                       ("investors", "outside investors hold shares"), ("saas", "cloud, managed services, data centre (NIS2 Annex I)"), ("digital", "marketplace, search engine or social network (NIS2 Annex II)"),
                       ("telecom", "public electronic communications, trust service, DNS or domain registry"), ("hardware", "devices or software sold as a product"), ("exports", "customers outside the EU"),
                       ("crypto", "own encryption feature"), ("public", "sells to public bodies"), ("related", "contracts with founders or their family exist")]:
        p.add_argument(f"--{name}", action="store_true", help=text)
    p.add_argument("--format", choices=["md", "json", "file"], default="md")
    p.add_argument("--out")
    a = p.parse_args()
    if a.employees < 0 or a.shareholders < 1 or any(v is not None and v < 0 for v in (a.turnover, a.assets)):
        p.error("numbers cannot be negative, and a company has at least one shareholder")
    if a.turnover is not None and a.turnover > 100000:
        p.error("--turnover is in millions of euro")
    items, cal = rules(a), dates(a)
    if a.format == "json":
        text = json.dumps({"size": size(a), "flags": flags(a), "obligations": items, "calendar": [{"date": d.isoformat(), "what": w, "basis": b} for d, w, b in cal]}, ensure_ascii=False, indent=2) + "\n"
    elif a.format == "file":
        text = json.dumps(as_file(a, items, cal), ensure_ascii=False, indent=2) + "\n"
    else:
        n = {s: [i for i in items if i["status"] == s] for s in (A, C, N)}
        out = [f"# Obligations: {a.country}, {a.employees} people, {size(a)}", "", "Draft. A lawyer and an accountant confirm this list. Flags set: " + (", ".join(flags(a)) or "none") + ".", "",
               f"## Applies now ({len(n[A])})", "", "| Duty | Basis | Who | Checks | When | Evidence |", "|---|---|---|---|---|---|"]
        out += [f"| {i['duty']} | {i['basis']} | {i['owner']} | {i['checker']} | {i['when']} | {i['evidence']} |" for i in n[A]]
        out += ["", f"## Decide with a specialist ({len(n[C])})", "", "| Duty | Why it is open | Who answers |", "|---|---|---|"] + [f"| {i['duty']} | {i['reason']} | {i['checker']} |" for i in n[C]]
        out += ["", f"## Does not apply ({len(n[N])})", "", "| Duty | Reason |", "|---|---|"] + [f"| {i['duty']} | {i['reason']} |" for i in n[N]]
        if cal:
            out += ["", "## Dates from the year end " + nice(a.year_end, False), "", "| Date | What | Basis |", "|---|---|---|"] + [f"| {nice(d)} | {w} | {b} |" for d, w, b in cal]
            out += ["", "Dates are not moved for weekends or holidays. Tax dates come from the accountant."]
        text = "\n".join(out) + "\n"
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"wrote {a.out}")
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
