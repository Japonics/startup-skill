#!/usr/bin/env python3
"""Check and rank an investor list before any email goes out.

Reads a CSV (see assets/investor-list-template.csv), flags rows that should
not be contacted yet, ranks the rest by expected value (the founder's own
estimate of the chance of a yes, times the cheque they could write, an idea
from Paul Graham's "How to Raise Money") and splits them into waves.

Standard library only. Reads one local file, writes nothing unless --out is
given, sends nothing anywhere.

Examples:
  investor_list.py startup/funding/investor-list.csv --ask 400000
  investor_list.py list.csv --ask 400000 --wave 5 --today YYYY-MM-DD
  investor_list.py list.csv --ask 400000 --out startup/funding/investor-ranking.md

Columns (header row required):
  name          person or firm
  type          angel | network | fund | public | corporate
  country       two-letter code or "eu"
  stage         stage they say they invest at (free text)
  cheque_min    smallest first cheque, in the round's currency
  cheque_max    largest first cheque
  evidence_url  page that shows the cheque size, stage and a recent investment
  evidence_date date of their most recent new investment you could find (YYYY-MM-DD)
  competitor    yes if they already back a direct competitor
  intro         warm:<who can introduce you> or cold
  chance        your honest estimate of a yes, in per cent (0 to 100)
  status        todo | sent | meeting | diligence | committed | no
  notes         free text
"""
import argparse
import csv
import datetime as dt
import re
import sys

REQUIRED = ["name", "type", "country", "stage", "cheque_min", "cheque_max",
            "evidence_url", "evidence_date", "competitor", "intro", "chance", "status"]
STALE_DAYS = 548  # about 18 months without a new investment


def number(raw):
    """1500, 1500.50, 1500,50, 1 500,50, 1.500,50 and 1,500.50 are clear. 1,500 and 1.500 are not, so they are refused."""
    clean = re.sub(r"[\s\u00a0\u202f_']", "", raw)
    if re.fullmatch(r"[1-9]\d{0,2}[.,]\d{3}", clean):
        raise argparse.ArgumentTypeError(f"'{raw}' can mean two numbers. Write {re.sub('[.,]', '', clean)} or {float(clean.replace(',', '.'))}.")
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
    raise argparse.ArgumentTypeError(f"not a number of zero or more: {raw}")


def num(text):
    """The number, or None when the cell is empty or unclear: see unclear()."""
    try:
        return number(text) if (text or "").strip() else None
    except argparse.ArgumentTypeError:
        return None


def unclear(text):
    try:
        number(text)
    except argparse.ArgumentTypeError as err:
        return str(err) if (text or "").strip() else ""
    return ""


def parse_date(text):
    try:
        return dt.date.fromisoformat((text or "").strip())
    except ValueError:
        return None


def check(row, ask, today):
    """Returns (blockers, warnings, expected_value)."""
    blockers, warnings = [], []
    lo, hi = num(row.get("cheque_min")), num(row.get("cheque_max"))
    chance = num(row.get("chance"))
    if (row.get("competitor") or "").strip().lower() in ("yes", "y", "true", "1"):
        blockers.append("backs a direct competitor: do not send them your numbers")
    if not (row.get("evidence_url") or "").strip().startswith("http"):
        blockers.append("no evidence link: a name without a source is a guess")
    for column in ("cheque_min", "cheque_max", "chance"):
        if unclear(row.get(column)):
            (warnings if column == "chance" else blockers).append(f"{column}: {unclear(row.get(column))}")
    if lo is None and hi is None and not unclear(row.get("cheque_min")) and not unclear(row.get("cheque_max")):
        blockers.append("cheque size unknown: find it on their site or ask a portfolio founder")
    if lo is not None and lo > ask:
        blockers.append(f"smallest cheque {lo:,.0f} is above the whole round {ask:,.0f}")
    if hi is not None and lo is not None and hi < lo:
        warnings.append("cheque_max is below cheque_min: check the row")
    d = parse_date(row.get("evidence_date"))
    if d is None:
        warnings.append("no date of a recent investment: ask how many new cheques they plan this year")
    elif (today - d).days > STALE_DAYS:
        warnings.append(f"last new investment found is from {d.isoformat()}, over 18 months ago: the money may be spent")
    elif d > today:
        warnings.append("evidence_date is in the future: check the row")
    intro = (row.get("intro") or "").strip().lower()
    if not intro:
        warnings.append("intro path empty: write warm:<name> or cold")
    if chance is None:
        warnings.append("no chance estimate: ranked last until you give one")
    elif not 0 <= chance <= 100:
        warnings.append("chance must be between 0 and 100")
        chance = None
    if (row.get("type") or "").strip().lower() == "fund" and hi is not None and hi < ask * 0.1:
        warnings.append("their largest cheque is under a tenth of the round: you will need many like this")
    cheque = None
    if hi is not None or lo is not None:
        top = hi if hi is not None else lo
        cheque = min(top, ask)
    ev = (chance / 100.0) * cheque if (chance is not None and cheque is not None) else 0.0
    return blockers, warnings, ev


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("csv_file", help="the investor list")
    p.add_argument("--ask", type=number, required=True, help="size of the round you are raising")
    p.add_argument("--wave", type=int, default=5, help="names per wave (default 5)")
    p.add_argument("--today", help="date to measure staleness from, YYYY-MM-DD (default: today)")
    p.add_argument("--out", help="also write the report to this file")
    a = p.parse_args(argv)
    today = parse_date(a.today) if a.today else dt.date.today()
    if today is None:
        p.error("--today must be YYYY-MM-DD")
    if a.ask <= 0 or a.wave <= 0:
        p.error("--ask and --wave must be positive")

    try:
        with open(a.csv_file, newline="", encoding="utf-8-sig") as fh:
            reader = csv.DictReader(fh)
            header = [h.strip() for h in (reader.fieldnames or [])]
            rows = [{(k or "").strip(): (v or "") for k, v in r.items()} for r in reader]
    except OSError as err:
        print(f"Cannot read {a.csv_file}: {err}", file=sys.stderr)
        return 2
    missing = [c for c in REQUIRED if c not in header]
    if missing:
        print("Missing columns: " + ", ".join(missing), file=sys.stderr)
        return 2
    rows = [r for r in rows if r.get("name", "").strip()]

    ready, blocked, closed = [], [], []
    for r in rows:
        status = r.get("status", "").strip().lower() or "todo"
        blockers, warnings, ev = check(r, a.ask, today)
        item = (r, blockers, warnings, ev, status)
        if status == "no":
            closed.append(item)
        elif blockers:
            blocked.append(item)
        else:
            ready.append(item)
    ready.sort(key=lambda x: -x[3])

    out = []
    out.append(f"# Investor list check, {today.isoformat()}")
    out.append("")
    out.append(f"Round: {a.ask:,.0f}. Rows: {len(rows)}. Ready: {len(ready)}. Blocked: {len(blocked)}. Said no: {len(closed)}.")
    committed = sum(1 for x in ready if x[4] == "committed")
    if committed:
        out.append(f"Committed: {committed}. A commitment is money in the bank or a signed document, nothing less.")
    if len(ready) < 20:
        out.append(f"Only {len(ready)} usable names. The cookbook's working number is about 30: keep researching before you start.")
    warm = sum(1 for x in ready if x[0].get("intro", "").lower().startswith("warm"))
    out.append(f"Warm paths: {warm} of {len(ready)}.")
    out.append("")
    out.append("## Ranked by expected value (your chance estimate x cheque, capped at the round)")
    out.append("")
    out.append("| # | Wave | Name | Type | Country | Cheque | Chance | Expected | Intro | Status | Warnings |")
    out.append("|---|---|---|---|---|---|---|---|---|---|---|")
    for i, (r, _, warnings, ev, status) in enumerate(ready, 1):
        lo, hi = num(r.get("cheque_min")), num(r.get("cheque_max"))
        cheque = " to ".join(f"{v:,.0f}" for v in (lo, hi) if v is not None)
        wave = (i - 1) // a.wave + 1
        out.append(f"| {i} | {wave} | {r['name']} | {r['type']} | {r['country']} | {cheque} | "
                   f"{r.get('chance','').strip() or '?'}% | {ev:,.0f} | {r.get('intro','')} | {status} | "
                   f"{'; '.join(warnings) or 'none'} |")
    if blocked:
        out.append("")
        out.append("## Blocked: fix or remove before contact")
        out.append("")
        for r, blockers, warnings, _, _ in blocked:
            out.append(f"- **{r['name']}**: " + "; ".join(blockers + warnings))
    if closed:
        out.append("")
        out.append("## Said no")
        out.append("")
        out.append("Keep them on the update list if they asked to hear more. Three similar reasons tell you what to fix.")
        for r, _, _, _, _ in closed:
            out.append(f"- {r['name']}: {r.get('notes','').strip() or 'reason not recorded'}")
    out.append("")
    out.append("Expected value sorts the list; it does not predict the round. The chance column is your estimate, so the ranking is only as honest as you were.")
    text = "\n".join(out) + "\n"
    sys.stdout.write(text)
    if a.out:
        with open(a.out, "w", encoding="utf-8") as fh:
            fh.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
