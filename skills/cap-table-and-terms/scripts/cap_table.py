#!/usr/bin/env python3
"""Model a cap table: holders, convertible instruments, one priced round, one sale.

Reads a JSON file (see assets/cap-table.example.json) and prints, as markdown:
  1. the table today, fully diluted;
  2. what each SAFE or convertible loan turns into;
  3. the table after a priced round, with the option pool counted either
     inside the pre-money valuation (existing holders pay for it) or after
     the round (everyone pays for it);
  4. optionally, who gets what if the company is sold for a given price.

It is a model for a conversation with a lawyer, not a legal record. Real
documents define "capitalisation", rounding and preferences in their own
words, and national law may round to whole shares of a fixed nominal value.

Standard library only. Reads one local file, writes only where --out says.

Usage:
  cap_table.py startup/funding/cap-table.json
  cap_table.py cap-table.json --out startup/funding/cap-table.md
  cap_table.py cap-table.json --exit 3000000 --exit 8000000

Input keys:
  currency      "EUR"
  holders       [{"name", "class", "shares"}]
                class: founder | investor | employee | adviser | options | pool
                "options" = granted options, "pool" = unallocated option pool
  convertibles  [{"name", "type", "amount", "cap", "discount", "rate", "months", "mfn"}]
                type "safe_post": cap is post-money in the Y Combinator sense
                  (ownership = amount / cap, measured after all convertibles
                  and before the new money and any new pool)
                type "loan_pre": cap is pre-money (price = cap / shares before
                  conversion); interest is simple: amount * rate% * months/12
                discount in per cent off the round price; cap 0 = no cap
                mfn true = takes the lowest cap among the other SAFEs
  round         {"investor", "pre_money", "new_money", "pool_post_pct", "pool_in_pre"}
                pool_post_pct: unallocated pool wanted after the round, in per
                  cent of all shares; pool_in_pre true = created before the
                  price is set (the "option pool shuffle")
  exit          {"prices": [..], "pref_multiple": 1, "participating": false,
                 "convertibles_preferred": true}
"""
import argparse
import json
import sys


def fail(msg):
    print("Input error: " + msg, file=sys.stderr)
    sys.exit(2)


def load(path):
    try:
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
    except OSError as err:
        fail(f"cannot read {path}: {err}")
    except json.JSONDecodeError as err:
        fail(f"{path} is not valid JSON: {err}")
    holders = data.get("holders") or []
    if not holders:
        fail("no holders")
    for h in holders:
        if not isinstance(h.get("shares"), (int, float)) or h["shares"] < 0:
            fail(f"holder {h.get('name')!r}: shares must be a number, zero or more")
        h.setdefault("class", "founder")
    for c in data.get("convertibles") or []:
        if c.get("type") not in ("safe_post", "loan_pre"):
            fail(f"convertible {c.get('name')!r}: type must be safe_post or loan_pre")
        if not c.get("amount") or c["amount"] <= 0:
            fail(f"convertible {c.get('name')!r}: amount must be above zero")
        for k in ("cap", "discount", "rate", "months"):
            c.setdefault(k, 0)
        if not 0 <= c["discount"] < 100:
            fail(f"convertible {c.get('name')!r}: discount must be between 0 and 99")
    rnd = data.get("round")
    if rnd:
        if not rnd.get("pre_money") or rnd["pre_money"] <= 0:
            fail("round.pre_money must be above zero")
        rnd.setdefault("new_money", 0)
        rnd.setdefault("pool_post_pct", 0)
        rnd.setdefault("pool_in_pre", True)
        rnd.setdefault("investor", "New investor")
        if not 0 <= rnd["pool_post_pct"] < 60:
            fail("round.pool_post_pct must be between 0 and 60")
    return data


def resolve_mfn(convs):
    caps = [c["cap"] for c in convs if c["type"] == "safe_post" and c["cap"] and not c.get("mfn")]
    notes = []
    for c in convs:
        if c.get("mfn"):
            if caps:
                c["cap"] = min(caps)
                notes.append(f"{c['name']}: most-favoured-nation right resolved to the lowest other SAFE cap, {c['cap']:,.0f}.")
            else:
                notes.append(f"{c['name']}: most-favoured-nation right with no other capped SAFE: converts at the round price.")
    return notes


def principal(c):
    if c["type"] == "loan_pre":
        return c["amount"] * (1 + c["rate"] / 100.0 * c["months"] / 12.0)
    return float(c["amount"])


def solve(data):
    """Fixed-point solution for conversion shares, new pool and round price."""
    holders = data["holders"]
    convs = data.get("convertibles") or []
    rnd = data.get("round")
    existing = float(sum(h["shares"] for h in holders))
    pool_now = float(sum(h["shares"] for h in holders if h["class"] == "pool"))
    if existing <= 0:
        fail("holders have no shares")
    conv_shares = [0.0] * len(convs)
    new_pool = 0.0
    price = None
    how = [""] * len(convs)
    for _ in range(2000):
        total_conv = sum(conv_shares)
        if rnd:
            base = existing + total_conv + (new_pool if rnd["pool_in_pre"] else 0.0)
            price = rnd["pre_money"] / base
        company_cap = existing + total_conv
        nxt = []
        for i, c in enumerate(convs):
            cands = []
            if c["cap"]:
                if c["type"] == "safe_post":
                    cands.append((c["cap"] / company_cap, "cap"))
                else:
                    cands.append((c["cap"] / existing, "cap"))
            if price is not None:
                if c["discount"]:
                    cands.append((price * (1 - c["discount"] / 100.0), "discount"))
                cands.append((price, "round price"))
            if not cands:
                nxt.append(0.0)
                how[i] = "no cap and no round: cannot be converted yet"
                continue
            best = min(cands, key=lambda x: x[0])
            how[i] = best[1]
            nxt.append(principal(c) / best[0])
        new_inv = rnd["new_money"] / price if rnd and price else 0.0
        target = 0.0
        if rnd and rnd["pool_post_pct"]:
            pct = rnd["pool_post_pct"] / 100.0
            without = existing + sum(nxt) + new_inv
            target = max(0.0, (pct * without - pool_now) / (1 - pct))
        delta = sum(abs(a - b) for a, b in zip(nxt, conv_shares)) + abs(target - new_pool)
        conv_shares = [0.5 * a + 0.5 * b for a, b in zip(nxt, conv_shares)]
        new_pool = 0.5 * target + 0.5 * new_pool
        if delta < 1e-9 * existing:
            break
    else:
        fail("the model did not settle; check caps and valuations")
    new_inv = rnd["new_money"] / price if rnd and price else 0.0
    return {"existing": existing, "pool_now": pool_now, "conv_shares": conv_shares, "how": how,
            "new_pool": new_pool, "price": price, "new_inv": new_inv}


def pct(x, total):
    return f"{100.0 * x / total:.2f}%" if total else "-"


def waterfall(rows, price, multiple, participating):
    """rows: [(name, shares, preference or 0)]. Unallocated pool is excluded by the caller."""
    prefs = {n: p * multiple for n, s, p in rows if p}
    shares = {n: s for n, s, p in rows}
    total_pref = sum(prefs.values())
    out = {n: 0.0 for n in shares}
    if price <= total_pref:
        for n, p in prefs.items():
            out[n] = price * p / total_pref if total_pref else 0.0
        return out
    if participating:
        rest = price - total_pref
        all_shares = sum(shares.values())
        for n in shares:
            out[n] = prefs.get(n, 0.0) + rest * shares[n] / all_shares
        return out
    converted = set()
    while True:
        staying = {n: p for n, p in prefs.items() if n not in converted}
        rest = price - sum(staying.values())
        base = sum(s for n, s in shares.items() if n not in staying)
        best, gain = None, 0.0
        for n, p in staying.items():
            if_joined = (rest + p) * shares[n] / (base + shares[n])
            if if_joined - p > gain:
                best, gain = n, if_joined - p
        if best is None:
            break
        converted.add(best)
    staying = {n: p for n, p in prefs.items() if n not in converted}
    rest = price - sum(staying.values())
    base = sum(s for n, s in shares.items() if n not in staying)
    for n in shares:
        out[n] = staying[n] if n in staying else (rest * shares[n] / base if base else 0.0)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("json_file", help="cap table input, see assets/cap-table.example.json")
    ap.add_argument("--exit", type=float, action="append", help="sale price to split (repeatable); overrides exit.prices")
    ap.add_argument("--out", help="also write the report to this file")
    a = ap.parse_args(argv)
    data = load(a.json_file)
    cur = data.get("currency", "EUR")
    convs = data.get("convertibles") or []
    rnd = data.get("round")
    notes = resolve_mfn(convs)
    r = solve(data)
    existing, price = r["existing"], r["price"]

    L = []
    L.append("# Cap table model")
    L.append("")
    L.append("A model, not a legal record. Ownership follows from signed documents and the official register.")
    L.append("")
    L.append("## 1. Today, fully diluted")
    L.append("")
    L.append("| Holder | Class | Shares | Share |")
    L.append("|---|---|---|---|")
    for h in data["holders"]:
        L.append(f"| {h['name']} | {h['class']} | {h['shares']:,.0f} | {pct(h['shares'], existing)} |")
    L.append(f"| **Total** | | **{existing:,.0f}** | 100.00% |")
    L.append("")
    L.append("Fully diluted means granted options and the unallocated pool are counted as if they were shares. Convertibles are not in this table yet.")

    if convs:
        L.append("")
        L.append("## 2. Convertible instruments")
        L.append("")
        L.append("| Instrument | Type | Paid in | Converts | Cap | Discount | Converts by | Price per share | Shares |")
        L.append("|---|---|---|---|---|---|---|---|---|")
        for c, s, how in zip(convs, r["conv_shares"], r["how"]):
            amt = principal(c)
            pps = f"{amt / s:,.4f}" if s else "-"
            kind = "SAFE (post-money)" if c["type"] == "safe_post" else "convertible loan (pre-money cap)"
            L.append(f"| {c['name']} | {kind} | {c['amount']:,.0f} | {amt:,.0f} | "
                     f"{(format(c['cap'], ',.0f') if c['cap'] else 'none')} | {c['discount']:g}% | {how} | {pps} | {s:,.0f} |")
        for n in notes:
            L.append("")
            L.append(n)
        if not rnd:
            L.append("")
            L.append("No priced round in the input: instruments with a cap are shown as if converted at the cap today. Discounts need a round price.")

    after = []  # (name, class, shares, paid)
    for h in data["holders"]:
        if h["class"] == "pool":
            continue
        after.append((h["name"], h["class"], float(h["shares"]), None))
    for c, s in zip(convs, r["conv_shares"]):
        after.append((c["name"], "converted", s, principal(c)))
    if rnd and r["new_inv"]:
        after.append((rnd["investor"], "new investor", r["new_inv"], float(rnd["new_money"])))
    pool_total = r["pool_now"] + r["new_pool"]
    total = sum(x[2] for x in after) + pool_total

    L.append("")
    L.append("## 3. After conversion" + (" and the round" if rnd else ""))
    L.append("")
    if rnd:
        where = "inside the pre-money valuation: existing holders pay for it" if rnd["pool_in_pre"] else "after the round: everyone pays for it, the new investor included"
        pool_txt = (f"Pool target {rnd['pool_post_pct']:g}% after the round, created {where}."
                    if rnd["pool_post_pct"] else "No new option pool.")
        L.append(f"Round: {rnd['new_money']:,.0f} {cur} at {rnd['pre_money']:,.0f} {cur} pre-money. " + pool_txt)
        L.append("")
        L.append(f"- Price per share: {price:,.4f} {cur}")
        L.append(f"- Post-money valuation (price x all shares): {price * total:,.0f} {cur}")
        L.append(f"- What the shares existing today are worth at this price: {price * existing:,.0f} {cur} "
                 f"(the headline pre-money is {rnd['pre_money']:,.0f}; the difference is the new pool and the convertibles)")
        L.append(f"- New pool shares created: {r['new_pool']:,.0f}")
        L.append("")
    L.append("| Holder | Class | Shares | Share | Share before | Paid per share |")
    L.append("|---|---|---|---|---|---|")
    before = {h["name"]: h["shares"] for h in data["holders"]}
    for name, cls, s, paid in after:
        b = pct(before[name], existing) if name in before else "-"
        pps = f"{paid / s:,.4f}" if paid and s else "-"
        L.append(f"| {name} | {cls} | {s:,.0f} | {pct(s, total)} | {b} | {pps} |")
    L.append(f"| Option pool, unallocated | pool | {pool_total:,.0f} | {pct(pool_total, total)} | {pct(r['pool_now'], existing)} | - |")
    L.append(f"| **Total** | | **{total:,.0f}** | 100.00% | | |")
    founders_before = sum(h["shares"] for h in data["holders"] if h["class"] == "founder")
    if founders_before:
        L.append("")
        L.append(f"Founders together: {pct(founders_before, existing)} today, {pct(founders_before, total)} afterwards.")

    exit_cfg = data.get("exit") or {}
    prices = a.exit or exit_cfg.get("prices") or []
    if prices:
        mult = float(exit_cfg.get("pref_multiple", 1))
        part = bool(exit_cfg.get("participating", False))
        conv_pref = bool(exit_cfg.get("convertibles_preferred", True))
        rows = []
        for name, cls, s, paid in after:
            pref = 0.0
            if cls == "new investor" or (cls == "converted" and conv_pref):
                pref = paid or 0.0
            rows.append((name, s, pref))
        L.append("")
        L.append("## 4. If the company is sold")
        L.append("")
        L.append(f"Liquidation preference {mult:g}x, {'participating' if part else 'non-participating'}, all preferred holders rank equally. "
                 f"{'Converted instruments carry a preference equal to the money converted.' if conv_pref else 'Converted instruments carry no preference.'} "
                 "Granted options are treated as exercised at no cost; the unallocated pool gets nothing. No debts, deal costs or taxes.")
        for pr in prices:
            res = waterfall(rows, pr, mult, part)
            L.append("")
            L.append(f"### Sale price {pr:,.0f} {cur}")
            L.append("")
            L.append("| Holder | Receives | Of the price | Share of the company |")
            L.append("|---|---|---|---|")
            issued = sum(s for _, s, _ in rows)
            for name, s, _ in rows:
                L.append(f"| {name} | {res[name]:,.0f} | {pct(res[name], pr)} | {pct(s, issued)} |")
    L.append("")
    L.append("Assumptions: one class of new shares, simple interest, fractional shares allowed, no rounding to nominal value, "
             "no anti-dilution adjustment, no pro rata purchases. Show the input file and this output to the lawyer.")
    text = "\n".join(L) + "\n"
    sys.stdout.write(text)
    if a.out:
        with open(a.out, "w", encoding="utf-8") as fh:
            fh.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
