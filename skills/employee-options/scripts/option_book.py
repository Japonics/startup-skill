#!/usr/bin/env python3
"""The option book: every grant, what has vested, what is left in the pool, and what one grant could be worth.

    python3 scripts/option_book.py check    startup/team/equity/book.json
    python3 scripts/option_book.py schedule startup/team/equity/book.json --as-of 2027-06-30 [--person dev-1] [--csv out.csv]
    python3 scripts/option_book.py pool     startup/team/equity/book.json --as-of 2027-06-30
    python3 scripts/option_book.py exit     startup/team/equity/book.json --grant G-001 --price 0 --price 3000000 --price 20000000
    python3 scripts/option_book.py explain  startup/team/equity/book.json --grant G-001 --price 0 ... --into explainer.json

check     contradictions: grants above the pool, a cliff longer than the vesting, no approval date, and others. Exit code 1 on an error
schedule  the vesting of each grant, or month by month for one person or grant
pool      granted, vested, exercised, returned by leavers, still free
exit      what one grant pays before tax at the sale prices you give, after debts and investor preferences. An example, not a promise
explain   writes the scenario table into the data file of assets/employee-explainer.html

Grants may sit in a CSV file: add --grants grants.csv (same column names as in the JSON).
The arithmetic knows no tax: every amount is before tax and contributions. Python 3.9+, standard library only. Sends nothing.
"""
import argparse
import csv
import datetime as dt
import json
import re
import sys
from calendar import monthrange
from pathlib import Path

TOP = {"_comment", "currency", "country", "instrument", "fully_diluted", "pool", "plan", "grants", "exit"}
POOL = {"units", "shareholders_approved_on", "returned_units_reusable"}
PLAN = {"vesting_months", "cliff_months", "step_months", "life_years", "leaver_months", "serious_breach_ends_vested",
        "earliest_exercise_months"}
GRANT = {"id", "person", "contract", "units", "strike", "granted_on", "board_approved_on", "accepted_on", "vesting_start",
         "vesting_months", "cliff_months", "step_months", "paused_months", "left_on", "leave_reason", "exercised", "exercised_on"}
EXIT = {"debts_and_costs", "preferences", "shares_without_preference", "accelerate"}
NEEDED = ("id", "person", "units", "strike", "granted_on")
NUMBERS = ("units", "strike", "vesting_months", "cliff_months", "step_months", "paused_months", "exercised")
CONTRACTS = {"employee", "board", "mandate", "contractor"}


class Bad(ValueError):
    pass


def day(value, where):
    try:
        return dt.date.fromisoformat(str(value))
    except ValueError:
        raise Bad(f"{where}: '{value}' is not a date like 2027-03-31")


def add_months(date, months):
    year, month = divmod(date.year * 12 + date.month - 1 + months, 12)
    return dt.date(year, month + 1, min(date.day, monthrange(year, month + 1)[1]))


def whole_months(start, end):
    if end < start:
        return 0
    months = (end.year - start.year) * 12 + end.month - start.month
    return months if add_months(start, months) <= end else months - 1


def is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and value == value and abs(value) != float("inf")


def number(text):
    """1.5, 1,5, 1 500,50 and 1.500,50 are clear. 1,500 and 1.500 are not, so they are refused."""
    clean = re.sub(r"[\s\u00a0\u202f_']", "", str(text))
    if not isinstance(text, (int, float)) and re.fullmatch(r"[-+]?[1-9]\d{0,2}[.,]\d{3}", clean):
        raise Bad(f"'{text}' can mean two numbers. Write 1500 or 1500.50, without a thousands separator.")
    if re.fullmatch(r"[-+]?\d*\.?\d+", clean):
        value = float(clean)
    elif re.fullmatch(r"[-+]?\d+,(\d{1,2}|\d{4,})", clean) or re.fullmatch(r"[-+]?0,\d+", clean):
        value = float(clean.replace(",", "."))
    elif re.fullmatch(r"[-+]?\d{1,3}(\.\d{3})+,\d+", clean):
        value = float(clean.replace(".", "").replace(",", "."))
    elif re.fullmatch(r"[-+]?\d{1,3}(,\d{3})+\.\d+", clean):
        value = float(clean.replace(",", ""))
    else:
        raise Bad(f"'{text}' is not a clear number. Write 1500 or 1500.50, without a thousands separator")
    return int(value) if value == int(value) else value


def price(text):
    try:
        return number(text)
    except Bad as error:
        raise argparse.ArgumentTypeError(str(error))


def load(path, grants_csv=None):
    try:
        book = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise Bad(f"cannot read {path}: {error}")
    if not isinstance(book, dict):
        raise Bad(f"{path}: expected a JSON object")
    if grants_csv:
        try:
            with open(grants_csv, encoding="utf-8-sig", newline="") as handle:
                rows = list(csv.DictReader(handle))
        except OSError as error:
            raise Bad(f"cannot read {grants_csv}: {error}")
        book["grants"] = [{key: number(value.strip()) if key in NUMBERS else value.strip()
                           for key, value in row.items() if key and value and value.strip()} for row in rows]
    for key in ("pool", "plan", "exit"):
        if not isinstance(book.setdefault(key, {}), dict):
            raise Bad(f"'{key}' must be an object")
    if not isinstance(book.setdefault("grants", []), list) or not all(isinstance(g, dict) for g in book["grants"]):
        raise Bad("'grants' must be a list of objects")
    for grant in book["grants"]:
        for key in NUMBERS:
            if isinstance(grant.get(key), str) and grant[key].strip():
                grant[key] = number(grant[key])
    return book


def term(book, grant, key, default=None):
    value = grant.get(key)
    return value if value is not None else book["plan"].get(key, default)


def steps(total, months, cliff, step, elapsed):
    """Units vested after a number of whole months. Rounded down, the last step takes the rest."""
    if elapsed < cliff:
        return 0
    if elapsed >= months:
        return total
    return int(total * (elapsed // step * step) // months)


def lapse_date(book, grant):
    """The first day on which the vested rest is gone, or None if leaving does not end it."""
    if not grant.get("left_on"):
        return None
    left = day(grant["left_on"], grant["id"])
    if grant.get("leave_reason") == "serious_breach" and book["plan"].get("serious_breach_ends_vested"):
        return left
    after = book["plan"].get("leaver_months")
    return None if after is None else add_months(left, after)


def state(book, grant, on, accelerate=False):
    """Where one grant stands on a day."""
    total = grant["units"]
    if on < day(grant["granted_on"], grant["id"]):
        return dict(vested=0, unvested=0, exercised=0, lapsed=0, live=0, granted=0)
    start = day(grant.get("vesting_start") or grant["granted_on"], grant["id"])
    months, cliff = term(book, grant, "vesting_months"), term(book, grant, "cliff_months", 0)
    left = day(grant["left_on"], grant["id"]) if grant.get("left_on") else None
    gone = left is not None and left <= on
    elapsed = max(0, whole_months(start, min(on, left) if gone else on) - (grant.get("paused_months") or 0))
    vested = steps(total, months, cliff, term(book, grant, "step_months", 1), elapsed)
    if accelerate and not gone:
        vested = total
    exercised = grant.get("exercised") or 0
    if grant.get("exercised_on") and on < day(grant["exercised_on"], grant["id"]):
        exercised = 0
    lapsed, unvested = (total - vested, 0) if gone else (0, total - vested)
    end = lapse_date(book, grant)
    life = book["plan"].get("life_years")
    if life and on >= add_months(day(grant["granted_on"], grant["id"]), int(life * 12)):
        end = min(end, on) if end else on
    live = max(0, vested - exercised)
    if end and end <= on:
        lapsed, live, unvested = total - exercised, 0, 0
    return dict(vested=vested, unvested=unvested, exercised=exercised, lapsed=lapsed, live=live, granted=total)


def check(book, today=None):
    errors, warnings = [], []
    unknown = lambda have, known, where: [warnings.append(f"{where}: unknown key '{k}' is ignored (typo?)")
                                          for k in have if k not in known]
    unknown(book, TOP, "file"); unknown(book["pool"], POOL, "pool"); unknown(book["plan"], PLAN, "plan"); unknown(book["exit"], EXIT, "exit")
    pool, full, plan = book["pool"].get("units"), book.get("fully_diluted"), book["plan"]
    country = book.get("country")
    if book.get("instrument") not in ("options", "virtual"):
        errors.append("file: 'instrument' must be \"options\" or \"virtual\"")
    whole = lambda v: is_number(v) and v == int(v)
    if not whole(pool) or pool <= 0:
        errors.append("pool: 'units' must be a whole number above 0")
        pool = None
    if not whole(full) or full <= 0:
        errors.append("file: 'fully_diluted' must be the number of all shares, options, the free pool and promises together")
        full = None
    if pool and full and pool >= full:
        errors.append(f"pool: {pool:,} units is not smaller than the fully diluted total {full:,}, which must include the pool")
    approved = None
    if not book["pool"].get("shareholders_approved_on"):
        errors.append("pool: no date of the shareholders' resolution. Nobody may be promised anything from a pool that does not exist")
    else:
        try:
            approved = day(book["pool"]["shareholders_approved_on"], "pool.shareholders_approved_on")
        except Bad as error:
            errors.append(str(error))
    for key in ("leaver_months", "life_years", "earliest_exercise_months"):
        if plan.get(key) is not None and (not is_number(plan[key]) or plan[key] < 0):
            errors.append(f"plan: '{key}' must be a number, 0 or more")
    if plan.get("leaver_months") is not None and not whole(plan["leaver_months"]):
        errors.append("plan: 'leaver_months' must be a whole number")
    if not book["grants"]:
        warnings.append("file: no grants yet")

    seen, good = set(), []
    for index, grant in enumerate(book["grants"], 1):
        name, before = str(grant.get("id") or f"grant {index}"), len(errors)
        unknown(grant, GRANT, name)
        for key in NEEDED:
            if grant.get(key) in (None, ""):
                errors.append(f"{name}: '{key}' is missing" + (" (0 is allowed if the plan says so)" if key == "strike" else ""))
        if name in seen:
            errors.append(f"{name}: this id is used twice")
        seen.add(name)
        for key in NUMBERS:
            value = term(book, grant, key)
            if value is None:
                continue
            if not is_number(value) or value < 0 or (key != "strike" and value != int(value)):
                errors.append(f"{name}: '{key}' must be a {'number' if key == 'strike' else 'whole number'}, 0 or more, not '{value}'")
        if grant.get("units") == 0:
            errors.append(f"{name}: a grant of 0 units")
        months, cliff, step = (term(book, grant, k, d) for k, d in (("vesting_months", None), ("cliff_months", 0), ("step_months", 1)))
        if months is None:
            errors.append(f"{name}: no vesting period, neither in the grant nor in the plan")
        elif is_number(months) and is_number(cliff) and is_number(step):
            if months == 0:
                errors.append(f"{name}: a vesting period of 0 months. Write 1 if everything is earned at once, and ask why")
            if step == 0:
                errors.append(f"{name}: 'step_months' of 0")
            if cliff > months:
                errors.append(f"{name}: the cliff ({cliff} months) is longer than the vesting ({months} months)")
            elif step > 0 and months % step:
                warnings.append(f"{name}: vesting of {months} months does not divide into steps of {step}. The last step is shorter")
            if step > 0 and cliff % step:
                warnings.append(f"{name}: the cliff of {cliff} months is not a multiple of the step of {step}. At the end of the cliff only "
                                f"{cliff // step * step} months count; compare it with the plan")
        dates = {}
        for key in ("granted_on", "board_approved_on", "accepted_on", "vesting_start", "left_on", "exercised_on"):
            if grant.get(key):
                try:
                    dates[key] = day(grant[key], f"{name}: {key}")
                except Bad as error:
                    errors.append(str(error))
        granted = dates.get("granted_on")
        if not grant.get("board_approved_on"):
            errors.append(f"{name}: no date of the board's approval. Without it the grant may not bind the company")
        elif granted and dates.get("board_approved_on") and dates["board_approved_on"] > granted:
            errors.append(f"{name}: granted on {granted}, before the board approved it on {dates['board_approved_on']}")
        if granted and approved and granted < approved:
            errors.append(f"{name}: granted on {granted}, before the shareholders created the pool on {approved}")
        if not grant.get("accepted_on"):
            warnings.append(f"{name}: no signed acceptance from the person")
        if granted and dates.get("vesting_start") and dates["vesting_start"] > granted:
            warnings.append(f"{name}: vesting starts after the grant date. Check that this is meant")
        left, reason = dates.get("left_on"), grant.get("leave_reason")
        if left and granted and left < granted:
            errors.append(f"{name}: left on {left}, before the grant")
        if reason not in (None, "", "ordinary", "serious_breach"):
            errors.append(f"{name}: 'leave_reason' is \"ordinary\" or \"serious_breach\", not '{reason}'")
        if left and not reason:
            warnings.append(f"{name}: no reason for leaving. The script treats it as ordinary")
        if reason and not left:
            warnings.append(f"{name}: a reason for leaving but no date")
        if reason == "serious_breach" and plan.get("serious_breach_ends_vested"):
            warnings.append(f"{name}: vested units are treated as lost for a serious breach. A lawyer must confirm it before anybody is told")
        contract = grant.get("contract")
        if contract not in CONTRACTS:
            warnings.append(f"{name}: 'contract' should be one of {', '.join(sorted(CONTRACTS))}: tax reliefs depend on it")
        if contract == "contractor":
            warnings.append(f"{name}: a contractor. Most reliefs do not cover contractors: ask the tax adviser about this person")
        if "@" in str(grant.get("person", "")) or len(str(grant.get("person", "")).split()) > 1:
            warnings.append(f"{name}: use a role or a code for 'person', not a full name or an email address")
        if len(errors) == before:
            good.append(grant)
            exercised = grant.get("exercised") or 0
            if exercised and not grant.get("exercised_on"):
                warnings.append(f"{name}: {exercised:,} exercised but no 'exercised_on'. For a day before the exercise the figures are wrong")
            if grant.get("exercised_on") and not exercised:
                warnings.append(f"{name}: 'exercised_on' without 'exercised'")
            if dates.get("exercised_on") and granted and dates["exercised_on"] < granted:
                errors.append(f"{name}: exercised on {dates['exercised_on']}, before the grant")
            most = state(book, grant, today or dt.date.today())
            if dates.get("exercised_on"):
                most = state(book, grant, max(dates["exercised_on"], granted))
            if exercised > most["vested"]:
                errors.append(f"{name}: {exercised:,} exercised, but only {most['vested']:,} had vested")
            if exercised and book.get("instrument") == "virtual":
                warnings.append(f"{name}: virtual units are paid out, not exercised. Check 'exercised'")

    if pool and len(good) == len(book["grants"]):
        reported = False
        for grant in sorted(good, key=lambda g: g["granted_on"]):
            on = day(grant["granted_on"], grant["id"])
            used = used_units(book, on)
            if used > pool and not reported:
                reported = True
                errors.append(f"pool: with {grant['id']} on {on} the grants reach {used:,} units, {used - pool:,} above the pool of {pool:,}. "
                              "The shareholders must enlarge the pool first")
    if full and pool:
        for grant in good:
            if grant["units"] / full > 0.05:
                warnings.append(f"{grant['id']}: {grant['units'] / full:.1%} of the fully diluted total for one person. "
                                "That is founder territory: read `founders-agreement`")

    after = plan.get("leaver_months")
    vesting = max([term(book, g, "vesting_months", 0) for g in good] + [plan.get("vesting_months") or 0], default=0)
    if country == "de" and is_number(after) and after < vesting:
        warnings.append(f"plan: vested units lapse {after} months after leaving, faster than they were earned ({vesting} months). The German Federal "
                        "Labour Court held such a clause in standard terms void: 10 AZR 67/24. Ask the lawyer")
    elif after == 0 and country != "de":
        warnings.append("plan: vested units end on the day of leaving. German law forbids it in standard terms, other courts may follow. Ask the lawyer")
    if country == "ee" and book.get("instrument") == "options" and (plan.get("earliest_exercise_months") or 0) < 36:
        warnings.append("plan: Estonia taxes the employer if the shares are acquired less than three years after the grant "
                        "(Income Tax Act § 48(5³)). Set 'earliest_exercise_months' to 36 or ask the tax adviser")
    if country == "ee" and book.get("instrument") == "options" and plan.get("life_years") and plan["life_years"] < 3:
        warnings.append("plan: the Estonian exception for a full sale needs an option term of at least three years")
    if plan.get("life_years") and vesting and plan["life_years"] * 12 < vesting:
        errors.append(f"plan: the options end after {plan['life_years']} years, before they have vested ({vesting} months)")
    return errors, warnings


def used_units(book, on):
    """Units that take room in the pool: granted and not returned by leavers. Exercised units stay counted."""
    total = 0
    for grant in book["grants"]:
        now = state(book, grant, on)
        total += now["granted"] - (now["lapsed"] if book["pool"].get("returned_units_reusable") else 0)
    return total


def table(rows, head):
    rows = [[str(c) for c in row] for row in rows]
    wide = [max(len(r[i]) for r in rows + [head]) for i in range(len(head))]
    left = lambda i, v: v.ljust(wide[i]) if i == 0 or not v[:1].isdigit() else v.rjust(wide[i])
    line = lambda r: "| " + " | ".join(left(i, c) for i, c in enumerate(r)) + " |"
    return "\n".join([line(head), "|" + "|".join("-" * (w + 2) for w in wide) + "|"] + [line(r) for r in rows])


def pick(book, name):
    for grant in book["grants"]:
        if grant["id"] == name:
            return grant
    raise Bad(f"no grant '{name}'. Grants: {', '.join(str(g['id']) for g in book['grants']) or 'none'}")


def schedule(book, args):
    on = args.as_of
    chosen = [g for g in book["grants"] if (not args.person or g["person"] == args.person) and (not args.grant or g["id"] == args.grant)]
    if not chosen:
        raise Bad("no grant matches")
    if args.person or args.grant:
        for grant in chosen:
            start = day(grant.get("vesting_start") or grant["granted_on"], grant["id"])
            months, rows, last = term(book, grant, "vesting_months"), [], 0
            pause = grant.get("paused_months") or 0
            for month in range(1, months + pause + 1):
                date = add_months(start, month)
                if grant.get("left_on") and date > day(grant["left_on"], grant["id"]):
                    break
                vested = steps(grant["units"], months, term(book, grant, "cliff_months", 0), term(book, grant, "step_months", 1), max(0, month - pause))
                if vested != last:
                    rows.append([date, f"{vested - last:,}", f"{vested:,}", f"{vested / grant['units']:.1%}"])
                last = vested
            print(f"\n{grant['id']} ({grant['person']}): {grant['units']:,} units, strike {grant['strike']:,}\n")
            print(table(rows, ["Date", "Vests", "Vested in total", "Share of the grant"]) if rows else "Nothing vests.")
            if pause:
                print(f"\nA pause of {pause} months is counted at the start, because the file does not say when it was. Dates before its end may differ.")
    rows = []
    for grant in chosen:
        now, end = state(book, grant, on), lapse_date(book, grant)
        rows.append([grant["id"], grant["person"], f"{grant['units']:,}", f"{now['vested']:,}", f"{now['unvested']:,}", f"{now['exercised']:,}",
                     f"{now['lapsed']:,}", f"{now['live']:,}", f"left {grant['left_on']}" + (f", vested ends {end}" if end else ", vested kept")
                     if grant.get("left_on") else ""])
    head = ["Grant", "Person", "Units", "Vested", "Unvested", "Exercised", "Lapsed", "Vested and open", "Note"]
    print(f"\nState on {on}\n\n{table(rows, head)}")
    if args.csv:
        with open(args.csv, "w", encoding="utf-8", newline="") as handle:
            csv.writer(handle).writerows([head] + rows)
        print(f"\nWritten: {args.csv}")


def pool_use(book, args):
    states = [state(book, g, args.as_of) for g in book["grants"]]
    total, pool, full = lambda key: sum(s[key] for s in states), book["pool"]["units"], book["fully_diluted"]
    used = used_units(book, args.as_of)
    share = lambda n: f"{n / full:.2%}"
    rows = [["Pool", pool], ["Granted", total("granted")], ["  of that vested and open", total("live")], ["  of that unvested", total("unvested")],
            ["  of that exercised", total("exercised")], ["  of that lapsed", total("lapsed")], ["Free for new grants", pool - used]]
    print(f"Pool on {args.as_of}\n\n{table([[a, f'{b:,}', share(b)] for a, b in rows], ['', 'Units', 'Of fully diluted'])}")
    print("\nLapsed units " + ("return to the pool." if book["pool"].get("returned_units_reusable") else
                              "do not return to the pool: the file says so or is silent. Check the plan."))


def per_unit(book, price, on, accelerate):
    """Value of one ordinary share in a sale: the amount at which all claims together use up the money. Found by halving."""
    rules = book["exit"]
    pot = max(0.0, price - (rules.get("debts_and_costs") or 0))
    prefs = rules.get("preferences") or []
    open_units = [(state(book, g, on, accelerate)["live"], g["strike"]) for g in book["grants"]]
    common = rules.get("shares_without_preference")
    if not is_number(common) or common <= 0:
        raise Bad("exit: 'shares_without_preference' is missing: the number of issued shares of founders and others without a preference")
    for p in prefs:
        if not is_number(p.get("amount")) or not is_number(p.get("shares")) or p["amount"] < 0 or p["shares"] <= 0:
            raise Bad("exit: every preference needs 'amount' (what comes back first) and 'shares'")

    # The plan counts a virtual unit as a share once a share is worth more than its base price; below that it takes nothing.
    virtual = book.get("instrument") == "virtual"

    def claims(value):
        total = common * value + sum(n * (value if virtual else value - strike) for n, strike in open_units if value > strike)
        for p in prefs:
            total += p["amount"] + p["shares"] * value if p.get("participating") else max(p["amount"], p["shares"] * value)
        return total
    if claims(0) >= pot:
        return 0.0, pot
    low, high = 0.0, pot / common
    for _ in range(200):
        middle = (low + high) / 2
        low, high = (middle, high) if claims(middle) < pot else (low, middle)
    return low, pot


def scenarios(book, args):
    grant, on, full = pick(book, args.grant), args.as_of, book["fully_diluted"]
    counted = book["exit"].get("shares_without_preference")
    if is_number(counted):
        counted += sum(p.get("shares") or 0 for p in book["exit"].get("preferences") or [])
        exercised = sum(g.get("exercised") or 0 for g in book["grants"])
        if counted + book["pool"]["units"] - exercised > full:
            raise Bad(f"exit: issued shares ({counted:,}) and the pool ({book['pool']['units']:,}) are more than 'fully_diluted' ({full:,})")
    accelerate = args.accelerate or bool(book["exit"].get("accelerate"))
    now, rows = state(book, grant, on, accelerate), []
    for price in args.price:
        if price < 0:
            raise Bad("a sale price cannot be negative")
        value, pot = per_unit(book, price, on, accelerate)
        gain = max(0.0, value - grant["strike"]) * now["live"]
        rows.append(dict(price=price, pot=pot, unit=value, gain=gain, naive=price * now["live"] / full, units=now["live"]))
    return grant, now, rows, accelerate


def assumptions(book, args, accelerate):
    return ["Example, not a promise and not a forecast. Most startups are never sold at a price that pays the team.",
            f"Before tax and contributions. Sale on {args.as_of}, all cash, paid at once.",
            "Debts and costs of the sale come first, then investor preferences (equal rank), then shares and vested units together.",
            "An investor without participation takes the higher of the preference and the share. A cap on participation is not modelled.",
            "The free pool and " + ("the lapsed units of leavers" if accelerate else "unvested units") + " get nothing. " +
            ("All unvested units of people still there vest at the sale." if accelerate else "Nothing vests early because of the sale."),
            "No new round before the sale: each one makes the share smaller and usually adds a preference."]


def money(value):
    return f"{value:,.0f}"


def show_exit(book, args):
    grant, now, rows, accelerate = scenarios(book, args)
    print(f"{grant['id']} ({grant['person']}): {grant['units']:,} units, {grant['units'] / book['fully_diluted']:.2%} of the fully diluted total today, "
          f"strike {grant['strike']:,}. Vested and open on {args.as_of}: {now['live']:,}.\n")
    print(table([[money(r["price"]), money(r["pot"]), f"{r['unit']:,.2f}", money(r["gain"]), money(r["naive"])] for r in rows],
                ["Sale price", "After debts", "One ordinary share", "This grant, before tax", "Naive: units / fully diluted x price"]))
    print(f"\nAmounts in {book.get('currency', 'EUR')}. The last column is what people usually calculate. It ignores debts, preferences and the strike.\n")
    print("\n".join("- " + line for line in assumptions(book, args, accelerate)))
    if not any(r["gain"] == 0 for r in rows):
        print("\nNone of these prices gives zero. Add one that does: the person must see it.")


MONTHS = {"en": "January February March April May June July August September October November December".split(),
          "pl": "stycznia lutego marca kwietnia maja czerwca lipca sierpnia września października listopada grudnia".split()}


def explain(book, args):
    polish = args.lang == "pl"
    show = lambda text: text.replace(",", " ").replace(".", ",") if polish else text
    grant, now, rows, accelerate = scenarios(book, args)
    if not any(r["gain"] == 0 for r in rows):
        raise Bad("no scenario gives zero. Add a price at which the grant is worth nothing, for example --price 0")
    target = Path(args.into)
    try:
        data = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise Bad(f"cannot read {target}: {error}. Create it with: document.py start assets/employee-explainer.html {target}")
    data["scenarios"] = [dict(price=show(money(r["price"])), after=show(money(r["pot"])), unit=show(f"{r['unit']:,.2f}"), gain=show(money(r["gain"]))) for r in rows]
    data["scenario_date"] = f"{args.as_of.day} {MONTHS[args.lang][args.as_of.month - 1]} {args.as_of.year}" + (" r." if polish else "")
    data["scenario_units"] = show(f"{now['live']:,}")
    if isinstance(data.get("_status"), dict):
        data["_status"] = {key: None for key in data["_status"]}
    target.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Written: {len(rows)} scenarios into {target}. Any earlier review mark was removed, because the figures changed.")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    date = lambda text: day(text, "date")
    for name in ("check", "schedule", "pool", "exit", "explain"):
        one = sub.add_parser(name)
        one.add_argument("book")
        one.add_argument("--grants", help="CSV file with the grants")
        one.add_argument("--as-of", default=dt.date.today().isoformat(), help="date like 2027-06-30, today if left out")
        if name == "schedule":
            one.add_argument("--person"); one.add_argument("--grant"); one.add_argument("--csv")
        if name in ("exit", "explain"):
            one.add_argument("--grant", required=True)
            one.add_argument("--price", type=price, action="append", required=True)
            one.add_argument("--accelerate", action="store_true", help="everything vests at the sale")
        if name == "explain":
            one.add_argument("--into", required=True)
            one.add_argument("--lang", choices=("en", "pl"), default="en", help="language of the page")
    args = parser.parse_args()
    try:
        args.as_of = date(args.as_of)
        book = load(args.book, args.grants)
        errors, warnings = check(book, args.as_of)
        if args.command == "check" or errors:
            print("\n".join([f"error: {e}" for e in errors] + [f"check: {w}" for w in warnings]) or "No contradictions found.")
            print(f"\n{len(errors)} errors, {len(warnings)} points to check. The script sees contradictions, not whether the plan is lawful.")
            if errors and args.command != "check":
                print("Nothing calculated: repair the errors first.")
            return 1 if errors else 0
        {"schedule": schedule, "pool": pool_use, "exit": show_exit, "explain": explain}[args.command](book, args)
        return 0
    except Bad as error:
        print(f"error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
