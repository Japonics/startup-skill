#!/usr/bin/env python3
"""Works out the calendar of a switch under Art. 25 of the Data Act, (EU) 2023/2854.

    python3 scripts/switch_dates.py 2027-02-01 --notice-days 30
    python3 scripts/switch_dates.py 2027-02-01 --notice-months 2 --retrieval 45 --holidays 2027-02-10
    python3 scripts/switch_dates.py 2027-02-01 --notice-days 0 --alternative-days 90
    python3 scripts/switch_dates.py 2027-02-01 --notice-days 30 --erase-only
    python3 scripts/switch_dates.py 2027-02-01 --notice-days 30 --charges-end YYYY-MM-DD

The days above are invented. --charges-end is the day from which Art. 29(1) forbids
switching charges: read it in the article. Without it the line on charges is unchecked.

Prints the latest dates. An earlier end is always allowed if both agree and the
switch has worked. Days are calendar days after the day of the request; how a
period is counted under the law of the contract, and what happens if it ends on a
holiday, is a question for the lawyer. Offline, standard library, Python 3.9+.
"""
import argparse
import calendar
import datetime
import sys

LAW = "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023R2854"


def day(text):
    try:
        return datetime.date.fromisoformat(text)
    except ValueError:
        raise argparse.ArgumentTypeError("use YYYY-MM-DD")


def add_months(start, months):
    index = start.month - 1 + months
    year, month = start.year + index // 12, index % 12 + 1
    return datetime.date(year, month, min(start.day, calendar.monthrange(year, month)[1]))


def working_days(start, number, holidays):
    current = start
    while number:
        current += datetime.timedelta(days=1)
        if current.weekday() < 5 and current not in holidays:
            number -= 1
    return current


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("request", type=day, help="day the customer's notice arrived, YYYY-MM-DD")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--notice-days", type=int, help="notice period of the contract in days")
    group.add_argument("--notice-months", type=int, help="notice period of the contract in months, at most 2")
    parser.add_argument("--transition", type=int, default=30, help="transition in calendar days, at most 30, default 30")
    parser.add_argument("--alternative-days", type=int, help="longer transition in days, if 30 are technically not feasible, at most seven months")
    parser.add_argument("--retrieval", type=int, default=30, help="days to fetch the data afterwards, at least 30, default 30")
    parser.add_argument("--holidays", default="", help="public holidays, comma-separated, for the 14 working days")
    parser.add_argument("--charges-end", type=day, metavar="DATE", help="day from which no switching charges are allowed, as read in Art. 29(1)")
    parser.add_argument("--erase-only", action="store_true", help="the customer wants erasure, no switch")
    args = parser.parse_args()
    try:
        holidays = {day(h.strip()) for h in args.holidays.split(",") if h.strip()}
    except argparse.ArgumentTypeError as error:
        parser.error(f"--holidays: {error}")
    limit = add_months(args.request, 2)
    if args.notice_months is not None:
        if args.notice_months < 0:
            parser.error("--notice-months must not be negative")
        notice = add_months(args.request, args.notice_months)
    else:
        if args.notice_days < 0:
            parser.error("--notice-days must not be negative")
        notice = args.request + datetime.timedelta(days=args.notice_days)
    if notice > limit:
        sys.exit(f"Not allowed: the notice period ends on {notice}, but two months are the maximum ({limit}, Art. 25(2)(d)).")
    if not 1 <= args.transition <= 30:
        sys.exit("Not allowed: the transition period is at most 30 calendar days (Art. 25(2)(a)). For more use --alternative-days.")
    if args.retrieval < 30:
        sys.exit("Not allowed: at least 30 calendar days to fetch the data (Art. 25(2)(g)).")
    rows = [(args.request, "Request received. Confirm it in writing")]
    if args.erase_only:
        rows.append((notice, "End of notice: contract ends, tell the customer (Art. 25(2)(c)(ii)). Erase as agreed; the retrieval period is tied to a switch, so offer a last export before"))
    else:
        rows.append((working_days(args.request, 14, holidays), "Last day to say, with reasons, that 30 days are technically not feasible (Art. 25(4), 14 working days)"))
        rows.append((notice, "End of notice: transition starts, the service goes on"))
        if args.alternative_days is not None:
            try:
                end = notice + datetime.timedelta(days=args.alternative_days)
            except OverflowError:
                parser.error("--alternative-days is too large")
            top = add_months(notice, 7)
            if args.alternative_days <= 30:
                sys.exit("Not allowed: --alternative-days is for a transition longer than 30 calendar days (Art. 25(4)). For 30 or fewer use --transition.")
            if end > top:
                sys.exit(f"Not allowed: seven months are the maximum ({top}, Art. 25(4)).")
            text = "End of the longer transition you justified (Art. 25(4))"
        else:
            end = notice + datetime.timedelta(days=args.transition)
            text = "End of the transition: the switch is done (Art. 25(2)(a)). The customer may extend once (Art. 25(5))"
        rows.append((end, text + ". Contract ends when the switch has succeeded: tell the customer (Art. 25(2)(c)(i))"))
        last = end + datetime.timedelta(days=args.retrieval)
        rows.append((last, "Last day to fetch data (Art. 25(2)(g))"))
        rows.append((last + datetime.timedelta(days=1), "Full erasure from now on, if the switch succeeded (Art. 25(2)(h)). Confirm it"))
    for date, text in sorted(rows, key=lambda r: r[0]):
        print(f"{date} {date.strftime('%a')}  {text}")
    ban = args.charges_end
    if args.erase_only:
        return
    if ban is None:
        print(f"Switching charges: UNCHECKED. Read in Art. 29(1) from which day they are forbidden and pass it as --charges-end: {LAW}")
    elif end < ban:
        print("Switching charges: at cost at most, and only if stated before the contract (Art. 29(2) to (4)).")
    elif args.request < ban:
        print(f"Switching charges: none from {ban} (Art. 29(1)). This switch runs across that day: charge nothing, or ask the lawyer.")
    else:
        print("Switching charges: none (Art. 29(1)).")


if __name__ == "__main__":
    main()
