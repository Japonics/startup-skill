#!/usr/bin/env python3
"""Numbers from a support ticket export, and warnings about legal deadlines.

Input: a CSV with one row per ticket.

  created       when it arrived: YYYY-MM-DD or YYYY-MM-DD HH:MM[:SS] (no zone = UTC)
  first_reply   first answer by a person, empty if none. Leave automatic receipts out
  closed        when it was settled, empty if open
  topic         a short label from a fixed list
  customer      optional: internal id, for repeated contacts. Never printed
  type          optional: complaint, data_request, data_complaint, withdrawal have a clock; question, bug,
                outage, billing, security, content_notice, legal, abuse, person_in_danger, wish do not
  country       optional: pl de fr nl ee uk es other, the customer's country

Deadlines this script knows (last safe day, not moved past weekends or holidays):
  complaint       pl 14 days (consumer rights act art. 7a), ee 15 days (TKS s. 24),
                  es 15 days (consumer act art. 21.3); elsewhere your own rule, --house-days
  data_request    one month (GDPR Art. 12(3); the same period in the UK GDPR)
  data_complaint  uk: 30 days to acknowledge, day of receipt included (DPA 2018 s. 164A); elsewhere your own rule
  withdrawal      14 days to pay back (Directive 2011/83/EU Art. 13; for goods you may
                  wait for the goods or proof of sending)
A deadline counts as met only when the ticket is closed: "we received your message" is not an
answer. The exception is data_complaint in the uk, where the first reply is the acknowledgement.

Times are elapsed hours, nights and weekends included, because that is what the customer waits.
Tickets are named by their line in the file, so no personal data leaves it. Read-only, offline,
standard library only. The deadline list is not complete: check the law of your countries.

Examples:
  python3 scripts/support_stats.py tickets.csv
  python3 scripts/support_stats.py tickets.csv --since 2027-01-01 --now 2027-02-01 --target-hours 24
  python3 scripts/support_stats.py export.csv --created-col "Created at" --topic-col Tag --country pl
"""
import argparse
import calendar
import csv
import datetime as dt
import json
import re
import sys
from collections import Counter, defaultdict

SMALL = 20
BUCKETS = [(1, "under 1 day"), (3, "1 to 3 days"), (7, "3 to 7 days"), (14, "7 to 14 days"), (30, "14 to 30 days"), (None, "over 30 days")]
COMPLAINT_DAYS = {"pl": (14, "PL consumer rights act art. 7a: silence means the complaint is accepted"),
                  "ee": (15, "EE consumer protection act s. 24"), "es": (15, "ES consumer act art. 21.3")}
TYPES = {"complaint": "complaint", "reklamacja": "complaint", "data_request": "data_request", "dsr": "data_request", "gdpr": "data_request",
         "data_complaint": "data_complaint", "withdrawal": "withdrawal", "refund_withdrawal": "withdrawal", "": ""}
TYPES.update({name: name for name in ("question", "bug", "outage", "billing", "security", "content_notice", "legal", "abuse", "person_in_danger", "wish")})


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
    return moment.replace(tzinfo=dt.timezone.utc) if moment.tzinfo is None else moment.astimezone(dt.timezone.utc)


def quantile(values, share):
    ordered = sorted(values)
    place = (len(ordered) - 1) * share
    low = int(place)
    high = min(low + 1, len(ordered) - 1)
    return ordered[low] + (ordered[high] - ordered[low]) * (place - low)


def hours(value):
    return f"{value * 60:.0f} min" if value < 1 else f"{value:.1f} h" if value < 48 else f"{value / 24:.1f} days"


def month_later(day):
    year, month = day.year + day.month // 12, day.month % 12 + 1
    return dt.date(year, month, min(day.day, calendar.monthrange(year, month)[1]))


def deadline(kind, country, day, house):
    if kind == "complaint":
        days, basis = COMPLAINT_DAYS.get(country, (house, "your own rule: no statutory deadline known to this script"))
        return day + dt.timedelta(days=days), basis
    if kind == "data_request":
        return month_later(day), "GDPR Art. 12(3)"
    if kind == "data_complaint":
        if country == "uk":
            return day + dt.timedelta(days=29), "UK DPA 2018 s. 164A: acknowledge within 30 days, day of receipt included"
        return day + dt.timedelta(days=house), "your own rule"
    if kind == "withdrawal":
        return day + dt.timedelta(days=14), "money back, Directive 2011/83/EU Art. 13"
    return None


def label(text):
    text = " ".join((text or "").split()) or "(no topic)"
    if "@" in text or len(text) > 50 or re.search(r"\d{6,}", text):
        return "(free text, hidden)"
    return text


def load(args):
    notes, rows, bad, odd, unknown = [], [], 0, 0, Counter()
    wanted = {"created": args.created_col, "reply": args.reply_col, "closed": args.closed_col, "topic": args.topic_col,
              "customer": args.customer_col, "type": args.type_col, "country": args.country_col}
    try:
        with open(args.file, newline="", encoding="utf-8-sig") as handle:
            lines = handle.read(4096).splitlines()
            handle.seek(0)
            first = lines[0] if lines else ""
            reader = csv.DictReader(handle, delimiter=";" if first.count(";") > first.count(",") else ",")
            columns = reader.fieldnames or []
            for key in ("created", "reply", "closed", "topic"):
                if wanted[key] not in columns:
                    sys.exit(f"error: column '{wanted[key]}' not found. Columns in the file: {', '.join(columns) or 'none'}")
            have = {key: name in columns for key, name in wanted.items()}
            for row in reader:
                get = lambda key: (row.get(wanted[key]) or "").strip() if have[key] else ""
                created = parse_time(get("created"))
                texts = {key: get(key) for key in ("reply", "closed")}
                times = {key: parse_time(text) for key, text in texts.items()}
                if created is None or any(text and times[key] is None for key, text in texts.items()):
                    bad += 1
                    continue
                if any(moment and moment < created for moment in times.values()):
                    odd += 1
                    continue
                kind = get("type").lower().replace(" ", "_").replace("-", "_")
                if kind not in TYPES:
                    unknown["other"] += 1
                rows.append({"line": reader.line_num, "created": created, "reply": times["reply"], "closed": times["closed"],
                             "topic": label(get("topic")), "customer": get("customer"), "type": TYPES.get(kind, ""),
                             "country": (get("country") or args.country or "").lower()})
    except (OSError, UnicodeDecodeError, csv.Error) as error:
        sys.exit(f"error: cannot read {args.file}: {error}")
    if bad:
        notes.append(f"{bad} rows with an unreadable date were skipped. A skipped complaint has no deadline warning: fix them.")
    if odd:
        notes.append(f"{odd} rows were answered or closed before they were created and were skipped. They get no deadline warning: fix them.")
    if unknown:
        notes.append(f"{unknown['other']} rows have a type this script does not know. They get no deadline: use the types in assets/support-setup.md.")
    if not have["type"]:
        notes.append("No type column: no deadline can be checked. Mark complaints, data requests and withdrawals when you sort.")
    if any("@" in row["customer"] for row in rows):
        notes.append("The customer column holds e-mail addresses. Export internal ids instead.")
    return rows, notes, have


def analyse(args):
    rows, notes, have = load(args)
    now = parse_time(args.now) if args.now else dt.datetime.now(dt.timezone.utc)
    since = parse_time(args.since) if args.since else None
    if now is None or (args.since and since is None):
        sys.exit("error: --now and --since need YYYY-MM-DD")
    if args.now and len(args.now.strip()) == 10:
        now += dt.timedelta(hours=23, minutes=59)
    rows = [r for r in rows if r["created"] <= now]
    for r in rows:
        for key in ("reply", "closed"):
            if r[key] and r[key] > now:
                r[key] = None
    if not rows:
        sys.exit("error: no usable tickets in the file. " + " ".join(notes))
    period = [r for r in rows if not since or r["created"] >= since]
    waits = [(r["reply"] - r["created"]).total_seconds() / 3600 for r in period if r["reply"]]
    silent = [r for r in rows if not r["reply"] and not r["closed"]]
    opened = [r for r in rows if not r["closed"]]
    result = {"now": now.isoformat(), "since": since.isoformat() if since else None, "tickets": len(period), "answered": len(waits),
              "waiting_for_first_reply": len(silent), "open": len(opened)}
    if waits:
        result["first_reply_hours"] = {"median": round(quantile(waits, .5), 2), "nine_of_ten": round(quantile(waits, .9), 2), "slowest": round(max(waits), 2),
                                       "within_target": sum(w <= args.target_hours for w in waits), "target": args.target_hours}
    if silent:
        result["longest_wait_now_hours"] = round(max((now - r["created"]).total_seconds() / 3600 for r in silent), 2)
    ages, closed_early = Counter(), sum(1 for r in period if r["closed"] and not r["reply"])
    for r in opened:
        days = (now - r["created"]).total_seconds() / 86400
        ages[next(name for limit, name in BUCKETS if limit is None or days < limit)] += 1
    result["open_by_age"] = {name: ages[name] for _, name in BUCKETS if ages[name]}
    topics = Counter(r["topic"] for r in period)
    result["topics"] = [{"topic": name, "tickets": count} for name, count in topics.most_common(args.top)]
    if have["customer"]:
        people = defaultdict(list)
        for r in period:
            if r["customer"]:
                people[r["customer"]].append(r)
        again = 0
        for tickets in people.values():
            tickets.sort(key=lambda r: r["created"])
            again += sum(1 for i, r in enumerate(tickets) if any(e["topic"] == r["topic"] and (r["created"] - e["created"]).days < args.repeat_days for e in tickets[:i]))
        result["repeated"] = {"customers": len(people), "with_two_or_more": sum(len(t) > 1 for t in people.values()),
                              "same_topic_again": again, "within_days": args.repeat_days}
    due = []
    for r in rows:
        found = deadline(r["type"], r["country"], r["created"].date(), args.house_days)
        if not found:
            continue
        last, basis = found
        done = r["closed"] or (r["reply"] if r["type"] == "data_complaint" and r["country"] == "uk" else None)
        left = (last - now.date()).days
        state = ("late" if done.date() > last else "met") if done else "OVERDUE" if left < 0 else "soon" if left <= args.warn_days else "open"
        due.append({"line": r["line"], "type": r["type"], "country": r["country"] or "?", "received": r["created"].date().isoformat(),
                    "last_day": last.isoformat(), "days_left": None if done else left, "state": state, "basis": basis})
    result["deadlines"] = {"met": sum(d["state"] == "met" for d in due), "answered_late": sum(d["state"] == "late" for d in due),
                           "waiting": sorted((d for d in due if d["days_left"] is not None), key=lambda d: d["last_day"])}
    if any(d["country"] == "?" for d in due):
        notes.append("Some deadline tickets have no country, so your own rule was used for complaints. Add the country column or --country.")
    outside = Counter(r["type"] for r in opened if r["type"] in ("content_notice", "legal", "security", "person_in_danger"))
    if outside:
        notes.append("Open tickets with a deadline this script cannot know: " + ", ".join(f"{name} {count}" for name, count in outside.items()) + ". Read each one and write the last day into the ticket.")
    if closed_early:
        notes.append(f"{closed_early} tickets were closed without a reply by a person. Look at each: spam, or a customer who got nothing?")
    if len(period) < SMALL:
        notes.append(f"Only {len(period)} tickets in the period: read each one instead of the averages.")
    if due:
        notes.append("The periods are the ones written into the articles named above. Open each article at the official source and check that it still says so.")
        notes.append("Days are counted from the day after the ticket arrived and are not moved past weekends. A complaint sent in the evening counts from that day. The exception is a data complaint in the uk: its 30 days begin with the day of receipt. Some countries give a later last day: do not plan on it.")
    result["notes"] = notes
    return result


def show(r):
    print(f"Tickets: {r['tickets']}" + (f" since {r['since'][:10]}" if r["since"] else "") + f". As of {r['now'][:16].replace('T', ' ')} UTC.")
    if "first_reply_hours" in r:
        f = r["first_reply_hours"]
        print(f"First reply: median {hours(f['median'])}, nine of ten within {hours(f['nine_of_ten'])}, slowest {hours(f['slowest'])}. "
              f"Within {f['target']:g} h: {f['within_target']} of {r['answered']}.")
    print(f"Waiting for a first reply now: {r['waiting_for_first_reply']}" + (f", the longest for {hours(r['longest_wait_now_hours'])}" if "longest_wait_now_hours" in r else "") + ".")
    print(f"\nOpen: {r['open']}")
    for name, count in r["open_by_age"].items():
        print(f"  {name:<16}{count:>5}")
    print("\nTopics")
    for t in r["topics"]:
        print(f"  {t['topic']:<52}{t['tickets']:>5}")
    if "repeated" in r:
        p = r["repeated"]
        print(f"\nRepeated contacts: {p['with_two_or_more']} of {p['customers']} customers wrote more than once. "
              f"Same topic again within {p['within_days']} days: {p['same_topic_again']} tickets.")
    d = r["deadlines"]
    if d["met"] or d["answered_late"] or d["waiting"]:
        print(f"\nDeadlines: {d['met']} met, {d['answered_late']} answered late, {len(d['waiting'])} waiting")
        for w in d["waiting"]:
            print(f"  {w['state']:<8} line {w['line']:<5} {w['type']:<15}{w['country']:<6} received {w['received']}  last day {w['last_day']}  ({w['days_left']} days)  {w['basis']}")
    print("\nNotes")
    for note in r["notes"] or ["none"]:
        print(f"- {note}")


def positive(text):
    try:
        value = float(re.sub(r"^(\d+),(\d{1,2})$", r"\1.\2", text.strip()))
    except ValueError:
        value = 0
    if not 0 < value < 1e6:
        raise argparse.ArgumentTypeError("must be a number above 0")
    return int(value) if value == int(value) else value


def whole(text):
    value = positive(text)
    if not isinstance(value, int):
        raise argparse.ArgumentTypeError("must be a whole number")
    return value


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file")
    p.add_argument("--since", help="count tickets created from this day (deadlines and open tickets always use all)")
    p.add_argument("--now", help="the day of the report, YYYY-MM-DD (default: now)")
    p.add_argument("--country", choices=["pl", "de", "fr", "nl", "ee", "uk", "es", "other"], help="used where the country column is empty")
    p.add_argument("--target-hours", type=positive, default=24, help="your promise for the first reply (default 24)")
    p.add_argument("--house-days", type=whole, default=14, help="your own deadline where no law is known (default 14)")
    p.add_argument("--warn-days", type=whole, default=5, help="warn this many days ahead (default 5)")
    p.add_argument("--repeat-days", type=whole, default=14, help="same topic again within so many days (default 14)")
    p.add_argument("--top", type=whole, default=10, help="topics to show (default 10)")
    for name, default in (("created", "created"), ("reply", "first_reply"), ("closed", "closed"), ("topic", "topic"), ("customer", "customer"), ("type", "type"), ("country", "country")):
        p.add_argument(f"--{name}-col", default=default, help=f"column name (default {default})")
    p.add_argument("--json", action="store_true")
    args = p.parse_args()
    result = analyse(args)
    print(json.dumps(result, indent=2, ensure_ascii=False)) if args.json else show(result)


if __name__ == "__main__":
    main()
