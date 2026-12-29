#!/usr/bin/env python3
"""Choose places to launch, make tagged links, and read the launch log.

Reads local files only. Sends nothing anywhere and publishes nothing.

    python3 scripts/launch_plan.py fit --buyers software-buyers --have live,own_domain,software,english
    python3 scripts/launch_plan.py links https://example.com/ --campaign launch --places product-hunt,saashub
    python3 scripts/launch_plan.py report startup/gtm/launch-log.csv --rate 30
"""
import argparse
import csv
import json
import re
import sys
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

DATA = Path(__file__).resolve().parent.parent / "assets" / "venues.json"

BUYERS = {
    "technical": "developers and technical founders",
    "makers": "people who build and launch products themselves",
    "software-buyers": "people comparing or replacing software",
    "consumers": "private people looking for an answer",
    "local": "local or offline customers, such as clinics or craftsmen",
}
FACTS = {
    "live": "a product strangers can use today",
    "try_free": "a way to try it easily, best without an account",
    "own_domain": "a site on your own domain",
    "software": "a software product (not an agency, course or newsletter)",
    "english": "a product and page in English",
    "developer": "a tool for developers",
    "eu_company": "a company, and any parent company, based in Europe",
    "budget": "money for a paid listing",
    "member": "a founder who already takes part in that community",
}
ROLES = [
    ("main", "MAIN PLACES: choose two or three, one per week"),
    ("practice", "PRACTICE: a first reaction before a main place"),
    ("background", "BACKGROUND: one afternoon, five at most"),
    ("optional", "OPTIONAL: only with a clear reason"),
]
NUMBERS = ["hours", "money", "visits", "signups", "active", "paying"]


def chosen(text, allowed, option):
    items = [part.strip() for part in text.split(",") if part.strip()]
    wrong = [item for item in items if item not in allowed]
    if wrong:
        sys.exit(f"{option}: unknown value {', '.join(wrong)}. Use: {', '.join(allowed)}")
    return items


def load_venues():
    return json.loads(DATA.read_text(encoding="utf-8"))


def fit(args):
    buyers = chosen(args.buyers, BUYERS, "--buyers")
    if not buyers:
        sys.exit("--buyers: name at least one group")
    have = set(chosen(args.have, FACTS, "--have"))
    data = load_venues()
    ready, later, skip = [], [], []
    for venue in data["venues"]:
        if not set(venue["audience"]) & set(buyers):
            skip.append(venue)
            continue
        missing = [need for need in venue["needs"] if need not in have]
        (later if missing else ready).append((venue, missing))

    print(f"Rules last checked on {data['checked']}. Open the current rules before you act.")
    if "local" in buyers:
        print("\nLOCAL CUSTOMERS: none of these places holds them. Start with first-customers and")
        print("references/venues.md, section 4 (associations, national forums, marketplaces of tools they use).")
    for role, title in ROLES:
        rows = [venue for venue, _ in ready if venue["role"] == role]
        if rows:
            print(f"\n{title}")
        for venue in rows:
            print(f"- {venue['name']}  [{venue['id']}]")
            print(f"    {venue['verdict']}")
            print(f"    Text: {venue['text']}")
            print(f"    Rules: {venue['rules']} ({venue['checked']})")
            for wish in venue["prefers"]:
                if wish not in have:
                    print(f"    Better with: {FACTS[wish]}")
    if later:
        print("\nNOT YET: something is missing")
        for venue, missing in later:
            print(f"- {venue['name']}: needs " + "; ".join(FACTS[need] for need in missing))
    if skip:
        print("\nWRONG AUDIENCE for the buyers you named")
        for venue in skip:
            print(f"- {venue['name']}: {', '.join(BUYERS[group] for group in venue['audience'])}")
    print("\nNOT A PLACE TO LAUNCH")
    for venue in data["rejected"]:
        print(f"- {venue['name']}: {venue['reason']}")
    if buyers != ["makers"] and any("makers" in venue["audience"] for venue, _ in ready):
        print("\nNote: several of these places are read mostly by other founders. Their votes are not demand.")
    print("Places your own users named come before everything on this list.")


def links(args):
    parts = urlsplit(args.url)
    if parts.scheme not in ("http", "https") or not parts.netloc:
        sys.exit("The address must start with http:// or https://")
    known = [venue["id"] for venue in load_venues()["venues"]]
    places = [part.strip() for part in args.places.split(",") if part.strip()] or known
    query = [(key, value) for key, value in parse_qsl(parts.query, keep_blank_values=True)
             if not key.startswith("utm_")]
    for place in places:
        if not re.fullmatch(r"[a-z0-9-]+", place):
            sys.exit(f"'{place}': use lower-case letters, digits and hyphens")
        tags = query + [("utm_source", place), ("utm_medium", "launch"), ("utm_campaign", args.campaign)]
        note = "" if place in known else "  (your own place)"
        print(f"{place}: {urlunsplit(parts._replace(query=urlencode(tags)))}{note}")


def parse_number(raw):
    """1500, 1500.50, 1500,50, 1.500,50 and 1,500.50 are clear. 1,500 and 1.500 are not, so they are refused."""
    clean = re.sub(r"[\s\u00a0\u202f_']", "", raw or "")
    if re.fullmatch(r"[-+]?[1-9]\d{0,2}[.,]\d{3}", clean):
        raise ValueError(f"'{raw}' can mean two numbers: write {re.sub('[.,]', '', clean)} or {float(clean.replace(',', '.'))}")
    if re.fullmatch(r"\d*\.?\d+|\d+\.", clean):
        return float(clean)
    if re.fullmatch(r"\d+,(\d{1,2}|\d{4,})|0,\d+", clean):
        return float(clean.replace(",", "."))
    if re.fullmatch(r"\d{1,3}(\.\d{3})+,\d+", clean):
        return float(clean.replace(".", "").replace(",", "."))
    if re.fullmatch(r"\d{1,3}(,\d{3})+\.\d+|\d{1,3}(,\d{3}){2,}", clean):
        return float(clean.replace(",", ""))
    if re.fullmatch(r"\d{1,3}(\.\d{3}){2,}", clean):
        return float(clean.replace(".", ""))
    raise ValueError(f"'{raw}' is not a number of zero or more")


def amount(raw):
    try:
        return parse_number(raw)
    except ValueError as error:
        raise argparse.ArgumentTypeError(str(error))


def number(row, field, line):
    text = (row.get(field) or "").strip()
    if not text:
        return None
    try:
        return parse_number(text)
    except ValueError as error:
        sys.exit(f"Row {line}, column '{field}': {error}")


def verdict(total):
    if any(total[field] is None for field in ("visits", "signups", "active", "paying")):
        return "numbers missing, no verdict yet"
    if total["paying"]:
        return "brought paying users: try it again, then consider marketing-channel"
    if total["active"]:
        return "active users, nobody pays: ask them why (pricing)"
    if total["signups"]:
        return "sign-ups, nobody returned: onboarding-and-retention"
    if total["visits"]:
        return "visits, no sign-ups: check that the page keeps the promise of the post"
    return "nobody came: another title or another place"


def report(args):
    try:
        handle = open(args.log, newline="", encoding="utf-8-sig")
    except OSError as error:
        sys.exit(f"Cannot open {args.log}: {error.strerror}")
    places = {}
    with handle:
        reader = csv.DictReader(handle)
        absent = [name for name in ["place"] + NUMBERS if name not in (reader.fieldnames or [])]
        if absent:
            sys.exit(f"Missing columns: {', '.join(absent)}")
        for row in reader:
            line = reader.line_num
            name = (row["place"] or "").strip()
            values = {field: number(row, field, line) for field in NUMBERS}
            if not name:
                if any(value is not None for value in values.values()):
                    sys.exit(f"Row {line}: the place is missing")
                continue
            total = places.setdefault(name, dict.fromkeys(NUMBERS, 0.0))
            for field, value in values.items():
                # One missing number makes the sum unknown: a gap is not a zero.
                total[field] = None if value is None or total[field] is None else total[field] + value
    if not places:
        sys.exit("The log has no rows yet")

    def show(value):
        return "?" if value is None else f"{value:g}"

    ordered = sorted(places.items(), key=lambda item: [-(item[1][field] or 0) for field in ("paying", "active", "signups")])
    for name, total in ordered:
        print(f"{name}")
        print("  " + ", ".join(f"{field} {show(total[field])}" for field in NUMBERS))
        for low, high in (("active", "signups"), ("paying", "signups"), ("signups", "visits")):
            if None not in (total[low], total[high]) and total[low] > total[high]:
                print(f"  check: more {low} than {high}. Some users came without the tagged link, or the log is wrong")
        if None not in (total["hours"], total["money"]):
            cost = total["hours"] * args.rate + total["money"]
            line = f"  cost with time: {cost:.0f}"
            for field, label in (("active", "active user"), ("paying", "paying user")):
                if total[field]:
                    line += f", {cost / total[field]:.0f} per {label}"
            print(line)
        if total["signups"] is not None and 0 < total["signups"] < 20:
            print("  fewer than 20 sign-ups: do not calculate percentages, talk to these people")
        print(f"  {verdict(total)}")
    print(f"\nHour rate used: {args.rate:g}. One launch is one attempt, not proof about the place.")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    values = lambda table: "\n".join(f"  {key}: {text}" for key, text in table.items())

    one = commands.add_parser("fit", help="which places fit the product",
                              formatter_class=argparse.RawDescriptionHelpFormatter,
                              epilog=f"buyers:\n{values(BUYERS)}\n\nfacts:\n{values(FACTS)}")
    one.add_argument("--buyers", required=True, help="who should use the product, separated by commas")
    one.add_argument("--have", default="", help="facts that are true today, separated by commas")
    one.set_defaults(run=fit)

    two = commands.add_parser("links", help="one tagged link per place")
    two.add_argument("url")
    two.add_argument("--campaign", default="launch")
    two.add_argument("--places", default="", help="separated by commas, your own names allowed; default: all")
    two.set_defaults(run=links)

    three = commands.add_parser("report", help="what each place brought")
    three.add_argument("log")
    three.add_argument("--rate", type=amount, required=True, help="what an hour of the founder's work costs")
    three.set_defaults(run=report)

    args = parser.parse_args()
    args.run(args)


if __name__ == "__main__":
    main()
