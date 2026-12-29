#!/usr/bin/env python3
"""Makes all contracts of one deal from one JSON file and checks that they fit together.

    python3 scripts/deal_pack.py check   startup/contracts/acme/deal.json
    python3 scripts/deal_pack.py render  startup/contracts/acme/deal.json --out startup/contracts/acme/pack --md
    python3 scripts/deal_pack.py compare startup/contracts/acme/nda.json startup/contracts/acme/deal.json

The JSON file holds the fields of the templates once, under the names that `document.py fields` shows, plus:

    "documents": ["saas-agreement", "order-form", "sla"]     templates in assets/, or a path to an .html template
    "overrides": {"statement-of-work": {"payment_days": 14}}  values that differ in one document
    "language": "pl"                                         use the Polish templates (<name>.pl.html), written for Polish law

A template with the same name next to the JSON file is used instead of the one in assets/, so a clause reworded
for one deal stays with the deal. assets/deal.example.json is a complete example. Templates of other skills fit in by path, for example
"../../data-processing-agreement/assets/dpa.html" as seen from the JSON file: their fields go into the same file.

check    finds gaps, dates in the wrong order, sums that do not add up, terms outside common legal limits,
         and documents that are named but not in the pack. Exit code 1 if there is an error
render   does the check, writes each document with its own data file, and what-we-commit-to.md: dates, money and
         promises on one page. --final refuses while there is an error or nobody is named as the reviewer
compare  checks that the parties, the law and the main agreement are the same in several data files

It compares facts. It does not read clauses and does not replace the lawyer. Dates may be written 2027-03-01,
1.3.2027 or 1 March 2027 (also with Polish, German, French, Dutch and Estonian month names).
Offline, Python 3.9+, standard library only.
"""
import argparse
import importlib.util
import json
import re
import subprocess
import sys
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / "assets"
SHARED = ("ours.name", "ours.short", "ours.register", "ours.address", "ours.signatory", "ours.email", "theirs.name", "theirs.short",
          "theirs.register", "theirs.address", "theirs.signatory", "theirs.email", "service_name", "law", "governing_law", "courts",
          "agreement_name", "agreement_date", "agreement_version")
MONTHS = (("jan", "sty", "jaan"), ("feb", "lut", "fev", "veeb"), ("mar", "maa", "mrt", "mär"), ("apr", "kwi", "avr"), ("may", "mai", "maj", "mei"),
          ("jun", "cze", "juin"), ("jul", "lip", "juil"), ("aug", "sie", "aou"), ("sep", "wrz"), ("oct", "okt", "paz", "oko"),
          ("nov", "lis"), ("dec", "dez", "gru", "det"))
LAWS = {"pl": ("polish", "polnisch", "polsk", "polon", "pools", "poola"), "de": ("german", "deutsch", "niemiec", "allemand", "duits", "saksa"),
        "fr": ("french", "français", "franz", "francusk", "frans", "prantsuse"), "nl": ("dutch", "nederland", "niederl", "holender", "néerl", "hollandi"),
        "ee": ("estonian", "eesti", "estni", "eston", "estisch"), "uk": ("english", "england", "scot", "british", "northern ir", "angiel", "engl", "anglais", "inglise")}


class Problem(Exception):
    pass


def tool():
    """document.py: next to this script in an installed skill, in the repository's scripts/ before the build."""
    for path in (HERE / "document.py", HERE.parents[2] / "scripts/document.py"):
        if path.is_file():
            sys.dont_write_bytecode = True
            spec = importlib.util.spec_from_file_location("document", path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            return module, path
    raise Problem("document.py is not in the scripts folder of this skill")


def as_date(text):
    text = re.sub(r"\s+r\.$", "", str(text or "").strip())  # Polish "1 marca 2027 r."
    match = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", text)
    parts = tuple(map(int, match.groups())) if match else None
    if not parts:
        match = re.fullmatch(r"(\d{1,2})[./](\d{1,2})[./](\d{4})", text)
        parts = (int(match[3]), int(match[2]), int(match[1])) if match else None
    if not parts:
        match = re.fullmatch(r"(\d{1,2})(?:\.|er|st|nd|rd|th)?\s+([^\W\d_]+)\.?\s+(\d{4})", text)
        if match:
            word = match[2].lower().translate(str.maketrans("éûźä", "euza"))
            # "ma" alone is ambiguous between March and May, and "ju" between June and July, so longer names decide
            if word.startswith(("juuli", "juil")):
                month = 7
            elif word.startswith(("juuni", "juin")):
                month = 6
            else:
                month = next((i for i, names in enumerate(MONTHS, 1) if word.startswith(names)), None)
            parts = (int(match[3]), month, int(match[1])) if month else None
    try:
        return date(*parts) if parts else None
    except ValueError:
        return None


def money(text):
    """'EUR 12,000.50' -> ('EUR', 12000.50). None if the text is not one plain amount at its start."""
    match = re.match(r"\s*(?P<a>[A-Z]{3}|€|£|zł)?\s*(?P<n>\d[\d.,\s\u00a0']*)\s*(?P<b>[A-Z]{3}\b|€|£|zł|euros?\b)?", str(text or ""))
    if not match or not (match["a"] or match["b"]):
        return None
    digits = re.sub(r"[\s\u00a0']", "", match["n"]).rstrip(".,")
    tail = re.search(r"[.,](\d{1,2})$", digits)
    whole = re.sub(r"[.,]", "", digits[:tail.start()] if tail else digits)
    unit = {"€": "EUR", "£": "GBP", "zł": "PLN", "euro": "EUR", "euros": "EUR"}.get(match["a"] or match["b"], match["a"] or match["b"])
    return unit, Decimal(whole + ("." + tail[1] if tail else ""))


def days(text):
    """'30 days', 'two months', '2 miesiące' or 30 -> number of days, months counted as 31"""
    words = {"one": 1, "two": 2, "three": 3, "four": 4, "six": 6, "jeden": 1, "dwa": 2, "dwóch": 2, "trzy": 3, "trzech": 3, "cztery": 4, "sześć": 6}
    match = re.search(r"(\d+|\b(?:" + "|".join(words) + r")\b)\s*(day|week|month|year|tydz|tyg|miesi|rok|lat)?", str(text or "").lower())
    if not match:
        return None
    count = int(match[1]) if match[1].isdigit() else words[match[1]]
    return count * {"week": 7, "tydz": 7, "tyg": 7, "month": 31, "miesi": 31, "year": 366, "rok": 366, "lat": 366}.get(match[2], 1)


def hours(text):
    """'48', '48 hours', '4 days', '2 doby' -> number of hours. A bare number counts as hours"""
    match = re.search(r"\d+\s*(?:h\b|hour|godz|stund|heure|uur|tund)", str(text or "").lower())
    if match:
        return days(re.match(r"\d+", match[0])[0])
    count = days(re.sub(r"\bd(?:ni|zie\u0144|oby|\u00f3b|oba)\b", "day", str(text or "").lower()))
    bare = re.fullmatch(r"\s*\d+\s*", str(text or ""))
    return count if count is None or bare else count * 24


def key_of(name):
    """'saas-agreement.pl' and '../assets/dpa.pl.html' -> 'saas-agreement', 'dpa': the checks know a document by this name in every language"""
    stem = Path(name).name[:-5] if name.endswith(".html") else name
    return re.sub(r"\.[a-z]{2}$", "", stem)


class Deal:
    def __init__(self, path):
        self.path, (self.document, self.script) = Path(path), tool()
        self.data = self.document.read_data(path)
        names = self.data.get("documents")
        if not isinstance(names, list) or not names or not all(isinstance(n, str) for n in names):
            raise Problem(f'{path} needs "documents": a list such as ["saas-agreement", "order-form"]')
        self.language = self.data.get("language") or "en"
        if not re.fullmatch(r"[a-z]{2}", str(self.language)):
            raise Problem('"language" is a code of two letters, such as "pl"')
        if len({key_of(n) for n in names}) != len(names):
            raise Problem("a document is listed twice")
        self.overrides = self.data.get("overrides") or {}
        stems = {key_of(n) for n in names}
        for name in self.overrides:
            if name not in stems:
                raise Problem(f"overrides name '{name}', which is not in documents")
        self.templates = {key_of(n): self.find(n) for n in names}
        self.polish = [name for name, path in self.templates.items() if path.name.endswith(".pl.html")]
        self.each = {name: self.subset(name) for name in self.templates}
        self.errors, self.warnings = [], []

    def find(self, name):
        if name.endswith(".html"):
            candidates = [Path(name), self.path.parent / name]
        else:
            if not re.fullmatch(r"[\w-]+(\.[a-z]{2})?", name):
                raise Problem(f"'{name}' is not the name of a template")
            local = name if self.language == "en" or name != key_of(name) else f"{name}.{self.language}"
            # never the English text by default when another language was asked for
            candidates = [self.path.parent / f"{local}.html", self.path.parent / f"{name}.html", ASSETS / f"{local}.html"]
        found = next((c for c in candidates if c.is_file() and self.document.meta(self.document.load(c), "review")), None)
        if not found:
            raise Problem(f"no template '{name}' in the language '{self.language}'. In assets/: {', '.join(sorted(p.stem for p in ASSETS.glob('*.html')))}")
        return found

    def subset(self, name):
        """The data of one document: only what its template asks for, so that each contract keeps its own record."""
        fields, decisions, lists = self.document.inventory(self.document.load(self.templates[name]))
        merged = json.loads(json.dumps(self.data))
        self.merge(merged, self.overrides.get(name) or {})
        out = {"_status": merged.get("_status") or {"reviewed_by": None, "reviewed_on": None}}
        for key in [*decisions, *fields, *lists]:
            value = self.document.lookup(merged, key)
            if value is None:
                continue
            target, (*path, last) = out, key.split(".")
            for part in path:
                target = target.setdefault(part, {})
            target[last] = value
        return out

    def merge(self, target, extra):
        for key, value in extra.items():
            if isinstance(value, dict) and isinstance(target.get(key), dict):
                self.merge(target[key], value)
            else:
                target[key] = value

    def get(self, name, key):
        return self.document.lookup(self.each.get(name, {}), key)

    # ------------------------------------------------------------ checks

    def check(self):
        error, warn = self.errors.append, self.warnings.append
        used = {k for name in self.each for k in self.flat(self.each[name])}
        if self.polish:
            used |= {"law", "governing_law"}  # the Polish templates name Polish law themselves
        for key in sorted(set(self.flat({k: v for k, v in self.data.items() if k not in ("documents", "overrides", "language") and not k.startswith("_")})) - used):
            if not self.overridden(key):
                warn(f"'{key}' is in the file but no document uses it (typo, or a document is missing from the pack)")
        for name, template in self.templates.items():
            result = self.document.prepare(template, json.loads(json.dumps(self.each[name])))
            for line in self.document.report(result, template, self.each[name]):
                (warn if line.startswith("warning") else error)(f"{name}: {line.replace('warning: ', '')}")
        for name, extra in self.overrides.items():
            for key in self.flat(extra):
                if key in SHARED and self.document.lookup(self.data, key) not in (None, self.document.lookup(extra, key)):
                    error(f"{name}: '{key}' differs from the rest of the pack")
        self.check_dates(error, warn)
        self.check_money(error, warn)
        self.check_terms(error, warn)
        self.check_documents(error, warn)
        return self

    def flat(self, value, prefix=""):
        for key, inner in value.items():
            if key.startswith("_") and not prefix:
                continue
            if isinstance(inner, dict):
                yield from self.flat(inner, prefix + key + ".")
            else:
                yield prefix + key

    def overridden(self, key):
        return any(self.document.lookup(extra, key) is not None for extra in self.overrides.values())

    def day(self, name, key):
        value = self.get(name, key)
        if value is None:
            return None
        found = as_date(value)
        if not found:
            self.warnings.append(f"{name}: '{key}' = '{value}' was not understood as a date, so it was not checked")
        return found

    def order(self, name, first, second, message, strict=False, hard=True):
        a, b = self.day(name, first), self.day(name, second)
        if a and b and (a > b or (strict and a == b)):
            (self.errors if hard else self.warnings).append(f"{name}: {message} ({first} {a}, {second} {b})")

    def check_dates(self, error, warn):
        for name in self.each:
            self.order(name, "start_date", "end_date", "the end is not after the start", strict=True)
            if name != "amendment":
                self.order(name, "date", "start_date", "the start is before the signature; do not backdate, say why it starts earlier", hard=False)
            self.order(name, "agreement_date", "date", "dated before the main agreement it refers to")
        if "pilot-agreement" in self.each:
            self.order("pilot-agreement", "setup_date", "start_date", "set-up ends after the start")
            self.order("pilot-agreement", "start_date", "review_date", "the review is before the start")
            self.order("pilot-agreement", "review_date", "end_date", "the review is after the end", hard=False)
            self.order("pilot-agreement", "end_date", "decision_date", "the decision is due before the end", hard=False)
        if "design-partner-letter" in self.each and self.get("design-partner-letter", "later_price"):
            self.order("design-partner-letter", "end_date", "offer_until", "the later price ends before the partnership does", hard=False)
        if "order-form" in self.each:
            if self.get("order-form", "discount"):
                self.order("order-form", "end_date", "discount_end", "the discount ends before the first term does: is the total right?", hard=False)
            if self.get("order-form", "renewal") == "auto":
                notice, start, end = days(self.get("order-form", "renewal_notice_days")), self.day("order-form", "start_date"), self.day("order-form", "end_date")
                if notice and start and end and end - timedelta(days=notice) <= start:
                    error("order-form: the notice against renewal would be due before the term starts")
        for item in self.get("statement-of-work", "deliverables") or []:
            due, begin = as_date(item.get("due")), as_date(self.get("statement-of-work", "date"))
            if due and begin and due < begin:
                error(f"statement-of-work: '{item.get('name')}' is due before the signature")

    def total(self, name, rows, column, total_key):
        parts = [money(r.get(column)) for r in self.get(name, rows) or []]
        total = money(self.get(name, total_key))
        if not total or not parts:
            return
        if any(p is None for p in parts):
            self.warnings.append(f"{name}: not every amount in '{rows}' is readable, so the sum was not checked")
        elif {p[0] for p in parts} != {total[0]}:
            self.errors.append(f"{name}: '{rows}' and '{total_key}' use different currencies")
        elif sum(p[1] for p in parts) != total[1]:
            self.errors.append(f"{name}: '{rows}' add up to {total[0]} {sum(p[1] for p in parts):,}, but '{total_key}' says {total[0]} {total[1]:,}")

    def check_money(self, error, warn):
        self.total("order-form", "items", "total", "contract_total")
        if self.get("statement-of-work", "pricing") == "fixed":
            self.total("statement-of-work", "milestones", "amount", "sow_total")
        used = {}
        for name, key in (("order-form", "contract_total"), ("statement-of-work", "sow_total"), ("pilot-agreement", "pilot_fee"), ("saas-agreement", "raised_cap_text")):
            amount = money(self.get(name, key))
            if amount:
                used.setdefault(amount[0], []).append(f"{name} {key}")
        if len(used) > 1:
            warn("more than one currency: " + "; ".join(f"{k} in {', '.join(v)}" for k, v in used.items()))

    def check_terms(self, error, warn):
        if self.polish:
            law, words = self.data.get("law"), str(self.data.get("governing_law") or "").lower()
            if (law and law != "pl") or (words and not any(n in words for n in LAWS["pl"])):
                error(f"the Polish templates are written for Polish law, but the file says '{law or self.data['governing_law']}': use the English templates or leave law and governing_law out")
            self.check_signature(error, warn)
        for name in self.each:
            law, words = self.get(name, "law"), str(self.get(name, "governing_law") or "").lower()
            if law and law not in (*LAWS, "other"):
                error(f"{name}: law is '{law}', use pl, de, fr, nl, ee, uk or other")
            meant = next((code for code, names in LAWS.items() if any(n in words for n in names)), None)
            if law and meant and meant != law:
                error(f"{name}: the clause set is for '{law}', but the contract says '{self.get(name, 'governing_law')}' law")
            pay = days(self.get(name, "payment_days"))
            if pay and pay > 60:
                warn(f"{name}: payment after {pay} days is above the usual ceiling of 60 (Directive 2011/7/EU, Art. 3(5)): references/late-payment.md")
            elif pay and pay > 30:
                warn(f"{name}: payment after {pay} days. Check the national limit when a large company buys from a small one: references/late-payment.md")
        # the reminder period is part of the time until silence counts as acceptance
        first, more = (days(self.get("statement-of-work", name)) for name in ("acceptance_days", "reminder_acceptance_days"))
        test = (first or 0) + (more or 0)
        if test > 30:
            total = f"{first or 0} days and {more or 0} more after the reminder make {test} days until acceptance"
            polish = "statement-of-work" in self.polish or self.get("statement-of-work", "law") == "pl"
            if (first or 0) > 30 and polish:
                error("statement-of-work: more than 30 days for acceptance is not allowed in Poland (Act on excessive delays, Art. 9(1))")
            elif polish:
                error(f"statement-of-work: {total}. Poland allows 30 at most (Act on excessive delays, Art. 9(1)). Shorten one of the two")
            else:
                warn(f"statement-of-work: {total}. Above 30 only if expressly agreed and not grossly unfair to the supplier (Directive 2011/7/EU, Art. 3(4)); in Poland not allowed")
        if self.get("statement-of-work", "ownership") == "customer":
            warn("statement-of-work: rights are transferred. A click or a simple electronic signature may not be enough: references/form-and-signature.md, section 3")
        if self.get("saas-agreement", "data_act"):
            notice, keep = days(self.get("saas-agreement", "switch_notice")), days(self.get("saas-agreement", "retrieval_days"))
            if notice and notice > 62:
                error("saas-agreement: the notice period for switching is above two months (Data Act Art. 25(2)(d))")
            if keep is not None and keep < 30:
                error("saas-agreement: less than 30 days to retrieve data (Data Act Art. 25(2)(g))")
            if self.get("saas-agreement", "early_exit") == "charge" and "order-form" not in self.each:
                warn("saas-agreement: an early termination charge must be stated before signing (Data Act Art. 29(4)); there is no order form in the pack")
        if self.get("saas-agreement", "law") == "de":
            warn("saas-agreement: German law. A sum in a clause used for many customers may not hold. Negotiate it and keep the record: references/liability-and-caps.md")
        if self.get("saas-agreement", "gross_unlimited") is False and self.get("saas-agreement", "law") in ("fr", "ee"):
            warn("saas-agreement: gross negligence is inside the cap. In France and Estonia that is likely to fail: references/liability-and-caps.md")
        notice, leave = days(self.get("saas-agreement", "price_notice_days")), days(self.get("saas-agreement", "price_exit_days"))
        if notice and leave and leave > notice:
            error("saas-agreement: the customer could still leave after the renewal at the new price (price_exit_days is above price_notice_days)")
        limit = hours(self.get("saas-agreement", "incident_hours"))
        if limit and limit > 72:
            warn("saas-agreement: more than 72 hours to report an incident. The customer may itself have 72 hours (GDPR Art. 33(1))")
        cap, worth = money(self.get("saas-agreement", "liability_cap")), money(self.get("order-form", "contract_total"))
        if cap and worth and cap[0] == worth[0] and cap[1] < worth[1]:
            warn(f"saas-agreement: the liability limit ({cap[1]:,}) is below the fees for the first term ({worth[1]:,}). Expect a discussion")
        if self.get("sla", "promise") == "binding":
            level = self.get("sla", "availability")
            warn(f"sla: {level}% is a promise. Run scripts/sla_calc.py history on your real outages before you sign")
            if any(self.number(c.get("below")) > self.number(level) for c in self.get("sla", "credits") or []):
                error("sla: a credit starts above the promised availability")
        if self.get("sla", "oncall"):
            warn("sla: on-call day and night is promised. Name the people who do it")
        for name in ("pilot-agreement", "statement-of-work"):
            if self.get(name, "criteria") and len(self.get(name, "criteria")) > 4:
                warn(f"{name}: more than four success measures. Two or three are enough")

    def check_signature(self, error, warn):
        """Polish law: the choice of court and the advance consent to a new contract partner need written form."""
        names = [n for n in ("nda", "design-partner-letter", "pilot-agreement", "saas-agreement") if n in self.polish]
        simple = [n for n in names if self.get(n, "signature") == "electronic"]
        registers = [str((self.data.get(side) or {}).get("register") or "") for side in ("ours", "theirs")]
        both = all(re.search(r"\bKRS\b|\bCEIDG\b", text, re.I) for text in registers)
        how = "Sign by hand or with a qualified electronic signature and set signature to \"qualified\": references/form-and-signature.md, section 3"
        if simple and both:
            error(f"{', '.join(simple)}: both companies are in a Polish register, and between them the choice of court needs written form (KPC Art. 46 § 1). {how}")
        elif simple:
            warn(f"{', '.join(simple)}: an ordinary electronic signature is not written form. If both companies are Polish, the choice of court may fail (KPC Art. 46 § 1). {how}")
        if "saas-agreement" in simple:
            warn("saas-agreement: with an ordinary electronic signature the consent to a buyer of your business is only promised, not given (Civil Code Arts 519, 522)")
        if set(names) - set(simple):
            warn("Polish law: ink or a qualified electronic signature is planned. Check before the day of signing that both signatories have one")

    @staticmethod
    def number(text):
        match = re.search(r"\d+(?:[.,]\d+)?", str(text or ""))
        return Decimal(match[0].replace(",", ".")) if match else Decimal(0)

    def check_documents(self, error, warn):
        listed = [(str(d.get("name") or ""), str(d.get("version") or "")) for d in self.get("order-form", "contract_documents") or []]
        has = lambda *words: next((d for d in listed if any(w in d[0].lower() for w in words)), None)
        if "order-form" in self.each:
            level = has("service level", "sla", "poziom")
            if self.get("saas-agreement", "sla") == "yes" and not level:
                error("order-form: the agreement refers to a service level agreement, but the list of documents does not contain it")
            if self.get("saas-agreement", "sla") == "no" and "sla" in self.each:
                error("saas-agreement: says that no availability is promised, but there is an SLA in the pack")
            if level and "sla" not in self.each:
                warn(f"order-form: lists '{level[0]}', which is not in this pack. Attach it")
            if level and self.get("sla", "sla_version") not in (None, level[1]):
                error(f"order-form: lists the SLA as version '{level[1]}', the SLA says '{self.get('sla', 'sla_version')}'")
            if self.get("order-form", "personal_data") and not has("data processing", "dpa", "przetwarzani", "auftragsverarbeitung", "verwerk", "traitement"):
                error("order-form: personal data is processed, but no data processing agreement is in the list (GDPR Art. 28(3)): skill data-processing-agreement")
        if "saas-agreement" in self.each and "order-form" not in self.each:
            warn("the subscription agreement needs an order form: without one nothing is ordered")
        if "dpa" in self.each:
            for main, key, what in (("incident_hours", "breach_hours", "hours to report an incident"), ("retrieval_days", "export_days", "days to fetch the data after the end"),
                                    ("raised_cap_text", "data_cap", "limit of liability for data")):
                one, two = self.get("saas-agreement", main), self.get("dpa", key)
                if one is not None and two is not None and str(one) != str(two):
                    warn(f"dpa: {what}: '{two}', but the subscription agreement says '{one}'. Use one value")
        needs = [name for name in self.each if self.get(name, "dpa_date") and (self.get(name, "personal_data") or self.get(name, "pilot_data") == "personal")]
        for name in needs if "dpa" not in self.each else []:
            warn(f"{name}: refers to a data processing agreement dated {self.get(name, 'dpa_date')}. It is made with the skill data-processing-agreement and signed first")

    # ------------------------------------------------------------ one page

    def commitments(self):
        """(date or None, who, what, document) for everything somebody has to do by a day."""
        rows, ours, theirs = [], self.either("ours.short"), self.either("theirs.short")

        def add(name, value, who, what):
            if value:
                rows.append((as_date(value), str(value), who, what, name))
        if "design-partner-letter" in self.each:
            n = "design-partner-letter"
            add(n, self.get(n, "start_date"), ours, "gives access to the product")
            add(n, self.get(n, "end_date"), "both", "the partnership ends by itself")
            if self.get(n, "later_price"):
                add(n, self.get(n, "offer_until"), ours, f"keeps the offered price open: {self.get(n, 'later_price_text')}")
        if "pilot-agreement" in self.each:
            n = "pilot-agreement"
            add(n, self.get(n, "setup_date"), ours, "service is set up")
            for item in self.get(n, "inputs") or []:
                add(n, item.get("when"), theirs, f"provides: {item.get('what')}")
            add(n, self.get(n, "start_date"), "both", "the pilot starts")
            add(n, self.get(n, "invoice_date"), ours, f"sends the invoice for {self.get(n, 'pilot_fee')}")
            add(n, self.get(n, "review_date"), "both", f"review meeting with {self.get(n, 'decision_maker')}")
            add(n, self.get(n, "end_date"), "both", "the pilot ends by itself")
            add(n, self.get(n, "decision_date"), theirs, f"says whether it continues. The price of {self.get(n, 'price_after')} is held until then")
        if "order-form" in self.each:
            n = "order-form"
            add(n, self.get(n, "start_date"), ours, "service is available")
            add(n, self.get(n, "start_date"), ours, f"invoices: {self.get(n, 'billing')}")
            end = as_date(self.get(n, "end_date"))
            if self.get(n, "discount"):
                add(n, self.get(n, "discount_end"), "both", "the discount ends")
            if end and self.get(n, "renewal") == "auto":
                last = end - timedelta(days=days(self.get(n, "renewal_notice_days")) or 0)
                remind = last - timedelta(days=days(self.get(n, "reminder_days")) or 0)
                add(n, remind.isoformat(), ours, "reminds the customer of the renewal deadline")
                add(n, last.isoformat(), "both", "last day to say no to the renewal")
                raised = days(self.get("saas-agreement", "price_notice_days"))
                if raised:
                    add("saas-agreement", (end + timedelta(days=1) - timedelta(days=raised)).isoformat(), ours, "last day to announce a higher price for the next term")
            add(n, self.get(n, "end_date"), "both", "the first term ends" + (f" and renews for {self.get(n, 'renewal_period')}" if self.get(n, "renewal") == "auto" else " and nothing renews"))
        if "statement-of-work" in self.each:
            n = "statement-of-work"
            for item in self.get(n, "deliverables") or []:
                add(n, item.get("due"), ours, f"hands over: {item.get('name')}")
        if "amendment" in self.each:
            n = "amendment"
            add(n, self.get(n, "effective_date"), "both", "the changes apply")
            if self.get(n, "term_extended"):
                add(n, self.get(n, "new_end_date"), "both", "the extended term ends")
        return sorted(rows, key=lambda r: (r[0] is None, r[0] or date.max))

    def either(self, key):
        return next((v for v in (self.get(name, key) for name in self.each) if v), "[name]")

    def summary(self):
        ours, theirs = self.either("ours.short"), self.either("theirs.short")
        cell = lambda v: str(v).replace("|", "/").replace("\n", " ")
        say = lambda name, template, *keys: template.format(*[self.get(name, k) for k in keys]) if all(self.get(name, k) not in (None, "") for k in keys) else None
        saas, order, sla, sow, pilot, letter = "saas-agreement", "order-form", "sla", "statement-of-work", "pilot-agreement", "design-partner-letter"
        monies = [say(order, "First term: {} plus VAT, payable within {} days", "contract_total", "payment_days"),
                  say(sow, "Work: {} plus VAT", "sow_total") if self.get(sow, "pricing") == "fixed" else say(sow, "Work: {} per day, estimate {} days", "day_rate", "estimate_days"),
                  say(pilot, "Pilot: {} plus VAT, payable within {} days", "pilot_fee", "payment_days"),
                  say(letter, "Design partnership: {} plus VAT", "partner_fee") if self.get(letter, "fee") == "discounted" else ("Design partnership: free of charge" if letter in self.each else None),
                  say(saas, "Price increase at renewal: at most {}", "price_increase_limit")]
        promises = [say(sla, "Availability of {}% in each calendar month, measured by {}", "availability", "measured_by") if self.get(sla, "promise") == "binding" else say(sla, "Availability of {}% as a goal, without credits", "availability"),
                    say(sla, "Support: {}", "support_hours"),
                    f"First answer to a fault: {', '.join('level ' + str(s.get('level')) + ' within ' + str(s.get('response')) for s in self.get(sla, 'severities') or [])}" if sla in self.each else None,
                    say(saas, "Tell the customer about a security incident within {} hours", "incident_hours"),
                    say(pilot, "Tell the customer about a security incident within {} hours", "incident_hours"),
                    "Never train AI models with the customer's data" if self.get(saas, "training") == "never" or pilot in self.each or letter in self.each else None,
                    say(saas, "Announce a change that takes something away {} days ahead", "change_notice_days"),
                    say(saas, "Let the customer leave at any time (notice: {}) and move the data within 30 days, free of charge", "switch_notice") if self.get(saas, "data_act") else None,
                    say(saas, "Keep the data ready for {} days after the end, then erase it, backups within {} days", "retrieval_days", "backup_days"),
                    say(sow, "Repair faults in the finished work for {}", "warranty_period"),
                    say(pilot, "Answer questions within {} and send figures every {}", "reply_time", "report_rhythm"),
                    say(letter, "Answer within {}", "reply_time"),
                    say(order, "Special terms: {}", "special_terms_text") if self.get(order, "special_terms") else None]
        wrong = [say(saas, "Limit of liability in ordinary cases: {}", "liability_cap"),
                 say(saas, "Higher limit for data, confidentiality and third-party claims: {}", "raised_cap_text") if self.get(saas, "raised_cap") else None,
                 say(pilot, "Limit of liability in the pilot: {}", "liability_cap"), say(letter, "Limit of liability in the design partnership: {}", "liability_cap") if self.get(letter, "law") != "de" else None,
                 "No limit: intent, injury to people, and what the law does not let you limit" + (". Gross negligence is unlimited too" if self.get(saas, "gross_unlimited") or self.get(saas, "law") == "de" or pilot in self.each or letter in self.each else "") if {saas, pilot, letter} & set(self.each) else None,
                 f"Largest service credit: {max(self.number(c.get('credit')) for c in self.get(sla, 'credits'))}% of the monthly fee" if self.get(sla, "promise") == "binding" and self.get(sla, "credits") else None,
                 f"Law: {'Polish' if self.polish else self.either('governing_law')}. Courts: {self.either('courts')}"]
        block = lambda title, lines: [f"## {title}", ""] + [f"- {cell(l)}" for l in lines if l] + [""] if any(lines) else []
        out = ["Status: draft. Not reviewed by a lawyer. Do not publish, sign or file before review.", "", f"# What we commit to: {ours} and {theirs}", "",
               "Internal. Made from the data of the contracts. The signed contracts count, not this page.", "",
               f"Documents: {', '.join(self.templates)}. Person who keeps this list: [name].", "", "## Dates", "", "| Date | Who | What | Document |", "|---|---|---|---|"]
        out += [f"| {day.isoformat() if day else cell(raw)} | {cell(who)} | {cell(what)} | {name} |" for day, raw, who, what, name in self.commitments()] + [""]
        out += block("Money", monies) + block(f"What {ours} promises all the time", promises) + block("If it goes wrong", wrong)
        out += block("Still to settle before signing", [f"{'Error' if kind == 'error' else 'Check'}: {line}" for kind, lines in (("error", self.errors), ("warning", self.warnings)) for line in lines])
        return "\n".join(out).rstrip() + "\n"

    def show(self):
        for line in self.errors:
            print(f"error:   {line}")
        for line in self.warnings:
            print(f"check:   {line}")
        print(f"{len(self.templates)} documents, {len(self.errors)} errors, {len(self.warnings)} points to check")

    def render(self, out, options, final):
        if final:
            status = self.data.get("_status") or {}
            if not (status.get("reviewed_by") and status.get("reviewed_on")):
                self.errors.append("nobody is named as the reviewer (_status.reviewed_by and _status.reviewed_on)")
            if self.errors:
                self.show()
                raise Problem("not final yet: settle the errors first")
        out = Path(out)
        if (out / self.path.name).resolve() == self.path.resolve():
            raise Problem("--out is the folder of the deal file; choose a folder of its own, such as pack")
        out.mkdir(parents=True, exist_ok=True)
        failed = False
        for name, template in self.templates.items():
            data = out / f"{name}.json"
            data.write_text(json.dumps(self.each[name], indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            if template.resolve().parent == out.resolve():
                raise Problem("--out holds a template; choose another folder")
            run = subprocess.run([sys.executable, str(self.script), "render", str(template), str(data), "--out", str(out / name)] + options + (["--final"] if final else []),
                                 capture_output=True, text=True)
            print(run.stdout.strip())
            if run.returncode:
                failed = True
                print(f"{name}: {run.stderr.strip()}", file=sys.stderr)
        page = out / "what-we-commit-to.md"
        page.write_text(self.summary(), encoding="utf-8")
        print(f"wrote {page}")
        return failed


def compare(paths):
    document, _ = tool()
    files = {path: document.read_data(path) for path in paths}
    bad = 0
    for key in SHARED:
        seen = {}
        for path, data in files.items():
            value = document.lookup(data, key)
            if value is not None:
                seen.setdefault(str(as_date(value) or " ".join(str(value).split())), []).append(Path(path).name)
        if len(seen) > 1:
            bad += 1
            print(f"differs: {key}: " + "; ".join(f"'{v}' in {', '.join(names)}" for v, names in seen.items()))
    print(f"{len(files)} files compared, {bad} differences")
    return 1 if bad else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("check", "render"):
        sub = commands.add_parser(name)
        sub.add_argument("deal", help="JSON file of the deal")
        if name == "render":
            sub.add_argument("--out", required=True, help="folder for the documents")
            sub.add_argument("--md", action="store_true")
            sub.add_argument("--pdf", action="store_true")
            sub.add_argument("--docx", action="store_true")
            sub.add_argument("--notes", action="store_true", help="keep the drafting notes, for you and your lawyer only")
            sub.add_argument("--final", action="store_true", help="refuse while there is an error or no reviewer")
    sub = commands.add_parser("compare")
    sub.add_argument("files", nargs="+")
    args = parser.parse_args()
    if args.command == "compare":
        if len(args.files) < 2:
            raise Problem("compare needs two or more files")
        return compare(args.files)
    deal = Deal(args.deal).check()
    if args.command == "check":
        deal.show()
        return 1 if deal.errors else 0
    if args.final and args.notes:
        raise Problem("--final and --notes do not go together: the notes are internal")
    failed = deal.render(args.out, [f"--{o}" for o in ("md", "pdf", "docx", "notes") if getattr(args, o)], args.final)
    deal.show()
    return 1 if failed or deal.errors else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as problem:
        if isinstance(problem, Problem) or type(problem).__name__ == "Problem":
            print(f"deal_pack.py: {problem}", file=sys.stderr)
            sys.exit(2)
        raise
