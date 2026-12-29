#!/usr/bin/env python3
"""Check a first-customers pipeline (CSV) and plan outreach numbers.

Two commands:

  check   Read a pipeline CSV and report what needs attention: overdue next
          steps, open rows without a next step or date, contacts without a
          recorded basis for contact, people who objected but are still open,
          "not now" rows without a reason, possible duplicates, and counts
          per stage. Read-only: it never changes the file and sends nothing.

  funnel  Work backwards from a number of customers to the number of
          conversations, replies and first contacts needed, given conversion
          rates. With --from-pipeline it estimates the rates from your own
          rows instead of assumptions.

Standard library only. No network access.

Expected columns (see assets/pipeline.csv):
  person, company, country, contact, how_we_met, problem_in_their_words,
  stage, next_step, next_step_date, contact_basis, consent_record,
  objected_on, not_now_reason, last_touch

Stages: list, contacted, conversation, need, offer, decision, customer, not_now
Dates:  YYYY-MM-DD

Examples:
  python3 scripts/pipeline_check.py check startup/sales/pipeline.csv
  python3 scripts/pipeline_check.py check pipeline.csv --today 2027-01-11 --json
  python3 scripts/pipeline_check.py funnel --customers 3
  python3 scripts/pipeline_check.py funnel --customers 3 --reply 0.3 --talk 0.6 --offer 0.5 --win 0.4
  python3 scripts/pipeline_check.py funnel --customers 3 --from-pipeline pipeline.csv
"""
import argparse
import csv
import datetime as dt
import json
import math
import re
import sys

STAGES = ["list", "contacted", "conversation", "need", "offer", "decision", "customer", "not_now"]
OPEN_STAGES = ["contacted", "conversation", "need", "offer", "decision"]
REQUIRED = ["person", "company", "stage", "next_step", "next_step_date"]
ELECTRONIC_HINTS = ("email", "e-mail", "mail", "sms", "text", "phone", "call", "linkedin",
                    "whatsapp", "messenger", "dm", "message")
# Order used to decide how far a row has travelled.
REACHED = {s: i for i, s in enumerate(["list", "contacted", "conversation", "need", "offer", "decision", "customer"])}


def share(raw):
    """A rate between 0 and 1. Accepts 0.3, 0,3 and 30%."""
    text = re.sub(r"[\s\u00a0\u202f]", "", raw)
    percent = text.endswith("%")
    text = text.rstrip("%").replace(",", ".")
    if not re.fullmatch(r"\d*\.?\d+", text):
        raise argparse.ArgumentTypeError("write a share such as 0.3, 0,3 or 30%% (got '%s')" % raw)
    value = float(text) / (100 if percent else 1)
    if not 0 < value <= 1:
        raise argparse.ArgumentTypeError("a share is above 0 and at most 1 (got '%s')" % raw)
    return value


def whole(raw):
    if not re.fullmatch(r"\d+", raw) or int(raw) < 1:
        raise argparse.ArgumentTypeError("write a whole number from 1 (got '%s')" % raw)
    return int(raw)


def day(raw):
    try:
        return dt.date.fromisoformat(raw)
    except ValueError:
        raise argparse.ArgumentTypeError("write the day as YYYY-MM-DD (got '%s')" % raw)


def parse_date(value):
    value = (value or "").strip()
    if not value:
        return None
    try:
        return dt.date.fromisoformat(value)
    except ValueError:
        return "bad"


def read_rows(path):
    try:
        with open(path, newline="", encoding="utf-8-sig") as handle:
            sample = handle.read(4096)
            handle.seek(0)
            try:
                dialect = csv.Sniffer().sniff(sample, delimiters=",;\t")
            except csv.Error:
                dialect = csv.excel
            reader = csv.DictReader(handle, dialect=dialect)
            if reader.fieldnames is None:
                sys.exit("The file is empty: %s" % path)
            fields = [f.strip().lower() for f in reader.fieldnames]
            rows = []
            for number, raw in enumerate(reader, start=2):
                row = {(k or "").strip().lower(): (v or "").strip() for k, v in raw.items()}
                if not any(row.values()):
                    continue
                row["_line"] = number
                rows.append(row)
            return fields, rows
    except FileNotFoundError:
        sys.exit("File not found: %s" % path)


def label(row):
    who = row.get("person") or "(no person)"
    company = row.get("company") or ""
    return "line %d: %s%s" % (row["_line"], who, ", " + company if company else "")


def check(args):
    fields, rows = read_rows(args.file)
    today = args.today or dt.date.today()
    problems = {
        "missing_columns": [c for c in REQUIRED if c not in fields],
        "unknown_stage": [],
        "overdue": [],
        "no_next_step": [],
        "bad_date": [],
        "no_contact_basis": [],
        "objected_but_open": [],
        "not_now_without_reason": [],
        "customer_stage_check": [],
        "possible_duplicates": [],
        "stale_list": [],
    }
    counts = {s: 0 for s in STAGES}
    seen = {}
    for row in rows:
        stage = row.get("stage", "").lower().replace(" ", "_")
        if stage not in STAGES:
            problems["unknown_stage"].append("%s (stage '%s')" % (label(row), row.get("stage", "")))
            continue
        counts[stage] += 1
        date = parse_date(row.get("next_step_date"))
        if date == "bad":
            problems["bad_date"].append("%s (next_step_date '%s')" % (label(row), row.get("next_step_date")))
            date = None
        if stage in OPEN_STAGES:
            if not row.get("next_step") or date is None:
                problems["no_next_step"].append(label(row))
            elif date < today:
                problems["overdue"].append("%s: %s, due %s (%d days ago)" % (
                    label(row), row.get("next_step"), date.isoformat(), (today - date).days))
        if stage != "list" and "contact_basis" in fields:
            how = (row.get("how_we_met", "") + " " + row.get("contact", "")).lower()
            electronic = any(h in how for h in ELECTRONIC_HINTS) or "@" in row.get("contact", "")
            if electronic and not row.get("contact_basis"):
                problems["no_contact_basis"].append(label(row))
        if row.get("objected_on") and stage not in ("not_now",):
            problems["objected_but_open"].append("%s (objected on %s)" % (label(row), row.get("objected_on")))
        if stage == "not_now" and not row.get("not_now_reason"):
            problems["not_now_without_reason"].append(label(row))
        if stage == "list":
            last = parse_date(row.get("last_touch"))
            if isinstance(last, dt.date) and (today - last).days > 90:
                problems["stale_list"].append("%s (untouched since %s)" % (label(row), last.isoformat()))
        key = (row.get("person", "").lower(), row.get("company", "").lower())
        if key != ("", ""):
            if key in seen:
                problems["possible_duplicates"].append("%s duplicates line %d" % (label(row), seen[key]))
            else:
                seen[key] = row["_line"]

    open_total = sum(counts[s] for s in OPEN_STAGES)
    result = {
        "file": args.file,
        "today": today.isoformat(),
        "rows": len(rows),
        "open_conversations": open_total,
        "stage_counts": counts,
        "problems": {k: v for k, v in problems.items() if v},
    }
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 1 if result["problems"] else 0

    print("Pipeline check: %s (%d rows, today %s)" % (args.file, len(rows), today.isoformat()))
    print()
    print("Stage counts")
    for stage in STAGES:
        print("  %-13s %d" % (stage, counts[stage]))
    print("  %-13s %d" % ("open in total", open_total))
    print()
    titles = [
        ("missing_columns", "Missing columns (add them to the sheet)"),
        ("unknown_stage", "Rows with an unknown stage (use: %s)" % ", ".join(STAGES)),
        ("overdue", "Overdue next steps: deal with these first"),
        ("no_next_step", "Open rows without a next step and a date: add one or close the row"),
        ("bad_date", "Dates that are not YYYY-MM-DD"),
        ("no_contact_basis", "Contacted by an electronic channel with no basis recorded "
                             "(consent, their request, introduction, existing customer, or the country rule you relied on)"),
        ("objected_but_open", "Objected to contact but still open: stop contact and move to not_now"),
        ("not_now_without_reason", "'not_now' without a reason: write one sentence"),
        ("possible_duplicates", "Possible duplicates"),
        ("stale_list", "On the list for over 90 days without contact: use or delete (do not keep personal data without a purpose)"),
    ]
    clean = True
    for key, title in titles:
        items = problems[key]
        if not items:
            continue
        clean = False
        print("%s (%d)" % (title, len(items)))
        for item in items:
            print("  - %s" % item)
        print()
    if clean:
        print("Nothing needs attention.")
    stuck = max(OPEN_STAGES, key=lambda s: counts[s])
    if open_total >= 5 and counts[stuck] >= 0.5 * open_total:
        print("Note: %d of %d open conversations sit at '%s'. Ask what would move them to the next stage."
              % (counts[stuck], open_total, stuck))
    return 0 if clean else 1


def rates_from_pipeline(path):
    _, rows = read_rows(path)
    reached = {name: 0 for name in REACHED}
    for row in rows:
        stage = row.get("stage", "").lower().replace(" ", "_")
        if stage == "not_now":
            # Count how far it got if the sheet says so, otherwise assume it was contacted.
            stage = (row.get("reached_stage", "") or "contacted").lower().replace(" ", "_")
        if stage not in REACHED:
            continue
        for name, index in REACHED.items():
            if index <= REACHED[stage]:
                reached[name] += 1
    def rate(num, den):
        return (reached[num] / reached[den]) if reached[den] else None
    return {
        "reply": rate("conversation", "contacted"),
        "talk": 1.0,
        "offer": rate("offer", "conversation"),
        "win": rate("customer", "offer"),
        "_reached": reached,
    }


def funnel(args):
    rates = {"reply": args.reply, "talk": args.talk, "offer": args.offer, "win": args.win}
    source = "assumptions given on the command line (defaults are placeholders, not benchmarks)"
    note = None
    if args.from_pipeline:
        measured = rates_from_pipeline(args.from_pipeline)
        reached = measured.pop("_reached")
        used = []
        for key, value in measured.items():
            if value is not None and value > 0:
                rates[key] = value
                used.append(key)
        source = "your pipeline (%s) for: %s" % (args.from_pipeline, ", ".join(used) or "nothing usable yet")
        note = ("Counts behind the rates: contacted %d, conversation %d, offer %d, customer %d. "
                "With fewer than about 20 in a step the rate is a rough guide only."
                % (reached["contacted"], reached["conversation"], reached["offer"], reached["customer"]))
    for key, value in rates.items():
        if not (0 < value <= 1):
            sys.exit("Rate '%s' must be between 0 and 1 (got %s)." % (key, value))
    customers = args.customers
    offers = math.ceil(customers / rates["win"])
    conversations = math.ceil(offers / rates["offer"])
    replies = math.ceil(conversations / rates["talk"])
    contacts = math.ceil(replies / rates["reply"])
    per_day = math.ceil(contacts / args.days)
    result = {
        "target_customers": customers,
        "rates": rates,
        "rates_source": source,
        "offers_needed": offers,
        "conversations_needed": conversations,
        "positive_replies_needed": replies,
        "first_contacts_needed": contacts,
        "working_days": args.days,
        "first_contacts_per_working_day": per_day,
    }
    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print("Working backwards from %d customer(s)" % customers)
    print("Rates from: %s" % source)
    if note:
        print(note)
    print()
    print("  %-34s %5d   (%.0f%% of offers become customers)" % ("offers with a price named", offers, rates["win"] * 100))
    print("  %-34s %5d   (%.0f%% of conversations reach an offer)" % ("real conversations", conversations, rates["offer"] * 100))
    print("  %-34s %5d   (%.0f%% of replies turn into a conversation)" % ("positive replies", replies, rates["talk"] * 100))
    print("  %-34s %5d   (%.0f%% of people contacted reply)" % ("people contacted", contacts, rates["reply"] * 100))
    print()
    print("Over %d working days: about %d new contacts a day." % (args.days, per_day))
    print()
    print("These are counts to plan with, not a forecast. Replace the rates with your own after the first week.")
    print("Each contact must be lawful in the recipient's country: run the first-10-customers tool before adding a channel.")
    return 0


def main():
    parser = argparse.ArgumentParser(
        description="Check a first-customers pipeline CSV and plan outreach numbers. Read-only, offline.",
        epilog=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command")

    p_check = sub.add_parser("check", help="report overdue steps, gaps and stage counts")
    p_check.add_argument("file", help="path to the pipeline CSV")
    p_check.add_argument("--today", type=day, help="date to compare against, YYYY-MM-DD (default: today)")
    p_check.add_argument("--json", action="store_true", help="print JSON")
    p_check.set_defaults(func=check)

    p_funnel = sub.add_parser("funnel", help="work backwards from a customer target")
    p_funnel.add_argument("--customers", type=whole, required=True, help="customers you want to win")
    p_funnel.add_argument("--reply", type=share, default=0.25, help="share of people contacted who reply positively (default 0.25, a placeholder)")
    p_funnel.add_argument("--talk", type=share, default=0.7, help="share of positive replies that become a conversation (default 0.7, a placeholder)")
    p_funnel.add_argument("--offer", type=share, default=0.5, help="share of conversations that reach an offer with a price (default 0.5, a placeholder)")
    p_funnel.add_argument("--win", type=share, default=0.3, help="share of offers that become paying customers (default 0.3, a placeholder)")
    p_funnel.add_argument("--days", type=whole, default=10, help="working days available (default 10, two weeks)")
    p_funnel.add_argument("--from-pipeline", help="estimate rates from this pipeline CSV where it has data")
    p_funnel.add_argument("--json", action="store_true", help="print JSON")
    p_funnel.set_defaults(func=funnel)

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        return 2
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
