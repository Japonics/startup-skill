#!/usr/bin/env python3
"""Sorts the standing legal duties of one small company: applies, check, does not apply, each with the reason.

Rules and articles are those of references/. This script holds no money or size thresholds of audit, NIS2 and
sustainability reporting: they change. You read them in the law and pass them with --limits.
Standard library only. No network access. Prints to stdout unless --out is given.

Examples:
  obligations.py --country de --limits-template > limits.json      which figures to read, in which article, on which page
  obligations.py --country de --employees 55 --turnover 6 --assets 3 --saas --limits limits.json
  obligations.py --country pl --employees 3 --shareholders 2 --year-end 2026-12-31
  obligations.py --country ee --employees 0 --shareholders 1 --ai --consumers --format json
  obligations.py --country nl --employees 12 --year-end 2026-12-31 --format file --company "Example B.V." --out compliance-file.json

--turnover and --assets are in millions, in the currency of the figures in the law. 0,4 and 0.4 are the same. Leave them
out if unknown: the script then says what it could not decide.
--limits: a figure left null, or an entry without the page and day in "read", stays unchecked and the duty goes to the
list "decide with a specialist".
--employees counts everybody who works for pay, employees and others, in the whole group if there is one.
--format file writes the data for assets/compliance-file.html.
General information, not legal advice: a lawyer and an accountant confirm the list.
"""
import argparse
import calendar
import datetime as dt
import json
import re
import sys

COUNTRIES = ["pl", "de", "fr", "nl", "ee", "uk", "other"]
EU = {"pl", "de", "fr", "nl", "ee", "other"}
A, C, N = "applies", "check", "does not apply"
CHANNEL = 50  # workers, Directive (EU) 2019/1937 Art. 8(3)
LEX = "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:"
SEJM = "https://api.sejm.gov.pl/eli/acts/DU/"

# Where the texts are. The agent opens these before it relies on a line.
PAGES = {
    "pl": [("Commercial Companies Code (KSH)", SEJM + "2000/1037/text/U/D20001037Lj.pdf"), ("Accounting Act", SEJM + "1994/591/text/U/D19940591Lj.pdf"), ("AML act", SEJM + "2018/723/text/U/D20180723Lj.pdf"),
           ("KRS Act", SEJM + "1997/769/text/U/D19970769Lj.pdf"), ("Electronic Delivery Act", SEJM + "2020/2320/text/U/D20202320Lj.pdf"), ("Whistleblower Act", SEJM + "2024/928/text/T/D20240928L.pdf"), ("National cybersecurity system act", SEJM + "2018/1560/text/U/D20181560Lj.pdf")],
    "de": [("HGB", "https://www.gesetze-im-internet.de/hgb/"), ("GmbHG", "https://www.gesetze-im-internet.de/gmbhg/"), ("GwG", "https://www.gesetze-im-internet.de/gwg_2017/"), ("HinSchG", "https://www.gesetze-im-internet.de/hinschg/")],
    "fr": [("Filing of accounts, with the articles of the Code de commerce", "https://entreprendre.service-public.gouv.fr/vosdroits/F31214"), ("Beneficial owners", "https://entreprendre.service-public.gouv.fr/vosdroits/F36703"),
           ("Statutory auditor", "https://entreprendre.service-public.gouv.fr/vosdroits/F31440"), ("Keeping documents", "https://entreprendre.service-public.gouv.fr/vosdroits/F10029")],
    "nl": [("Civil Code, Book 2", "https://wetten.overheid.nl/BWBR0003045/"), ("Handelsregisterwet 2007", "https://wetten.overheid.nl/BWBR0021777/"), ("Wet bescherming klokkenluiders", "https://wetten.overheid.nl/BWBR0037852/")],
    "ee": [("Commercial Code, Accounting Act, Auditors Activities Act, Money Laundering and Terrorist Financing Prevention Act", "https://www.riigiteataja.ee/en/"), ("e-Business Register", "https://ariregister.rik.ee/eng")],
    "uk": [("Companies Act 2006", "https://www.legislation.gov.uk/ukpga/2006/46/contents"), ("Identity checks at Companies House", "https://www.gov.uk/guidance/verifying-your-identity-for-companies-house"), ("Audit exemption", "https://www.gov.uk/audit-exemptions-for-private-limited-companies")],
    "other": [("National acts that carry out a directive", "https://eur-lex.europa.eu/collection/n-law/mne.html")],
}

# Audit: article, page, which figures count when they are only reached (the others must be exceeded), and how the test runs over the years.
AUDIT = {
    "pl": ("Accounting Act art. 64(1)(4)", SEJM + "1994/591/text/U/D19940591Lj.pdf", ("employees", "turnover", "assets"), "the figures of the year before count; staff is the yearly average in full-time posts, and the law gives the amounts in euro. A joint-stock company (S.A.) and some others are audited at any size"),
    "de": ("HGB § 316(1) with § 267(1)", "https://www.gesetze-im-internet.de/hgb/__267.html", (), "the size class changes only after two year ends in a row (§ 267(4))"),
    "fr": ("Code de commerce, as explained by Service Public (F31440)", "https://entreprendre.service-public.gouv.fr/vosdroits/F31440", ("employees", "turnover", "assets"), "the duty starts with the year after the one in which the figures were crossed; groups have their own rule"),
    "nl": ("BW 2:393 with 2:396(1)", "https://wetten.overheid.nl/jci1.3:c:BWBR0003045&boek=2&artikel=396", ("employees",), "the size class changes only after two balance dates in a row; group companies are added (2:396(2))"),
    "ee": ("Auditors Activities Act § 91(1)", "https://www.riigiteataja.ee/en/", (), "§ 91(3) names companies that are audited at any size"),
    "uk": ("Companies Act 2006 s. 477 and 382", "https://www.gov.uk/audit-exemptions-for-private-limited-companies", (), "figures in pounds; some companies and groups cannot use the exemption"),
    "other": ("Directive 2013/34/EU Art. 34 and 3(2); the national act sets the figures", LEX + "32013L0034", (), "the national act decides"),
}


def limit_keys(country):
    """{key: (what it decides, article, page)}: every figure this script needs from the law."""
    article, page = AUDIT[country][:2]
    keys = {"audit": ("Audit: two of the three figures", article, page)}
    if country == "ee":
        keys["audit_one"] = ("Audit: one of the three figures is enough", "Auditors Activities Act § 91(2)", page)
        keys["review"] = ("Review instead of an audit: two of the three figures", "Auditors Activities Act § 92(1)", page)
        keys["review_one"] = ("Review: one of the three figures is enough", "Auditors Activities Act § 92(2)", page)
    if country in EU:
        keys["nis2"] = ("Lower limit of a medium-sized enterprise: staff, or turnover and balance sheet total together", "Directive (EU) 2022/2555 Art. 2(1); Recommendation 2003/361/EC, annex, Art. 2(2)", LEX + "32003H0361")
        keys["csrd"] = ("Sustainability reporting: staff and turnover, both", "Directive 2013/34/EU Art. 19a(1), current consolidated text", LEX + "32013L0034")
    return keys


def template(country):
    out = {"_how": "Open each page, take the text in force for this financial year, fill the figures (money in millions) and write article, page and day into read. Leave null what you could not read."}
    for key, (what, article, page) in limit_keys(country).items():
        out[key] = {"what": what, "article": article, "page": page, "employees": None, "turnover": None, "assets": None, "read": ""}
        if key == "csrd":
            del out[key]["assets"]
    return out


def number(raw):
    """1500, 1500.50, 1500,50, 1 500,50, 1.500,50 and 1,500.50 are clear. 1,500 and 1.500 are not, so they are refused."""
    clean = re.sub(r"[\s\u00a0\u202f_']", "", str(raw))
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


def limits_file(path):
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict):
            raise ValueError("the file must hold one object, as --limits-template prints it")
        out = {}
        for key, entry in data.items():
            if key.startswith("_"):
                continue
            if not isinstance(entry, dict):
                raise ValueError(f"{key}: an object is expected")
            out[key] = {k: None if entry.get(k) in (None, "") else number(entry[k]) for k in ("employees", "turnover", "assets")}
            out[key]["read"] = str(entry.get("read") or "").strip()
        return out
    except (OSError, ValueError, argparse.ArgumentTypeError) as error:
        raise argparse.ArgumentTypeError(f"{path}: {error}")


def usable(a, key, names=("employees", "turnover", "assets")):
    """The limits under this key, or None when a figure or the place where it was read is missing."""
    entry = a.limits.get(key)
    return entry if entry and entry["read"] and all(entry[n] is not None for n in names) else None


def where(a, key):
    _, article, page = limit_keys(a.country)[key]
    return f"unchecked: read {article}, {page}, and pass the figures with --limits"


def crossed(a, limit, reach, need):
    """True, False or None: were at least `need` of the three figures crossed? None when a missing figure decides."""
    hits = unknown = 0
    for name in ("employees", "turnover", "assets"):
        own = getattr(a, name)
        if own is None:
            unknown += 1
        elif own > limit[name] or (name in reach and own == limit[name]):
            hits += 1
    return True if hits >= need else (False if hits + unknown < need else None)

ACCOUNTS = {
    "pl": ("prepare within 3 months, approve within 6, file with the court register within 15 days of approval", "Accounting Act art. 52, 53, 69; KSH art. 231 (PSA: 300-82)"),
    "de": ("prepare within 3 months (small: up to 6), adopt within 8 months (small: 11), publish within 12", "HGB s. 264(1), 325(1a); GmbHG s. 42a(2)"),
    "fr": ("approve in the time the statuts give (SAS) or within 6 months (SARL), file within 1 month of approval, 2 if online", "Code de commerce art. L232-21 to L232-26, as explained by Service Public (F31214)"),
    "nl": ("prepare within 5 months unless the shareholders extend by up to 5, file within 8 days of adoption, at the latest 12 months after the year end", "BW 2:210 and 2:394"),
    "ee": ("approve and file the annual report within 6 months", "Commercial Code s. 179(4)"),
    "uk": ("file within 9 months of the year end; the first accounts follow another rule", "Companies Act 2006 s. 442"),
    "other": ("ask the accountant; an EU company publishes within 12 months at the latest", "Directive 2013/34/EU Art. 30(1)"),
}
OWNERS = {
    "pl": ("CRBR within 14 days of the entry or the change, Saturdays and public holidays not counted", "AML act art. 58 to 61, 153"),
    "de": ("Transparenzregister without delay", "GwG s. 19 and 20"),
    "fr": ("with the registration; a change within 30 days", "Code monétaire et financier art. L561-45-1 and following, as explained by Service Public (F36703)"),
    "nl": ("UBO register at KVK at registration; a change within one week", "Handelsregisterwet 2007 art. 15a, 19 and 20(2)"),
    "ee": ("e-Business Register at formation; a change within 30 days after the company learns of it, and a confirmation with each annual report", "Money Laundering and Terrorist Financing Prevention Act § 77"),
    "uk": ("Companies House, a change within 14 days", "Companies Act 2006 Part 21A, as explained by GOV.UK"),
    "other": ("national register; ask for the time limit", "Directive (EU) 2024/1640 Art. 10"),
}
KEEP = {
    "pl": "accounts at least 5 years, books and vouchers 5 years, counted as Accounting Act art. 74 says",
    "de": "books and accounts 10 years, vouchers 8, commercial letters 6 (HGB s. 257(4))",
    "nl": "7 years (BW 2:10(3))", "ee": "7 years (Accounting Act s. 12)", "uk": "6 years from the end of the financial year (GOV.UK)",
    "fr": "books, vouchers and annual accounts 10 years from the end of the financial year (Code de commerce art. L123-22)", "other": "ask the accountant",
}


def size(a):
    """Size for NIS2: medium starts at the staff figure, or where turnover and balance sheet total are both above theirs."""
    limit = usable(a, "nis2") if a.country in EU else None
    if not limit:
        return "size not decided"
    if a.employees >= limit["employees"]:
        return "medium or larger"
    money = [(a.turnover, limit["turnover"]), (a.assets, limit["assets"])]
    if any(own is not None and own <= top for own, top in money):
        return "small"
    return "small by headcount; money figures missing" if any(own is None for own, _ in money) else "medium or larger"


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
        add("owners-eu", "every company", C, "Beneficial owners under the EU anti-money-laundering regulation: 25 percent or more counts, yearly check, changes within 28 days", "Regulation (EU) 2024/1624 Art. 52, 63 and 90", "a board member", "lawyer", "before the day in Art. 90, then yearly", "dated yearly check in the file", f"binds directly in every EU state from the day in Art. 90: read it ({LEX}32024R1624). Before that day the national threshold counts, but prepare the list; from that day everyone with exactly 25 percent is an owner too")
    add("registers", "every company", A, "Register of shareholders, minute book, resolutions", {"pl": "KSH art. 188, 248", "nl": "BW 2:194", "uk": "Companies Act 2006 s. 113, 248, 355", "de": "GmbHG s. 40, 48", "ee": "Commercial Code s. 182"}.get(a.country, "national company law"), "a board member", "lawyer", "on the day of each change", "register and minutes in the company folder", "every company; an investor reads these first")
    add("register-data", "every company", A, "Report changes to the company register: board, address, shareholders, articles", {"pl": "KRS Act art. 22: 7 days", "de": "GmbHG s. 39 and 40", "nl": "Handelsregisterwet 2007 art. 20(2): one week", "uk": "Companies Act 2006, by type of change"}.get(a.country, "national register law"), "a board member", "lawyer", "after each change" + {"pl": ", within 7 days", "nl": ", within one week"}.get(a.country, ""), "register extract after the change", "every company")
    if a.country == "uk":
        add("confirmation", "every company", A, "Confirmation statement", "Companies Act 2006 s. 853A", "a director", "accountant", "within 14 days after each review period", "Companies House receipt", "every UK company")
        add("identity", "every company", A, "Identity check of every director and every person with significant control", "Companies Act 2006 as changed by the Economic Crime and Corporate Transparency Act 2023; GOV.UK, Verifying your identity for Companies House", "each director and owner", "a director", "before the appointment or the confirmation statement; read on the page who must have done it by when", "personal code linked to the register entry", "every UK company; the page also says what happens to a company with an unverified director")
    if a.country == "pl":
        add("e-delivery", "every company", A, "Address for electronic delivery (e-Doręczenia, ADE) in the national database; two people read the mailbox", "Electronic Delivery Act (ustawa o doręczeniach elektronicznych) art. 9(1)(8), 11 and 42(2)", "a board member", "lawyer", "with the registration; read the mailbox every week", "confirmation of the address, names of the two readers", "every company in the register of entrepreneurs. A letter nobody opens counts as delivered after 14 days")
    add("retention", "every company", A, "Keep accounting records", KEEP[a.country], "accountant and a board member", "accountant", "rolling", "retention schedule", "every company")
    add("tax", "every company", A, "Tax returns, VAT, e-invoicing, social insurance", "national tax law", "accountant", "accountant", "see the skill startup-taxes-europe", "filing receipts", "every company; dates are not computed here")
    add("related", "every company", A if a.shareholders == 1 or a.related else C, "Contracts between the company and its owners or board members: right signatory, consent, record", {"pl": "KSH art. 15, 210 (PSA: 300-67), 209", "de": "BGB s. 181; GmbHG s. 35(3)", "nl": "BW 2:239(6), 2:247", "ee": "Commercial Code s. 168, 177, 181", "uk": "Companies Act 2006 s. 177, 190, 197, 231"}.get(a.country, "national company law"), "a board member", "lawyer", "before each contract", "resolution and contract kept together", "one shareholder, or such contracts exist" if a.shareholders == 1 or a.related else "applies as soon as a founder lends, sells, rents or works for pay")
    if eu:
        add("ropa", "every company", A, "Record of processing activities", "GDPR Art. 30(1), (2) and (5)", "a named person", "lawyer", "keep current", "the record; skill data-map-and-vendors", f"Art. 30(5) exempts smaller employers, with exceptions. Read the headcount and the exceptions there in the current consolidated text ({LEX}32016R0679). Keep the list even if you are exempt: customers and people who use their rights will ask for it")
    else:
        add("ropa", "every company", C, "Record of processing activities" + (", UK GDPR" if a.country == "uk" else ""), "UK GDPR Art. 30: read the current text", "a named person", "lawyer", "keep current", "the record; skill data-map-and-vendors", "UK data law changed on its own; also EU GDPR if you sell to people in the EU")
    add("sanctions", "every company", A, "Check customers and payments against EU sanctions" if eu else "Check customers and payments against sanctions lists", "Council Regulations on restrictive measures, e.g. (EU) No 833/2014 and (EU) No 269/2014; Directive (EU) 2024/1226" if eu else "UK sanctions law: ask", "whoever accepts customers", "lawyer", "before a contract with a new company or a new country", "dated search result", "applies to everyone; a short check is enough for customers in the EU whose owners are known")

    # by size
    if eu:
        if n >= CHANNEL:
            s, why = A, f"{n} people, threshold {CHANNEL}"
        elif regulated or a.transport_env:
            s, why = C, f"under {CHANNEL} people, but the threshold does not apply to companies under the EU acts on financial services, money laundering prevention, transport safety and protection of the environment listed in parts I.B and II of the annex (Art. 8(4))"
        else:
            s, why = N, f"{n} people, threshold {CHANNEL}. A short voluntary channel is optional"
        add("whistle", "by size", s, "Internal channel and procedure for reporting breaches", {"pl": "Whistleblower Act art. 23 to 29", "de": "HinSchG s. 12 to 17", "nl": "Wet bescherming klokkenluiders art. 2"}.get(a.country, "Directive (EU) 2019/1937 Art. 8 and 9; national act"), "board, a named receiver", "lawyer", "before the threshold is reached; count on the days the national act names", "procedure, authorisations, register", why)
        add("no-retaliation", "by size", A if n >= 1 else N, "No retaliation against a person who reports a breach", "Directive (EU) 2019/1937 Art. 19 to 21", "board", "lawyer", "always", "none needed", "protects workers at an employer of any size" if n >= 1 else "nobody works for the company yet")
    else:
        add("whistle", "by size", C, "Whistleblowing", "UK Employment Rights Act 1996: ask", "board", "lawyer", "when you hire", "none", "the UK has no general duty to run a channel in the sources read; workers who report are protected")
    article, page, reach, years = AUDIT[a.country]
    known = "turnover and balance sheet total" if a.turnover is None and a.assets is None else "turnover" if a.turnover is None else "balance sheet total"
    def audit_row(id_, two, one, duty, basis):
        limit = usable(a, two)
        if not limit:
            return add(id_, "by size", C, duty, basis, "board", "accountant", "ask at each year end", "audit report or a note of the exemption", where(a, two))
        both = [crossed(a, limit, reach, 2)]
        if one:
            single = usable(a, one)
            both.append(crossed(a, single, reach, 1) if single else None)
        s = A if True in both else (C if None in both else N)
        why = {A: "enough of the limits are crossed; " + years, C: where(a, one) if one and not usable(a, one) else f"give {known}: it decides", N: "fewer limits crossed than the law asks for; " + years + ". An investor, a bank or a grant may still ask for an audit"}[s]
        add(id_, "by size", s, duty, basis, "board chooses, shareholders appoint" if a.country == "pl" else "board", "accountant", "contract before the stock-taking at the year end" if a.country == "pl" else "ask at each year end", "audit report" if s == A else "a note of the exemption", f"{why}. Limits: {limit['read']}")
    audit_row("audit", "audit", "audit_one" if a.country == "ee" else None, "Statutory audit of the accounts", article + ("; § 91(2)" if a.country == "ee" else ""))
    if a.country == "ee" and out[-1]["status"] != A:
        audit_row("review", "review", "review_one", "Review of the accounts by an auditor, smaller than an audit", "Auditors Activities Act § 92(1) and (2)")
    if eu:
        limit = usable(a, "csrd", ("employees", "turnover"))
        if not limit:
            s, why = C, where(a, "csrd") + ". A company with a handful of people will not be near them, but the figure must come from the text"
        elif n <= limit["employees"] or a.turnover is not None and a.turnover <= limit["turnover"]:
            s, why = N, f"needs staff and turnover above both limits. Limits: {limit['read']}. A large customer may still send a questionnaire: answer with the voluntary standard, do not build a report"
        elif a.turnover is None:
            s, why = C, "staff is above the limit; give the turnover"
        else:
            s, why = A, f"above both limits. Limits: {limit['read']}"
        add("csrd", "by size", s, "Sustainability reporting (CSRD)", "Directive 2013/34/EU Art. 19a", "board", "accountant", "with the accounts", "report", why)
        sector = a.saas or a.digital
        if a.telecom:
            s, why = A, "public electronic communications, trust services, domain registries and DNS are covered at any size (Art. 2(2))"
        elif sector and big == "medium or larger":
            s, why = A, "a listed sector and medium size or larger"
        elif sector and big == "small":
            s, why = N, "a listed sector, but a small enterprise. A state can still name a small company, and customers pass the duties on by contract"
        elif sector and "missing" in big:
            s, why = C, "a listed sector; give turnover and balance sheet total, and count partner and linked companies"
        elif sector:
            s, why = C, "a listed sector; the size decides. " + where(a, "nis2")
        elif n >= CHANNEL or big == "medium or larger":
            s, why = C, "no digital sector named; read Annexes I and II for the other sectors"
        else:
            s, why = N, "no digital sector named: say so if this is wrong"
        add("nis2", "by activity", s, "NIS2: registration, security measures, incident reports, board approval", "Directive (EU) 2022/2555 Art. 2, 3, 20, 21, 23; " + ("Act on the national cybersecurity system" if a.country == "pl" else "national act"), "board", "lawyer", "register in the time the national act gives", "registration, approved measures", why)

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
    add("bribery", "with people", s, "Written rule on bribery and gifts", "national criminal law; Directive (EU) 2026/1021 Art. 13 and 16 through the national act: look for it on EUR-Lex" if eu else "Bribery Act 2010 s. 7 (adequate procedures as a defence)", "board", "lawyer", "before the first tender or agent", "signed policy, gift register", why)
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
    limit = usable(a, "audit") if a.country == "de" else None
    large = crossed(a, limit, (), 2) if limit else None
    small = large is False
    size_note = "" if large is not None else " (time limit of a larger company, because the size is unchecked: HGB s. 267(1) with --limits)"
    if a.country == "pl":
        appr = m(6)
        out = [(m(3), "Annual accounts prepared and signed", "Accounting Act art. 52(1)"), (appr, "Last day for the annual meeting to approve", "Accounting Act art. 53(1), KSH art. 231"),
               (appr + dt.timedelta(15), "Last day to file with the court register if approved on the last day; otherwise 15 days from approval", "Accounting Act art. 69(1)")]
    elif a.country == "de":
        out = [(m(6) if small else m(3), "Annual accounts prepared" + (" (small company, if ordinary business allows)" if small else size_note), "HGB s. 264(1)"), (m(11) if small else m(8), "Accounts adopted by the shareholders" + (" (small company)" if small else size_note), "GmbHG s. 42a(2)"), (m(12), "Accounts published in the Unternehmensregister", "HGB s. 325(1a)")]
    elif a.country == "fr":
        out = [(m(6), "Accounts approved: fixed for a SARL, usual for an SAS (read the statuts)", "Service Public (F31214)"), (m(7), "Accounts filed if approved on the last day, on paper; one month more if online", "Service Public (F31214)")]
    elif a.country == "nl":
        out = [(m(5), "Accounts prepared, unless the shareholders extended the time", "BW 2:210(1)"), (m(12), "Last day to file with KVK, or 8 days after adoption if earlier", "BW 2:394")]
    elif a.country == "ee":
        out = [(m(6), "Annual report approved and filed", "Commercial Code s. 179(4)")]
    elif a.country == "uk":
        out = [(m(9), "Accounts filed with Companies House (not for the first accounts: take the date from the Companies House account)", "Companies Act 2006 s. 442")]
    else:
        out = [(m(12), "Accounts published at the latest; the national limit may be earlier", "Directive 2013/34/EU Art. 30(1)")]
    return sorted(out)


def nice(d, flag=True):
    return f"{d.day} {d.strftime('%B %Y')}" + (" (weekend)" if flag and d.weekday() > 4 else "")


def as_file(a, items, cal):
    pick = lambda s: [i for i in items if i["status"] == s]
    row = lambda i: {k: i[k] for k in ("duty", "basis", "owner", "checker", "when", "evidence")}
    return {"_status": {"reviewed_by": None, "reviewed_on": None}, "company": {"name": a.company or "", "country": a.country, "register": ""}, "as_of": "",
            "facts": {"employees": a.employees, "turnover": "" if a.turnover is None else f"{a.turnover:g} million", "size": size(a), "activity": ", ".join(flags(a)) or "none of the flags"},
            "has_checks": bool(pick(C)), "has_calendar": bool(cal),
            "applies": [row(i) for i in pick(A)], "checks": [{"duty": i["duty"], "reason": i["reason"], "who": i["checker"], "by": ""} for i in pick(C)],
            "not_applicable": [{"duty": i["duty"], "reason": i["reason"]} for i in pick(N)],
            "calendar": [{"date": nice(d), "what": w, "basis": b, "owner": ""} for d, w, b in cal],
            "retention": [{"what": "Annual accounts, books, vouchers", "how_long": KEEP[a.country], "where": "", "owner": ""}],
            # open decisions: the founder says whether there is anything to list
            "has_contracts": None, "contracts": [], "has_insurance": None, "insurance": []}


def flags(a):
    names = ["consumers", "ai", "health", "regulated", "transport_env", "investors", "saas", "digital", "telecom", "hardware", "exports", "crypto", "public", "related"]
    return [n for n in names if getattr(a, n)]


def day(s):
    try:
        return dt.date.fromisoformat(s)
    except ValueError:
        raise argparse.ArgumentTypeError(f"not a date in YYYY-MM-DD form: {s}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--country", required=True, choices=COUNTRIES)
    p.add_argument("--employees", type=int, help="people who work for pay, group included")
    p.add_argument("--shareholders", type=int, default=2)
    p.add_argument("--turnover", type=number, help="in millions")
    p.add_argument("--assets", type=number, help="balance sheet total, in millions")
    p.add_argument("--limits", type=limits_file, default={}, help="JSON with the figures you read in the law; start from --limits-template")
    p.add_argument("--limits-template", action="store_true", help="print the empty JSON for this country, with article and page for each figure")
    p.add_argument("--year-end", type=day, help="end of the financial year, YYYY-MM-DD")
    p.add_argument("--company", help="name for --format file")
    for name, text in [("consumers", "sells to consumers"), ("ai", "AI in the product or at work"), ("health", "processes health data"), ("regulated", "finance, health care or another licensed activity"),
                       ("transport-env", "covered by EU acts on transport safety or protection of the environment (Directive (EU) 2019/1937, annex, parts I.B and II)"), ("investors", "outside investors hold shares"), ("saas", "cloud, managed services, data centre (NIS2 Annex I)"), ("digital", "marketplace, search engine or social network (NIS2 Annex II)"),
                       ("telecom", "public electronic communications, trust service, DNS or domain registry"), ("hardware", "devices or software sold as a product"), ("exports", "customers outside the EU"),
                       ("crypto", "own encryption feature"), ("public", "sells to public bodies"), ("related", "contracts with founders or their family exist")]:
        p.add_argument(f"--{name}", action="store_true", help=text)
    p.add_argument("--format", choices=["md", "json", "file"], default="md")
    p.add_argument("--out")
    a = p.parse_args()
    if a.limits_template:
        print(json.dumps(template(a.country), ensure_ascii=False, indent=2))
        return
    if a.employees is None:
        p.error("--employees is needed")
    unknown = sorted(set(a.limits) - set(limit_keys(a.country)))
    if unknown:
        p.error(f"--limits: unknown entries for {a.country}: {', '.join(unknown)}")
    if a.employees < 0 or a.shareholders < 1:
        p.error("numbers cannot be negative, and a company has at least one shareholder")
    if a.turnover is not None and a.turnover > 100000:
        p.error("--turnover is in millions")
    items, cal = rules(a), dates(a)
    if a.format == "json":
        text = json.dumps({"size": size(a), "flags": flags(a), "read_first": [{"act": x, "page": y} for x, y in PAGES[a.country]], "obligations": items, "calendar": [{"date": d.isoformat(), "what": w, "basis": b} for d, w, b in cal]}, ensure_ascii=False, indent=2) + "\n"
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
        out += ["", "## Open before you rely on this list", ""] + [f"- {x}: {y}" for x, y in PAGES[a.country]]
        out += ["", "Read the article named in each line on the day, and write the page and the day next to it."]
        text = "\n".join(out) + "\n"
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"wrote {a.out}")
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
