#!/usr/bin/env python3
"""Withdrawal deadline, refund date and refund amount for one consumer order.

    refund_calc.py deadline --kind service --start 2027-03-01 --informed yes
    refund_calc.py refund-date --kind goods --notice 2027-03-10 --goods-back 2027-03-30
    refund_calc.py amount --kind service --price 120 --period-days 365 --used-days 10 --informed yes --requested yes

Rules: Directive 2011/83/EU (CRD) Arts 9, 10, 13, 14 and 16, Regulation 1182/71 Art. 3, and for --rule uk the
Consumer Contracts Regulations 2013. It explains every line. It does not decide whether someone is a consumer,
whether an exception applies, or what a national act adds. Public holidays come from you: the script knows none.
Standard library only. A lawyer checks the method before you rely on it.
"""
import argparse
import calendar
import json
import re
import sys
from datetime import date, timedelta
from decimal import ROUND_DOWN, Decimal

CENT = Decimal("0.01")


def day(text):
    try:
        return date.fromisoformat(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"'{text}' is not a date in the form YYYY-MM-DD")


def days(text):
    return {day(part.strip()) for part in text.split(",") if part.strip()}


def number(text):
    """120, 120.50, 120,50, 1 200,50, 1.200,50 and 1,200.50 are clear. 1,200 and 1.200 are not, so they are refused."""
    clean = re.sub(r"[\s\u00a0\u202f_']", "", text)
    if re.fullmatch(r"[-+]?[1-9]\d{0,2}[.,]\d{3}", clean):
        raise argparse.ArgumentTypeError(f"'{text}' can mean two numbers: write {re.sub('[.,]', '', clean)} or {float(clean.replace(',', '.'))}")
    if re.fullmatch(r"[-+]?\d*\.?\d+", clean) or re.fullmatch(r"[-+]?\d+\.", clean):
        return Decimal(clean)
    if re.fullmatch(r"[-+]?\d+,(\d{1,2}|\d{4,})", clean) or re.fullmatch(r"[-+]?0,\d+", clean):
        return Decimal(clean.replace(",", "."))
    if re.fullmatch(r"[-+]?\d{1,3}(\.\d{3})+,\d+", clean):
        return Decimal(clean.replace(".", "").replace(",", "."))
    if re.fullmatch(r"[-+]?\d{1,3}(,\d{3})+\.\d+", clean) or re.fullmatch(r"[-+]?\d{1,3}(,\d{3}){2,}", clean):
        return Decimal(clean.replace(",", ""))
    if re.fullmatch(r"[-+]?\d{1,3}(\.\d{3}){2,}", clean):
        return Decimal(clean.replace(".", ""))
    raise argparse.ArgumentTypeError(f"'{text}' is not an amount, write 120, 120.50 or 120,50")


def money(text):
    value = number(text)
    if value < 0:
        raise argparse.ArgumentTypeError("an amount cannot be negative")
    return value


def whole(text):
    try:
        value = int(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"'{text}' is not a whole number")
    if value < 0:
        raise argparse.ArgumentTypeError("a number of days or units cannot be negative")
    return value


def informed(text):
    return text if text in ("yes", "no") else day(text)


def show(value):
    return f"{value.isoformat()} ({value.strftime('%A')})"


def add_months(start, months):
    """Same date in the later month, or its last day (Reg. 1182/71 Art. 3(2)(c))."""
    index = start.month - 1 + months
    year, month = start.year + index // 12, index % 12 + 1
    return date(year, month, min(start.day, calendar.monthrange(year, month)[1]))


def roll(end, holidays, rule):
    """Move a last day that is a Saturday, Sunday or given holiday to the next working day (EU rule only)."""
    if rule == "uk":
        return end
    while end.weekday() >= 5 or end in holidays:
        end += timedelta(days=1)
    return end


def deadline(args):
    lines = []
    first_end = args.start + timedelta(days=args.period)
    what = {"service": "the contract was concluded", "digital": "the contract was concluded",
            "goods": "the customer received the goods (the last item of an order delivered in parts)"}[args.kind]
    lines.append(f"Start: {show(args.start)}, the day {what}. This day is not counted.")
    lines.append(f"Day {args.period}: {show(first_end)}. CRD Art. 9; weekends and holidays inside the period count.")
    end = first_end
    if args.informed == "no" or (isinstance(args.informed, date) and args.informed > args.start):
        long_end = add_months(first_end, 12)
        if args.informed == "no":
            end = long_end
            lines.append(f"The customer was not told about the right: 12 months are added, to {show(long_end)}. CRD Art. 10(1).")
        elif args.informed <= add_months(args.start, 12):
            end = args.informed + timedelta(days=args.period)
            lines.append(f"The information came late, on {show(args.informed)}: {args.period} days run from then, "
                         f"to {show(end)}. CRD Art. 10(2).")
        else:
            end = long_end
            lines.append(f"The information came more than 12 months after the start, too late to shorten anything: "
                         f"the period ends {show(long_end)}. CRD Art. 10.")
    else:
        lines.append("The customer had the withdrawal information in time: no extension.")
    last = roll(end, args.holidays, args.rule)
    if args.rule == "uk":
        lines.append("UK: the 2013 Regulations have no weekend rule, so the last day is not moved.")
    elif last != end:
        lines.append(f"The last day is a weekend day or a holiday you listed: it moves to {show(last)}. Reg. 1182/71 Art. 3(4).")
    else:
        lines.append("The last day is not a weekend day or a holiday you listed: it stays. Reg. 1182/71 Art. 3(4).")
    result = {"last_day": last.isoformat()}
    lines.append(f"RESULT: the customer can withdraw until the end of {show(last)}. Sending the notice by then is enough (Art. 11).")
    if args.sent:
        result["in_time"] = args.sent <= last
        lines.append(f"Notice sent {show(args.sent)}: {'in time' if result['in_time'] else 'late'}."
                     + ("" if result["in_time"] else " Check conformity rights and your own policy before you say no."))
    if args.rule != "uk" and not args.holidays:
        lines.append("Note: you gave no holidays. If the last day is a public holiday where the customer lives, run it again with --holidays.")
    if args.kind == "digital":
        lines.append("Note: for digital content the right may already be lost. Run 'amount --kind digital' to test the three conditions.")
    return result, lines


def refund_date(args):
    lines = [f"Notice received: {show(args.notice)}. This day is not counted."]
    base = args.notice + timedelta(days=14)
    back = min((d for d in (args.goods_back, args.proof) if d), default=None)
    if back and back < args.notice:
        lines.append("Note: the goods or the proof came before the notice. Check the dates.")
    result = {}
    if args.kind != "goods" or args.collect == "yes":
        if args.kind == "goods":
            lines.append("You offered to collect the goods, so you cannot wait for them. CRD Art. 13(3).")
        due = base
        lines.append(f"14 days from the notice: {show(due)}. CRD Art. 13(1).")
    elif back is None:
        lines.append(f"14 days from the notice: {show(base)}.")
        lines.append("Nothing has come back and there is no proof of sending: you may hold the refund until one of them "
                     "arrives. CRD Art. 13(3). Run this again with --goods-back or --proof.")
        lines.append("RESULT: no fixed date yet.")
        return {"due": None, "legal_end": None}, lines
    elif args.rule == "uk":
        due = back + timedelta(days=14)
        lines.append(f"Goods back or proof of sending, whichever came first: {show(back)}.")
        lines.append(f"UK: 14 days from that day: {show(due)}. Consumer Contracts Regulations 2013 reg. 34.")
    else:
        lines.append(f"14 days from the notice: {show(base)}. CRD Art. 13(1).")
        due = max(base, back)
        lines.append(f"Goods back or proof of sending, whichever came first: {show(back)}. You may hold the refund until then. Art. 13(3).")
        if back > base:
            lines.append("The 14 days have already passed on that day, so pay on the day itself: the law gives no second period.")
    last = roll(due, args.holidays, args.rule)
    if last != due and args.kind == "goods" and args.collect != "yes" and back == due and back > base:
        lines.append(f"That day is a weekend day or a holiday you listed. The next working day is {show(last)}: pay then at "
                     "the latest. Whether Reg. 1182/71 moves this day is not settled by its text, because no period ends "
                     "on it, so do not plan for more.")
    elif last != due:
        lines.append(f"The last day is a weekend day or holiday: under Reg. 1182/71 the period ends {show(last)}. "
                     "Plan for the earlier date anyway, bank transfers take time.")
    result.update(due=due.isoformat(), legal_end=last.isoformat())
    lines.append(f"RESULT: pay by {show(due)}, by the same payment method, with no fee.")
    return result, lines


def amount(args, parser):
    lines, owed = [], Decimal(0)
    if args.kind == "digital":
        missing = [name for name in ("consent", "acknowledged", "confirmed") if getattr(args, name) != "yes"]
        if missing:
            lines.append(f"Missing: {', '.join(missing)}. The right was not lost and nothing is owed for what was "
                         "delivered. CRD Arts 16(m) and 14(4)(b).")
            refund = args.price
        else:
            lines.append("Consent to immediate delivery, acknowledgement of the loss and confirmation are all recorded: "
                         "the right of withdrawal ended when delivery began. CRD Art. 16(m).")
            if args.informed != "yes":
                lines.append("Check: were the conditions under which the right is lost shown before the order (CRD Art. 6(1)(k))? "
                             "You did not confirm the information with --informed yes.")
            lines.append("This says nothing about faults: a file that does not work is a conformity claim (Directive 2019/770).")
            refund = Decimal(0)
        return finish(args.price, args.price - refund, refund, lines)
    if args.kind == "goods":
        standard = args.delivery if args.standard_delivery is None else min(args.standard_delivery, args.delivery)
        paid = args.price + args.delivery
        lines.append(f"Goods {args.price:.2f} plus outbound delivery {standard:.2f} (the cheapest standard option you offered). CRD Art. 13(1) and (2).")
        if args.delivery > standard:
            lines.append(f"The extra {args.delivery - standard:.2f} for a faster delivery the customer chose is not refunded.")
        cut = args.diminished
        if cut and args.informed != "yes":
            lines.append("You cannot deduct lost value: the customer was not informed of the right. CRD Art. 14(2).")
            cut = Decimal(0)
        elif cut > args.price:
            parser.error("--diminished cannot be more than --price")
        elif cut:
            lines.append(f"Lost value {cut:.2f}: only for handling beyond what is needed to test the goods, and you must be able to show it. Art. 14(2).")
        refund = args.price + standard - cut
        lines.append("The customer pays to send the goods back only if you said so before the sale. Art. 14(1).")
        return finish(paid, paid - refund, refund, lines)

    # services and subscriptions
    done = args.completed == "yes" and args.requested == "yes" and args.acknowledged == "yes"
    if done and args.informed != "yes":
        lines.append("Fully performed, with request and acknowledgement, but there is no record that the customer was informed "
                     "of the right of withdrawal. Without that information the consumer owes nothing, even after full "
                     "performance. CRD Art. 14(4)(a)(i) and (5), C-97/22.")
        lines.append("If the text of the acknowledgement itself gave all the information of Art. 6(1)(h), show it to a lawyer "
                     "before you refuse.")
        return finish(args.price, Decimal(0), args.price, lines)
    if done:
        lines.append("The service was fully performed, at the customer's express request and with the acknowledgement: "
                     "the right of withdrawal ended. CRD Art. 16(a).")
        return finish(args.price, args.price, Decimal(0), lines)
    if args.completed == "yes":
        lines.append("Fully performed, but the request or the acknowledgement is missing: the right was not lost. CRD Art. 16(a).")
    if args.informed != "yes" or args.requested != "yes":
        reason = "the customer was not informed of the right" if args.informed != "yes" else "there is no express request to start during the 14 days"
        lines.append(f"Nothing is owed for the time used, because {reason}. CRD Art. 14(4)(a).")
        return finish(args.price, Decimal(0), args.price, lines)
    if args.units_total is not None or args.units_used is not None:
        total, used, unit = args.units_total, args.units_used, "units"
        lines.append("You chose units (credits, calls, sessions). The Court accepted time as the measure for a subscription "
                     "(C-641/19); for prepaid units ask the lawyer to confirm this measure.")
    else:
        total, used, unit = args.period_days, args.used_days, "days"
    if total is None or used is None:
        parser.error("a service needs --period-days and --used-days, or --units-total and --units-used")
    if total == 0:
        parser.error("the period or the number of units cannot be 0")
    if used > total:
        parser.error(f"more {unit} used ({used}) than sold ({total})")
    base = args.price
    if args.separate_item:
        if args.separate_item > args.price:
            parser.error("--separate-item cannot be more than --price")
        if args.separate_agreed == "yes":
            owed += args.separate_item
            base -= args.separate_item
            lines.append(f"Separate item delivered in full at the start, with its own price in the contract: {args.separate_item:.2f} is owed. C-641/19.")
        else:
            lines.append("The separate item is ignored: the contract did not say expressly that it is supplied in full "
                         "at the start for its own price. C-641/19.")
    part = (base * used / total).quantize(CENT, ROUND_DOWN)
    owed += part
    lines.append(f"{base:.2f} x {used} / {total} {unit} = {part:.2f}, rounded down. CRD Art. 14(3).")
    lines.append("If the total price is excessive, the law measures the part by market value instead.")
    return finish(args.price, owed, args.price - owed, lines)


def finish(paid, owed, refund, lines):
    paid, owed, refund = (Decimal(v).quantize(CENT) for v in (paid, owed, refund))
    lines.append(f"RESULT: paid {paid}, you keep {owed}, you refund {refund}.")
    lines.append("Amounts are with tax, as the customer paid them. The accountant corrects the invoice and the VAT.")
    return {"paid": str(paid), "kept": str(owed), "refund": str(refund)}, lines


def build():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    yes_no = {"choices": ["yes", "no"]}

    one = commands.add_parser("deadline", help="last day on which the customer can withdraw")
    one.add_argument("--kind", choices=["service", "digital", "goods"], required=True)
    one.add_argument("--start", type=day, required=True, help="contract date; for goods the day the customer received them")
    one.add_argument("--informed", type=informed, required=True, help="yes, no, or the date the information was given late")
    one.add_argument("--period", type=int, choices=[14, 30], default=14, help="30 only for some doorstep sales in some countries")
    one.add_argument("--sent", type=day, help="the day the customer sent the notice, to test it")

    two = commands.add_parser("refund-date", help="last day to pay the refund")
    two.add_argument("--kind", choices=["service", "digital", "goods"], required=True)
    two.add_argument("--notice", type=day, required=True, help="the day the notice reached you")
    two.add_argument("--goods-back", type=day)
    two.add_argument("--proof", type=day, help="the day the customer showed proof of sending")
    two.add_argument("--collect", default="no", help="yes if you offered to collect the goods", **yes_no)

    for sub in (one, two):
        sub.add_argument("--holidays", type=days, default=set(), help="public holidays, comma separated: 2027-12-25,2027-12-26")
        sub.add_argument("--rule", choices=["eu", "uk"], default="eu")

    three = commands.add_parser("amount", help="how much to refund after a withdrawal")
    three.add_argument("--kind", choices=["service", "digital", "goods"], required=True)
    three.add_argument("--price", type=money, required=True, help="price paid, with tax, without delivery")
    three.add_argument("--informed", default="no", help="withdrawal information given before the contract", **yes_no)
    three.add_argument("--requested", default="no", help="express request to start during the 14 days is recorded", **yes_no)
    three.add_argument("--period-days", type=whole)
    three.add_argument("--used-days", type=whole, help="days supplied up to the notice")
    three.add_argument("--units-total", type=whole)
    three.add_argument("--units-used", type=whole)
    three.add_argument("--separate-item", type=money, help="price of a part supplied in full at the start")
    three.add_argument("--separate-agreed", default="no", help="the contract says so expressly, with that price", **yes_no)
    three.add_argument("--completed", default="no", help="one-off service fully performed", **yes_no)
    three.add_argument("--consent", default="no", help="digital: consent to immediate delivery", **yes_no)
    three.add_argument("--acknowledged", default="no", help="acknowledged that the right is lost", **yes_no)
    three.add_argument("--confirmed", default="no", help="digital: confirmation sent on a durable medium", **yes_no)
    three.add_argument("--delivery", type=money, default=Decimal(0))
    three.add_argument("--standard-delivery", type=money, help="price of your cheapest standard delivery")
    three.add_argument("--diminished", type=money, default=Decimal(0), help="lost value from handling beyond a test")

    for sub in (one, two, three):
        sub.add_argument("--json", action="store_true", help="machine-readable output")
    return parser


def main():
    parser = build()
    args = parser.parse_args()
    if args.command == "deadline":
        result, lines = deadline(args)
    elif args.command == "refund-date":
        result, lines = refund_date(args)
    else:
        result, lines = amount(args, parser)
    print(json.dumps({**result, "explanation": lines}, indent=2) if args.json else "\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
