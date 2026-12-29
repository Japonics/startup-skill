#!/usr/bin/env python3
"""Tests the data file of a founder exit agreement for contradictions.

  check_exit.py startup/founders/conflict/exit-agreement.json

It counts shares (held = earned + unearned = sold + kept, and the sum of the buyers), and looks for a leaver who
signs for the company, a price paid in instalments with no security, a release that comes before payment,
guarantees with no date, rights that were never transferred, and an unpaid ban on competition for an employee.
Covers assets/founder-exit-agreement.html and the Polish version. Standard library only, sends nothing.
It does not say whether the terms are fair or lawful: that is the lawyer's work.
Exit code 0: nothing found. 1: contradictions found. 2: the file cannot be read.
"""
import argparse
import json
import re
import sys


class Ambiguous(ValueError):
    pass


def group(data, key):
    return data.get(key) if isinstance(data.get(key), dict) else {}


def rows(data, key):
    return [r for r in data.get(key) or [] if isinstance(r, dict)] if isinstance(data.get(key), list) else []


def parse_number(value):
    """5000, "5 000", "10,5", "1.500,50" and "1,500.50" are clear. "1,500" and "1.500" can mean two numbers: Ambiguous."""
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return float(value)
    text = re.sub(r"[\s\u00a0\u202f_']", "", str(value))
    if re.fullmatch(r"[1-9]\d{0,2}[.,]\d{3}", text):
        plain, point = re.sub(r"[.,]", "", text), text.replace(",", ".")
        raise Ambiguous(f"'{value}' can mean two numbers. Write {plain} or {point.rstrip('0').rstrip('.')}, without a thousands separator.")
    if re.fullmatch(r"\d+([.,]\d+)?", text):
        return float(text.replace(",", "."))
    if re.fullmatch(r"\d{1,3}(\.\d{3})+,\d+", text) or re.fullmatch(r"\d{1,3}(\.\d{3}){2,}", text):
        return float(text.replace(".", "").replace(",", "."))
    if re.fullmatch(r"\d{1,3}(,\d{3})+\.\d+", text) or re.fullmatch(r"\d{1,3}(,\d{3}){2,}", text):
        return float(text.replace(",", ""))
    raise ValueError(f"'{value}' is not a number.")


def number(value):
    """The number, or None when the text is not one. An ambiguous number still stops the check."""
    try:
        return parse_number(value)
    except Ambiguous:
        raise
    except ValueError:
        return None


def same(one, two):
    return abs(one - two) < 1e-6


def check(data):
    wrong, look = [], []
    count = {k: number(group(data, "count").get(k)) for k in ("held", "earned", "unearned", "sold", "kept")}
    sold = count["sold"] if data.get("buyback") is True else 0
    kept = count["kept"] if data.get("keeps_shares") is True else 0
    if count["held"] is None:
        wrong.append("Shares: the number of shares the leaver holds is missing or not a number.")
    elif sold is None or kept is None:
        wrong.append("Shares: give the shares sold and the shares kept as numbers.")
    elif not same(sold + kept, count["held"]):
        wrong.append(f"Shares: {sold:g} sold and {kept:g} kept make {sold + kept:g}, but the leaver holds {count['held']:g}.")
    if data.get("vesting_applies") is True:
        if None in (count["earned"], count["unearned"]):
            wrong.append("Shares: give the earned and unearned shares as numbers.")
        elif count["held"] is not None and not same(count["earned"] + count["unearned"], count["held"]):
            wrong.append("Shares: earned and unearned shares do not add up to the shares held.")
        elif sold is not None and sold > count["unearned"] + 1e-6:
            look.append("The leaver also sells earned shares. Does the price reflect that?")
        elif sold is not None and sold < count["unearned"] - 1e-6:
            look.append("The leaver keeps shares that were not earned. Is that agreed?")
    if data.get("buyback") is True:
        bought = [number(r.get("shares")) for r in rows(data, "sales")]
        if not bought or None in bought:
            wrong.append("Shares: every buyer needs a number of shares.")
        elif sold is not None and not same(sum(bought), sold):
            wrong.append(f"Shares: the buyers take {sum(bought):g}, but {sold:g} are sold.")
        if data.get("payment") == "instalments" and str(data.get("security") or "").strip().lower() in ("", "none", "brak"):
            look.append("Price in instalments without security: the leaver carries the risk.")
        firm = str(group(data, "firm").get("name") or "").lower()
        if any("company" in str(r.get("buyer")).lower() or "spółka" in str(r.get("buyer")).lower() or firm and str(r.get("buyer")).lower() == firm
               for r in rows(data, "sales")):
            look.append("The company buys its own shares: the lawyer checks whether it may, the resolution and the money allowed for it.")
    leaver, signs = str(data.get("leaver") or "").strip().lower(), str(group(data, "firm").get("signatory") or "").lower()
    if leaver and leaver in signs:
        wrong.append("The leaver signs for the company as well. Somebody else must represent it.")
    if any(leaver and leaver == str(r.get("name") or "").strip().lower() for r in rows(data, "buyers")):
        wrong.append("The leaver is also listed as a remaining founder.")
    for row in rows(data, "guarantees") if data.get("has_guarantees") is True else []:
        if not row.get("by"):
            wrong.append(f"Guarantees: no date for '{row.get('item') or '?'}'.")
    if data.get("has_guarantees") is True and data.get("personal_cover") is not True:
        look.append("Only the company stands behind the guarantees. Is there money in it?")
    if data.get("ip_mode") == "sign":
        look.append("The rights to the work are transferred in a separate document: have it ready for the same signing.")
    if data.get("release") is True and data.get("payment") == "instalments":
        look.append("The settlement of claims waits for the last instalment. Do both sides know that?")
    if data.get("employed") is True and data.get("competition") in ("customers", "full") and data.get("competition_paid") is not True:
        look.append("The leaver is an employee and the ban after leaving is unpaid. In many countries it does not bind.")
    if number(data.get("thinking_days")) == 0:
        look.append("No time to think before signing. That helps whoever attacks the agreement later.")
    return wrong, look


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file")
    args = parser.parse_args()
    try:
        with open(args.file, encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError) as error:
        print(f"cannot read {args.file}: {error}", file=sys.stderr)
        return 2
    if not isinstance(data, dict):
        print(f"cannot read {args.file}: it must hold a JSON object", file=sys.stderr)
        return 2
    try:
        wrong, look = check(data)
    except Ambiguous as error:
        print(f"cannot read a number in {args.file}: {error}", file=sys.stderr)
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
