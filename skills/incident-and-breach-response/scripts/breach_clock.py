#!/usr/bin/env python3
"""Deadlines after an incident, counted from the moment you became aware.

    python3 scripts/breach_clock.py --aware 2027-03-05T16:20 --tz Europe/Warsaw
    python3 scripts/breach_clock.py --aware 2027-03-05T16:20 --tz Europe/Warsaw --role both --contract "Hospital=24h" --contract "Shop=1bd"
    python3 scripts/breach_clock.py --aware 2027-03-05T16:20 --tz Europe/Berlin --regime gdpr,nis2,cra-incident --sent 2027-03-08T10:00
    python3 scripts/breach_clock.py --aware 2027-03-05T16:20+01:00 --regime cra-vulnerability --fix 2027-03-12T09:00

Regimes (choose them with references/other-regimes.md, the script does not know which apply to you):
  gdpr               GDPR Art. 33(1): authority, 72 hours. UK GDPR Art. 33 has the same number
  nis2               NIS2 Art. 23(4): early warning 24 h, notification 72 h, final report one month after it
  nis2-trust         the same for a trust service provider: notification already within 24 h
  cra-incident       Cyber Resilience Act Art. 14(4): 24 h, 72 h, one month after the notification
  cra-vulnerability  Cyber Resilience Act Art. 14(2): 24 h, 72 h, 14 days after a fix is available
  dora               for the financial entity itself, Delegated Regulation (EU) 2025/301 Art. 5: 4 h after the incident
                     is classified as major and 24 h after awareness, intermediate 72 h later, final one month later.
                     A supplier uses it to see how soon the customer needs facts. Times: --classified, --dora-initial,
                     --dora-intermediate
  telecom            Regulation 611/2013 Art. 2: 24 h, the rest within three days (EU telecom providers only)

Contracts: --contract "Name=24h" (hours) or "Name=2bd" (end of the second business day). The clock of a
contract can start elsewhere, for example at suspicion: read it, and give that time as "Name=24h@2027-03-05T11:00".

--sent is when the 72-hour notification really went out: the month runs from there. --now defaults to the
clock of this computer. --holidays takes the public holidays of your country as dates with commas: the script
does not know them. Nothing is sent anywhere. Python 3.9+, standard library only.
"""
import argparse
import calendar
import json
import re
import sys
from datetime import date, datetime, time, timedelta, timezone
from math import ceil

REGIMES = ("gdpr", "nis2", "nis2-trust", "cra-incident", "cra-vulnerability", "dora", "telecom")
UTC = timezone.utc


class Problem(Exception):
    pass


def zone(name):
    try:
        from zoneinfo import ZoneInfo
        return ZoneInfo(name)
    except Exception:
        raise Problem(f"unknown time zone '{name}'. Use a name such as Europe/Warsaw. On a system without a time zone "
                      "database leave --tz out and write the offset into the time: 2027-03-05T16:20+01:00")


def moment(text, tz, notes, label):
    try:
        value = datetime.fromisoformat(text.strip().replace("Z", "+00:00"))
    except ValueError:
        raise Problem(f"{label}: '{text}' is not a time. Write 2027-03-05T16:20")
    if not re.search(r"\d[T ]\d", text.strip()):
        raise Problem(f"{label}: give the hour too, 2027-03-05T16:20. A period in hours cannot start from a date alone")
    if value.tzinfo:
        return value.astimezone(tz) if tz else value
    if not tz:
        raise Problem(f"{label}: say the time zone with --tz Europe/Warsaw or an offset such as +01:00")
    value = value.replace(tzinfo=tz)
    if value.astimezone(UTC).astimezone(tz).replace(tzinfo=None) != value.replace(tzinfo=None):
        raise Problem(f"{label}: {text} does not exist in this time zone, the clocks jumped over it. Check the log")
    if value.utcoffset() != value.replace(fold=1).utcoffset():
        notes.append(f"{label}: this hour happened twice because the clocks went back. The earlier one is used, which is the safe choice.")
    return value


def plus_hours(start, hours):
    """Real hours, also across a change of the clocks."""
    return (start.astimezone(UTC) + timedelta(hours=hours)).astimezone(start.tzinfo)


def end_of(day, tz):
    return datetime.combine(day, time(23, 59), tzinfo=tz)


def plus_month(day):
    year, month = (day.year + 1, 1) if day.month == 12 else (day.year, day.month + 1)
    return date(year, month, min(day.day, calendar.monthrange(year, month)[1]))


def working(day, holidays):
    return day.weekday() < 5 and day not in holidays


def next_working(day, holidays):
    while not working(day, holidays):
        day += timedelta(days=1)
    return day


def reading_1182(aware, hours):
    """Art. 3(1): the hour in which the event happens is not counted, so the period starts at the next full hour."""
    return plus_hours(aware.replace(minute=0, second=0, microsecond=0), hours + 1)


def contract(text, aware, tz, holidays, notes):
    match = re.fullmatch(r"\s*(.+?)\s*=\s*(\d+)\s*(h|bd)\s*(?:@\s*(.+))?", text)
    if not match:
        raise Problem(f"contract '{text}': write \"Name=24h\", \"Name=2bd\" or \"Name=24h@2027-03-05T11:00\"")
    name, number, unit, start = match[1], int(match[2]), match[3], match[4]
    if not 0 < number <= 2000:
        raise Problem(f"contract '{name}': the period has to be between 1 and 2000")
    begin = moment(start, tz, notes, f"contract '{name}'") if start else aware
    if unit == "h":
        due, how = plus_hours(begin, number), f"{number} hours from {begin:%Y-%m-%d %H:%M}"
    else:
        day = begin.date()
        for _ in range(number):
            day = next_working(day + timedelta(days=1), holidays)
        due, how = end_of(day, begin.tzinfo), f"end of business day {number} after {begin:%Y-%m-%d}; read how the contract defines one"
    return {"regime": "contract", "due": due, "start": begin, "to": name, "what": "Notice to the customer under the contract", "law": how}


def dora_rows(aware, dora, holidays, notes):
    classified, initial, middle = dora["classified"], dora["dora_initial"], dora["dora_intermediate"]
    to, law = "Financial supervisor of the financial entity", "Delegated Regulation (EU) 2025/301 Art. 5"

    def row(due, start, what, part):
        if not working(due.date(), holidays):
            notes.append(f"dora: '{what.split(':')[0]}' falls on {due:%a %Y-%m-%d}. Art. 5(4) lets some entities file by noon of the next working day, "
                         f"{next_working(due.date(), holidays)}. Banks, other entities under NIS2 and those the supervisor names may not use this for "
                         "the initial and the intermediate report (Art. 5(5), (6)).")
        return {"regime": "dora", "due": due, "start": start, "to": to, "what": what, "law": f"{law}{part}"}

    day = plus_hours(aware, 24)
    if classified is None:
        first = row(day, aware, "Initial notification: within 4 hours after the incident is classified as major, and at the latest at this time", "(1)(a)")
        notes.append("dora: no --classified given. The 4 hours start with the classification as major and can end earlier than the time shown.")
    elif classified > day:
        first = row(plus_hours(classified, 4), classified, "Initial notification: classified as major later than 24 hours after awareness", "(2)")
    else:
        first = row(min(plus_hours(classified, 4), day), classified, "Initial notification: 4 hours after classification, at most 24 after awareness", "(1)(a)")
    base = initial or first["due"]
    second = row(plus_hours(base, 72), base, "Intermediate report: also when nothing has changed. Updates follow without delay", "(1)(b)")
    base = middle or second["due"]
    third = row(end_of(plus_month(base.date()), aware.tzinfo), base, "Final report: one month after the last intermediate report", "(1)(c)")
    if not initial or not middle:
        notes.append("dora: later steps are counted from the last moment of the step before. Run again with --dora-initial and --dora-intermediate when they are out.")
    return [first, second, third]


def rows_for(regime, aware, sent, fix, tz, holidays, notes, dora):
    def hours(number, to, what, law):
        return {"regime": regime, "due": plus_hours(aware, number), "start": aware, "to": to, "what": what, "law": law}

    def month_after(to, law):
        base = sent or plus_hours(aware, 24 if regime == "nis2-trust" else 72)
        day = plus_month(base.date())
        later = next_working(day, holidays)
        text = "Final report. Incident still running: a progress report now, the final one later" if regime.startswith("nis2") else "Final report"
        if not sent:
            text += ". Counted from the last moment for the notification: run again with --sent when it has gone out"
        if later != day:
            national = ", but NIS2 works through national law with its own rules" if regime.startswith("nis2") else ""
            notes.append(f"{regime}: the month ends on {day}, which is not a working day. Regulation 1182/71 Art. 3(4) moves a period "
                         f"in months to {later}{national}. Plan for the earlier date.")
        return {"regime": regime, "due": end_of(day, aware.tzinfo), "start": base, "to": to, "what": text, "law": law}

    if regime == "gdpr":
        return [hours(72, "Data protection authority",
                      "Notification, unless a risk to people is unlikely. Missing facts follow in phases (33(4)). Later than this: with reasons",
                      "GDPR Art. 33(1)")]
    if regime.startswith("nis2"):
        to = "CSIRT or authority of the national NIS2 law"
        full = 24 if regime == "nis2-trust" else 72
        return [hours(24, to, "Early warning: malicious or not, cross-border or not", "NIS2 Art. 23(4)(a) and national law"),
                hours(full, to, "Incident notification: first assessment, severity, impact, indicators of compromise",
                      "NIS2 Art. 23(4)" + (" last subparagraph" if full == 24 else "(b)") + " and national law"),
                month_after(to, "NIS2 Art. 23(4)(d), (e) and national law")]
    if regime.startswith("cra"):
        to, part = "CSIRT and ENISA through the single reporting platform", "4" if regime == "cra-incident" else "2"
        rows = [hours(24, to, "Early warning, with the member states where the product is available", f"CRA Art. 14({part})(a)"),
                hours(72, to, "Notification: nature, first assessment, what you did and what users can do", f"CRA Art. 14({part})(b)")]
        if regime == "cra-incident":
            rows.append(month_after(to, "CRA Art. 14(4)(c)"))
        elif fix:
            day = fix.date() + timedelta(days=14)
            later = next_working(day, holidays)
            if later != day:
                notes.append(f"{regime}: day 14 is {day}, not a working day. Regulation 1182/71 Art. 3(4) moves it to {later}. Plan for the earlier date.")
            rows.append({"regime": regime, "due": end_of(day, fix.tzinfo), "start": fix, "to": to,
                         "what": "Final report", "law": "CRA Art. 14(2)(c): 14 days after a fix or mitigation is available"})
        else:
            notes.append("cra-vulnerability: the final report is due 14 days after a fix or mitigation is available. Run again with --fix.")
        return rows
    if regime == "dora":
        return dora_rows(aware, dora, holidays, notes)
    return [hours(24, "National authority for telecom breaches", "Notification of every breach, no risk threshold", "Regulation 611/2013 Art. 2(2)"),
            {"regime": regime, "due": plus_hours(sent or plus_hours(aware, 24), 72), "start": sent or plus_hours(aware, 24),
             "to": "National authority for telecom breaches", "what": "Second notification with the missing facts, within three days of the first",
             "law": "Regulation 611/2013 Art. 2(3)"}]


def span(delta):
    minutes = int(abs(delta.total_seconds()) // 60)
    days, rest = divmod(minutes, 1440)
    hours, minutes = divmod(rest, 60)
    return (f"{days} d " if days else "") + f"{hours} h {minutes:02d} min"


def build(args):
    notes = []
    tz = zone(args.tz) if args.tz else None
    aware = moment(args.aware, tz, notes, "--aware")
    now = moment(args.now, tz or aware.tzinfo, notes, "--now") if args.now else datetime.now(UTC).astimezone(aware.tzinfo)
    if aware > now:
        raise Problem(f"--aware ({aware:%Y-%m-%d %H:%M}) is later than now ({now:%Y-%m-%d %H:%M}). Check the date, or give --now for an exercise")
    optional = {}
    for key in ("sent", "fix", "classified", "dora_initial", "dora_intermediate"):
        value = getattr(args, key)
        optional[key] = moment(value, tz or aware.tzinfo, notes, f"--{key.replace('_', '-')}") if value else None
        if key not in ("fix", "classified") and optional[key] and optional[key] < aware:
            raise Problem(f"--{key.replace('_', '-')} is earlier than --aware")
    if optional["dora_initial"] and optional["dora_intermediate"] and optional["dora_intermediate"] < optional["dora_initial"]:
        raise Problem("--dora-intermediate is earlier than --dora-initial")
    try:
        holidays = {date.fromisoformat(item.strip()) for item in (args.holidays or "").split(",") if item.strip()}
    except ValueError:
        raise Problem("--holidays: write dates with commas, 2027-03-08,2027-04-05")
    regimes = [item.strip() for item in args.regime.split(",") if item.strip()]
    for item in regimes:
        if item not in REGIMES:
            raise Problem(f"unknown regime '{item}'. Choose from: {', '.join(REGIMES)}")
    if "dora" not in regimes and any(optional[key] for key in ("classified", "dora_initial", "dora_intermediate")):
        raise Problem("--classified, --dora-initial and --dora-intermediate belong to the regime dora: add it to --regime")
    rows = []
    if args.role in ("processor", "both"):
        rows.append({"regime": "gdpr", "due": None, "start": aware, "to": "Every customer whose data is affected",
                     "what": "Notice without undue delay. The law gives no number and you need no risk assessment first. The contract may set hours",
                     "law": "GDPR Art. 33(2)"})
    for item in dict.fromkeys(regimes):
        if item == "gdpr" and args.role == "processor":
            notes.append("As a processor you do not notify the authority: your customer does. In principle its 72 hours start when you tell it "
                         "(EDPB Guidelines 9/2022, para 44), so each hour you wait delays the people affected. For your own data, such as accounts "
                         "and staff, you are a controller: use --role both.")
            continue
        rows += rows_for(item, aware, optional["sent"], optional["fix"], tz, holidays, notes, optional)
    rows += [contract(item, aware, tz or aware.tzinfo, holidays, notes) for item in args.contract]
    rows.sort(key=lambda row: (row["due"] is not None, row["due"] or aware))

    if "gdpr" in regimes and args.role == "both":
        notes.append("The 72-hour row is for data you control yourself. For data you hold for customers, the customers notify the authority.")
    if "gdpr" in regimes and args.role != "processor":
        limit = plus_hours(aware, 72)
        days = [aware.date() + timedelta(days=n) for n in range((limit.date() - aware.date()).days + 1)]
        weekend = [day for day in days if not working(day, holidays)]
        if weekend:
            notes.append("Weekends and holidays count. " + ", ".join(f"{day:%a %Y-%m-%d}" for day in weekend) + " fall inside the 72 hours. Regulation "
                         "1182/71 Art. 3(3) includes them, and the shift to the next working day in Art. 3(4) is only for periods not expressed in hours.")
            notes.append("Art. 3(5) of the same regulation says that a period of two days or more includes at least two working days. Whether that "
                         "lengthens the 72 hours is a question for a lawyer who defends a late notification, not something to plan on.")
        notes.append(f"Strictly, Regulation 1182/71 Art. 3(1) leaves out the hour in which you became aware, so the 72 hours would end at "
                     f"{reading_1182(aware, 72):%a %Y-%m-%d %H:%M}. The table uses the earlier, exact time. Use that one.")
        notes.append("72 hours is the outer limit, not the plan: the duty is 'without undue delay' (Art. 33(1)).")
        notes.append("People at high risk are told without undue delay (Art. 34(1)). There is no number of hours, and it does not wait for the authority.")
    if holidays == set():
        notes.append("No public holidays given: only Saturdays and Sundays are treated as non-working.")
    for row in rows:
        row["used"] = now - row["start"]
        row["left"] = row["due"] - now if row["due"] else None
        if row["due"]:
            total = (row["due"] - row["start"]).total_seconds()
            row["share"] = max(0, ceil(100 * row["used"].total_seconds() / total)) if total else 100
    return aware, now, rows, notes


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--aware", required=True, help="when you became aware: reasonably certain that data or the service was compromised")
    parser.add_argument("--tz", help="time zone of the times you type, for example Europe/Warsaw")
    parser.add_argument("--role", choices=("controller", "processor", "both"), default="controller", help="your role for the personal data")
    parser.add_argument("--regime", default="gdpr", help="comma separated: " + ", ".join(REGIMES))
    parser.add_argument("--contract", action="append", default=[], metavar="NAME=24h", help="contract deadline, may repeat")
    parser.add_argument("--sent", help="when the 72-hour notification (telecom: the first one) was sent")
    parser.add_argument("--fix", help="when a fix or mitigation became available (CRA vulnerability)")
    parser.add_argument("--classified", help="dora: when the financial entity classified the incident as major")
    parser.add_argument("--dora-initial", help="dora: when the initial notification was sent")
    parser.add_argument("--dora-intermediate", help="dora: when the latest intermediate report was sent")
    parser.add_argument("--now", help="count from this time instead of the computer's clock")
    parser.add_argument("--holidays", help="public holidays, comma separated dates")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    args = parser.parse_args()
    try:
        aware, now, rows, notes = build(args)
    except Problem as error:
        sys.exit(f"error: {error}")
    if args.json:
        print(json.dumps({"aware": aware.isoformat(), "now": now.isoformat(), "notes": notes, "deadlines": [
            {"regime": r["regime"], "due": r["due"].isoformat() if r["due"] else None, "to": r["to"], "what": r["what"], "basis": r["law"],
             "hours_left": round(r["left"].total_seconds() / 3600, 1) if r["left"] is not None else None,
             "overdue": bool(r["left"] is not None and r["left"] < timedelta(0))} for r in rows]}, indent=2))
        return
    print(f"Aware:  {aware:%a %Y-%m-%d %H:%M %Z} ({aware.astimezone(UTC):%Y-%m-%d %H:%M} UTC)")
    print(f"Now:    {now:%a %Y-%m-%d %H:%M %Z}. Used so far: {span(now - aware)}\n")
    for row in rows:
        if row["due"] is None:
            print("NOW               without undue delay")
        else:
            state = f"OVERDUE by {span(row['left'])}" if row["left"] < timedelta(0) else (
                f"{span(row['left'])} left" + (f", {row['share']}% used" if row["used"] >= timedelta(0) else ""))
            print(f"{row['due']:%a %Y-%m-%d %H:%M}  {state}")
        print(f"    {row['to']}\n    {row['what']}\n    [{row['law']}]")
        if row["left"] is not None and row["left"] < timedelta(0):
            print("    If it was not sent: send it now and give the reasons for the delay. A late notice is better than none.")
        print()
    print("Notes")
    for note in notes:
        print(f"- {note}")
    print("- This counts time. It does not decide which law applies or whether you must notify. A lawyer checks both, and the clock runs meanwhile.")


if __name__ == "__main__":
    main()
