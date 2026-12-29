#!/usr/bin/env python3
"""Put a company's debts next to its cash, by due date.

The first question when closing a company, and whenever money is tight, is
whether it can pay what is due. This script does the arithmetic from a list
of debts so the founder can show a lawyer or accountant one page: what is
overdue and for how long, what falls due in the next 30 and 90 days, and how
that compares with cash and money that will really come in.

It is arithmetic, not an insolvency test. The legal tests (inability to pay,
over-indebtedness, cessation of payments, no reasonable prospect) differ by
country and only a lawyer can apply them to a case.

Standard library only. Reads one local file, writes only where --out says,
sends nothing. Do not put private persons' names in the file: a role is
enough ("employee 1", "landlord").

Usage:
  liabilities_check.py startup/exit/liabilities.csv --cash 8200 --receivables 3000
  liabilities_check.py liabilities.csv --cash 8200 --today 2031-01-15 --out startup/exit/solvency-check.md

CSV columns (header row required; see assets/liabilities-template.csv):
  creditor            who is owed (a role, not a private person's name)
  kind                tax | social | salary | supplier | loan | refund | owner | other
  amount              in the company's currency: 4200.50 or 4200,50 (in quotes, or in a file with
                      semicolons between columns). 1,500 can mean two numbers: such a row is skipped
  due_date            YYYY-MM-DD
  related_party       yes if the creditor is a founder, shareholder, relative or their company
  personal_guarantee  yes if a founder guaranteed this debt privately
  disputed            yes if the company contests the debt
  notes               free text

Exit code 0; 1 when rows were skipped and the totals are too low; 2 when the file cannot be used.
"""
import argparse
import csv
import datetime as dt
import re
import sys

REQUIRED = ["creditor", "kind", "amount", "due_date", "related_party", "personal_guarantee", "disputed"]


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


def number_arg(raw):
    try:
        return parse_number(raw)
    except ValueError as error:
        raise argparse.ArgumentTypeError(str(error))


def yes(v):
    return (v or "").strip().lower() in ("yes", "y", "true", "1", "tak", "ja", "oui")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv_file")
    ap.add_argument("--cash", type=number_arg, required=True, help="money in the company's bank accounts today")
    ap.add_argument("--receivables", type=number_arg, default=0.0,
                    help="money owed to the company that will really arrive within 30 days (default 0)")
    ap.add_argument("--today", help="YYYY-MM-DD (default: today)")
    ap.add_argument("--out", help="also write the report to this file")
    a = ap.parse_args(argv)
    try:
        today = dt.date.fromisoformat(a.today) if a.today else dt.date.today()
    except ValueError:
        ap.error("--today must be YYYY-MM-DD")
    try:
        with open(a.csv_file, newline="", encoding="utf-8-sig") as fh:
            first = fh.readline()
            fh.seek(0)
            reader = csv.DictReader(fh, delimiter=";" if first.count(";") > first.count(",") else ",")
            header = [(h or "").strip() for h in (reader.fieldnames or [])]
            rows = []
            for r in reader:
                spill = r.pop(None, None)
                row = {(k or "").strip(): (v or "").strip() for k, v in r.items()}
                row["_spill"] = bool(spill)
                rows.append(row)
    except OSError as err:
        print(f"Cannot read {a.csv_file}: {err}", file=sys.stderr)
        return 2
    missing = [c for c in REQUIRED if c not in header]
    if missing:
        print("Missing columns: " + ", ".join(missing), file=sys.stderr)
        return 2

    debts, bad = [], []
    for i, r in enumerate(rows, 2):
        if not r.get("creditor"):
            if r.get("amount"):
                bad.append(f"line {i}: an amount without a creditor")
            continue
        if r["_spill"]:
            bad.append(f"line {i} ({r['creditor']}): more values than columns. An amount with a comma needs quotes: \"4200,50\"")
            continue
        try:
            amount = parse_number(r["amount"])
        except ValueError as err:
            bad.append(f"line {i} ({r['creditor']}): amount {err}")
            continue
        if amount < 0:
            bad.append(f"line {i} ({r['creditor']}): a debt cannot be negative; money owed to the company goes into --receivables")
            continue
        try:
            due = dt.date.fromisoformat(r["due_date"])
        except ValueError:
            bad.append(f"line {i} ({r['creditor']}): due_date '{r['due_date']}' is not YYYY-MM-DD")
            continue
        debts.append({"creditor": r["creditor"], "kind": r["kind"].lower() or "other", "amount": amount, "due": due,
                      "related": yes(r["related_party"]), "guarantee": yes(r["personal_guarantee"]),
                      "disputed": yes(r["disputed"]), "notes": r.get("notes", "")})
    if not debts:
        print("No readable debts in the file." + "".join(f"\n  {b}" for b in bad), file=sys.stderr)
        return 2

    def total(items):
        return sum(d["amount"] for d in items)

    overdue = [d for d in debts if d["due"] < today]
    due_today = [d for d in debts if d["due"] == today]
    next30 = [d for d in debts if today < d["due"] <= today + dt.timedelta(days=30)]
    next90 = [d for d in debts if today + dt.timedelta(days=30) < d["due"] <= today + dt.timedelta(days=90)]
    later = [d for d in debts if d["due"] > today + dt.timedelta(days=90)]
    due_now = overdue + due_today
    undisputed_now = [d for d in due_now if not d["disputed"]]

    L = []
    L.append(f"# Debts against cash, {today.isoformat()}")
    L.append("")
    L.append("Arithmetic only. Whether the company is insolvent in the legal sense is for a lawyer to say, under the law of the company's country.")
    L.append("")
    if bad:
        L.append(f"**{len(bad)} row(s) could not be read and are NOT in the totals, so the debts below are too low. Correct them and run again:**")
        L.append("")
        L.extend(f"- {b}" for b in bad)
        L.append("")
    L.append("| | Amount | Count |")
    L.append("|---|---|---|")
    L.append(f"| Cash in bank | {a.cash:,.2f} | |")
    L.append(f"| Money that will really arrive within 30 days | {a.receivables:,.2f} | |")
    L.append(f"| Overdue | {total(overdue):,.2f} | {len(overdue)} |")
    L.append(f"| Due today | {total(due_today):,.2f} | {len(due_today)} |")
    L.append(f"| Due in the next 30 days | {total(next30):,.2f} | {len(next30)} |")
    L.append(f"| Due in 31 to 90 days | {total(next90):,.2f} | {len(next90)} |")
    L.append(f"| Due later | {total(later):,.2f} | {len(later)} |")
    L.append(f"| **All debts** | **{total(debts):,.2f}** | {len(debts)} |")
    L.append("")
    gap_now = a.cash - total(undisputed_now)
    gap_30 = a.cash + a.receivables - total(undisputed_now) - total([d for d in next30 if not d["disputed"]])
    L.append("## Three comparisons")
    L.append("")
    L.append(f"1. Cash minus undisputed debts due now: **{gap_now:,.2f}**"
             + (" (cannot pay everything that is due today)" if gap_now < 0 else ""))
    L.append(f"2. Cash plus expected receipts minus undisputed debts due within 30 days: **{gap_30:,.2f}**"
             + (" (shortfall within a month)" if gap_30 < 0 else ""))
    L.append(f"3. Cash plus expected receipts minus all debts: **{a.cash + a.receivables - total(debts):,.2f}** "
             "(other assets are not counted here; list them separately at sale value)")
    if overdue:
        oldest = min(overdue, key=lambda d: d["due"])
        L.append("")
        L.append(f"Oldest overdue debt: {oldest['creditor']}, due {oldest['due'].isoformat()}, "
                 f"{(today - oldest['due']).days} days ago. Write this date down: filing periods in several countries run from the day the company could no longer pay.")
    L.append("")
    L.append("## Overdue and due now")
    L.append("")
    if due_now:
        L.append("| Creditor | Kind | Amount | Due | Days overdue | Flags |")
        L.append("|---|---|---|---|---|---|")
        for d in sorted(due_now, key=lambda d: d["due"]):
            flags = [f for f, on in (("related party", d["related"]), ("personal guarantee", d["guarantee"]),
                                     ("disputed", d["disputed"])) if on]
            L.append(f"| {d['creditor']} | {d['kind']} | {d['amount']:,.2f} | {d['due'].isoformat()} | "
                     f"{(today - d['due']).days} | {', '.join(flags) or '-'} |")
    else:
        L.append("Nothing is overdue.")
    L.append("")
    L.append("## Points to raise with the lawyer or accountant")
    L.append("")
    pts = []
    if gap_now < 0 or gap_30 < 0:
        pts.append("The company cannot cover what is due now or within a month from cash and near receipts. See an insolvency lawyer this week and take this page.")
    if a.cash + a.receivables - total(debts) < 0:
        pts.append("All debts together exceed cash and near receipts. Some countries also test whether debts exceed assets (over-indebtedness). List the other assets at sale value and ask the lawyer whether that test applies.")
    pub = [d for d in due_now if d["kind"] in ("tax", "social")]
    if pub:
        pts.append(f"Overdue tax or social contributions: {total(pub):,.2f}. Several countries attach personal liability of directors or short notification periods to these.")
    sal = [d for d in due_now if d["kind"] == "salary"]
    if sal:
        pts.append(f"Unpaid salaries: {total(sal):,.2f}. Employees have priority and their own protections in most countries.")
    rel = [d for d in debts if d["related"]]
    if rel:
        pts.append(f"Debts to founders, shareholders or relatives: {total(rel):,.2f}. Do not repay these ahead of other creditors without advice: such payments can be challenged later.")
    gua = [d for d in debts if d["guarantee"]]
    if gua:
        pts.append(f"Debts with a founder's personal guarantee: {total(gua):,.2f}. These follow the founder after the company is gone.")
    ref = [d for d in debts if d["kind"] == "refund"]
    if ref:
        pts.append(f"Customer refunds owed: {total(ref):,.2f}. Promise refunds only if every creditor can be paid.")
    dis = [d for d in debts if d["disputed"]]
    if dis:
        pts.append(f"Disputed debts: {total(dis):,.2f}, left out of comparisons 1 and 2. Ask whether they must be counted.")
    if not pts and bad:
        pts.append("Rows are missing from the totals: no conclusion can be drawn yet.")
    if not pts:
        pts.append("On these figures the company pays what is due with room to spare. If that is the whole picture, closing is a formality with a timetable.")
    L.extend("- " + p for p in pts)
    L.append("")
    L.append("Missing from this page: assets other than cash, debts not yet invoiced (notice pay, rent to the end of a lease, tax on the final period), and costs of the closing itself. Add them before deciding.")
    text = "\n".join(L) + "\n"
    sys.stdout.write(text)
    if a.out:
        with open(a.out, "w", encoding="utf-8") as fh:
            fh.write(text)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
