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
  cap_table.py cap-table.json --lang pl      the report in Polish; the JSON file keeps its English codes

Input keys:
  currency      "EUR"
  holders       [{"name", "class", "shares", "document", "in_register"}]
                class: founder | investor | employee | adviser | options | pool
                "options" = granted options, "pool" = unallocated option pool
                document: the signed paper behind the line; in_register: yes | no |
                  not needed. Both optional: when given, they appear in the report
  convertibles  [{"name", "type", "amount", "cap", "discount", "rate", "months", "mfn"}]
                type "safe_post": cap is post-money in the Y Combinator sense
                  (ownership = amount / cap, measured after all convertibles
                  and before the new money and any new pool)
                type "loan_pre": cap is pre-money (price = cap / shares before
                  conversion); interest is simple: amount * rate% * months/12
                discount in per cent off the round price; cap 0 = no cap
                mfn true = takes the lowest cap and the highest discount among the
                  other SAFEs, and keeps its own when that is better
  round         {"investor", "pre_money", "new_money", "pool_post_pct", "pool_in_pre"}
                pool_post_pct: unallocated pool wanted after the round, in per
                  cent of all shares; pool_in_pre true = created before the
                  price is set (the "option pool shuffle")
  promises      [{"to", "what", "said_on", "document"}]: said, not signed, or without
                a number of shares. Listed in the report, not in the arithmetic
  exit          {"prices": [..], "pref_multiple": 1, "participating": false,
                 "convertibles_preferred": true}
Numbers may be written as text: "4200,50" and "4200.50" are the same. "1,500" is
refused, because it can mean two numbers.
"""
import argparse
import json
import re
import sys

# The report in other languages; the English text is the key. tests/test_models.py finds a missing one.
PL = {
    "digits": str.maketrans({",": "\u00a0", ".": ","}),
    "Status: draft. A model, not a legal record. Ownership follows from signed documents and the official register.": "Status: draft (projekt). To model, a nie dokument prawny. O własności decydują podpisane dokumenty, księga udziałów i rejestr.",
    "Cap table model": "Model tabeli kapitalizacyjnej", "Today, fully diluted": "Dziś, pełne rozwodnienie", "Total": "Razem",
    "Holder": "Uprawniony", "Class": "Rodzaj", "Shares": "Udziały", "Share": "Część", "Document": "Dokument", "Matches the register": "Zgodne z rejestrem",
    "yes": "tak", "no": "nie", "not needed": "nie trzeba", "**none**": "**brak**",
    "founder": "założyciel", "investor": "inwestor", "employee": "pracownik", "adviser": "doradca", "options": "opcje", "pool": "pula", "converted": "z konwersji", "new investor": "nowy inwestor",
    "Fully diluted means granted options and the unallocated pool are counted as if they were shares. Convertibles are not in this table yet.":
        "Pełne rozwodnienie: opcje przyznane i nieprzyznana pula liczą się tak, jakby były udziałami. Tej tabeli nie zmieniają jeszcze SAFE ani pożyczki konwertowalne.",
    "Promised, not in the calculation": "Obiecane, poza obliczeniami", "To": "Komu", "What": "Co", "Said on": "Kiedy", "Settle each one in writing before a round.": "Przed rundą każdą z tych pozycji ureguluj na piśmie.",
    "Convertible instruments": "Instrumenty konwertowalne", "Instrument": "Instrument", "Type": "Typ", "Paid in": "Wpłacono", "Converts": "Kwota konwersji", "Cap": "Limit wyceny", "Discount": "Dyskonto",
    "Converts by": "Podstawa konwersji", "Price per share": "Cena za udział", "none": "brak", "SAFE (post-money)": "SAFE (post-money)", "convertible loan (pre-money cap)": "pożyczka konwertowalna (limit pre-money)",
    "cap": "limit wyceny", "discount": "dyskonto", "round price": "cena z rundy", "no cap and no round: cannot be converted yet": "bez limitu i bez rundy: konwersja jeszcze niemożliwa",
    "{0}: most-favoured-nation right resolved to the lowest SAFE cap, {1}.": "{0}: prawo do najlepszych warunków (MFN) daje najniższy limit wyceny spośród SAFE, {1}.",
    "{0}: most-favoured-nation right resolved to the highest SAFE discount, {1}%.": "{0}: prawo do najlepszych warunków (MFN) daje najwyższe dyskonto spośród SAFE, {1}%.",
    "{0}: most-favoured-nation right with no other SAFE that has a cap or a discount: its own terms apply.": "{0}: prawo do najlepszych warunków (MFN), ale żaden inny SAFE nie ma limitu ani dyskonta: obowiązują jego własne warunki.",
    "{0}: there is a convertible loan too. Read whether the right reaches its terms: its pre-money cap counts other shares, so the model does not take it over.": "{0}: jest też pożyczka konwertowalna. Sprawdź, czy prawo obejmuje jej warunki: limit pre-money liczy inne udziały, więc model go nie przejmuje.",
    "No priced round in the input: instruments with a cap are shown as if converted at the cap today. Discounts need a round price.": "W danych nie ma rundy z wyceną: instrumenty z limitem pokazano tak, jakby konwertowały dziś po limicie. Dyskonto wymaga ceny z rundy.",
    "After conversion": "Po konwersji", "After conversion and the round": "Po konwersji i rundzie",
    "Round: {0} {1} at {2} {1} pre-money.": "Runda: {0} {1} przy wycenie pre-money {2} {1}.", "No new option pool.": "Bez nowej puli opcji.",
    "Pool target {0}% after the round, created inside the pre-money valuation: existing holders pay for it.": "Pula po rundzie: {0}%, tworzona w ramach wyceny pre-money: płacą za nią dotychczasowi wspólnicy.",
    "Pool target {0}% after the round, created after the round: everyone pays for it, the new investor included.": "Pula po rundzie: {0}%, tworzona po rundzie: płacą za nią wszyscy, także nowy inwestor.",
    "Price per share: {0} {1}": "Cena za udział: {0} {1}", "Post-money valuation (price x all shares): {0} {1}": "Wycena post-money (cena x wszystkie udziały): {0} {1}",
    "What the shares existing today are worth at this price: {0} {1} (the headline pre-money is {2}; the difference is the new pool and the convertibles)": "Wartość dzisiejszych udziałów po tej cenie: {0} {1} (ogłoszona wycena pre-money to {2}; różnica to nowa pula i konwersje)",
    "New pool shares created: {0}": "Nowe udziały w puli: {0}", "Share before": "Część przed", "Paid per share": "Zapłacono za udział", "Option pool, unallocated": "Pula opcji, część nieprzyznana",
    "Founders together: {0} today, {1} afterwards.": "Założyciele razem: {0} dziś, {1} potem.",
    "If the company is sold": "Gdyby spółkę sprzedano", "Liquidation preference {0}x, participating, all preferred holders rank equally.": "Preferencja likwidacyjna {0}x, z udziałem w reszcie (participating), wszyscy uprzywilejowani są zaspokajani równorzędnie.",
    "Liquidation preference {0}x, non-participating, all preferred holders rank equally.": "Preferencja likwidacyjna {0}x, bez udziału w reszcie (non-participating), wszyscy uprzywilejowani są zaspokajani równorzędnie.",
    "Converted instruments carry a preference equal to the money converted.": "Udziały z konwersji mają preferencję równą kwocie konwersji.", "Converted instruments carry no preference.": "Udziały z konwersji nie mają preferencji.",
    "Granted options are treated as exercised at no cost; the unallocated pool gets nothing. No debts, deal costs or taxes.": "Opcje przyznane liczą się jak wykonane bez kosztu, nieprzyznana pula nie dostaje nic. Bez długów, kosztów transakcji i podatków.",
    "Sale price {0} {1}": "Cena sprzedaży {0} {1}", "Receives": "Otrzymuje", "Of the price": "Część ceny", "Share of the company": "Część spółki",
    "Assumptions: one class of new shares, simple interest, fractional shares allowed, no rounding to nominal value, no anti-dilution adjustment, no pro rata purchases. Show the input file and this output to the lawyer.":
        "Założenia: jeden rodzaj nowych udziałów, odsetki proste, ułamki udziałów, bez zaokrąglania do wartości nominalnej, bez ochrony przed rozwodnieniem i bez prawa dokupienia udziałów (pro rata). Pokaż prawnikowi plik z danymi i ten wynik.",
}
LANGUAGES = {"en": {}, "pl": PL}
CLASSES = ("founder", "investor", "employee", "adviser", "options", "pool")


def fail(msg):
    print("Input error: " + msg, file=sys.stderr)
    sys.exit(2)


def number(raw):
    """1500, 1500.50, 1500,50, 1 500,50, 1.500,50 and 1,500.50 are clear. 1,500 and 1.500 are not, so they are refused."""
    if isinstance(raw, (int, float)) and not isinstance(raw, bool):
        return raw
    clean = re.sub(r"[\s\u00a0\u202f_']", "", str(raw))
    sign, clean = (-1, clean[1:]) if clean.startswith("-") else (1, clean)
    if re.fullmatch(r"[1-9]\d{0,2}[.,]\d{3}", clean):
        raise argparse.ArgumentTypeError(f"'{raw}' can mean two numbers. Write {re.sub('[.,]', '', clean)} or {float(clean.replace(',', '.'))}.")
    if re.fullmatch(r"\d*\.?\d+|\d+\.", clean):
        return sign * float(clean)
    if re.fullmatch(r"\d+,(\d{1,2}|\d{4,})|0,\d+", clean):
        return sign * float(clean.replace(",", "."))
    if re.fullmatch(r"\d{1,3}(\.\d{3})+,\d+", clean):
        return sign * float(clean.replace(".", "").replace(",", "."))
    if re.fullmatch(r"\d{1,3}(,\d{3})+\.\d+|\d{1,3}(,\d{3}){2,}", clean):
        return sign * float(clean.replace(",", ""))
    if re.fullmatch(r"\d{1,3}(\.\d{3}){2,}", clean):
        return sign * float(clean.replace(".", ""))
    raise argparse.ArgumentTypeError(f"not a number: {raw}")


def sale_price(raw):
    value = number(raw)
    if value < 0:
        raise argparse.ArgumentTypeError(f"a sale price cannot be below zero: {raw}")
    return value


def tidy(block, keys, where):
    """Turn the figures of one block into numbers, or stop with the place of the mistake."""
    for k in keys:
        if block.get(k) is not None:
            try:
                block[k] = number(block[k])
            except argparse.ArgumentTypeError as err:
                fail(f"{where}, {k}: {err}")
            if block[k] < 0:
                fail(f"{where}, {k}: must be zero or more")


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
        tidy(h, ["shares"], f"holder {h.get('name')!r}")
        if not isinstance(h.get("shares"), (int, float)) or h["shares"] < 0:
            fail(f"holder {h.get('name')!r}: shares must be a number, zero or more")
        if h.setdefault("class", "founder") not in CLASSES:
            fail(f"holder {h.get('name')!r}: class must be one of {', '.join(CLASSES)}")
    for c in data.get("convertibles") or []:
        if c.get("type") not in ("safe_post", "loan_pre"):
            fail(f"convertible {c.get('name')!r}: type must be safe_post or loan_pre")
        tidy(c, ["amount", "cap", "discount", "rate", "months"], f"convertible {c.get('name')!r}")
        if not c.get("amount") or c["amount"] <= 0:
            fail(f"convertible {c.get('name')!r}: amount must be above zero")
        for k in ("cap", "discount", "rate", "months"):
            c.setdefault(k, 0)
        if not 0 <= c["discount"] < 100:
            fail(f"convertible {c.get('name')!r}: discount must be between 0 and 99")
    rnd = data.get("round")
    if rnd:
        tidy(rnd, ["pre_money", "new_money", "pool_post_pct"], "round")
        if not rnd.get("pre_money") or rnd["pre_money"] <= 0:
            fail("round.pre_money must be above zero")
        rnd.setdefault("new_money", 0)
        rnd.setdefault("pool_post_pct", 0)
        rnd.setdefault("pool_in_pre", True)
        rnd.setdefault("investor", "New investor")
        if not 0 <= rnd["pool_post_pct"] < 60:
            fail("round.pool_post_pct must be between 0 and 60")
    exits = data.get("exit") or {}
    tidy(exits, ["pref_multiple"], "exit")
    try:
        exits["prices"] = [sale_price(p) for p in exits.get("prices") or []]
    except argparse.ArgumentTypeError as err:
        fail(f"exit.prices: {err}")
    names = [str(x.get("name")) for x in holders + (data.get("convertibles") or [])] + ([str(rnd["investor"])] if rnd else [])
    if len(set(names)) < len(names):
        fail("two entries have the same name: tell them apart, for example 'Angel 1, second loan'")
    return data


def resolve_mfn(convs, t=lambda text, *values: text.format(*values)):
    """A copy of the instruments with most-favoured-nation rights filled in, and the notes about them."""
    others = [c for c in convs if c["type"] == "safe_post" and not c.get("mfn")]
    caps, discounts = [c["cap"] for c in others if c["cap"]], [c["discount"] for c in others if c["discount"]]
    loans = any(c["type"] == "loan_pre" and not c.get("mfn") for c in convs)
    out, notes = [], []
    for c in map(dict, convs):
        out.append(c)
        if not c.get("mfn"):
            continue
        if caps:
            c["cap"] = min(caps + ([c["cap"]] if c["cap"] else []))
        c["discount"] = max(discounts + [c["discount"]])
        if caps:
            notes.append(t("{0}: most-favoured-nation right resolved to the lowest SAFE cap, {1}.", c["name"], format(c["cap"], ",.0f")))
        if discounts:
            notes.append(t("{0}: most-favoured-nation right resolved to the highest SAFE discount, {1}%.", c["name"], format(c["discount"], "g")))
        if not caps and not discounts:
            notes.append(t("{0}: most-favoured-nation right with no other SAFE that has a cap or a discount: its own terms apply.", c["name"]))
        if loans:
            notes.append(t("{0}: there is a convertible loan too. Read whether the right reaches its terms: its pre-money cap counts other shares, so the model does not take it over.", c["name"]))
    return out, notes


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
    # A holder gives up the preference p when s shares are worth more: at a price per share v above p / s.
    # Go from the lowest p / s upwards and stop where the price per share no longer pays for the next one.
    order = sorted((n for n in prefs if shares[n]), key=lambda n: prefs[n] / shares[n])
    rest, base = price - total_pref, sum(s for n, s in shares.items() if n not in prefs)
    joined = set()
    for n in order:
        if (rest + prefs[n]) * shares[n] <= prefs[n] * (base + shares[n]):
            break
        joined.add(n)
        rest, base = rest + prefs[n], base + shares[n]
    for n in shares:
        out[n] = prefs[n] if n in prefs and n not in joined else (rest * shares[n] / base if base else 0.0)
    return out


def row(*cells):
    return "| " + " | ".join(str(c).replace("|", "/").replace("\n", " ") for c in cells) + " |"


def table(head, rows):
    return [row(*head), "|" + "---|" * len(head)] + [row(*r) for r in rows] + [""]


def report(data, prices=None, lang="en"):
    words = LANGUAGES[lang]

    def t(text, *values):
        found = words.get(text, text)
        return found.format(*values) if values else found

    def num(value, form=",.0f"):
        return format(value, form).translate(words.get("digits", {}))

    def part_of(value, whole):
        return pct(value, whole).translate(words.get("digits", {}))

    cur, convs, rnd = data.get("currency", "EUR"), data.get("convertibles") or [], data.get("round")
    convs, notes = resolve_mfn(convs, lambda text, *v: t(text, v[0], *(x.translate(words.get("digits", {})) for x in v[1:])))
    r = solve({**data, "convertibles": convs})
    existing, price = r["existing"], r["price"]
    holders, part = data["holders"], iter(range(1, 9))

    def heading(text):
        return [f"## {next(part)}. {t(text)}", ""]

    L = [t("Status: draft. A model, not a legal record. Ownership follows from signed documents and the official register."), "", "# " + t("Cap table model"), ""]
    L += heading("Today, fully diluted")
    papers = any(h.get("document") or h.get("in_register") for h in holders)
    head = ["Holder", "Class", "Shares", "Share"] + (["Document", "Matches the register"] if papers else [])
    rows = [[h["name"], t(h["class"]), num(h["shares"]), part_of(h["shares"], existing)] + ([h.get("document") or t("**none**"), t(h.get("in_register") or "-")] if papers else []) for h in holders]
    rows.append([f"**{t('Total')}**", "", f"**{num(existing)}**", part_of(1, 1)] + ["", ""] * papers)
    L += table([t(x) for x in head], rows)
    L += [t("Fully diluted means granted options and the unallocated pool are counted as if they were shares. Convertibles are not in this table yet."), ""]

    if data.get("promises"):
        L += heading("Promised, not in the calculation")
        L += table([t(x) for x in ("To", "What", "Said on", "Document")], [[p.get("to") or "-", p.get("what") or "-", p.get("said_on") or "-", p.get("document") or t("**none**")] for p in data["promises"]])
        L += [t("Settle each one in writing before a round."), ""]

    if convs:
        L += heading("Convertible instruments")
        rows = []
        for c, s, how in zip(convs, r["conv_shares"], r["how"]):
            rows.append([c["name"], t("SAFE (post-money)" if c["type"] == "safe_post" else "convertible loan (pre-money cap)"), num(c["amount"]), num(principal(c)),
                         num(c["cap"]) if c["cap"] else t("none"), num(c["discount"], "g") + "%", t(how), num(principal(c) / s, ",.4f") if s else "-", num(s)])
        L += table([t(x) for x in ("Instrument", "Type", "Paid in", "Converts", "Cap", "Discount", "Converts by", "Price per share", "Shares")], rows)
        for n in notes:
            L += [n, ""]
        if not rnd:
            L += [t("No priced round in the input: instruments with a cap are shown as if converted at the cap today. Discounts need a round price."), ""]

    after = [(h["name"], h["class"], float(h["shares"]), None) for h in holders if h["class"] != "pool"]  # name, class, shares, paid
    after += [(c["name"], "converted", s, principal(c)) for c, s in zip(convs, r["conv_shares"])]
    if rnd and r["new_inv"]:
        after.append((rnd["investor"], "new investor", r["new_inv"], float(rnd["new_money"])))
    pool_total = r["pool_now"] + r["new_pool"]
    total = sum(x[2] for x in after) + pool_total

    L += heading("After conversion and the round" if rnd else "After conversion")
    if rnd:
        text = "No new option pool."
        if rnd["pool_post_pct"]:
            text = ("Pool target {0}% after the round, created inside the pre-money valuation: existing holders pay for it." if rnd["pool_in_pre"]
                    else "Pool target {0}% after the round, created after the round: everyone pays for it, the new investor included.")
        L += [t("Round: {0} {1} at {2} {1} pre-money.", num(rnd["new_money"]), cur, num(rnd["pre_money"])) + " " + t(text, num(rnd["pool_post_pct"], "g")), "",
              "- " + t("Price per share: {0} {1}", num(price, ",.4f"), cur),
              "- " + t("Post-money valuation (price x all shares): {0} {1}", num(price * total), cur),
              "- " + t("What the shares existing today are worth at this price: {0} {1} (the headline pre-money is {2}; the difference is the new pool and the convertibles)", num(price * existing), cur, num(rnd["pre_money"])),
              "- " + t("New pool shares created: {0}", num(r["new_pool"])), ""]
    before = {h["name"]: h["shares"] for h in holders}
    rows = [[name, t(cls), num(s), part_of(s, total), part_of(before[name], existing) if name in before else "-", num(paid / s, ",.4f") if paid and s else "-"] for name, cls, s, paid in after]
    rows += [[t("Option pool, unallocated"), t("pool"), num(pool_total), part_of(pool_total, total), part_of(r["pool_now"], existing), "-"], [f"**{t('Total')}**", "", f"**{num(total)}**", part_of(1, 1), "", ""]]
    L += table([t(x) for x in ("Holder", "Class", "Shares", "Share", "Share before", "Paid per share")], rows)
    founders = sum(h["shares"] for h in holders if h["class"] == "founder")
    if founders:
        L += [t("Founders together: {0} today, {1} afterwards.", part_of(founders, existing), part_of(founders, total)), ""]

    exit_cfg = data.get("exit") or {}
    prices = prices or exit_cfg.get("prices") or []
    if prices:
        mult, joins, conv_pref = float(exit_cfg.get("pref_multiple", 1)), bool(exit_cfg.get("participating", False)), bool(exit_cfg.get("convertibles_preferred", True))
        rows = [(name, s, (paid or 0.0) if cls == "new investor" or (cls == "converted" and conv_pref) else 0.0) for name, cls, s, paid in after]
        L += heading("If the company is sold")
        L += [" ".join([t("Liquidation preference {0}x, participating, all preferred holders rank equally." if joins else "Liquidation preference {0}x, non-participating, all preferred holders rank equally.", num(mult, "g")),
                        t("Converted instruments carry a preference equal to the money converted." if conv_pref else "Converted instruments carry no preference."),
                        t("Granted options are treated as exercised at no cost; the unallocated pool gets nothing. No debts, deal costs or taxes.")]), ""]
        issued = sum(s for _, s, _ in rows)
        for pr in prices:
            res = waterfall(rows, pr, mult, joins)
            L += ["### " + t("Sale price {0} {1}", num(pr), cur), ""]
            L += table([t(x) for x in ("Holder", "Receives", "Of the price", "Share of the company")], [[name, num(res[name]), part_of(res[name], pr), part_of(s, issued)] for name, s, _ in rows])
    L.append(t("Assumptions: one class of new shares, simple interest, fractional shares allowed, no rounding to nominal value, no anti-dilution adjustment, no pro rata purchases. Show the input file and this output to the lawyer."))
    return "\n".join(L) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("json_file", help="cap table input, see assets/cap-table.example.json")
    ap.add_argument("--exit", type=sale_price, action="append", help="sale price to split (repeatable); overrides exit.prices")
    ap.add_argument("--out", help="also write the report to this Markdown file")
    ap.add_argument("--lang", choices=sorted(LANGUAGES), default="en", help="language of the report, en")
    a = ap.parse_args(argv)
    text = report(load(a.json_file), a.exit, a.lang)
    sys.stdout.write(text)
    if a.out:
        with open(a.out, "w", encoding="utf-8") as fh:
            fh.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
