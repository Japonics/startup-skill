#!/usr/bin/env python3
"""Moves agreed terms into the data file of the founders' agreement and tests that file for contradictions.

  agreement_data.py start    assets/founders-agreement.html startup/founders/term-sheet.json startup/founders/agreement.json
  agreement_data.py schedule startup/founders/agreement.json
  agreement_data.py check    startup/founders/agreement.json [--terms startup/founders/term-sheet.json]

start     makes an empty data file for the agreement and copies into it only the points the term sheet marks as agreed.
          It lists what it left out and what still has to be decided. It refuses to overwrite a file.
schedule  works out the annex with earned shares (cliff date, each later year, end) and writes it into the data file.
check     finds contradictions document.py cannot see: stakes that do not add up to 100, a cliff longer than the
          vesting period, a missing category or price, an option that ends before the last buyback can be used,
          a schedule that does not match the terms, a form that cannot work in the country. With --terms it also
          shows where the agreement differs from what the founders agreed.

It covers assets/founders-agreement.html and the Polish version. Standard library only, sends nothing.
It does not say whether a term is fair or lawful: that is the lawyer's work.
Exit code 0: nothing found. 1: contradictions found. 2: a file could not be read or written.
"""
import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

sys.dont_write_bytecode = True
from check_term_sheet import KINDS, SYMBOLIC, AGREED, group, number, rows  # noqa: E402
from vesting_schedule import whole_months  # noqa: E402

MONTHS = {
    "en": ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"],
    "pl": ["stycznia", "lutego", "marca", "kwietnia", "maja", "czerwca", "lipca", "sierpnia", "września", "października", "listopada", "grudnia"],
}
# Point of the term sheet -> keys that mean the same in both documents.
SHARED = {
    "goals": ["goals.aim", "goals.profit", "goals.investors"],
    "roles": ["areas", "roles.board", "roles.signing"],
    "time": ["time"],
    "pay": ["pay.salary", "pay.expenses"],
    "equity": ["equity", "split.reason", "split.review", "split.dilution"],
    "vesting": ["vesting.period", "vesting.cliff", "vesting.start", "vesting.steps"],
    "leaving": ["leaving.window"],
    "rights": ["assets"],
    "decisions": ["decisions.limit"],
    "outside": ["outside.secret", "outside.allowed", "outside.forbidden"],
    "sale": ["sale.lock"],
    "review": ["review.date", "review.events"],
}
# Point -> what the term sheet says in free words and the agreement asks as a decision or a number.
BY_HAND = {
    "vesting": ["vesting.credit", "vesting.part_time", "vesting.sale"],
    "leaving": ["leaving.value", "leaving.buyer", "leaving.payment", "leaving.decider", "leaving.votes"],
    "pay": ["pay.loans"],
    "decisions": ["decisions.all"],
    "deadlock": ["deadlock.pause", "deadlock.outsider", "deadlock.casting", "deadlock.buyout"],
    "outside": ["outside.after", "outside.approach"],
    "sale": ["sale.first_refusal", "sale.tag", "sale.drag"],
    "life": ["life.illness", "life.family"],
}
# Compared as facts. Everything else the two documents share is prose.
FACTS = {"vesting.period", "vesting.cliff", "vesting.start", "vesting.steps", "leaving.window", "sale.lock"}
COLUMNS = {"equity": ("holder", "stake"), "time": ("founder", "hours"), "areas": ("area", "owner")}
EMPLOYEE_BAN = {"pl": "Labour Code Art. 101[2]", "de": "HGB § 74", "fr": "case law, see references/exit-clause-by-country.md",
                "ee": "Employment Contracts Act § 24"}


class Problem(Exception):
    pass


def read(path):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise Problem(f"cannot read {path}: {error}")
    if not isinstance(data, dict):
        raise Problem(f"cannot read {path}: it must hold a JSON object")
    return data


def write(path, data):
    try:
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        Path(path).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    except OSError as error:
        raise Problem(f"cannot write {path}: {error}")


def get(data, key):
    for part in key.split("."):
        data = data.get(part) if isinstance(data, dict) else None
    return None if data == "" else data


def put(data, key, value):
    *path, last = key.split(".")
    for part in path:
        if not isinstance(data.get(part), dict):
            data[part] = {}
        data = data[part]
    data[last] = value


def as_date(value):
    """2027-02-01, '1 February 2027' or '1 lutego 2027 r.'; None for anything else, such as 'when we register'."""
    text = str(value or "").strip().lower()
    match = re.match(r"(\d{4})-(\d\d)-(\d\d)$", text)
    try:
        if match:
            return date(*map(int, match.groups()))
        match = re.match(r"(\d{1,2})\s+(\S+)\s+(\d{4})(\s*(r\.?|roku))?$", text)
        for names in MONTHS.values():
            if match and match.group(2) in names:
                return date(int(match.group(3)), names.index(match.group(2)) + 1, int(match.group(1)))
    except ValueError:
        pass
    return None


def say_date(day, like):
    """Writes a date the way the start date of the vesting is written."""
    text = str(like).lower()
    if re.match(r"\d{4}-", text):
        return day.isoformat()
    if any(name in text for name in MONTHS["pl"]):
        return f"{day.day} {MONTHS['pl'][day.month - 1]} {day.year} r."
    return f"{day.day} {MONTHS['en'][day.month - 1].capitalize()} {day.year}"


def add_months(day, months):
    year, month = divmod(day.year * 12 + day.month - 1 + months, 12)
    for last in (day.day, 30, 29, 28):
        try:
            return date(year, month + 1, last)
        except ValueError:
            continue


def same_person(short, full):
    """'Ada' and 'Ada Example' are the same founder, 'Ada' and 'Adam' are not."""
    one, two = str(short or "").lower().split(), str(full or "").lower().split()
    return bool(one and two) and (one == two[:len(one)] or two == one[:len(two)])


def is_founder(holder, founders):
    return any(same_person(holder, row.get("name")) for row in founders)


def terms_of_vesting(data):
    vesting = group(data, "vesting")
    return number(vesting.get("period")), number(vesting.get("cliff")), as_date(vesting.get("start")), vesting.get("steps")


def credit_of(data, name):
    if data.get("has_credit") is not True:
        return 0
    return int(next((number(row.get("months")) or 0 for row in rows(data, "credits") if same_person(name, row.get("founder"))), 0))


def earned(shares, months, credit, period, cliff, steps):
    """Whole shares earned after a number of full months. The credit counts towards the cliff as well."""
    counted = months + credit
    if counted < cliff:
        return 0
    if steps == "quarterly" and counted < period:
        counted = cliff + (counted - cliff) // 3 * 3
    return int(shares) * int(min(counted, period)) // int(period)


def make_schedule(data):
    period, cliff, start, steps = terms_of_vesting(data)
    if not period or cliff is None or not start:
        raise Problem("vesting.period and vesting.cliff must be numbers and vesting.start a date such as 1 February 2027")
    founders, result = rows(data, "founders"), []
    for row in rows(data, "equity"):
        shares = number(row.get("shares"))
        if not is_founder(row.get("holder"), founders):
            continue
        if not shares:
            raise Problem(f"equity: the number of shares of {row.get('holder')} is missing")
        credit = credit_of(data, row.get("holder"))
        marks = sorted({max(0, int(cliff) - credit)} | {m for m in range(12, int(period), 12) if m + credit > cliff and m + credit < period}
                       | {max(0, int(period) - credit)})
        for months in marks:
            have = earned(shares, months, credit, period, cliff, steps)
            result.append({"founder": row["holder"], "date": say_date(add_months(start, months), group(data, "vesting")["start"]),
                           "earned": have, "unearned": int(shares) - have})
    if not result:
        raise Problem("no founder found in the equity table: names in 'founders' and 'equity' must match")
    return result


def check(data, terms=None):
    wrong, look = [], []
    founders, equity = rows(data, "founders"), rows(data, "equity")

    # parties and stakes
    if len(founders) < 2:
        wrong.append("Fewer than two founders are named as parties.")
    stakes, shares = [number(r.get("stake")) for r in equity], [number(r.get("shares")) for r in equity]
    if not equity or None in stakes:
        wrong.append("Shares: every holder needs a stake as a number.")
    elif abs(sum(stakes) - 100) > 0.01:
        wrong.append(f"Shares: the stakes add up to {sum(stakes):g}%, not 100%.")
    if equity and (None in shares or not all(shares)):
        wrong.append("Shares: every holder needs a number of shares.")
    elif equity and None not in stakes:
        for row, stake, count in zip(equity, stakes, shares):
            if abs(count / sum(shares) * 100 - stake) > 0.05:
                wrong.append(f"Shares: {row.get('holder')} has {count:g} of {sum(shares):g} shares, which is {count / sum(shares) * 100:.2f}%, but the table says {stake:g}%.")
    if any(not person.get("name") for person in founders):
        wrong.append("A founder has no name in the list of parties.")
    for table, key in (("equity", "holder"), ("time", "founder")):
        for person in founders:
            if not person.get("name"):
                continue
            if not any(same_person(row.get(key), person.get("name")) for row in rows(data, table)):
                wrong.append(f"{person.get('name')} is a party but is missing from the table '{table}'.")
    for key in ("credits", "contributions", "schedule"):
        if key == "credits" and data.get("has_credit") is not True or key == "contributions" and data.get("has_contributions") is not True:
            continue
        for row in rows(data, key):
            if row.get("founder") and not is_founder(row["founder"], founders):
                wrong.append(f"'{row['founder']}' in '{key}' is not a party.")

    # vesting
    period, cliff, start, steps = terms_of_vesting(data)
    window = number(group(data, "leaving").get("window"))
    if not period or cliff is None:
        wrong.append("Vesting: period and cliff must be numbers of months.")
    elif cliff > period:
        wrong.append(f"Vesting: the cliff ({cliff:g}) is longer than the period ({period:g}).")
    if group(data, "vesting").get("start") and not start:
        look.append("Vesting: the start is not a calendar date, so the dates below could not be tested.")
    for person in founders:
        credit = credit_of(data, person.get("name"))
        if period and credit >= period:
            wrong.append(f"Vesting: {person.get('name')} is credited with {credit} months, so every share is earned on the first day.")
        elif cliff and credit >= cliff:
            look.append(f"Vesting: with {credit} months credited, {person.get('name')} is past the cliff on the first day. Is that meant?")
    if steps == "quarterly" and period and cliff is not None and (period - cliff) % 3:
        wrong.append("Vesting: with quarterly steps the months after the cliff must divide by three.")

    # leaving: a category and a price for every case
    for key, allowed in (("good_earned", ("keep", "fair")), ("neutral_earned", ("keep", "fair")), ("bad_earned", ("keep", "discount", "cost")),
                         ("unearned_price", ("cost", "lower")), ("late_full_time", ("neutral", "bad", "none")), ("mechanism", ("option", "promise"))):
        if data.get(key) not in allowed:
            wrong.append(f"Leaving: '{key}' must be one of {', '.join(allowed)}; found '{data.get(key)}'.")
    discount = number(data.get("bad_discount"))
    if data.get("bad_earned") == "discount":
        if discount is None or not 0 < discount < 100:
            wrong.append("Leaving: the discount for a bad leaver must be above 0 and below 100 percent.")
        elif discount > 50:
            look.append("Leaving: a discount above one half is hard to defend. Ask the lawyer for a reason and a court decision that supports it.")
    if data.get("good_earned") == "fair" and data.get("neutral_earned") == "keep":
        wrong.append("Leaving: a good leaver can be bought out but a neutral leaver keeps the shares. The good leaver is worse off.")
    if data.get("bad_earned") == "keep" and "fair" in (data.get("good_earned"), data.get("neutral_earned")):
        wrong.append("Leaving: a bad leaver keeps earned shares while another leaver can be bought out.")
    if data.get("bad_earned") == "cost":
        look.append("Leaving: a bad leaver gets only the cost price for shares that were earned. This is the clause most likely to be attacked.")
    if not window:
        wrong.append("Leaving: the time to buy must be a number of days.")
    elif (number(data.get("category_days")) or 0) >= window:
        wrong.append("Leaving: the category may be named only when the time to buy is already over. Make category_days shorter than leaving.window.")
    end = as_date(data.get("option_end"))
    if data.get("option_end") and not end:
        wrong.append("Leaving: option_end must be a calendar date.")
    if end and start and period and window and (end - add_months(start, int(period))).days < window:
        wrong.append(f"Leaving: the option ends on {end}, before the time to buy after the last vesting month is over. It must run at least until "
                     f"{date.fromordinal(add_months(start, int(period)).toordinal() + int(window))}.")
    if data.get("mechanism") and not data.get("attorney") and not data.get("in_articles"):
        look.append("Leaving: no power of attorney and nothing in the articles. If the leaver does not sign, only a court helps.")
    if any(SYMBOLIC.search(str(v)) for v in (data.get("nc_amount"), data.get("difference"))):
        look.append("A symbolic amount is used. Ask whether it holds.")

    # term
    last = as_date(data.get("term_end"))
    if last and end and last < end:
        wrong.append("Term: the agreement ends before the option does.")
    lock = as_date(group(data, "sale").get("lock"))
    if lock and start and period and lock < add_months(start, int(period)):
        look.append("Selling shares: the ban on sales ends before the last share is earned. A founder could then sell unearned shares after the pre-emption offer.")
    if data.get("drag") is True:
        share = number(data.get("drag_percent"))
        if share is None or not 50 < share <= 100:
            wrong.append("Selling shares: the majority for a forced sale must be above 50 and at most 100 percent.")
        elif None not in stakes and any(s and s >= share for s in stakes):
            look.append("Selling shares: one holder alone reaches the majority for a forced sale.")
        if not data.get("drag_floor"):
            wrong.append("Selling shares: a forced sale has no minimum price.")
    if data.get("joint") == "majority":
        share = number(data.get("joint_percent"))
        if share is None or not 50 < share <= 100:
            wrong.append("Decisions: the majority must be above 50 and at most 100 percent.")
    if data.get("buyout") == "price_choice" and len(founders) > 2:
        wrong.append("Deadlock: the buy-or-sell rule is written for two founders. Choose 'expert' or have it redrafted.")

    # country
    law, form = "pl" if data.get("legal_form") else data.get("law"), str(data.get("form") or "").lower()
    if law == "de" and not re.search("notar", form):
        wrong.append("Form: in Germany a promise to transfer GmbH shares needs a notary (GmbHG § 15(4)). The form must say so.")
    if law == "pl" and data.get("legal_form") != "psa" and not re.search("notar", form):
        wrong.append("Form: in an sp. z o.o. the signatures must be certified by a notary, or the option cannot be enforced (KSH Art. 180, civil code Art. 390 § 2).")
    if data.get("legal_form") == "psa" and data.get("in_articles") is True and data.get("bad_earned") != "keep":
        look.append("Simple joint-stock company: compulsory redemption costs at least the fair value (KSH Art. 300[45] § 2). The cost price and the discount work only through the option.")
    if law == "uk" and "deed" not in form:
        look.append("Form: in the United Kingdom sign as a deed, because of the power of attorney.")
    if law == "fr" and data.get("in_articles") is not True:
        look.append("France: exclusion of a shareholder is valid only from the articles (reported from Court of Cassation, no 25-18.171: read it at courdecassation.fr). Without them everything rests on the personal promise to sell.")
    if data.get("nc_after") is True and data.get("nc_pay") == "unpaid" and law in EMPLOYEE_BAN:
        look.append(f"Competition: an unpaid ban does not bind a founder who is also an employee ({EMPLOYEE_BAN[law]}). Check which contract each founder has.")
    if data.get("company_stage") == "planned":
        look.append("The company does not exist yet: the option and the power of attorney are signed again after registration. Put the date in the calendar.")

    # annex
    if rows(data, "schedule") and period and cliff is not None and start:
        for row in rows(data, "schedule"):
            day, have = as_date(row.get("date")), number(row.get("earned"))
            count = next((number(r.get("shares")) for r in equity if same_person(r.get("holder"), row.get("founder"))), None)
            if day is None or have is None or not count:
                wrong.append(f"Schedule: a row of {row.get('founder') or '?'} is incomplete. Run the command 'schedule'.")
                continue
            right = earned(count, whole_months(start, day), credit_of(data, row["founder"]), period, cliff, steps)
            if have != right or number(row.get("unearned")) != count - right:
                wrong.append(f"Schedule: {row['founder']} on {row['date']}: {right} earned and {count - right:g} unearned by the terms, but the table says {have:g} and {row.get('unearned')}.")
    else:
        wrong.append("Schedule: the annex is empty. Run the command 'schedule'.")

    # against the term sheet: facts one by one, wording as a list of places to read
    if terms is not None:
        wording = []
        for key in dict.fromkeys(k for keys in SHARED.values() for k in keys):
            agreed, now = get(terms, key), get(data, key)
            if agreed in (None, [], {}) or now in (None, [], {}):
                continue
            if key in COLUMNS and isinstance(agreed, list) and isinstance(now, list):
                fact = [[plain(row.get(k)) for k in COLUMNS[key]] for row in agreed], [[plain(row.get(k)) for k in COLUMNS[key]] for row in now]
            elif key == "vesting.steps":
                fact = steps_of(agreed), now
            else:
                fact = plain(agreed), plain(now)
            if fact[0] == fact[1]:
                continue
            if key in FACTS or key in COLUMNS:
                look.append(f"Not what the term sheet says: {key} is {show(fact[1])}, agreed was {show(fact[0])}.")
            else:
                wording.append(key)
        if wording:
            look.append("Worded differently from the term sheet, read these side by side: " + ", ".join(wording) + ".")
    return wrong, look


def plain(value):
    """Makes 40 and '40', or two ways to write one date, equal."""
    return str(as_date(value) or value).strip().rstrip(".")


def show(fact):
    return "; ".join(" ".join(row) for row in fact) if isinstance(fact, list) else str(fact)


def steps_of(text):
    text = str(text or "").lower()
    return "quarterly" if re.search("quarter|kwarta", text) else "monthly" if re.search("month|miesi", text) else None


def start_file(template, terms_path, out):
    if Path(out).exists():
        raise Problem(f"{out} exists already. Choose another name.")
    import document
    try:
        data = document.skeleton(document.load(template))
    except document.Problem as error:
        raise Problem(str(error))
    terms, copied, left, hand = read(terms_path), [], [], []
    for point in dict.fromkeys(list(SHARED) + list(BY_HAND)):
        status = str(group(terms, "status").get(point) or "no status").strip()
        if not status.lower().startswith(AGREED):
            left.append(f"{point} ({status})")
            continue
        for key in SHARED.get(point, []):
            value = get(terms, key)
            if value in (None, [], {}):
                continue
            if key == "vesting.steps":
                value = steps_of(value)
            if key == "equity":
                value = [{"holder": r.get("holder"), "shares": r.get("shares"), "stake": r.get("stake"), "price": r.get("price")} for r in value]
            put(data, key, value)
            copied.append(key)
        hand += [f"{key}: {get(terms, key)}" for key in BY_HAND.get(point, []) if get(terms, key)]
    people = [str(row.get("founder")) for row in rows(terms, "time") if row.get("founder")]
    if people:
        data["founders"] = [dict(dict.fromkeys(data["founders"][0]), name=name) for name in people]
    if "leaver_events" in terms:
        for row in rows(terms, "leaver_events"):
            kind = next((k for k, starts in KINDS.items() if str(row.get("kind") or "").lower().startswith(starts)), "?")
            hand.append(f"leaver event, {kind}: {row.get('event')} | unearned: {row.get('unearned')} | earned: {row.get('earned')}")
    write(out, data)
    print(f"Written: {out}")
    print("Copied, because the term sheet says agreed: " + (", ".join(copied) or "nothing"))
    if left:
        print("Not copied, because not agreed yet: " + "; ".join(left))
    if hand:
        print("Said in words in the term sheet, to be turned into the choices and numbers of the agreement by hand:")
        for line in hand:
            print(f"  - {line}")
    print("Next: fill in the rest, full names first, add the number of shares, run 'schedule', then 'check' and document.py check.")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    one = commands.add_parser("start", help="make the data file of the agreement from an agreed term sheet")
    one.add_argument("template")
    one.add_argument("terms")
    one.add_argument("out")
    two = commands.add_parser("schedule", help="write the table of earned shares into the data file")
    two.add_argument("file")
    three = commands.add_parser("check", help="find contradictions")
    three.add_argument("file")
    three.add_argument("--terms", help="the term sheet, to show differences")
    args = parser.parse_args()
    try:
        if args.command == "start":
            start_file(args.template, args.terms, args.out)
            return 0
        data = read(args.file)
        if args.command == "schedule":
            data["schedule"] = make_schedule(data)
            write(args.file, data)
            for row in data["schedule"]:
                print(f"{row['founder']:<20} {row['date']:<22} earned {row['earned']:>8}   unearned {row['unearned']:>8}")
            return 0
        wrong, look = check(data, read(args.terms) if args.terms else None)
    except Problem as error:
        print(error, file=sys.stderr)
        return 2
    print(f"{len(wrong)} contradiction(s) in {args.file}:" if wrong else f"No contradictions found in {args.file}.")
    for line in wrong:
        print(f"  - {line}")
    if look:
        print("To look at or take to the lawyer:")
        for line in look:
            print(f"  - {line}")
    print("This check compares the terms with each other. It says nothing about whether they are fair or lawful.")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
