#!/usr/bin/env python3
"""Checks the data of an employment contract against the mandatory items and the limits of one country.

    python3 scripts/check_contract.py contract.json --country de
    python3 scripts/check_contract.py umowa.json --country pl --conditions informacja.json
    python3 scripts/check_contract.py contract.json --country nl --contracts 3 --total-months 30
    python3 scripts/check_contract.py non-compete.json --country pl
    python3 scripts/check_contract.py --limits

It reads the JSON files that belong to employment-contract, non-compete and employment-conditions.
Three kinds of lines come out:
  ERROR  an item is missing or a value is outside a statutory limit, with the article
  CHECK  the script cannot decide this: a person has to look
  OK     what was tested and passed (only with --verbose)
Exit code: 0 no error, 1 errors, 2 the file or a number in it cannot be read. No error does not mean the contract is valid.
Collective agreements, minimum wage and case law are not checked. A lawyer in the country checks the result.
The script knows periods and percentages fixed by an act, with the article. An act can be amended: open the article
through references/official-sources.md before you rely on a line. Python 3.9+, standard library only, no network.
"""
import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

COUNTRIES = ("pl", "de", "fr", "nl", "ee", "uk", "other")
ACT = {
    "pl": "KP art. 29 § 1", "de": "NachwG § 2(1)", "fr": "Code du travail Art. R1221-34",
    "nl": "BW 7:655", "ee": "TLS § 5(1)", "uk": "Employment Rights Act 1996 s. 1", "other": "Directive (EU) 2019/1152 Art. 4(2)",
}
# item, keys of which at least one has to be filled, point of Article 4(2) of the directive
ITEMS = [
    ("name of the employer", ["company.name"], "a"),
    ("address of the employer", ["company.address"], "b"),
    ("name of the employee", ["employee.name"], "a"),
    ("place of work", ["place"], "b"),
    ("job title", ["job.title"], "c"),
    ("description of the work", ["job.duties"], "c"),
    ("first working day", ["start"], "d"),
    ("base pay", ["pay_amount"], "k"),
    ("pay frequency", ["pay_frequency"], "k"),
]
ITEMS_EN = [
    ("paid leave", ["leave_days"], "i"),
    ("notice period of the employee", ["notice_employee"], "j"),
    ("notice period of the employer", ["notice_employer"], "j"),
    ("form of notice", ["notice_form"], "j"),
    ("training", ["training"], "h"),
    ("overtime and how it is compensated", ["overtime"], "l"),
    ("social security institutions", ["social_institutions"], "o"),
]
CONDITIONS_PL = [
    ("daily and weekly working time", ["daily_hours", "weekly_hours"], "lit. b"),
    ("overtime rules", ["overtime_approval", "overtime_limit"], "lit. e"),
    ("paid leave", ["leave_days", "leave_rules"], "lit. i"),
    ("labour court for an appeal", ["labour_court"], "lit. j"),
    ("training", ["training"], "lit. k"),
    ("social security institution", ["social_institution"], "pkt 2"),
]
NO_WORK_RULES_PL = [("pay date", ["pay_day"]), ("place and way of payment", ["pay_place"]), ("night time", ["night_hours"]),
                    ("confirming presence", ["presence"]), ("justifying absence", ["absence"])]
LIMITS = """Statutory limits this script applies. Open the article on the day you use one: references/official-sources.md
pl  probation   3 months; 1 or 2 months before a planned fixed term under 6 or under 12 months; one extra month if the work justifies it (KP art. 25)
    fixed term  33 months and 3 contracts in total, with exceptions (KP art. 25[1])
    non-compete separate written agreement, at least 25 percent (KP art. 101[2], 101[3])
de  probation   6 months (BGB § 622(3)), in proportion to a fixed term (TzBfG § 15(3))
    fixed term  without a reason 2 years and 3 extensions, new companies 4 years (TzBfG § 14(2), (2a))
    non-compete 2 years, at least half of the last contractual benefits (HGB §§ 74, 74a; GewO § 110)
fr  probation   indefinite: 2, 3 or 4 months by category (Art. L1221-19); fixed term: 1 day per week of the term, at most 2 weeks up to 6 months, 1 month above (Art. L1242-10)
    fixed term  18 months unless a branch agreement or the case says otherwise (Art. L1242-8-1)
    non-compete money is a condition (case law)
nl  probation   none up to 6 months; 1 month under 2 years; 2 months otherwise (BW 7:652)
    fixed term  3 contracts and 36 months in a chain (BW 7:668a)
    non-compete fixed term: only with written reasons (BW 7:653)
ee  probation   4 months, at most half of a fixed term of up to 8 months (TLS § 10[1])
    fixed term  5 years and a good reason (TLS § 9), chains (TLS § 10)
    non-compete 1 year, monthly compensation, in writing (TLS §§ 23 to 25)
uk  probation   no maximum here; look up the qualifying period for unfair dismissal and decide before it ends (acas.org.uk)
    fixed term  4 years of successive contracts, then permanent unless objectively justified (SI 2002/2034 reg. 8)
all other EU    probation 6 months (Directive (EU) 2019/1152 Art. 8)"""

MONTHS = {}
for number, names in enumerate([
        "january stycznia styczeń", "february lutego luty", "march marca marzec", "april kwietnia kwiecień", "may maja maj",
        "june czerwca czerwiec", "july lipca lipiec", "august sierpnia sierpień", "september września wrzesień",
        "october października październik", "november listopada listopad", "december grudnia grudzień"], 1):
    MONTHS.update({name: number for name in names.split()})
WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "twelve": 12,
         "jeden": 1, "dwa": 2, "dwóch": 2, "trzy": 3, "cztery": 4, "pięć": 5, "sześć": 6}


def get(data, key):
    for part in key.split("."):
        if not isinstance(data, dict):
            return None
        data = data.get(part)
    return data


def filled(value):
    return value is not None and str(value).strip() not in ("", "[]", "{}")


def is_true(value):
    return value is True or str(value).strip().lower() in ("true", "yes", "tak")


def read_date(text):
    text = str(text or "").lower()
    iso = re.search(r"(\d{4})-(\d{2})-(\d{2})", text)
    try:
        if iso:
            return date(*map(int, iso.groups()))
        found = re.search(r"(\d{1,2})\.? +([^\W\d]+) +(\d{4})", text)
        if found and found.group(2) in MONTHS:
            return date(int(found.group(3)), MONTHS[found.group(2)], int(found.group(1)))
    except ValueError:
        pass
    return None


def read_months(text):
    """'6 months' -> 6.0, '2 weeks' -> 0.46, '3 miesiące' -> 3.0. None if it cannot be read."""
    text = str(text or "").lower().strip()
    found = re.search(r"(-?\d[\d.,]*|[^\W\d]+)[ -]+(month|miesi|week|tydz|tygod|day|dni|dzień|year|rok|lat)", text)
    if not found:
        return None
    raw = found.group(1)
    count = WORDS.get(raw) if raw[0].isalpha() else number(raw)
    if count is None:
        return None
    unit = found.group(2)
    if unit in ("month", "miesi"):
        return count
    if unit in ("week", "tydz", "tygod"):
        return count * 7 / 30.4
    return count * 12 if unit in ("year", "rok", "lat") else count / 30.4


class Unclear(ValueError):
    pass


def number(raw):
    """1500, 1500.50, 1500,50, 1 500,50 and 1.500,50 are clear. 1,500 and 1.500 are not, so they are refused."""
    clean = re.sub(r"[\s\u00a0\u202f_']", "", str(raw))
    if not isinstance(raw, (int, float)) and re.fullmatch(r"[-+]?[1-9]\d{0,2}[.,]\d{3}", clean):
        raise Unclear(f"'{raw}' can mean two numbers. Write 1500 or 1500.50, without a thousands separator.")
    if re.fullmatch(r"[-+]?\d*\.?\d+", clean):
        return float(clean)
    if re.fullmatch(r"[-+]?\d+,(\d{1,2}|\d{4,})", clean) or re.fullmatch(r"[-+]?0,\d+", clean):
        return float(clean.replace(",", "."))
    if re.fullmatch(r"[-+]?\d{1,3}(\.\d{3})+,\d+", clean):
        return float(clean.replace(".", "").replace(",", "."))
    if re.fullmatch(r"[-+]?\d{1,3}(,\d{3})+\.\d+", clean):
        return float(clean.replace(",", ""))
    raise Unclear(f"'{raw}' is not a clear number. Write 1500 or 1500.50, without a thousands separator.")


def number_of(value):
    """The first number in a value such as 40, '33,3' or '25 percent'. None if there is none."""
    if isinstance(value, bool) or value is None:
        return None
    if isinstance(value, (int, float)):
        return float(value)
    found = re.search(r"[-+]?\d[\d.,]*", str(value))
    return number(found.group().rstrip(".,")) if found else None


def duration(value):
    """Months from '12', 12, '12 months', '2 years' or '26 weeks'."""
    return read_months(value) if read_months(value) is not None else number_of(value)


def probation_days(text):
    """French fixed terms count probation in days: '10 days' -> 10, '2 weeks' -> 14, '1 month' -> 30."""
    months = read_months(text)
    if months is None:
        return None
    if re.search(r"month|miesi|mois", str(text).lower()):
        return months * 30
    return round(months * 30.4)


def term_months(start, end):
    """Length of a term that includes its last day: 1 January to 30 June is 6."""
    if not start or not end or end < start:
        return None
    whole = (end.year - start.year) * 12 + end.month - start.month
    days = end.day - start.day + 1
    if (date.fromordinal(end.toordinal() + 1).day == 1) and start.day == 1:
        return float(whole + 1)
    return whole + days / 30.4


def show(months):
    return f"{months:.2f}".rstrip("0").rstrip(".") + (" month" if months == 1 else " months")


class Checker:
    def __init__(self, data, country, args):
        self.data, self.country, self.args = data, country, args
        self.lines = []
        self.start, self.end = read_date(data.get("start")), read_date(data.get("fixed_end"))
        self.kind = data.get("contract_type")
        self.term = term_months(self.start, self.end) if self.kind == "fixed" else None

    def add(self, level, text, source=""):
        self.lines.append((level, text, source))

    def error(self, text, source):
        self.add("ERROR", text, source)

    def check(self, text, source=""):
        self.add("CHECK", text, source)

    def ok(self, text, source=""):
        self.add("OK", text, source)

    def need(self, items, source, data=None):
        for item, keys, *point in items:
            empty = [k for k in keys if not filled(get(data or self.data, k))]
            where = source
            if point:
                where = f"{source} {point[0]}".replace("pkt 1 pkt 2", "pkt 2") if source.startswith("KP art. 29 § 3") else self.source(point[0])
            if empty:
                self.error(f"missing: {item} ({', '.join(empty)})", where)
            else:
                self.ok(item, where)

    def source(self, point):
        if self.country in ("pl", "uk"):
            return ACT[self.country]
        directive = f"Directive (EU) 2019/1152 Art. 4(2)({point})"
        return directive if self.country == "other" else f"{directive}; national list: {ACT[self.country]}"

    def limit(self, what, value, maximum, source):
        if value <= 0:
            self.error(f"{what} is {show(value)}: write a length above zero", source)
        elif value > maximum + 1e-6:
            self.error(f"{what} is {show(value)}, the limit is {show(maximum)}", source)
        else:
            self.ok(f"{what}: {show(value)}, limit {show(maximum)}", source)

    def run(self):
        self.items()
        self.dates()
        if self.kind == "fixed":
            self.fixed()
        if self.kind == "probation" or is_true(self.data.get("probation")):
            self.probation()
        if is_true(self.data.get("noncompete")):
            self.noncompete()
        self.hours()

    def items(self):
        act = ACT[self.country]
        self.need(ITEMS, act)
        allowed = ("probation", "fixed", "indefinite") if self.country == "pl" else ("fixed", "indefinite")
        if self.kind not in allowed:
            self.error(f"contract_type is {self.kind!r}, expected one of: {', '.join(allowed)}", act)
        if self.kind == "fixed" and not filled(self.data.get("fixed_end")):
            self.error("missing: end date of the fixed term (fixed_end)", act)
        if self.country == "pl":
            if not filled(self.data.get("date")):
                self.error("missing: date on which the contract is concluded (date)", act)
            if not filled(self.data.get("work_share")):
                self.error("missing: share of full time (work_share)", "KP art. 29 § 1 pkt 4")
            if not self.args.conditions:
                self.check("the information under art. 29 § 3 was not checked: pass its file with --conditions", "KP art. 29 § 3")
            return
        self.need([i for i in ITEMS_EN if not (self.country == "uk" and i[2] == "o")], act)
        if "collective_agreement" not in self.data:
            self.error("missing: whether a collective agreement applies (collective_agreement)", self.source("n"))
        if self.country == "uk":
            self.check("sick pay, other paid leave, pensions and benefits belong in the written statement too", act)
        if self.country == "de" and not filled(self.data.get("challenge_period")):
            self.error("missing: time limit for a claim against dismissal (challenge_period)", "NachwG § 2(1) no. 14")
        pattern = self.data.get("pattern")
        if pattern == "unpredictable":
            self.need([("guaranteed hours", ["guaranteed_hours"]), ("reference hours and days", ["reference_hours"]),
                       ("notice before an assignment", ["assignment_notice"])], act)
        elif not filled(self.data.get("hours_week")):
            self.error("missing: length of the working week (hours_week)", act)

    def dates(self):
        signed = read_date(self.data.get("date"))
        if filled(self.data.get("start")) and not self.start:
            self.check(f"cannot read the start date {self.data.get('start')!r}: write it as 1 February 2027 or 2027-02-01")
        if signed and self.start and signed > self.start:
            late = (signed - self.start).days
            strict = {"pl": "KP art. 29 § 2: in writing, or the terms confirmed in writing, before the person starts",
                      "uk": "Employment Rights Act 1996 s. 1(2): the statement is due when the employment begins"}
            if self.country == "de" and self.kind == "fixed":
                strict["de"] = "TzBfG § 14(4), § 16: without written form before the start the contract is indefinite"
            if self.country in strict:
                self.error("the contract is dated after the first working day", strict[self.country])
            elif late > 7:
                self.error(f"the contract is dated {late} days after the first working day: the main terms are due within 7 days", "Directive (EU) 2019/1152 Art. 5(1)")
            else:
                self.check("the contract is dated after the first working day. The information has 7 days, but probation, a fixed term and a "
                           "non-compete count only from a valid signature, and national law can want some items on day one"
                           + (" (NachwG § 2(1): names, pay and hours)" if self.country == "de" else ""), "Directive (EU) 2019/1152 Art. 5(1)")
        if self.kind == "fixed" and filled(self.data.get("fixed_end")) and self.term is None:
            self.error("the fixed term cannot be calculated: end date unreadable or before the start", ACT[self.country])

    def fixed(self):
        data, country = self.data, self.country
        total = self.args.total_months if self.args.total_months is not None else self.term
        count = self.args.contracts
        if self.args.total_months is None or count is None:
            self.check("earlier fixed-term contracts with this person count too: pass --contracts and --total-months")
        count = count or 1
        reason = filled(data.get("fixed_reason")) and data.get("fixed_reason_given") is not False
        if total is None:
            return
        if country == "pl":
            if is_true(data.get("fixed_exception")):
                if not filled(data.get("fixed_reason")):
                    self.error("the exception needs its reason in the contract (fixed_reason)", "KP art. 29 § 1[1]")
                ground = data.get("fixed_ground")
                if ground not in ("replacement", "seasonal", "term_of_office", "objective"):
                    self.error("name the ground (fixed_ground): replacement, seasonal, term_of_office or objective", "KP art. 25[1] § 4")
                elif ground == "objective":
                    self.check("notify the district labour inspector of the contract and its reasons within 5 working days of signing", "KP art. 25[1] § 5")
                return
            self.limit("total length of fixed-term contracts", total, 33, "KP art. 25[1] § 1")
            if count > 3:
                self.error(f"this is fixed-term contract number {count}, the limit is 3", "KP art. 25[1] § 1 and 3")
        elif country == "de":
            if reason:
                self.check("the reason must be one the law accepts", "TzBfG § 14(1)")
            else:
                maximum = 48 if self.args.new_company else 24
                self.limit("fixed term without a reason", total, maximum, "TzBfG § 14(2a)" if self.args.new_company else "TzBfG § 14(2)")
                if count > 4 and not self.args.new_company:
                    self.error(f"{count - 1} extensions, the limit is 3", "TzBfG § 14(2)")
                self.check("not allowed without a reason if the person ever worked for you before", "TzBfG § 14(2)")
            self.check("both signatures on paper, or qualified electronic ones, before the first day", "TzBfG § 14(4)")
        elif country == "fr":
            if not reason:
                self.error("the precise reason is missing (fixed_reason): the contract counts as indefinite", "Code du travail Art. L1242-12")
            self.limit("total length of the fixed term", total, 18, "Code du travail Art. L1242-8-1, unless a branch agreement or the case sets another")
            self.check("hand the signed contract over within two working days", "Code du travail Art. L1242-13")
        elif country == "nl":
            self.limit("chain of fixed terms", total, 36, "BW 7:668a")
            if count > 3:
                self.error(f"this is fixed-term contract number {count}, the limit is 3", "BW 7:668a")
        elif country == "ee":
            if not reason:
                self.error("a fixed term needs a good reason (fixed_reason)", "TLS § 9")
            self.limit("fixed term", total, 60, "TLS § 9")
            if count > 2:
                self.error(f"this is consecutive contract number {count}: more than two make the contract indefinite", "TLS § 10")
        elif country == "other":
            self.check("limits on successive fixed terms are national: look them up")
        else:
            if count > 1 and total >= 48:
                text = "four years or more on successive fixed terms: the contract counts as permanent unless the last renewal was objectively justified"
                (self.check if reason else self.error)(text + (". Ask the lawyer whether the reason holds" if reason else ""), "SI 2002/2034 reg. 8")
            self.check("the end of a fixed term counts as a dismissal: fair reason and procedure", "gov.uk/fixed-term-contracts")
        if country in ("de", "nl") and data.get("fixed_early_exit") is not True:
            self.check("nobody can give notice before the end date unless the contract says so",
                       "TzBfG § 15(4)" if country == "de" else "BW 7:667(3)")

    def probation(self):
        data, country = self.data, self.country
        length = read_months(data.get("probation_length"))
        if not filled(data.get("probation_length")):
            self.error("missing: length of the probation period (probation_length)", "KP art. 29 § 1 pkt 6" if country == "pl" else ACT[country])
            return
        if length is None:
            self.check(f"cannot read the probation length {data.get('probation_length')!r}: write for example '3 months'")
            return
        if country == "pl":
            maximum, source = 3, "KP art. 25 § 2"
            if is_true(data.get("next_fixed")):
                planned = read_months(data.get("next_fixed_length"))
                if planned is None:
                    self.error("the planned fixed term has to be named (next_fixed_length)", "KP art. 29 § 1 pkt 6 lit. b")
                elif planned < 12:
                    maximum, source = (1 if planned < 6 else 2), "KP art. 25 § 2[2]"
                    if is_true(data.get("probation_extended")):
                        maximum, source = maximum + 1, "KP art. 25 § 2[3]"
                elif is_true(data.get("probation_extended")):
                    self.error("the extra month exists only before a planned fixed term shorter than 12 months", "KP art. 25 § 2[3]")
            elif is_true(data.get("probation_extended")):
                self.error("the extra month exists only before a planned fixed term shorter than 12 months", "KP art. 25 § 2[3]")
            self.limit("probation", length, maximum, source)
            until = read_date(data.get("probation_end"))
            real = term_months(self.start, until)
            if until and real is not None and abs(real - length) > 0.15:
                self.error(f"the dates give {show(real)}, the text says {data.get('probation_length')}", "KP art. 29 § 1 pkt 6")
        elif country == "de":
            self.limit("probation", length, 6, "BGB § 622(3)")
            if self.kind == "fixed":
                self.check("probation must be in proportion to the fixed term and the work", "TzBfG § 15(3)")
        elif country == "fr":
            if self.kind == "fixed":
                if self.term is None:
                    return
                weeks = ((self.end - self.start).days + 1) / 7
                cap = 14 if self.term <= 6 else 30
                maximum, days, source = min(int(weeks), cap), probation_days(data.get("probation_length")), "Code du travail Art. L1242-10"
                if days <= 0:
                    self.error("probation: write a length above zero", source)
                elif days > maximum and days <= min(weeks + 1, cap):
                    self.check(f"probation is {days:g} days in a term of {weeks:.1f} weeks: one day per full week gives {maximum}", source)
                elif days > maximum:
                    self.error(f"probation in this fixed term is {days:g} days, the limit is {maximum} (one day per week, at most "
                               + ("two weeks)" if cap == 14 else "one month)"), source)
                else:
                    self.ok(f"probation: {days:g} days, limit {maximum}", source)
            elif not self.args.category:
                self.check("name the category with --category worker, technician or manager: the limit is 2, 3 or 4 months", "Code du travail Art. L1221-19")
            else:
                self.limit("probation", length, {"worker": 2, "technician": 3, "manager": 4}[self.args.category], "Code du travail Art. L1221-19")
        elif country == "nl":
            if self.kind == "fixed":
                if self.term is None:
                    return
                if self.term <= 6:
                    self.error("no probation is allowed in a contract of six months or less: the clause is void", "BW 7:652")
                    return
                self.limit("probation", length, 1 if self.term < 24 else 2, "BW 7:652")
            else:
                self.limit("probation", length, 2, "BW 7:652")
        elif country == "ee":
            maximum = 4
            if self.kind == "fixed" and self.term and self.term <= 8:
                maximum = min(4, self.term / 2)
            self.limit("probation", length, maximum, "TLS § 10[1]")
        elif country == "uk":
            self.check("no maximum in this script. Open the qualifying period for unfair dismissal for the day the job may end, and decide before it is over", "acas.org.uk/dismissals/unfair-dismissal")
        else:
            self.limit("probation", length, 6, "Directive (EU) 2019/1152 Art. 8(1); national law may be stricter")
        if self.kind == "fixed" and country == "other":
            self.check("probation must be in proportion to the fixed term", "Directive (EU) 2019/1152 Art. 8(2)")

    def noncompete(self):
        data, country = self.data, self.country
        percent, months = number_of(data.get("noncompete_percent")), duration(data.get("noncompete_months"))
        if months is None:
            self.error("the non-compete has no duration (noncompete_months)", "KP art. 101[2] § 1" if country == "pl" else "")
        elif months <= 0:
            self.error(f"the non-compete lasts {show(months)}: write a length above zero, or remove the clause (noncompete_months)", "")
        for key, what in (("noncompete_scope", "activity"), ("noncompete_area", "area"), ("noncompete_reason", "legitimate interest")):
            if not filled(data.get(key)):
                self.error(f"the non-compete does not name the {what} ({key})", "BW 7:653" if country == "nl" and key == "noncompete_reason" else "")
        if country == "pl":
            self.error("a non-compete has to be a separate agreement: use non-compete.pl.html", "KP art. 101[1] § 1, 101[2] § 1")
            return
        if country == "de":
            if percent is None or percent < 50:
                self.error(f"compensation is {percent or 0:g} percent, the minimum is half of the last contractual benefits", "HGB § 74(2), GewO § 110")
            if months and months > 0:
                self.limit("non-compete", months, 24, "HGB § 74a(1), GewO § 110")
            self.check("the employee needs the document with your original signature", "HGB § 74(1)")
        elif country == "ee":
            if months and months > 0:
                self.limit("non-compete", months, 12, "TLS § 24")
            if not percent or percent <= 0:
                self.error("reasonable monthly compensation is required", "TLS § 24")
        elif country == "fr":
            if not percent:
                self.error("a non-compete without compensation is void", "case law, service-public.gouv.fr F1910")
            self.check("compare the amount with the collective agreement")
        elif country == "nl":
            if self.kind == "fixed":
                self.check("fixed term: the contract itself must explain why weighty business interests require it", "BW 7:653(2)")
            self.check("open BW 7:653 on the day of signing: see whether it sets a maximum duration, compensation or a notice before you use the clause", "wetten.overheid.nl")
        else:
            if not percent:
                self.check("a non-compete without compensation: valid in few countries, ask the lawyer")
            self.check("the limits of this clause are national law and case law: the lawyer in the country names them")

    def hours(self):
        hours = number_of(self.data.get("hours_week"))
        if hours and hours > 48:
            self.error(f"{hours:g} hours a week exceed the average limit of 48", "Directive 2003/88/EC Art. 6")
        if self.country == "pl" and is_true(self.data.get("part_time")) and not filled(self.data.get("part_time_limit")):
            self.error("part time: missing the hours above which the overtime supplement is due (part_time_limit)", "KP art. 151 § 5")
        if self.country == "pl" and is_true(self.data.get("remote")) and self.data.get("remote_rules") == "annex":
            self.need([("cost rule for remote work", ["remote_costs", "remote_costs_basis"]), ("contact and presence", ["remote_channel", "remote_presence"]),
                       ("equipment", ["remote_equipment"])], "KP art. 67[20] § 6, 67[24]")

    def conditions(self, data):
        self.need(CONDITIONS_PL, "KP art. 29 § 3 pkt 1", data)
        if not is_true(data.get("work_rules")):
            self.need(NO_WORK_RULES_PL, "KP art. 29 § 3 pkt 1 lit. m", data)
        if is_true(data.get("shifts")) and not filled(data.get("shift_rules")):
            self.error("missing: rules for changing shifts (shift_rules)", "KP art. 29 § 3 pkt 1 lit. f")
        if is_true(self.data.get("remote")):
            if not is_true(data.get("remote")):
                self.error("the contract agrees remote work, the information does not cover it (remote)", "KP art. 67[21] § 1")
            else:
                self.need([("unit and person responsible for remote work", ["remote_unit", "remote_person"])], "KP art. 67[21] § 1", data)
        if self.data.get("contract_type") != data.get("contract_type"):
            self.error("contract and information name different types of contract, so the notice periods are wrong", "KP art. 29 § 3 pkt 1 lit. j")
        settlement = read_months(data.get("settlement_period"))
        if settlement:
            self.limit("settlement period", settlement, 4, "KP art. 129 § 1; longer only by the procedure in art. 129 § 2 and 150 § 3")
        given = read_date(data.get("given_on"))
        if given and self.start and (given - self.start).days > 7:
            self.error("the information is dated more than 7 days after the first working day", "KP art. 29 § 3 pkt 1")

    def separate_noncompete(self):
        self.need([("name of the employer", ["company.name"]), ("name of the employee", ["employee.name"]), ("prohibited activity", ["scope"])], "KP art. 101[1] § 1")
        if is_true(self.data.get("after")):
            percent = number_of(self.data.get("noncompete_percent"))
            self.need([("important information the employee knows", ["secrets"]), ("duration", ["noncompete_months"])], "KP art. 101[2] § 1")
            months = duration(self.data.get("noncompete_months"))
            if filled(self.data.get("noncompete_months")) and (months is None or months <= 0):
                self.error(f"the ban has no usable length: {self.data.get('noncompete_months')!r}", "KP art. 101[2] § 1")
            if percent is None or percent < 25:
                self.error(f"compensation is {percent or 0:g} percent, the minimum is 25 percent", "KP art. 101[2] § 3")
            else:
                self.ok(f"compensation {percent:g} percent", "KP art. 101[2] § 3")
        self.check("signatures by hand or qualified electronic signatures, otherwise the agreement is void", "KP art. 101[3]")


def load(path):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as problem:
        raise SystemExit(f"cannot read {path}: {problem}")
    if not isinstance(data, dict):
        raise SystemExit(f"{path} is not a JSON object")
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("contract", nargs="?", help="JSON data of the contract or of a Polish non-compete agreement")
    parser.add_argument("--country", choices=COUNTRIES, help="country where the person works; default: 'country' in the file")
    parser.add_argument("--conditions", help="Poland: JSON data of employment-conditions.pl")
    parser.add_argument("--category", choices=("worker", "technician", "manager"), help="France: category for the probation limit")
    parser.add_argument("--contracts", type=int, help="number of fixed-term contracts with this person, this one included")
    parser.add_argument("--total-months", type=number, help="length of all fixed-term contracts together, this one included")
    parser.add_argument("--new-company", action="store_true", help="Germany: the company is in its first four years")
    parser.add_argument("--limits", action="store_true", help="print the limits and stop")
    parser.add_argument("--verbose", action="store_true", help="also show what passed")
    args = parser.parse_args()
    if args.limits:
        print(LIMITS)
        return 0
    if not args.contract:
        parser.error("name the JSON file of the contract, or use --limits")
    try:
        data = load(args.contract)
        extra = load(args.conditions) if args.conditions else None
    except SystemExit as problem:
        print(problem, file=sys.stderr)
        return 2
    country = args.country or data.get("country")
    if country not in COUNTRIES:
        parser.error(f"name the country with --country: {', '.join(COUNTRIES)}")
    if "offer_effect" in data:
        parser.error("this is an offer letter: check the contract that follows it")
    if extra and country != "pl":
        parser.error("--conditions is for Poland")
    checker = Checker(data, country, args)
    if "during" in data or "after" in data:
        if country != "pl":
            parser.error("this looks like the Polish non-compete agreement: use --country pl")
        work = [checker.separate_noncompete]
    else:
        work = [checker.run] + ([lambda: checker.conditions(extra)] if extra else [])
    try:
        for step in work:
            step()
    except Unclear as problem:
        print(problem, file=sys.stderr)
        return 2
    errors = sum(1 for level, *_ in checker.lines if level == "ERROR")
    for level in ("ERROR", "CHECK", "OK"):
        for _, text, source in [l for l in checker.lines if l[0] == level]:
            if level != "OK" or args.verbose:
                print(f"{level:5}  {text}" + (f"  [{source}]" if source else ""))
    print(f"\n{country}: {errors} errors, {sum(1 for l in checker.lines if l[0] == 'CHECK')} points for a person to check. "
          "This is not a legal opinion: a lawyer in the country checks the contract before anyone signs.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
