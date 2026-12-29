#!/usr/bin/env python3
"""Checks an accelerator application draft, converts a deadline to European time, works out the deal.

No programme's dates or terms are built in: read them on the official page and pass them in.

Three commands:

    yc_check.py lint PATH [--max-words 120] [--strict] [--json]
        Reads a Markdown or text draft and reports what a tired reader would trip over:
        buzzwords, vague claims, numbers without a date, growth without a base,
        unfilled gaps, long sentences and long answers. It does not judge the idea
        and it does not rewrite anything.

    yc_check.py deadline "YYYY-MM-DD HH:MM" --zone America/Los_Angeles [--home-zone Europe/Warsaw]
                     [--now "YYYY-MM-DD HH:MM"]
        Converts a programme deadline to local time in European cities, so that an
        evening in California is not mistaken for the evening in Europe. --home-zone is
        the founder's own time zone: it adds the sending time there, and --now is read in it.
        YC states deadlines in Pacific time, which is the zone America/Los_Angeles.

    yc_check.py deal --fixed-cash SUM --fixed-pct PERCENT --mfn-cash SUM --cap LOW,MID,HIGH [--sold PERCENT]
        Equity cost of a deal in two parts: a fixed percentage, and an uncapped SAFE with a
        most-favoured-nation clause that takes the lowest cap agreed later. All values are
        yours; use one currency and the same unit throughout.

Standard library only. Nothing is sent anywhere and nothing is written to disk.
Exit code: 0, or 1 with --strict when lint finds problems, 2 on a usage error.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timedelta, timezone

BUZZWORDS = [
    "platform", "solution", "solutions", "ecosystem", "revolutionary", "revolutionise", "revolutionize",
    "revolutionising", "revolutionizing", "innovative", "innovation-driven", "next-generation", "next generation",
    "cutting-edge", "cutting edge", "state-of-the-art", "state of the art", "world-class", "world class",
    "best-in-class", "game-changing", "game changer", "disrupt", "disruptive", "disrupting", "empower",
    "empowering", "synergy", "synergies", "holistic", "end-to-end", "paradigm", "unlock", "unlocking",
    "supercharge", "reimagine", "reimagining", "transformative", "ai-powered", "ai-driven", "ai-native",
    "scalable", "frictionless", "mission-critical", "one-stop", "turnkey", "bleeding-edge", "unique",
    "passionate", "visionary", "democratise", "democratize", "democratising", "democratizing",
]

VAGUE = [
    r"strong interest", r"enormous interest", r"huge interest", r"great interest", r"a lot of interest",
    r"significant traction", r"strong traction", r"great traction", r"early traction", r"gaining traction",
    r"advanced talks", r"in talks with", r"in discussions with", r"several (?:large |big |major )?(?:customers|clients|companies|partners)",
    r"many (?:customers|clients|users|companies)", r"numerous", r"a number of", r"rapidly growing", r"growing rapidly",
    r"growing fast", r"exponential(?:ly)?", r"huge market", r"massive market", r"enormous market", r"multi-billion",
    r"trillion", r"no (?:direct |real |major )?(?:competition|competitors)", r"no (?:major |real |significant )?risks?",
    r"experienced team", r"world-class team", r"highly motivated", r"well positioned", r"first[- ]mover",
    r"we believe", r"we are confident", r"soon", r"in the near future", r"pipeline of", r"positive feedback",
    r"great feedback", r"very excited", r"only \d+ ?% of the market", r"just \d+ ?% of the market",
]

MACHINE_TELLS = [
    "delve", "leverage", "leveraging", "seamless", "seamlessly", "robust", "tapestry", "landscape", "journey",
    "at its core", "in today's", "it's not just", "it is not just", "not only", "furthermore", "moreover",
    "in conclusion", "elevate", "foster", "pivotal", "testament", "navigate the", "realm",
]

PLACEHOLDER = re.compile(
    r"\[[^\]\n]*to fill in[^\]\n]*\]|\bTODO\b|\bTBD\b|\bXXX\b|\[(?!x\])(?:[a-z][a-z0-9 ,/'-]{0,40}|\.\.\.)\](?!\()")
METRIC_WORD = re.compile(
    r"\b(users?|customers?|clients?|accounts?|practices|clinics|companies|sign-?ups?|downloads?|revenue|mrr|arr|"
    r"paying|subscribers?|orders?|pilots?|waitlist|waiting list|active)\b", re.I)
MONTHS = r"jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|jul(?:y)?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?"
DATE_HINT = re.compile(
    r"\b(?:" + MONTHS + r")\b|\b20\d\d\b|\b\d{4}-\d{2}-\d{2}\b|\bsince\b|\bweek of\b|\blast (?:week|month|30 days|7 days)\b|"
    r"\bper (?:month|week|year)\b|\ba (?:month|week|year)\b|\bmonthly\b|\bweekly\b|\byearly\b|\bannual", re.I)
NUMBER = re.compile(r"(?<![\w.])\d[\d,.]*\s?(?:k|m|bn)?\b", re.I)
GROWTH = re.compile(r"\d[\d,.]*\s?%[^.\n]{0,40}\b(growth|grew|increase|up)\b|\b(growth|grew|growing|increase[ds]?)\b[^.\n]{0,40}\d[\d,.]*\s?%", re.I)
BASE = re.compile(r"\bfrom\b[^.\n]{0,40}\bto\b", re.I)
SENTENCE_END = re.compile(r"(?<=[.!?])\s+")

EUROPE = [
    ("Lisbon", "Europe/Lisbon"), ("Dublin", "Europe/Dublin"), ("London", "Europe/London"),
    ("Paris", "Europe/Paris"), ("Amsterdam", "Europe/Amsterdam"), ("Berlin", "Europe/Berlin"),
    ("Warsaw", "Europe/Warsaw"), ("Tallinn", "Europe/Tallinn"), ("Helsinki", "Europe/Helsinki"),
    ("Kyiv", "Europe/Kyiv"),
]


def word_pattern(term: str) -> re.Pattern:
    return re.compile(r"(?<![\w-])" + re.escape(term) + r"(?![\w-])", re.I)


def split_sections(text: str):
    """Yield (heading, first_line_number, lines) for each block under a Markdown heading."""
    heading, start, block = "(start of file)", 1, []
    for number, line in enumerate(text.splitlines(), 1):
        if re.match(r"^#{1,6}\s", line):
            if block:
                yield heading, start, block
            heading, start, block = line.lstrip("#").strip(), number + 1, []
        else:
            block.append((number, line))
    if block:
        yield heading, start, block


def is_prose(line: str) -> bool:
    stripped = line.strip()
    if not stripped or stripped.startswith(("|", "```", ">", "<!--", "---")):
        return False
    return True


def lint(text: str, max_words: int):
    findings = []

    def add(kind, line_no, message, excerpt=""):
        findings.append({"kind": kind, "line": line_no, "message": message, "excerpt": excerpt.strip()[:160]})

    in_code = False
    in_comment = False
    for heading, _start, block in split_sections(text):
        words_in_answer = 0
        first_line = block[0][0] if block else 0
        for number, line in block:
            if line.strip().startswith("```"):
                in_code = not in_code
                continue
            if "<!--" in line:
                in_comment = True
            if in_comment:
                if "-->" in line:
                    in_comment = False
                continue
            if in_code or not is_prose(line):
                # table rows still get the placeholder check
                if not in_code and PLACEHOLDER.search(line):
                    add("gap", number, "Unfilled gap or placeholder in brackets.", line)
                continue
            words_in_answer += len(line.split())
            low = line.lower()

            for term in BUZZWORDS:
                if word_pattern(term).search(low):
                    add("buzzword", number, f'"{term}" tells the reader nothing. Say what the thing is or does.', line)
            for pattern in VAGUE:
                match = re.search(pattern, low)
                if match:
                    add("vague", number, f'"{match.group(0)}" cannot be checked. Give the number, the name or the date, or cut it.', line)
            for term in MACHINE_TELLS:
                if word_pattern(term).search(low):
                    add("tone", number, f'"{term}" reads as machine-written or padded. Use the founder\'s own plain words.', line)
            if "\u2014" in line or "\u2013" in line:
                add("tone", number, "Long dash. Use a full stop or a comma.", line)
            if PLACEHOLDER.search(line):
                add("gap", number, "Unfilled gap or placeholder in brackets.", line)

            for sentence in SENTENCE_END.split(line.strip()):
                count = len(sentence.split())
                if count > 30:
                    add("long-sentence", number, f"Sentence of {count} words. Split it: one thought each.", sentence)
                if METRIC_WORD.search(sentence) and NUMBER.search(sentence) and not DATE_HINT.search(sentence):
                    add("undated-number", number, "A number about users or money with no date or period. Add when it was true.", sentence)
                if GROWTH.search(sentence) and not BASE.search(sentence):
                    add("growth-without-base", number, 'Growth as a percentage with no base. Write "from X to Y between date and date".', sentence)
        if words_in_answer > max_words and heading != "(start of file)":
            add("long-answer", first_line, f'Answer under "{heading}" has {words_in_answer} words (limit set to {max_words}). Cut to what a reader needs.')
    return findings


def cmd_lint(args) -> int:
    try:
        with open(args.path, encoding="utf-8") as handle:
            text = handle.read()
    except OSError as error:
        print(f"error: cannot read {args.path}: {error}", file=sys.stderr)
        return 2
    findings = lint(text, args.max_words)
    if args.json:
        print(json.dumps({"file": args.path, "findings": findings}, ensure_ascii=False, indent=2))
    else:
        if not findings:
            print(f"{args.path}: nothing found. Now give it to a person outside the field and ask them to say what the company does.")
        else:
            order = ["gap", "undated-number", "growth-without-base", "vague", "buzzword", "tone", "long-sentence", "long-answer"]
            counts = {}
            for item in findings:
                counts[item["kind"]] = counts.get(item["kind"], 0) + 1
            print(f"{args.path}: {len(findings)} finding(s): " + ", ".join(f"{counts[k]} {k}" for k in order if k in counts))
            print()
            for item in sorted(findings, key=lambda f: (order.index(f["kind"]), f["line"])):
                print(f"line {item['line']:>4}  [{item['kind']}] {item['message']}")
                if item["excerpt"]:
                    print(f"           > {item['excerpt']}")
            print()
            print("These are patterns, not verdicts. A flagged word may be right in context; a clean report does not mean the text is clear.")
    return 1 if (findings and args.strict) else 0


def parse_number(raw):
    """1500, 1500.50, 1500,50, 1 500,50, 1.500,50 and 1,500.50 are clear. 1,500 and 1.500 are not, so they are refused."""
    clean = re.sub(r"[\s\u00a0\u202f_']", "", raw)
    if re.fullmatch(r"[-+]?[1-9]\d{0,2}[.,]\d{3}", clean):
        raise ValueError(f"'{raw}' can mean two numbers: write {re.sub('[.,]', '', clean)} or {float(clean.replace(',', '.'))}")
    if re.fullmatch(r"[-+]?\d*\.?\d+", clean) or re.fullmatch(r"[-+]?\d+\.", clean):
        return float(clean)
    if re.fullmatch(r"[-+]?\d+,(\d{1,2}|\d{4,})", clean) or re.fullmatch(r"[-+]?0,\d+", clean):
        return float(clean.replace(",", "."))
    if re.fullmatch(r"[-+]?\d{1,3}(\.\d{3})+,\d+", clean):
        return float(clean.replace(".", "").replace(",", "."))
    if re.fullmatch(r"[-+]?\d{1,3}(,\d{3})+\.\d+", clean) or re.fullmatch(r"[-+]?\d{1,3}(,\d{3}){2,}", clean):
        return float(clean.replace(",", ""))
    if re.fullmatch(r"[-+]?\d{1,3}(\.\d{3}){2,}", clean):
        return float(clean.replace(".", ""))
    raise ValueError(f"'{raw}' is not a number")


def number_arg(raw: str) -> float:
    try:
        return parse_number(raw)
    except ValueError as error:
        raise argparse.ArgumentTypeError(str(error))


def number_list(raw: str) -> list:
    """Several numbers: commas between them, or semicolons when the numbers have decimal commas."""
    return [parse_number(part) for part in raw.split(";" if ";" in raw else ",") if part.strip()]


def parse_local(value: str) -> datetime:
    for fmt in ("%Y-%m-%d %H:%M", "%Y-%m-%dT%H:%M", "%Y-%m-%d"):
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue
    raise ValueError(f'cannot read "{value}". Use "YYYY-MM-DD HH:MM", for example "YYYY-MM-DD 20:00" with the real date.')


def cmd_deadline(args) -> int:
    try:
        from zoneinfo import ZoneInfo
    except ImportError:
        print("error: this Python has no zoneinfo module (needs Python 3.9 or later).", file=sys.stderr)
        return 2
    try:
        source_zone = ZoneInfo(args.zone)
        moment = parse_local(args.when).replace(tzinfo=source_zone)
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    except Exception as error:  # missing tz database or unknown zone name
        print(f"error: time zone data not available for {args.zone}: {error}. "
              "On this system convert by hand at an official time service.", file=sys.stderr)
        return 2

    home, cities = None, list(EUROPE)
    if args.home_zone:
        try:
            home = ZoneInfo(args.home_zone)
        except Exception as error:
            print(f"error: --home-zone {args.home_zone}: {error}", file=sys.stderr)
            return 2
        if args.home_zone not in (zone for _city, zone in EUROPE):
            cities.insert(0, (args.home_zone, args.home_zone))
    elif args.now:
        print("error: --now needs --home-zone, the time zone your clock shows, for example Europe/Warsaw.", file=sys.stderr)
        return 2

    print(f"Deadline: {moment.strftime('%A %d %B %Y, %H:%M')} in {args.zone} (UTC{moment.strftime('%z')[:3]}:{moment.strftime('%z')[3:]})")
    print()
    print("| City | Local time | Day |")
    print("|---|---|---|")
    for city, zone in cities:
        try:
            local = moment.astimezone(ZoneInfo(zone))
        except Exception:
            continue
        shifted = " (next day)" if local.date() > moment.date() else ""
        print(f"| {city} | {local.strftime('%H:%M')} | {local.strftime('%A %d %B %Y')}{shifted} |")
    print()
    if home:
        safe = (moment.astimezone(timezone.utc) - timedelta(hours=24)).astimezone(home)
        print(f"Send by {safe.strftime('%A %d %B %Y, %H:%M')} ({args.home_zone}) at the latest: one full day early, while someone is awake to fix a failed upload.")
    else:
        print("Send one full day before the hour in your row at the latest, while someone is awake to fix a failed upload. Add --home-zone for the exact time.")
    if args.now:
        try:
            now = parse_local(args.now).replace(tzinfo=home)
        except ValueError as error:
            print(f"error: {error}", file=sys.stderr)
            return 2
        # through UTC: subtracting two times with the same zone would ignore a clock change
        seconds = (moment.astimezone(timezone.utc) - now.astimezone(timezone.utc)).total_seconds()
        hours = int(abs(seconds) // 3600)
        span = f"{hours // 24} day(s) and {hours % 24} hour(s)"
        if seconds < 0:
            print(f"The deadline passed {span} ago by this clock. Check whether the programme reads late applications.")
        else:
            print(f"Time left from {args.now} ({args.home_zone}): {span}.")
    print()
    print("Confirm the date and hour on the programme's own page before relying on this.")
    return 0


def cmd_deal(args) -> int:
    try:
        caps = number_list(args.cap)
    except ValueError as error:
        print(f"error: --cap takes one or more numbers separated by commas, or by semicolons with decimal commas: {error}", file=sys.stderr)
        return 2
    problems = []
    if not caps or any(not 0 < cap < float("inf") for cap in caps):
        problems.append("every --cap must be above zero")
    if not 0 <= args.fixed_pct < 100:
        problems.append("--fixed-pct must be from 0 to below 100")
    if not (0 <= args.fixed_cash < float("inf") and 0 <= args.mfn_cash < float("inf")):
        problems.append("sums cannot be negative")
    if args.sold is not None and not 0 <= args.sold < 100:
        problems.append("--sold must be from 0 to below 100")
    if problems:
        print("error: " + "; ".join(problems), file=sys.stderr)
        return 2

    print(f"Fixed part: {args.fixed_cash:,.0f} for {args.fixed_pct:g}%. "
          f"Second part: {args.mfn_cash:,.0f} on an uncapped SAFE with MFN. Terms as you entered them.")
    print()
    after = f" | Team and other holders after a round selling {args.sold:g}%" if args.sold is not None else ""
    print("| Lowest cap agreed later | Fixed % | Second part % | Total for the programme % | Left for the team and other holders %" + after + " |")
    print("|---|---|---|---|---|" + ("---|" if after else ""))
    warned = False
    for cap in caps:
        second = args.mfn_cash / cap * 100
        total = args.fixed_pct + second
        if total >= 100:
            print(f"| {cap:,.0f} | {args.fixed_pct:.2f} | {second:.2f} | not possible | |" + (" |" if after else ""))
            warned = True
            continue
        left = 100 - total
        row = f"| {cap:,.0f} | {args.fixed_pct:.2f} | {second:.2f} | {total:.2f} | {left:.2f} |"
        if args.sold is not None:
            row += f" {left * (1 - args.sold / 100):.2f} |"
        print(row)
    print()
    if warned:
        print("A cap this low would hand over the whole company. Check that the cap and the sums use the same unit.")
    print("Simplified: post-money SAFEs, percentages added, no other SAFEs, new option pool or pro rata purchase. For a full table use a cap table model.")
    print("Write down the page and the day you read these terms, and have a lawyer read the documents before anyone signs.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command")

    p_lint = sub.add_parser("lint", help="check a draft for buzzwords, vague claims, undated numbers and gaps")
    p_lint.add_argument("path", help="the draft file (Markdown or plain text)")
    p_lint.add_argument("--max-words", type=int, default=120, help="words allowed under one heading before a warning (default 120)")
    p_lint.add_argument("--strict", action="store_true", help="exit with code 1 when anything is found")
    p_lint.add_argument("--json", action="store_true", help="machine-readable output")
    p_lint.set_defaults(func=cmd_lint)

    p_dead = sub.add_parser("deadline", help="convert a deadline to European local times")
    p_dead.add_argument("when", help='"YYYY-MM-DD HH:MM" in the programme\'s time zone')
    p_dead.add_argument("--zone", required=True, help="time zone stated by the programme, for example America/Los_Angeles for Pacific time")
    p_dead.add_argument("--home-zone", help="the founder's time zone, for example Europe/Warsaw: shows when to send")
    p_dead.add_argument("--now", help='optional current time in --home-zone, "YYYY-MM-DD HH:MM", to show the time left')
    p_dead.set_defaults(func=cmd_deadline)

    p_deal = sub.add_parser("deal", help="equity cost of a fixed part plus an uncapped MFN SAFE, with terms you enter")
    p_deal.add_argument("--fixed-cash", type=number_arg, required=True, help="sum paid for the fixed percentage")
    p_deal.add_argument("--fixed-pct", type=number_arg, required=True, help="the fixed percentage")
    p_deal.add_argument("--mfn-cash", type=number_arg, required=True, help="sum on the uncapped SAFE with MFN (0 if none)")
    p_deal.add_argument("--cap", required=True, help="lowest later valuation cap(s), comma-separated, same unit as the sums")
    p_deal.add_argument("--sold", type=number_arg, help="percent new investors buy in the priced round (optional)")
    p_deal.set_defaults(func=cmd_deal)

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        return 2
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
