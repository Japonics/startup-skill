#!/usr/bin/env python3
"""Activation rate, time to first value, and retention of activated and not activated users.

Input: a CSV with one row per event.

  user      internal id (not a name or an e-mail address)
  event     what happened, for example signup, report_sent, login
  time      YYYY-MM-DD or YYYY-MM-DD HH:MM[:SS], with or without a zone (no zone = UTC)
  signup    optional: the sign-up time on every row, instead of a sign-up event
  account   optional: the company the user belongs to (use --by account for B2B)

Definitions, printed with every result:
  activated    the key event happened at least N times within the window after sign-up
  eligible     signed up early enough for the whole window to have passed before --until
  active       at least one --active event (default: any event) in that week of the user's life
Retention starts with the first full week AFTER the window. Inside the window activated users
are active by definition, so comparing the groups there would prove nothing.

The two groups differ in more than activation: motivated people activate AND stay. The table
shows a link, never a cause. Read-only, offline, standard library only. No ids are printed.

Examples:
  python3 scripts/activation.py events.csv --key report_sent
  python3 scripts/activation.py events.csv --key report_sent:2 --window 14 --by account
  python3 scripts/activation.py events.csv --key report_sent --steps data_imported,report_sent
  python3 scripts/activation.py events.csv --key report_sent --active report_sent,report_opened --until 2027-03-01
"""
import argparse
import csv
import datetime as dt
import json
import math
import sys

SMALL, TINY = 20, 5


def parse_time(value):
    text = (value or "").strip()
    if text.upper().endswith(" UTC"):
        text = text[:-4] + "+00:00"
    if text.endswith(("Z", "z")):
        text = text[:-1] + "+00:00"
    try:
        moment = dt.datetime.fromisoformat(text)
    except ValueError:
        return None
    if moment.tzinfo is None:
        return moment.replace(tzinfo=dt.timezone.utc)
    return moment.astimezone(dt.timezone.utc)


def quantile(values, share):
    ordered = sorted(values)
    place = (len(ordered) - 1) * share
    low = int(place)
    high = min(low + 1, len(ordered) - 1)
    return ordered[low] + (ordered[high] - ordered[low]) * (place - low)


def wilson(hits, total):
    """95% range for a share. Honest for small numbers, where the plain share is not."""
    z = 1.96
    share, square = hits / total, z * z
    middle = (share + square / (2 * total)) / (1 + square / total)
    half = z * math.sqrt(share * (1 - share) / total + square / (4 * total * total)) / (1 + square / total)
    return max(0.0, middle - half), min(1.0, middle + half)


def span(days):
    if days < 1 / 24:
        return f"{days * 1440:.0f} minutes"
    return f"{days * 24:.1f} hours" if days < 2 else f"{days:.1f} days"


def percent(hits, total):
    return f"{100 * hits / total:.0f}%" if total else "-"


def load(args):
    unit = args.account_col if args.by == "account" else args.user_col
    notes, people, bad, blank, mails = [], {}, 0, 0, False
    try:
        with open(args.file, newline="", encoding="utf-8-sig") as handle:
            sample = handle.read(4096)
            handle.seek(0)
            first = sample.splitlines()[0] if sample.splitlines() else ""
            reader = csv.DictReader(handle, delimiter=";" if first.count(";") > first.count(",") else ",")
            columns = reader.fieldnames or []
            for need in {unit, args.event_col, args.time_col}:
                if need not in columns:
                    sys.exit(f"error: column '{need}' not found. Columns in the file: {', '.join(columns) or 'none'}")
            has_signup = args.signup_col in columns
            for row in reader:
                who, event, when = (row.get(unit) or "").strip(), (row.get(args.event_col) or "").strip(), parse_time(row.get(args.time_col))
                if not who:
                    blank += 1
                    continue
                if not event or when is None:
                    bad += 1
                    continue
                mails = mails or "@" in who
                person = people.setdefault(who, {"signup": None, "events": []})
                person["events"].append((when, event))
                start = parse_time(row.get(args.signup_col)) if has_signup else (when if event == args.signup else None)
                if start and (person["signup"] is None or start < person["signup"]):
                    person["signup"] = start
    except (OSError, UnicodeDecodeError, csv.Error) as error:
        sys.exit(f"error: cannot read {args.file}: {error}")
    if not people:
        sys.exit("error: no usable rows in the file")
    if bad:
        notes.append(f"{bad} rows without an event or a readable time were skipped.")
    if blank:
        notes.append(f"{blank} rows without a value in '{unit}' were skipped.")
    if mails:
        notes.append("The ids look like e-mail addresses. Export internal ids instead: this file does not need personal contact data.")
    return people, notes


def analyse(args):
    people, notes = load(args)
    key, _, count = args.key.partition(":")
    if not key or (count and not (count.isdigit() and int(count) > 0)):
        sys.exit("error: --key is an event name, optionally with a number: report_sent or report_sent:3")
    needed = int(count or 1)
    names = {event for person in people.values() for _, event in person["events"]}
    steps = [s.strip() for s in (args.steps or "").split(",") if s.strip()]
    active_events = {s.strip() for s in (args.active or "").split(",") if s.strip()}
    for name in [key, *steps, *active_events]:
        if name not in names:
            sys.exit(f"error: no event '{name}' in the file. Events: {', '.join(sorted(names)[:30])}")
    if args.until:
        until = parse_time(args.until)
        if until is None:
            sys.exit("error: --until needs YYYY-MM-DD")
        if len(args.until.strip()) == 10:
            until += dt.timedelta(days=1)
    else:
        until = max(when for person in people.values() for when, _ in person["events"])
        notes.append("--until not given: the last event in the file counts as the end of the data.")
    window, week = dt.timedelta(days=args.window), dt.timedelta(days=7)
    start_week = -(-args.window // 7)
    no_signup = late = young = before = 0
    eligible = []
    for person in people.values():
        begin = person["signup"]
        if begin is None:
            no_signup += 1
            continue
        if begin > until:
            late += 1
            continue
        events = sorted(e for e in person["events"] if begin <= e[0] <= until)
        before += any(e[0] < begin and e[1] == key for e in person["events"])
        if begin + window > until:
            young += 1
            continue
        hits = [when for when, event in events if event == key]
        reached = hits[needed - 1] if len(hits) >= needed else None
        eligible.append({"begin": begin, "events": events, "reached": reached,
                         "activated": reached is not None and reached < begin + window})
    unit = "accounts" if args.by == "account" else "users"
    if no_signup:
        notes.append(f"{no_signup} {unit} have no sign-up time and are left out. Check --signup or --signup-col.")
    if young:
        notes.append(f"{young} {unit} signed up less than {args.window} days before the end of the data and are not counted yet.")
    if late:
        notes.append(f"{late} {unit} signed up after --until and are left out.")
    if before:
        notes.append(f"{before} {unit} have the key event before their sign-up. Those events are ignored: check the tracking.")
    if not eligible:
        sys.exit("error: nobody is old enough for the window. " + " ".join(notes))
    done = [p for p in eligible if p["activated"]]
    rest = [p for p in eligible if not p["activated"]]
    low, high = wilson(len(done), len(eligible))
    result = {"unit": unit, "until": until.isoformat(), "key_event": key, "times_needed": needed, "window_days": args.window,
              "active_means": sorted(active_events) or "any event", "eligible": len(eligible), "activated": len(done),
              "activation_rate": round(len(done) / len(eligible), 4), "range_95": [round(low, 4), round(high, 4)],
              "reached_later": sum(1 for p in rest if p["reached"]), "never_reached": sum(1 for p in rest if not p["reached"])}
    if done:
        waits = [(p["reached"] - p["begin"]).total_seconds() / 86400 for p in done]
        result["days_to_value"] = {"quarter": round(quantile(waits, .25), 4), "median": round(quantile(waits, .5), 4), "three_quarters": round(quantile(waits, .75), 4)}
    if steps:
        left, table = eligible, []
        clock = {id(p): p["begin"] for p in eligible}
        for step in steps:
            still = []
            for p in left:
                hit = next((w for w, e in p["events"] if e == step and clock[id(p)] <= w < p["begin"] + window), None)
                if hit:
                    clock[id(p)] = hit
                    still.append(p)
            table.append({"step": step, "reached": len(still), "lost_here": len(left) - len(still)})
            left = still
        result["steps"] = table

    def kept(group, number):
        full = [p for p in group if p["begin"] + (number + 1) * week <= until]
        stay = sum(1 for p in full if any(p["begin"] + number * week <= w < p["begin"] + (number + 1) * week
                                          and (not active_events or e in active_events) for w, e in p["events"]))
        return {"active": stay, "of": len(full)}

    result["retention"] = []
    for number in range(start_week, start_week + args.weeks):
        line = {"week": number + 1, "activated": kept(done, number), "not_activated": kept(rest, number)}
        if line["activated"]["of"] + line["not_activated"]["of"]:
            result["retention"].append(line)
    if len(eligible) < SMALL:
        notes.append(f"Only {len(eligible)} {unit}. Read the counts, not the percentages, and talk to each of them.")
    for group, name in ((done, "activated"), (rest, "not activated")):
        if len(group) < SMALL:
            notes.append(f"Small group: {len(group)} {name}. One of them is {100 / max(len(group), 1):.0f} points." if group else f"Nobody in the group '{name}': there is nothing to compare.")
    notes.append("A gap between the groups is a link, not a cause. People with a real need both activate and stay. "
                 "To learn whether the step helps, change the start for new customers and compare them with the ones before, and ask.")
    result["notes"] = notes
    return result


def show(r):
    print(f"Activated = '{r['key_event']}' at least {r['times_needed']}x within {r['window_days']} days of sign-up. "
          f"Data until {r['until'][:16].replace('T', ' ')} UTC.")
    print(f"\nActivation: {r['activated']} of {r['eligible']} {r['unit']} ({100 * r['activation_rate']:.0f}%; "
          f"with this many, the true rate may be anywhere from {100 * r['range_95'][0]:.0f}% to {100 * r['range_95'][1]:.0f}%)")
    print(f"Reached it later: {r['reached_later']}. Not reached: {r['never_reached']}.")
    if "days_to_value" in r:
        d = r["days_to_value"]
        print(f"Time to value of the activated: median {span(d['median'])} (a quarter within {span(d['quarter'])}, three quarters within {span(d['three_quarters'])})")
    if "steps" in r:
        print("\nSteps in this order, within the window:")
        for s in r["steps"]:
            print(f"  {s['step']:<28} {s['reached']:>5} reached   {s['lost_here']:>5} stopped before it")
    if r["retention"]:
        means = r["active_means"] if isinstance(r["active_means"], str) else ", ".join(r["active_means"])
        print(f"\nActive again, by week after sign-up (active = {means}):")
        print(f"  {'week':<6}{'activated':>20}{'not activated':>22}")
        for line in r["retention"]:
            cells = []
            for g in (line["activated"], line["not_activated"]):
                share = f" ({percent(g['active'], g['of'])})" if g["of"] >= TINY else ""
                cells.append(f"{g['active']} of {g['of']}{share}" if g["of"] else "-")
            print(f"  {line['week']:<6}{cells[0]:>20}{cells[1]:>22}")
        print("  Only people whose week is complete are counted, so the groups shrink to the right.")
    else:
        print("\nNo complete week after the window yet: retention cannot be read.")
    print("\nNotes")
    for note in r["notes"]:
        print(f"- {note}")


def positive(text):
    try:
        value = int(text)
    except ValueError:
        value = 0
    if value < 1:
        raise argparse.ArgumentTypeError("must be a whole number of at least 1")
    return value


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file")
    p.add_argument("--key", required=True, help="event that shows first real value, optionally name:times")
    p.add_argument("--window", type=positive, default=7, help="days after sign-up to reach it (default 7)")
    p.add_argument("--by", choices=["user", "account"], default="user")
    p.add_argument("--steps", help="events on the way, in order, separated by commas")
    p.add_argument("--active", help="events that count as active later (default: any event)")
    p.add_argument("--weeks", type=positive, default=8, help="how many weeks to show (default 8)")
    p.add_argument("--until", help="last complete day of the data, YYYY-MM-DD")
    p.add_argument("--signup", default="signup", help="name of the sign-up event (default signup)")
    p.add_argument("--signup-col", default="signup", help="column with the sign-up time, if there is one")
    p.add_argument("--user-col", default="user")
    p.add_argument("--event-col", default="event")
    p.add_argument("--time-col", default="time")
    p.add_argument("--account-col", default="account")
    p.add_argument("--json", action="store_true")
    args = p.parse_args()
    result = analyse(args)
    print(json.dumps(result, indent=2, ensure_ascii=False)) if args.json else show(result)


if __name__ == "__main__":
    main()
