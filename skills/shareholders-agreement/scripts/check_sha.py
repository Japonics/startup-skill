#!/usr/bin/env python3
"""Find contradictions in a shareholders' agreement data file, a term sheet data file, or between the two.

Usage:
  python3 check_sha.py --sha sha.json
  python3 check_sha.py --term-sheet term-sheet.json
  python3 check_sha.py --sha sha.json --term-sheet term-sheet.json [--json]

It reads the JSON files that fill assets/shareholders-agreement(.pl).html and
../cap-table-and-terms/assets/term-sheet(.pl).html. It does arithmetic and compares
values. It does not judge law, and a clean result is not a legal review.

Exit code: 0 nothing wrong, 1 at least one ERROR, 2 the input cannot be read.
WARN and INFO lines do not change the exit code.
"""
import argparse
import json
import re
import sys

ROLES = {"founder": "founder", "założyciel": "founder", "założycielka": "founder",
         "investor": "investor", "inwestor": "investor", "inwestorka": "investor",
         "pool": "pool", "pula": "pool", "other": "other", "inny": "other", "inna": "other"}

# Share of votes that can change the articles on its own by statute.
# "strict" means the law asks for more than this figure. Open the provision before you rely on the line.
# France is absent: in an SAS the articles set the majority.
ARTICLES = {
    "pl:spzoo": (200 / 3, False, "KSH art. 246 § 1"),
    "pl:psa": (75, False, "KSH art. 300⁹⁸ § 2"),
    "de": (75, False, "GmbHG § 53(2)"),
    "ee": (200 / 3, False, "Commercial Code § 175"),
    "nl": (50, True, "BW 2:231, simple majority unless the articles ask for more"),
    "uk": (75, False, "Companies Act 2006 s.21 and s.283"),
}

SHARED = [
    ("round.amount", "round amount"), ("round.currency", "currency"), ("round.pre_money", "pre-money valuation"),
    ("round.share_price", "price per share"), ("round.new_shares", "number of new shares"),
    ("pool.pct", "pool"), ("preference.type", "liquidation preference"),
    ("preference.multiple", "preference multiple"), ("preference.cap_multiple", "preference cap"),
    ("preference.carve_out", "carve-out before the preference"), ("preference.carve_out_pct", "carve-out percent"),
    ("antidilution.type", "anti-dilution"), ("antidilution.until", "end of anti-dilution"),
    ("antidilution.pay_to_play", "pay-to-play"), ("preemption.days", "days for new shares"),
    ("board.founder_seats", "founder seats"), ("board.investor_seats", "investor seats"),
    ("board.independent", "independent member"), ("board.independent_seats", "independent seats"),
    ("board.observer", "observer"), ("reserved.majority_pct", "reserved matters majority"),
    ("reserved.spend_limit", "spending limit"), ("reserved.debt_limit", "debt limit"),
    ("reserved.related_limit", "related party limit"), ("reserved.pay_limit", "pay limit"),
    ("reserved.answer_days", "days to answer"), ("reserved.silence", "meaning of silence"),
    ("info.period", "reporting period"), ("info.monthly_days", "days for reports"),
    ("info.annual_days", "days for annual accounts"), ("transfer.lock_until", "founder lock-up"),
    ("transfer.founder_free_pct", "free founder sale"), ("rofr.days", "days for first refusal"),
    ("tag.threshold_pct", "tag along threshold"), ("drag.majority_pct", "drag along majority"),
    ("drag.investor_consent", "investor consent to a drag"), ("drag.founder_consent", "founder consent to a drag"),
    ("drag.founder_consent_until", "end of founder consent"), ("drag.min_price", "drag along minimum price"),
    ("drag.currency", "drag along currency"), ("compete.after", "non-compete after leaving"),
    ("compete.after_months", "months of non-compete"), ("warranties.given", "warranties"),
    ("warranties.by", "who gives warranties"), ("warranties.founder_cap", "founder liability cap"),
]
VESTING = [("vesting.months", "vesting months"), ("vesting.cliff_months", "cliff"), ("vesting.step", "vesting step"),
           ("vesting.start", "vesting start"), ("vesting.credit", "vesting credit"),
           ("vesting.unearned_price", "price of unearned shares"), ("vesting.acceleration", "acceleration"),
           ("vesting.double_months", "acceleration window")]


class InputError(Exception):
    pass


RATIOS = {"round.share_price", "pool.pct", "preference.multiple", "preference.cap_multiple", "preference.carve_out_pct",
          "reserved.majority_pct", "transfer.founder_free_pct", "tag.threshold_pct", "drag.majority_pct", "percent"}
FIGURE = r"-?\d[\d\s.,'\u00a0\u202f]*"
MONEY = {"zł": "pln", "€": "eur", "euro": "eur", "£": "gbp", "$": "usd"}


def number(value, small=False):
    """Read 420,000 / 420 000 / 5.00 / 12,5 / 8.000.000 / 30 000 zł. None if there is no single clear number.

    1.250 or 1,250 is read as a thousand and more in a count or an amount. In a price per share, a
    multiple or a percentage (small=True) it can mean two numbers, so it is refused: see unclear().
    """
    if isinstance(value, bool) or value is None:
        return None
    if isinstance(value, (int, float)):
        return float(value)
    found = re.findall(FIGURE, str(value))
    if len(found) != 1:
        return None
    text = re.sub(r"[\s'\u00a0\u202f]", "", found[0]).rstrip(".,")
    if small and unclear(value):
        return None
    for mark in ",.":
        other = "." if mark == "," else ","
        if text.count(mark) > 1 or (mark in text and other in text and text.rfind(mark) < text.rfind(other)):
            text = text.replace(mark, "")
    mark = "," if "," in text else "."
    if text.count(mark) == 1:
        head, tail = text.split(mark)
        whole = len(tail) == 3 and head.lstrip("-") not in ("", "0") and len(head.lstrip("-")) <= 3
        text = head + tail if whole else head + "." + tail
    try:
        return float(text)
    except ValueError:
        return None


def unclear(value):
    """True for text such as 1.250 or 1,250, which can mean two numbers."""
    found = re.findall(FIGURE, value) if isinstance(value, str) else []
    text = re.sub(r"[\s'\u00a0\u202f]", "", found[0]).rstrip(".,") if len(found) == 1 else ""
    return bool(re.fullmatch(r"-?[1-9]\d{0,2}[.,]\d{3}", text))


def get(data, path):
    for part in path.split("."):
        if not isinstance(data, dict) or part not in data:
            return None
        data = data[part]
    return data


def num(data, path):
    return number(get(data, path), path in RATIOS)


def show(value):
    return f"{value:,.2f}".rstrip("0").rstrip(".")


def close(a, b, relative=0.0005, absolute=0.0):
    return abs(a - b) <= max(absolute, relative * max(abs(a), abs(b)))


def load(path):
    try:
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
    except OSError as error:
        raise InputError(f"cannot open {path}: {error.strerror}")
    except (json.JSONDecodeError, UnicodeDecodeError) as error:
        raise InputError(f"{path} is not valid JSON: {error}")
    if not isinstance(data, dict):
        raise InputError(f"{path} must hold one JSON object")
    return data


class Report:
    def __init__(self):
        self.lines = []

    def add(self, level, where, text):
        self.lines.append({"level": level, "where": where, "text": text})


def rows(data, key, shares, percent, report, label):
    """Return [(name, role, shares)] and check the sum and each printed percent."""
    items = get(data, key)
    if not isinstance(items, list) or not items:
        report.add("ERROR", label, f"the list '{key}' is missing or empty, so shares cannot be checked")
        return []
    out = []
    for position, item in enumerate(items, 1):
        if not isinstance(item, dict):
            raise InputError(f"{key}, row {position}: expected an object with name, kind and shares")
        name = item.get("name") or f"row {position}"
        role = ROLES.get(str(item.get("kind", "")).strip().lower())
        count = number(item.get(shares))
        if role is None:
            report.add("WARN", label, f"{name}: role '{item.get('kind')}' is not known. Use founder, investor, pool or other "
                                      "(założyciel, inwestor, pula, inny). Treated as other")
            role = "other"
        if count is None or count < 0:
            report.add("ERROR", label, f"{name}: '{shares}' is not a usable number: {item.get(shares)!r}")
            continue
        out.append((name, role, count, number(item.get(percent), True)))
    total = sum(row[2] for row in out)
    if len(out) != len(items) or not total:
        report.add("ERROR", label, f"the list '{key}' is not usable as it stands, so checks that need it were skipped")
        return []
    for name, _, count, printed in out:
        real = 100 * count / total
        if printed is None:
            report.add("WARN", label, f"{name}: no percent given, the shares make {show(real)}")
        elif abs(printed - real) > 0.1:
            report.add("ERROR", label, f"{name}: the table says {show(printed)} percent, the shares make {show(real)}")
    return [row[:3] for row in out]


def check_round(data, table_before, table_after, report, label):
    amount, pre, price, new = (num(data, "round." + k) for k in ("amount", "pre_money", "share_price", "new_shares"))
    post = num(data, "round.post_money")
    if None not in (amount, pre, post) and not close(pre + amount, post):
        report.add("ERROR", label, f"post-money is {show(post)}, but pre-money plus the round is {show(pre + amount)}")
    if None not in (amount, price, new) and abs(price * new - amount) > max(price, 0.005 * amount):
        report.add("ERROR", label, f"{show(new)} shares at {show(price)} cost {show(price * new)}, not {show(amount)}")
    before = sum(r[2] for r in table_before) if table_before else None
    after = sum(r[2] for r in table_after) if table_after else None
    if before is None and after is not None and new is not None:
        before = after - new
    if before and None not in (pre, price) and not close(pre / before, price, 0.005):
        report.add("ERROR", label, f"pre-money divided by {show(before)} shares before the round gives {show(pre / before)} "
                                   f"per share, the document says {show(price)}. Check whether the pool or convertibles are counted")
    if table_before and after is not None and new is not None and abs(after - before - new) > 0.5:
        report.add("WARN", label, f"the table grows by {show(after - before)} shares, the round issues {show(new)}. "
                                  "Right only if convertibles or a larger pool explain the rest")


def check_pool(data, table, report, label):
    want = num(data, "pool.pct")
    total = sum(r[2] for r in table)
    if want is None or not total:
        return
    real = 100 * sum(r[2] for r in table if r[1] == "pool") / total
    if abs(real - want) > 0.1:
        report.add("ERROR", label, f"the pool clause says {show(want)} percent, the table shows {show(real)}")


def check_votes(data, table, report, label):
    voters = [r for r in table if r[1] != "pool" and r[2] > 0]
    total = sum(r[2] for r in voters)
    if not total:
        return
    votes = [(name, role, 100 * count / total) for name, role, count in voters]
    report.add("INFO", label, "votes without the unissued pool, one vote per share: "
               + ", ".join(f"{n} {show(v)}" for n, _, v in votes))
    founders = sum(v for _, r, v in votes if r == "founder")
    investors = sum(v for _, r, v in votes if r == "investor")
    for path, title in (("drag.majority_pct", "drag along"), ("reserved.majority_pct", "reserved matters")):
        level = num(data, path)
        if level is None:
            continue
        if not 0 < level <= 100:
            report.add("ERROR", label, f"{title}: a majority of {show(level)} percent is impossible")
            continue
        consent = {
            "drag along": [w for w, k in (("the investors", "drag.investor_consent"), ("the founders", "drag.founder_consent"))
                           if get(data, k) is True],
            "reserved matters": (["the investors"] if label == "term sheet" or get(data, "has_investor") else ["the founders (part B only)"])
            + (["the founders"] if get(data, "reserved.founder_consent") is True else []),
        }[title]
        extra = f" The text also asks for consent of {' and '.join(consent)}, which softens this" if consent else ""
        if level <= 50:
            report.add("WARN", label, f"{title}: {show(level)} percent is not more than half, so two opposite groups can both reach it")
        for name, _, share in votes:
            if share >= level - 1e-9 and len(votes) > 1:
                report.add("WARN", label, f"{title}: {name} alone has {show(share)} percent of votes and always meets the "
                                          f"{show(level)} percent majority.{extra}")
        blockers = [(n, s) for n, _, s in votes if 100 - s < level - 1e-9]
        if len(votes) > 1 and len(blockers) == len(votes):
            report.add("WARN", label, f"{title}: {show(level)} percent needs every single shareholder. Even the smallest one can stop it")
        else:
            for name, share in blockers:
                if share < level - 1e-9:
                    report.add("WARN" if share < 25 else "INFO", label,
                               f"{title}: {name} with {show(share)} percent can stop it alone")
        if founders and investors:
            if investors >= level - 1e-9 and founders and title == "drag along" and get(data, "drag.founder_consent") is not True:
                report.add("WARN", label, "drag along: the investors can sell the company without any founder")
            if founders >= level - 1e-9 and title == "drag along" and get(data, "drag.investor_consent") is not True:
                report.add("INFO", label, "drag along: the founders together can sell the company without the investor")
    country = str(get(data, "country") or "").lower()
    if country == "pl":
        country = f"pl:{get(data, 'legal_form') or 'spzoo'}"
    rule = ARTICLES.get(country)
    level = num(data, "reserved.majority_pct")
    if rule:
        need, strict, source = rule
        if level is not None and (level < need - 0.5):
            report.add("INFO", label, f"reserved matters: {show(level)} percent is below the statutory majority for the articles "
                                      f"({show(need)} percent, {source}). The higher one applies to changes of the articles")
        for name, role, share in votes:
            if len(votes) > 1 and (share > need if strict else share >= need - 1e-9):
                report.add("WARN", label, f"{name} alone has {show(share)} percent and can change the articles by statute ({source}). "
                                          "Protection of the others must stand in the articles themselves")
    elif country == "fr":
        report.add("INFO", label, "France: the majority for the articles comes from the statuts. Compare them by hand")
    tag = num(data, "tag.threshold_pct")
    if tag is not None:
        if not 0 <= tag < 100:
            report.add("ERROR", label, f"tag along: a threshold of {show(tag)} percent is impossible")
        elif tag > 50:
            report.add("WARN", label, f"tag along starts only above {show(tag)} percent: control can change hands without it")


def check_terms(data, table, report, label, investor):
    kind = get(data, "preference.type")
    multiple, amount = num(data, "preference.multiple"), num(data, "round.amount")
    if not investor:
        if kind not in (None, "none"):
            report.add("WARN", label, "there is no investor, but a liquidation preference is set. The text leaves it out")
        if get(data, "antidilution.type") not in (None, "none"):
            report.add("WARN", label, "there is no investor, but anti-dilution is set. The text leaves it out")
        return
    if kind in ("participating", "capped"):
        report.add("WARN", label, f"the preference is {kind}: the investor is paid back first and then shares in the rest as well. "
                                  "Show the founders the result in money before they agree")
    if kind and kind != "none":
        if multiple is None:
            report.add("ERROR", label, "a preference is set without a multiple")
        elif multiple > 1:
            report.add("WARN", label, f"the preference is {show(multiple)} times the investment, more than the money paid in")
        cap = num(data, "preference.cap_multiple")
        if kind == "capped" and (cap is None or multiple is not None and cap <= multiple):
            report.add("ERROR", label, "the cap must be a number above the preference multiple, or it does nothing")
        carve = num(data, "preference.carve_out_pct")
        if get(data, "preference.carve_out") is True and carve is not None and not 0 < carve < 100:
            report.add("ERROR", label, f"a carve-out of {show(carve)} percent is impossible")
        price = num(data, "drag.min_price")
        if None not in (multiple, amount, price):
            if get(data, "drag.currency") != get(data, "round.currency"):
                report.add("WARN", label, "the minimum drag price and the round use different currencies, so they were not compared")
            elif price <= multiple * amount:
                report.add("ERROR", label, f"the minimum drag price {show(price)} is not above this round's preference "
                                           f"{show(multiple * amount)}: the founders can be forced to sell for almost nothing")
            else:
                post = num(data, "round.post_money")
                if post is None and num(data, "round.pre_money") is not None:
                    post = num(data, "round.pre_money") + amount
                if post is not None and price < post:
                    report.add("WARN", label, f"the minimum drag price {show(price)} is below today's post-money {show(post)}")
                report.add("INFO", label, "the minimum price was compared with this round only. Add preferences from earlier rounds by hand")
    if get(data, "antidilution.type") == "full_ratchet":
        report.add("WARN", label, "anti-dilution is a full ratchet: one small cheap issue resets the price of the whole investment")
    seats = [num(data, "board." + k) for k in ("founder_seats", "investor_seats")]
    if None not in seats and seats[1] >= seats[0]:
        report.add("WARN", label, f"the investors name {show(seats[1])} Board members and the founders {show(seats[0])}. "
                                  "The founders have no majority there")
    elif None not in seats and get(data, "board.independent") is True:
        neutral = num(data, "board.independent_seats") or 0
        if seats[0] <= seats[1] + neutral:
            report.add("WARN", label, f"the founders name {show(seats[0])} of {show(sum(seats) + neutral)} Board members: with the "
                                      "independent members counted they have no majority there")
    if table and seats[1] and not any(r[1] == "investor" for r in table):
        report.add("ERROR", label, "the investors have Board seats, but nobody in the table is an investor")


def check_vesting(data, on, report, label):
    if not on:
        return
    months, cliff = num(data, "vesting.months"), num(data, "vesting.cliff_months")
    if months is None or months <= 0:
        report.add("ERROR", label, "vesting is on, but its length in months is missing or zero")
    elif cliff is not None and cliff >= months:
        report.add("ERROR", label, f"the cliff ({show(cliff)} months) is not shorter than the vesting ({show(months)} months)")
    if get(data, "vesting.acceleration") == "single":
        report.add("INFO", label, "acceleration on a sale alone (single): buyers often lower the price for it")


def same(a, b, small=False):
    if isinstance(a, bool) or isinstance(b, bool):
        return a is b
    x, y = number(a, small), number(b, small)
    if x is not None and y is not None:
        return close(x, y, 1e-9) and words(a) == words(b)
    return words(a, False) == words(b, False)


def words(value, drop_number=True):
    """The text around the figure, with one spelling for each currency."""
    text = re.sub(FIGURE, " ", str(value)) if drop_number else str(value)
    for sign, code in MONEY.items():
        text = re.sub(rf"\b{sign}\b" if sign.isalpha() else re.escape(sign), f" {code} ", text, flags=re.I)
    return re.sub(r"\s+", " ", text).strip().rstrip(".").lower()


def check_unclear(data, report, label):
    for path in sorted(RATIOS - {"percent"}):
        value = get(data, path)
        if unclear(value):
            digits = re.sub(r"[^\d.,-]", "", value)
            report.add("ERROR", label, f"{path}: '{value}' can mean two numbers. Write {re.sub('[.,]', '', digits)} or "
                                       f"{digits.replace(',', '.').rstrip('0').rstrip('.')}. Checks that need it were skipped")


def compare(sha, sheet, table_sha, table_sheet, report):
    where = "term sheet against agreement"
    keys = list(SHARED)
    place = get(sha, "vesting.place")
    if place == "here" and get(sheet, "vesting.on") is True:
        keys += VESTING
    elif place == "none" and get(sheet, "vesting.on") is True:
        report.add("ERROR", where, "the term sheet has founder vesting, the agreement has none")
    elif place == "here" and get(sheet, "vesting.on") is False:
        report.add("ERROR", where, "the agreement has founder vesting, the term sheet has none")
    elif place == "founders_agreement":
        report.add("INFO", where, "vesting stands in the founders' agreement. Compare it with the term sheet by hand")
    if get(sha, "has_investor") is False:
        report.add("ERROR", where, "the agreement says there is no investor, but there is a term sheet")
        return
    skip = set()
    for block, kinds in (("preference", {"multiple": "none", "cap_multiple": None, "carve_out": "none", "carve_out_pct": None}),
                         ("antidilution", {"until": "none", "pay_to_play": "none"})):
        for key, off in kinds.items():
            if off and get(sha, f"{block}.type") == off and get(sheet, f"{block}.type") == off:
                skip.add(f"{block}.{key}")
    if get(sha, "preference.type") != "capped" and get(sheet, "preference.type") != "capped":
        skip.add("preference.cap_multiple")
    for switch, dependants in (("preference.carve_out", ["preference.carve_out_pct"]), ("board.independent", ["board.independent_seats"]),
                               ("drag.founder_consent", ["drag.founder_consent_until"]), ("compete.after", ["compete.after_months"]),
                               ("warranties.given", ["warranties.by", "warranties.founder_cap"])):
        if not get(sha, switch) and not get(sheet, switch):
            skip.update(dependants)
    if get(sha, "investment_terms") == "separate":
        skip.update(k for k, _ in SHARED if k.startswith("round."))
        report.add("INFO", where, "the investment terms are in a separate agreement. Compare amount and price there")
    absent = []
    for path, title in keys:
        if path in skip:
            continue
        old, new = get(sheet, path), get(sha, path)
        if old in (None, "") and new in (None, ""):
            continue
        if old in (None, "") or new in (None, ""):
            absent.append(f"{title} (only in the {'agreement' if old in (None, '') else 'term sheet'})")
        elif not same(old, new, path in RATIOS):
            report.add("ERROR", where, f"{title}: term sheet {old!s}, agreement {new!s}")
    if absent:
        report.add("INFO", where, "in one document only: " + "; ".join(absent))
    if not table_sha or not table_sheet:
        return
    left = {n.lower(): c for n, r, c in table_sheet if r != "pool"}
    right = {n.lower(): c for n, r, c in table_sha if r != "pool"}
    left["the pool"] = sum(c for _, r, c in table_sheet if r == "pool")
    right["the pool"] = sum(c for _, r, c in table_sha if r == "pool")
    for name in sorted(set(left) | set(right)):
        a, b = left.get(name), right.get(name)
        if a is None or b is None:
            report.add("ERROR", where, f"{name}: in the table of the {'agreement' if a is None else 'term sheet'} only")
        elif abs(a - b) > 0.5:
            report.add("ERROR", where, f"{name}: {show(a)} shares after the round in the term sheet, {show(b)} in the agreement")


def names_match(data, table, report, label):
    if not table:
        return
    listed = {n.lower() for n, r, _ in table if r != "pool"}
    parties = {str(p.get("name", "")).lower(): p.get("name") for key, on in
               (("founders", True), ("investors", get(data, "has_investor")), ("others", get(data, "has_others")))
               if on for p in (get(data, key) or []) if isinstance(p, dict)}
    for low, name in parties.items():
        if low not in listed:
            report.add("ERROR", label, f"{name} signs the agreement but is not in the shareholding table")
    for name, role, _ in table:
        if role != "pool" and name.lower() not in parties:
            report.add("ERROR", label, f"{name} has shares in the table but does not sign the agreement")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--sha", help="JSON data of the shareholders' agreement")
    parser.add_argument("--term-sheet", help="JSON data of the term sheet")
    parser.add_argument("--json", action="store_true", help="print the findings as JSON")
    args = parser.parse_args()
    if not args.sha and not args.term_sheet:
        parser.error("give --sha, --term-sheet or both")
    report, table_sha, table_sheet = Report(), [], []
    try:
        sha = load(args.sha) if args.sha else None
        sheet = load(args.term_sheet) if args.term_sheet else None
        if sha is not None:
            if "holders" not in sha:
                raise InputError(f"{args.sha} has no 'holders' list. Is it the data of the shareholders' agreement?")
            label = "agreement"
            investor = get(sha, "has_investor") is True
            table_sha = rows(sha, "holders", "shares", "percent", report, label)
            names_match(sha, table_sha, report, label)
            if investor and get(sha, "investment_terms") != "separate":
                check_round(sha, None, table_sha, report, label)
            check_pool(sha, table_sha, report, label)
            check_votes(sha, table_sha, report, label)
            check_unclear(sha, report, label)
            check_terms(sha, table_sha, report, label, investor)
            check_vesting(sha, get(sha, "vesting.place") == "here", report, label)
            if get(sha, "vesting.place") == "founders_agreement" and get(sha, "founders_agreement.status") != "kept":
                report.add("ERROR", label, "vesting points to the founders' agreement, but that agreement is not kept")
            if get(sha, "vesting.place") == "here" and get(sha, "founders_agreement.status") == "kept":
                report.add("WARN", label, "vesting stands here and the founders' agreement stays in force. Remove its leaver clause, "
                                          "or two prices apply to one exit")
        if sheet is not None:
            if "cap_table" not in sheet:
                raise InputError(f"{args.term_sheet} has no 'cap_table' list. Is it the data of the term sheet?")
            label = "term sheet"
            before = rows(sheet, "cap_table", "before", "before_pct", report, label)
            table_sheet = rows(sheet, "cap_table", "after", "after_pct", report, label)
            check_round(sheet, before, table_sheet, report, label)
            check_pool(sheet, table_sheet, report, label)
            check_votes(sheet, table_sheet, report, label)
            check_unclear(sheet, report, label)
            check_terms(sheet, table_sheet, report, label, True)
            check_vesting(sheet, get(sheet, "vesting.on") is True, report, label)
            if get(sheet, "exclusivity.on") is True and not get(sheet, "exclusivity.until"):
                report.add("ERROR", label, "exclusivity has no end date")
        if sha is not None and sheet is not None:
            compare(sha, sheet, table_sha, table_sheet, report)
    except InputError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    counts = {level: sum(1 for line in report.lines if line["level"] == level) for level in ("ERROR", "WARN", "INFO")}
    if args.json:
        print(json.dumps({"counts": counts, "findings": report.lines}, ensure_ascii=False, indent=2))
    else:
        for level in ("ERROR", "WARN", "INFO"):
            for line in report.lines:
                if line["level"] == level:
                    print(f"{level:5} [{line['where']}] {line['text']}")
        print(f"\n{counts['ERROR']} errors, {counts['WARN']} warnings, {counts['INFO']} notes. "
              "This checks numbers, not law. A lawyer still reads the document.")
    return 1 if counts["ERROR"] else 0


if __name__ == "__main__":
    sys.exit(main())
