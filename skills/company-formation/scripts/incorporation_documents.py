#!/usr/bin/env python3
"""List of incorporation documents for one company: what, who signs, in what form, where it goes.

The rules are those of references/incorporation-documents.md, with the article beside each.
Standard library only. No network access. Prints to stdout unless --out is given.

Examples:
  incorporation_documents.py --country pl --form sp-zoo --founders 2 --route template
  incorporation_documents.py --country pl --form sp-zoo --founders 1 --route notary --loan --ip
  incorporation_documents.py --country de --form gmbh --founders 3 --route notary --own-clauses
  incorporation_documents.py --country ee --form ou --founders 2 --route template --format json

General information, not legal advice: a lawyer or notary in the country confirms the list.
"""
import argparse
import json
import sys

FORMS = {
    "pl": ["sp-zoo", "psa"], "de": ["gmbh", "ug"], "fr": ["sas", "sarl"], "nl": ["bv"], "ee": ["ou"], "uk": ["ltd"], "other": ["company"],
}
# countries with a closed state template, and what it is called
TEMPLATE = {"pl": "S24", "de": "Musterprotokoll (GmbHG s. 2(1a))", "ee": "expedited procedure with standard articles (Commercial Code s. 139-1)",
            "uk": "model articles"}

W, R, B, C, L = ("assets/articles-worksheet.html", "assets/shareholders-resolution.html", "assets/board-resolution.html",
                 "assets/board-member-consent.html", "assets/share-register.html")
LOAN = "assets/founder-loan.html"


def rows(a):
    """(document, who signs, form, goes to, basis, template) in the order of work."""
    many, tpl, pl_psa = a.founders > 1, a.route == "template", a.form == "psa"
    out = []
    add = lambda *row: out.append(row)
    if many:
        add("Founders' agreement", "all founders", "writing; a lawyer checks if a notary is needed", "company folder", "contract", "skill founders-agreement")
    add("Articles worksheet", "all founders", "ordinary, not a deed", "notary, lawyer or online form", "working paper", W)
    if a.country == "pl":
        if tpl:
            add("Articles from the S24 form", "all shareholders", "qualified, trusted or personal e-signature", "KRS through S24", "KSH art. 300-7" if pl_psa else "KSH art. 157-1", None)
        else:
            add("Articles", "all shareholders", "notarial deed", "KRS through the court register portal", "KSH art. 300-6" if pl_psa else "KSH art. 157 s. 2", None)
        add("Application for entry", "all board members", "electronic only", "KRS", "KSH art. 300-12 s. 1" if pl_psa else "KSH art. 164 s. 1; KRS Act art. 19(2)", None)
        add("Statement on contributions", "all board members", "signed electronically" + ("; within 7 days of the entry if not attached" if tpl and not pl_psa else ""), "KRS", "KSH art. 300-12 s. 3" if pl_psa else "KSH art. 167", None)
        add("List of shareholders", "all board members", "signed electronically", "KRS", "KSH art. 300-12 s. 4" if pl_psa else "KSH art. 167 s. 2", L)
        add("Consent and address for service of each board member", "each board member", "writing; not needed if the person signs the application or the minutes contain it", "KRS", "KRS Act art. 19a(5)", C)
        if a.outside_eu:
            add("Agent for service in Poland", "the board member living outside the EU", "power of attorney", "KRS", "KRS Act art. 19a(5a)", None)
        add("Beneficial owner filing", "a person who represents the company, not the accountant", "online, qualified or trusted signature", "CRBR, 14 days from the entry without Saturdays and public holidays", "AML act art. 59 to 61", "skill corporate-compliance")
        add("Address for electronic delivery (e-Doreczenia, ADE); two people read the mailbox", "a person who represents the company", "in the register application or online", "national database of electronic addresses", "Electronic Delivery Act art. 9(1)(8), 11 and 42(2)", None)
        add("NIP-8", "the company", "official form", "tax office", "NIP act art. 5(2c)", None)
        if tpl and not pl_psa:  # a PSA is not among the companies the tax covers: PCC act art. 1a(2)
            add("PCC-3", "the company", "official form", "tax office", "PCC act art. 10(1)", None)
        if pl_psa:
            add("Resolution choosing the operator of the register of shareholders, and the contract", "shareholders, then the board", "writing", "operator; read whether the board also reports the operator to the register court", "KSH art. 300-31 and 300-32, text in force on the day", R)
        else:
            add("Share book", "the board", "writing", "company folder", "KSH art. 188", L)
    elif a.country == "de":
        add("Musterprotokoll" if tpl else "Articles (Gesellschaftsvertrag)", "all shareholders", "notarial form, also by video with a notary", "commercial register through the notary", "GmbHG s. 2(1a)" if tpl else "GmbHG s. 2 and 3", None)
        if not tpl:
            add("List of shareholders", "all managing directors", "signed", "commercial register", "GmbHG s. 8(1) no. 3 and s. 40", L)
            add("Appointment of managing directors, if not in the articles", "shareholders", "writing", "commercial register", "GmbHG s. 6 and 8", R)
        add("Filing with assurances on contributions and on no bar to office", "all managing directors", "publicly certified", "commercial register", "GmbHG s. 8; HGB s. 12", C)
        if a.in_kind:
            add("Contracts and report on contributions in kind", "shareholders", "writing", "commercial register", "GmbHG s. 5(4) and s. 8(1)", None)
        add("Trade notification", "a managing director", "local form", "trade office", "Gewerbeordnung: confirm", None)
        add("Tax registration questionnaire", "a managing director", "electronic", "tax office", "confirm with the Steuerberater", None)
        add("Beneficial owner filing", "the company", "online", "Transparenzregister, without delay", "GwG s. 20", "skill corporate-compliance")
    elif a.country == "fr":
        g = "guichet unique"
        add("Articles (statuts)", "all partners", "writing, dated and signed", g, "official list, Service Public (F35934), with the articles of the Code de commerce", None)
        add("Appointment of the manager, if not in the statuts", "partners", "writing", g, "the same", R)
        add("Certificate of deposit of funds", "bank, notary or Caisse des depots", "original", g, "the same", None)
        add("Certificate of publication of the notice of formation", "journal of legal notices", "certificate", g, "the same", None)
        add("Proof of the address", "owner or landlord", "copy", g, "the same", None)
        add("Identity document and declaration of no conviction and of parentage", "each manager", "original, signed", g, "the same", C)
        if a.in_kind:
            add("Report of the contributions auditor", "auditor", "writing", "annexed to the statuts", "the same; ask when it may be skipped", None)
        if a.before_entry:
            add("List of acts done for the company in formation", "founders", "annex to the statuts", g, "the same", None)
        add("Beneficial owner declaration", "legal representative", "online", g, "the same", "skill corporate-compliance")
        add("Register of share movements and register of decisions", "president", "paper or electronic: confirm the form", "company folder", "confirm with the lawyer", L)
    elif a.country == "nl":
        add("Deed of incorporation with articles", "all founders", "notarial deed, on paper or electronic", "notary", "BW 2:175 to 2:177", None)
        add("Written power of attorney, if a founder does not appear", "that founder", "writing", "notary", "BW 2:176", None)
        add("Registration and deposit of the deed", "directors, in practice the notary", "the notary's filing", "KVK", "BW 2:180", None)
        add("Beneficial owner registration", "director, in practice through the notary", "KVK form", "UBO register", "Handelsregisterwet 2007 art. 15a, 19 and 20", "skill corporate-compliance")
        add("Shareholders' register", "the board", "writing", "company folder", "BW 2:194", L)
    elif a.country == "ee":
        add("Memorandum and articles", "all founders", "digital signature, standard text" if tpl else "notarised", "e-Business Register", "Commercial Code s. 139-1" if tpl else "Commercial Code s. 138 and 139", None)
        add("Petition for entry with consents of board members", "all board members", "digital signature or notarised", "e-Business Register", "Commercial Code s. 144", C)
        add("Proof that the capital is fully paid", "bank or register account", "with the petition", "e-Business Register", "Commercial Code s. 140(2)", None)
        add("Contact person, if the company's address is abroad", "the board", "in the petition", "e-Business Register", "Commercial Register Act: confirm the section", None)
        add("Beneficial owners", "the board", "online", "e-Business Register", "confirm with the notary", "skill corporate-compliance")
        add("List of shareholders", "filed data", "kept by the register", "e-Business Register", "Commercial Code s. 182", L)
    elif a.country == "uk":
        add("Memorandum of association", "every subscriber", "prescribed text", "Companies House", "Companies Act 2006 s. 8 and 9", None)
        add("Model articles, no filing needed" if tpl else "Own articles", "nobody" if tpl else "subscribers", "none" if tpl else "file sent with the application", "Companies House", "Companies Act 2006 s. 18 to 20", None)
        add("Application with officers, share capital, significant control and compliance", "subscribers or their agent", "online or form IN01; each director's identity verified first", "Companies House", "Companies Act 2006 s. 9 to 13", None)
        add("Register of members and share certificates", "the company", "paper or electronic", "company folder", "Companies Act 2006 s. 113", L)
    else:
        for name in ("Articles or deed", "Application for entry", "Appointment and consent of directors", "Proof of capital", "Proof of address", "List of shareholders", "Beneficial owner filing", "Tax and VAT registration"):
            add(name, "ask", "ask", "ask", "ask the notary: ten questions in references/incorporation-documents.md, section other",
                {"Appointment and consent of directors": C, "List of shareholders": L}.get(name))
    if a.before_entry:
        add("Resolution taking over acts done before the entry", "shareholders or board, by country", "writing", "company folder", {"pl": "KSH art. 13 and 161", "nl": "BW 2:203", "de": "GmbHG s. 11(2)"}.get(a.country, "confirm"), R)
    if a.loan or a.ip:
        what = " and ".join(x for x, on in (("the founder's loan", a.loan), ("the transfer of rights from a founder", a.ip)) if on)
        if a.country == "pl" and a.founders == 1:
            add(f"Notarial deed for {what}, if the only shareholder is the only board member", "the shareholder in person", "notarial deed; the notary informs the court", "company folder", "KSH art. 300-67 s. 3 or 300-79 s. 4" if pl_psa else "KSH art. 210 s. 2 (exception for system templates: s. 3)", None)
        else:
            basis = {"pl": "KSH art. 300-67 (300-79 with a board of directors), secret ballot at a meeting" if pl_psa else "KSH art. 210 and 247 s. 2: secret ballot at a meeting", "ee": "Commercial Code s. 168(1)10) and 181(3)", "de": "BGB s. 181", "nl": "BW 2:239(6)", "uk": "Companies Act 2006 s. 177 and 190"}.get(a.country, "confirm")
            add(f"Resolution: consent and who signs for the company in {what}", "shareholders", "writing, before the contract", "company folder", basis + ("; loan also KSH art. 15" if a.country == "pl" and a.loan else ""), R)
    if a.loan:
        add("Founder loan agreement", "founder and the company's representative", "see the row above for the form", "company folder", "contract", LOAN)
    if a.ip:
        add("Transfer of copyright and other rights", "founder and the company's representative", "writing with a handwritten or qualified e-signature is the safe form", "company folder", "contract", "skill ip-and-open-source")
    add("First decisions of the board: bank, accountant, who files what", "the board", "writing", "company folder", "good order", B)
    return out


def warnings(a):
    out = []
    if a.route == "template" and a.country not in TEMPLATE:
        out.append(f"This list knows no official template of articles for this country ({a.country}). EU law asks states to offer one (Directive (EU) 2017/1132, Art. 13h): ask the notary or the register. The list below assumes drafted articles." if a.country != "other" else "Ask whether a state template exists.")
    if a.route == "template" and a.own_clauses:
        out.append(f"You want own clauses (leaver, classes of shares, first right to buy). The standard text ({TEMPLATE.get(a.country, 'if one exists')}) has no room for them: use drafted articles.")
    if a.route == "template" and a.in_kind and a.country in ("pl", "ee", "de"):
        out.append("A contribution in kind does not fit the template route: use the notary." if a.country != "ee" else "Contribution in kind with the standard articles: ask the notary first.")
    if a.country == "de" and a.route == "template" and a.founders > 3:
        out.append("The Musterprotokoll allows at most three shareholders (GmbHG s. 2(1a)).")
    if a.country == "de" and a.form == "ug" and a.in_kind:
        out.append("A UG cannot be formed with contributions in kind (GmbHG s. 5a(2)).")
    if a.country == "pl" and a.founders == 1 and a.form == "sp-zoo":
        out.append("One founder: before the entry you may not represent the company except to file it (KSH art. 162). Do not sign contracts in its name.")
    if a.country == "ee":
        out.append("Riigi Teataja shows for each version of the Commercial Code the days between which it is valid: open the one for the day of filing and compare the section numbers below.")
    if a.country == "fr":
        out.append("Open the articles of the Code de commerce named on the official page (entreprendre.service-public.gouv.fr, F35934) on Legifrance; the lawyer confirms them.")
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--country", required=True, choices=list(FORMS))
    p.add_argument("--form", required=True, help="; ".join(f"{c}: {' '.join(f)}" for c, f in FORMS.items()))
    p.add_argument("--founders", required=True, type=int)
    p.add_argument("--route", choices=["template", "notary"], default="notary", help="state template, or articles drafted by a notary or lawyer")
    p.add_argument("--own-clauses", action="store_true", help="leaver, classes of shares or similar in the articles")
    p.add_argument("--outside-eu", action="store_true", help="a board member has an address outside the EU")
    p.add_argument("--in-kind", action="store_true", help="a founder contributes a thing or a right, not cash")
    p.add_argument("--before-entry", action="store_true", help="contracts were or will be signed before the entry")
    p.add_argument("--loan", action="store_true", help="a founder lends money to the company")
    p.add_argument("--ip", action="store_true", help="a founder transfers code, design or a name")
    p.add_argument("--format", choices=["md", "json"], default="md")
    p.add_argument("--out")
    a = p.parse_args()
    if a.form not in FORMS[a.country]:
        p.error(f"--form {a.form} is not known for {a.country}; use one of: {', '.join(FORMS[a.country])}")
    if a.founders < 1:
        p.error("--founders must be 1 or more")
    table, notes = rows(a), warnings(a)
    keys = ["document", "signed_by", "form", "goes_to", "basis", "prepared_with"]
    if a.format == "json":
        text = json.dumps({"country": a.country, "form": a.form, "founders": a.founders, "route": a.route, "warnings": notes,
                           "documents": [dict(zip(keys, r)) for r in table]}, ensure_ascii=False, indent=2) + "\n"
    else:
        out = [f"# Incorporation documents: {a.form}, {a.country}, {a.founders} founder(s), route: {a.route}", "",
               "Draft. Open the provision beside each row before you rely on it. A lawyer or notary confirms this list before anyone signs or files.", ""]
        out += [f"> {n}" for n in notes] + ([""] if notes else [])
        out += ["| No. | Document | Who signs | Form | Goes to | Basis | Prepare with |", "|---|---|---|---|---|---|---|"]
        out += [f"| {i} | " + " | ".join(c or "official form, notary or lawyer" for c in r) + " |" for i, r in enumerate(table, 1)]
        text = "\n".join(out) + "\n"
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"wrote {a.out}")
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
