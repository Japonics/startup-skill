#!/usr/bin/env python3
"""Financial model for a young European technology company: 36 months, three scenarios, a report in Markdown.

    build_model.py start  startup/funding/model.json              write an empty input file with every question in it
    build_model.py check  startup/funding/model.json              what is missing, what is doubtful
    build_model.py report startup/funding/model.json --out model.md      calculate, summary in Markdown
    ... --lang pl    the report and the notes of check in Polish; the input file stays the same

The input is one JSON file, see assets/model.example.json (invented). Each assumption carries a value for the base
scenario, if it differs one for "low" and "no_raise", a status (known, assumed, unknown) and a source. Percentages are
written as percentages: 5 means 5%. All amounts are net of VAT unless the label says otherwise.

It knows no tax rate, contribution rate or deadline: the founder reads them at the authority. A result is a plan built on
assumptions, not a forecast of what will happen, and an accountant must check it before anyone relies on it.
Standard library only, no network. It writes only the file named after --out (or after start).
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import model as M  # noqa: E402
from labels import Language  # noqa: E402

DRAFT = "Status: draft. Not reviewed by an accountant. Do not send to an investor, a bank or a grant body before review."
UNITS = {"money": "{cur}", "cents": "{cur}", "quantity": "number", "percent": "%", "months": "months", "month": "month number", "month0": "month number",
         "count": "number", "switch": "1 or 0", "period": "1, 3 or 12"}
WHOLE = ("months", "month", "month0", "switch", "period")
NAMES = dict(M.SCENARIOS)


class Problem(Exception):
    pass


def number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and value == value and abs(value) < 1e13


class Model:
    def __init__(self, data, lang="en"):
        self.t = Language(lang)
        if not isinstance(data, dict):
            raise Problem("the file must hold one JSON object")
        self.data, self.errors, self.notes, self.gaps = data, [], [], []
        self.currency = str(data.get("currency") or "EUR")[:8]
        self.company = str(data.get("company") or self.t("Company"))
        match = re.fullmatch(r"(20\d\d)-(0[1-9]|1[0-2])", str(data.get("start") or ""))
        if not match:
            self.errors.append('start: write the first month as "2027-01"')
        self.start = M.serial(int(match[1]), int(match[2])) if match else M.serial(2030, 1)
        self.values = {name: {"start": self.start} for name in NAMES}
        self.entries, self.tables = {}, {}
        self.read_assumptions(data.get("assumptions"))
        self.read_tables(data)
        history = data.get("history") or {}
        self.history = history.get("revenue") or [] if isinstance(history, dict) else None
        if not isinstance(self.history, list) or not all(number(x) and x >= 0 for x in self.history):
            self.errors.append("history.revenue: a list of monthly revenue already earned, oldest first, net of VAT")
            self.history = []
        self.history_source = str(history.get("source") or "") if isinstance(history, dict) else ""
        self.runs = {}

    def read_assumptions(self, given):
        if not isinstance(given, dict):
            self.errors.append("assumptions: missing")
            given = {}
        for key in given:
            if key not in M.SPEC and not key.startswith("_"):
                self.errors.append(f"assumptions.{key}: the model does not know it")
        for key, label, unit, default, low, high, how in M.SPEC.values():
            entry = given.get(key)
            if entry is not None and not isinstance(entry, dict):
                self.errors.append(f'assumptions.{key}: write {{"base": ..., "status": ..., "source": ...}}')
                entry = None
            entry = dict(entry or {})
            asked = "base" in entry and entry["base"] is None
            if asked or (not entry and default is None):
                self.gaps.append(f"{key}: {label}")
            if entry.get("base") is None:
                entry.update(base=default if default is not None else 0, status=entry.get("status") if asked else "default")
            if entry.get("status") not in M.STATUS + ["default"]:
                self.errors.append(f"assumptions.{key}.status: known, assumed or unknown")
                entry["status"] = "unknown"
            for name in NAMES:
                value = entry.get(name)
                if value is None:
                    entry[name] = None
                    value = 0 if key == "round_on" and name == "no_raise" else entry["base"]
                    if key == "round_on" and name == "no_raise":
                        entry[name] = 0
                bad = not number(value) or not low <= value <= high or (unit in WHOLE and value != int(value)) or (unit == "period" and value not in (1, 2, 3, 6, 12))
                if bad:
                    self.errors.append(f"assumptions.{key}.{name}: {value!r} is not {'a whole number' if unit in WHOLE else 'a number'} from {low:g} to {high:g}")
                    value = default or 0
                self.values[name][key] = value / 100 if unit == "percent" else value
            if entry["base"] and how == "read" and not str(entry.get("source") or "").strip():
                self.notes.append(self.t("{0}: no source. Read it at the authority, write the page and the day.", self.t(label)))
            self.entries[key] = entry
        for name in NAMES:
            if self.values[name].get("round_on") and name == "no_raise":
                self.errors.append("assumptions.round_on.no_raise must be 0: that is what the scenario is for")

    def read_tables(self, data):
        for table, (title, _, fields) in M.TABLES.items():
            rows, given = [], data.get(table) or []
            if not isinstance(given, list):
                self.errors.append(f"{table}: must be a list")
                given = []
            for count, raw in enumerate(given, 1):
                where = f"{table} line {count}"
                if not isinstance(raw, dict):
                    self.errors.append(f"{where}: must be an object")
                    continue
                known = {"name", "status", "source", "low", "matures"} | {f[0] for f in fields}
                self.errors += [f"{where}: the model does not know '{k}'" for k in raw if k not in known and not k.startswith("_")]
                row = {"name": str(raw.get("name") or self.t("line {0}", count)), "status": raw.get("status"), "source": str(raw.get("source") or ""), "matures": raw.get("matures")}
                if row["status"] not in M.STATUS:
                    self.errors.append(f"{where}: status must be known, assumed or unknown")
                    row["status"] = "unknown"
                for field, label, unit, required, low, high in fields:
                    value = raw.get(field)
                    if value is None or value == "":
                        if required:
                            self.gaps.append(f"{where} ({row['name']}): {field}, {label}")
                        row[field] = None
                    elif isinstance(unit, list):
                        value = {True: "yes", False: "no"}.get(value, value) if unit == M.YES else value
                        if value not in unit:
                            self.errors.append(f"{where}, {field}: one of {', '.join(unit)}")
                        row[field] = value
                    elif not number(value) or not low <= value <= high or (unit in WHOLE and value != int(value)):
                        self.errors.append(f"{where}, {field}: {value!r} is not {'a whole number' if unit in WHOLE else 'a number'} from {low:g} to {high:g}")
                        row[field] = None
                    else:
                        row[field] = value / 100 if unit == "percent" else value
                if row.get("end") and row.get("start") and row["end"] < row["start"]:
                    self.errors.append(f"{where}: ends before it starts")
                rows.append(row)
            self.tables[table] = rows
        for count, row in enumerate(self.tables["headcount"], 1):
            if row.get("employer") is not None and not row["source"].strip():
                self.notes.append(self.t("{0}: employer's cost without a source. Read it at the authority or ask the accountant.", row["name"]))
        for count, row in enumerate(self.tables["grants"], 1):
            if (row.get("advance") or 0) + (row.get("retained") or 0) > 1:
                self.errors.append(f"grants line {count}: advance and retained part are together more than the grant")
        for count, row in enumerate(self.tables["funding"], 1):
            if row.get("kind") == "loan" and not row.get("term"):
                self.gaps.append(f"funding line {count} ({row['name']}): term, over how many months it is repaid")
            if row.get("month") == 0 and row.get("kind") == "equity":
                self.errors.append(f"funding line {count}: money for shares already received is in the bank: leave it out")
            if row.get("month") == 0 and row.get("signed") == "no":
                self.errors.append(f"funding line {count}: it is already here but not signed")

    def run(self, name="base", change=None, tables=None):
        if change is None and tables is None:
            if name not in self.runs:
                self.runs[name] = M.Run(self.values[name], self.tables)
            return self.runs[name]
        return M.Run({**self.values[name], **(change or {})}, tables or self.tables)

    # --- reading the result

    def history_growth(self):
        paid = list(self.history)
        while paid and not paid[0]:
            paid.pop(0)
        return (paid[-1] / paid[0]) ** (1 / (len(paid) - 1)) - 1 if len(paid) > 1 else None

    def gap(self):
        """Deepest point if everything is spent as planned and no unsigned money arrives."""
        def without(table):
            return [dict(row, **({"amount": 0} if table == "funding" else {"total": 0})) if row.get("signed") == "no" else row for row in self.tables[table]]
        run = self.run("base", tables={**self.tables, "funding": without("funding"), "grants": without("grants")})
        return run.lowest() + (run,)

    def unsigned(self):
        return [row for table in ("funding", "grants") for row in self.tables[table] if row.get("signed") == "no"]

    def warnings(self):
        out, base, low, a = list(self.notes), self.run("base"), self.run("low"), self.values["base"]
        t, n = self.t, self.t.number
        out += [t('{0} for "{1}" is a placeholder: the value is unknown.', n(self.entries[k]["base"]), t(M.SPEC[k][1])) for k in self.entries if self.entries[k]["status"] == "unknown"]
        out += [t("{0}: unknown, the figures are placeholders.", row["name"]) for rows in self.tables.values() for row in rows if row["status"] == "unknown"]
        worst = max(abs(run.value("check", m)) for run in (base, low, self.run("no_raise")) for m in range(M.MONTHS + 1))
        if worst > 0.05:
            out.append(t("The balance sheet is out by {0}: the model has a fault. Do not use it.", n(worst, ",.2f")))
        past, ahead = self.history_growth(), growth(base)
        if len(self.history) < 4:
            out.append(t("Fewer than four months of revenue: the growth rate has no history behind it."))
        elif ahead is not None and past is not None and ahead > past + 0.005:
            out.append(t("The model grows revenue by {0} a month in its first year. Your last {1} months grew by {2}. Say what changes, or use your own rate.",
                         n(ahead, ".1%"), len(self.history), n(past, ".1%")))
        if a["new_growth"] > 0 and a["new_max"] >= 1000000:
            out.append(t("New customers grow without a ceiling. Set new_max: how many can this team win and set up in a month?"))
        if (a["opening_customers"] or a["new_first"]) and not a["churn"] and a["annual_share"] < 1:
            out.append(t("Churn is zero. Nobody keeps every customer: count who left."))
        if all(self.values["low"][k] == a[k] for k in a):
            out.append(t("The low scenario is the same as the base. Give it fewer customers, a higher churn, a later round and later grants."))
        elif low.value("cash", M.MONTHS) >= base.value("cash", M.MONTHS):
            out.append(t("The low scenario ends with more cash than the base. Check what you entered as low."))
        if any((row.get("pay") or 0) == 0 and (row.get("people") or 0) > 0 for row in self.tables["headcount"]):
            out.append(t("Somebody works without pay. Show what the job would cost: the plan is not real until it can pay the founders."))
        if base.sum("rev_use", 1, 36) + base.sum("rev_sub", 1, 36) > 0 and not a["uses"]:
            out.append(t("No use of AI or hosting per customer is entered. If the product calls a model, that cost grows with customers."))
        if not a["pay_rise"] and self.tables["headcount"]:
            out.append(t("No pay rise in three years."))
        if base.sum("revenue", 1, 36) and not a["late_share"]:
            out.append(t("Every customer pays in the month of the invoice. True for cards, rarely for companies and never for public bodies."))
        if base.sum("revenue", 1, 36) and not a["vat_sales_rate"] and not a["vat_buy_rate"]:
            out.append(t("No VAT in the model. Right only if sales and purchases carry none."))
        for row in self.tables["funding"]:
            if row.get("signed") == "no" and row.get("month") is not None and row["month"] < 6:
                out.append(t("{0}: unsigned money in month {1}. Raising often takes six months or more: test a delay.", row["name"], row["month"]))
            if row.get("kind") == "convertible" and row.get("matures") and not row.get("converts"):
                out.append(t("{0}: falls due in month {1} and does not convert in the model. Where would the money come from?", row["name"], row["matures"]))
        no_raise = self.run("no_raise")
        for row in self.tables["funding"]:
            if row.get("kind") == "convertible" and row.get("matures") and row.get("converts") and row["matures"] <= M.MONTHS:
                out.append(t("{0}: without a round it does not convert and falls due in month {1}, with {2} owed on all convertibles. The no-raise scenario does not repay it.",
                             row["name"], row["matures"], n(no_raise.value("b_convertibles", row["matures"]), ",.0f")))
        for row in self.tables["grants"]:
            if not all(row.get(k) for k in ("total", "rate", "start", "end")):
                continue
            needed, last = row["total"] / row["rate"], min(row["end"], M.MONTHS)
            spent = sum(base.sum(k, row["start"], last) for k in ("payroll", "buy"))
            part = needed * (last - row["start"] + 1) / (row["end"] - row["start"] + 1)
            if part > spent * 0.7:
                out.append(t("{0}: to earn it you must spend about {1} of eligible costs by month {2}; the whole plan spends {3} in that time. Check what counts as eligible.",
                             row["name"], n(part, ",.0f"), last, n(spent, ",.0f")))
            if row.get("signed") == "no" and a["grant_on"]:
                out.append(t("{0}: not signed, and the base scenario counts it. Set grant_on to 0 to see the plan without it.", row["name"]))
        return out

    def sensitivity(self, month=24):
        """Each assumption moved by a fifth, months by three, in the direction that hurts. Sorted by cash in the given month."""
        base = self.run("base")
        a, tries, t = self.values["base"], [], self.t
        for key, label, unit, _, low, high, _ in M.SPEC.values():
            if key in ("asset_life", "dev_life", "dev_share", "tax_year_end", "vat_period", "use_from", "use_months", "cash_reserve", "round_on", "grant_on", "round_delay",
                       "grant_delay", "hire_delay", "cost_overrun", "tax_loss_limit", "tax_losses", "opening_deferred", "opening_assets") or (key == "new_max" and a[key] >= 1000000):
                continue
            if not a[key] and unit not in ("months", "month"):
                continue
            if unit in ("months", "month"):
                if key == "launch_month" and not a["new_first"] or key == "late_months" and not a["late_share"] or key in ("vat_refund_lag", "tax_pay_lag"):
                    continue
                tries += [(*(("New customers", "none for 3 months") if key == "launch_month" else (label, "3 months more")), {key: min(high, a[key] + 3)}, None)]
            else:
                top = high / 100 if unit == "percent" else high
                tries += [(label, word, {key: min(top, a[key] * factor)}, None) for word, factor in (("a fifth higher", 1.2), ("a fifth lower", 0.8))]
        if self.tables["headcount"]:
            dearer = [dict(row, pay=(row.get("pay") or 0) * 1.2) for row in self.tables["headcount"]]
            tries += [("Pay of all roles", "a fifth higher", {}, {**self.tables, "headcount": dearer}), ("New hires", "3 months later", {"hire_delay": a["hire_delay"] + 3}, None)]
        if self.tables["costs"]:
            tries.append(("Other costs", "a fifth higher", {"cost_overrun": (1 + a["cost_overrun"]) * 1.2 - 1}, None))
        if any(row.get("signed") == "no" for row in self.tables["funding"]) and a["round_on"]:
            tries += [("Unsigned round", "3 months later, with its hires", {"round_delay": a["round_delay"] + 3}, None),
                      ("Unsigned round", "a fifth smaller, same spending", {}, {**self.tables, "funding": [dict(r, amount=(r.get("amount") or 0) * 0.8) if r.get("signed") == "no" else r for r in self.tables["funding"]]})]
        if self.tables["grants"]:
            tries.append(("Grant payments", "3 months later", {"grant_delay": a["grant_delay"] + 3}, None))
            if any(row.get("signed") == "no" for row in self.tables["grants"]) and a["grant_on"]:
                tries.append(("Unsigned grants", "refused", {"grant_on": 0}, None))
        at, rows = base.value("cash", month), {}
        for topic, word, change, tables in tries:
            run = self.run("base", change, tables)
            effect = run.value("cash", month) - at
            spot = (topic, word) if topic == "Unsigned round" else topic  # of the others only the worse direction
            if effect < -0.5 and (spot not in rows or effect < rows[spot][1]):
                rows[spot] = (f"{t(topic)}: {t(word)}", effect, run.first("broke"), run.lowest())
        return sorted(rows.values(), key=lambda r: r[1])

    def use_of_funds(self):
        """Money out in the window by purpose, and where it comes from. Base scenario. Ends at the closing cash."""
        base, a = self.run("base"), self.values["base"]
        first, last = a["use_from"], min(M.MONTHS, a["use_from"] + a["use_months"] - 1)
        return first, last, [(self.t(label), sum(sign * base.sum(key, first, last) for sign, key in keys)) for label, keys in USE], base.value("cash", first - 1), base.value("cash", last)


USE = [
    ("Product team", [(1, "p_product"), (1, "dev")]), ("Sales and marketing team", [(1, "p_sales")]), ("Support and delivery team", [(1, "p_service")]),
    ("Management and office team", [(1, "p_admin")]), ("Marketing", [(1, "c_marketing")]),
    ("AI, hosting and other direct costs", [(1, "c_use"), (1, "c_host"), (1, "c_fee"), (1, "c_other")]), ("Technology for the team", [(1, "c_technology")]),
    ("Advisers", [(1, "c_professional")]), ("Office, hiring and other", [(1, "c_office"), (1, "c_misc")]), ("Equipment", [(1, "equipment")]),
    ("Interest, loans repaid, cost of the deal", [(-1, "out_interest"), (-1, "out_loans")]), ("Corporate income tax", [(-1, "out_tax")]),
]


def growth(run):
    """Compounded monthly growth of revenue over the first twelve months with revenue."""
    row = run.row("revenue")
    first = next((i for i, x in enumerate(row) if x > 0), None)
    if first is None or first + 11 >= len(row) or row[first + 11] <= 0:
        return None
    return (row[first + 11] / row[first]) ** (1 / 11) - 1


def when(t, run, month, inside=False):
    """A month in words; inside: as part of a sentence, with its preposition."""
    if month is None:
        return t("not within 36 months")
    if month == 0:
        return t("before month 1")
    return t("{0} (month {1})", t.month(run.date(month), inside), month)


# --- Markdown ---------------------------------------------------------------------------------------------------

def show(t, value, unit):
    if isinstance(unit, list):
        return t(value)
    if unit == "percent":
        return t.number(value * 100, "g") + "%" if abs(value) < 1e6 else str(value)
    if unit in ("cents", "quantity"):
        return t.number(float(f"{value:.4f}"), ",.10g")
    return t.number(value, ",.0f" if unit == "money" else "g")


def cell(text):
    return re.sub(r"\s+", " ", str(text)).replace("|", "/").strip()


def table(head, rows):
    return ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(cell(x) for x in row) + " |" for row in rows] + [""]


def statements(model):
    """Profit and loss, cash flow and balance sheet by year for the base scenario, then the cash of every month in all three."""
    t, runs, L = model.t, [model.run(name) for name in NAMES], []
    base = runs[0]
    L += ["## " + t("Profit and loss, cash flow and balance sheet"), "", t("Base scenario, {0}. Years of the model: months 1 to 12, 13 to 24, 25 to 36.", model.currency), ""]
    for heading, group in M.LINES[1:5]:
        rows = []
        for key, label, _, options in group:
            if key in ("broke", "under", "cac", "payback", "burn3", "arpa"):
                continue
            form, flow, values = options.get("as", "money"), options.get("flow", True), []
            for last in (12, 24, 36):
                if key == "margin":
                    revenue = base.sum("revenue", last - 11, last)
                    values.append(t.number(base.sum("gross", last - 11, last) / revenue, ".0%") if revenue else "-")
                else:
                    value = base.sum(key, last - 11, last) if flow else base.value(key, last)
                    values.append(t.number(round(value, 2) + 0.0, ",.0f" if form in ("money", "cents") else ",.1f"))
            name = t({"margin": "Gross margin of the year", "cash": "Cash at the end of the year"}.get(key, label))
            if not flow and heading != "Balance sheet" and key not in ("cash", "margin"):
                name += t(", at the end of the year")
            rows.append([f"**{name}**", *(f"**{v}**" for v in values)] if options.get("sum") or key in ("cash", "assets", "debts", "equity") else [name, *values])
        L += [f"### {t(heading)}", ""] + table(["", *(t(f"Year {y}") for y in (1, 2, 3))], rows)
    L += ["## " + t("Cash at the end of each month"), ""]
    L += table([t("Month"), *(t(n) for n in NAMES.values())], [[f"{m}. {t.month(base.date(m))}", *(t.number(run.value("cash", m), ",.0f") for run in runs)] for m in range(1, M.MONTHS + 1)])
    return L


def report(model, month=24):
    base, low, none = (model.run(name) for name in NAMES)
    t, cur, runs, L = model.t, model.currency, (base, low, none), []
    names, no_source = [t(n) for n in NAMES.values()], f"**{t('none')}**"

    def money(value, form=",.0f"):
        return t.number(value, form)

    L += [t(DRAFT), "", "# " + t("Financial model: {0}", cell(model.company)), "",
          t("36 months, starting in {0}, amounts in {1}. A plan built on the assumptions below, not a prediction.", t.month(base.date(1)), cur), "", "## " + t("First, the uncomfortable part"), ""]
    ends = {name: run.first("broke") for name, run in zip(NAMES, runs)}
    L.append("- " + (t("**Without new money the cash ends {0}.**", when(t, none, ends["no_raise"], True)) if ends["no_raise"] is not None else t("Without new money the cash lasts the whole 36 months, if the assumptions hold.")))
    if ends["base"] is not None:
        L.append("- " + t("**Even with the round and everything in the base scenario, the cash ends {0}.** The plan does not work as written.", when(t, base, ends["base"], True)))
    L.append("- " + (t("In the low scenario the cash ends {0}.", when(t, low, ends["low"], True)) if ends["low"] is not None else t("In the low scenario the cash lasts the whole 36 months.")))
    depth, at, _ = model.gap()
    if model.unsigned():
        L.append("- " + t("The base scenario counts on money nobody has signed: {0}. If the plan were spent as written and none of it came, the lowest point would be {1}, {2}.",
                          ", ".join(cell(r["name"]) for r in model.unsigned()), money(depth), when(t, base, at, True)))
    past, ahead = model.history_growth(), growth(base)
    if ahead is not None:
        L.append("- " + t("Revenue grows by {0} a month over the first twelve months.", t.number(ahead, ".1%")) + " "
                 + (t("The last {0} months grew by {1}, compounded.", len(model.history), t.number(past, ".1%")) if past is not None else t("There is no revenue history to compare it with.")))
    count = [e["status"] for e in model.entries.values() if e["status"] != "default"] + [r["status"] for rows in model.tables.values() for r in rows]
    L += ["- " + t("Of {0} inputs {1} are known, {2} assumed and {3} unknown.", len(count), *(count.count(s) for s in M.STATUS)), ""]
    if ends["no_raise"] is not None and ends["no_raise"] <= 12:
        L += [t("If debts may not be paid when they fall due, directors in many European countries have duties with short deadlines. See a lawyer when it shows here, not when the account is empty."), ""]
    L += ["## " + t("Three scenarios"), ""]
    figures = [(t("Cash ends"), lambda r: when(t, r, r.first("broke"))), (t("Lowest cash"), lambda r: t("{0} in month {1}", money(r.lowest()[0]), r.lowest()[1])),
               (t("First month below the reserve"), lambda r: when(t, r, r.first("under")))]
    figures += [(t("Cash after month {0}", m), lambda r, m=m: money(r.value("cash", m))) for m in (12, 24, 36)]
    figures += [(t("Revenue in year {0}", y), lambda r, y=y: money(r.sum("revenue", y * 12 - 11, y * 12))) for y in (1, 2, 3)]
    figures += [(t("Net result in year {0}", y), lambda r, y=y: money(r.sum("net", y * 12 - 11, y * 12))) for y in (1, 2, 3)]
    figures += [(t("Yearly recurring revenue in month 36"), lambda r: money(r.value("arr", 36))), (t("Paying customers in month 36"), lambda r: money(r.value("customers", 36))),
                (t("People in month 36"), lambda r: money(r.value("team", 36), "g")), (t("Gross margin in year 3"), lambda r: t.number(r.sum("gross", 25, 36) / r.sum("revenue", 25, 36), ".0%") if r.sum("revenue", 25, 36) else "-")]
    L += table(["", *names], [[label] + [f(r) for r in runs] for label, f in figures])
    L += statements(model) + ["## " + t("What moves the result most"), "", t("Each assumption of the base scenario made worse by a fifth, or three months later. Sorted by the effect on cash in month {0}.", month), ""]
    L += table([t("Change"), t("Effect on cash in month {0}", month), t("Lowest cash"), t("Cash ends")],
               [[label, money(effect, "+,.0f"), t("{0} in month {1}", money(lowest[0]), lowest[1]), when(t, base, broke)] for label, effect, broke, lowest in model.sensitivity(month)[:12]])
    first, last, uses, opening, closing = model.use_of_funds()
    total = sum(v for _, v in uses)
    L += ["## " + t("Use of funds"), "", t("Base scenario, month {0} to {1}. Costs as they are incurred, without VAT.", first, last), ""]
    L += table([t("Purpose"), cur, t("Share")], [[label, money(v), t.number(v / total, ".0%") if total else "-"] for label, v in uses if abs(v) >= 0.5] + [[f"**{t('Together')}**", f"**{money(total)}**", ""]])
    L += [t("Cash before month {0}: {1}. Cash after month {2}: {3}.", first, money(opening), last, money(closing)), "", "## " + t("Check before you use it"), ""]
    L += [f"- {cell(w)}" for w in model.warnings()] or ["- " + t("Nothing found by the script. That does not make the assumptions right.")]
    L += ["", "## " + t("Assumptions"), ""]
    for title, group in M.ASSUMPTIONS:
        rows = []
        for key, label, unit, *_ in group:
            entry = model.entries[key]
            if entry["status"] == "default":
                continue
            rows.append([t(label), *(show(t, model.values[n][key], unit) for n in NAMES), t(entry["status"]), entry.get("source") or no_source])
        if rows:
            L += [f"### {t(title)}", ""] + table(["", *names, t("Status"), t("Source")], rows)
    for name, (title, _, fields) in M.TABLES.items():
        if model.tables[name]:
            L += [f"### {t(title)}", ""] + table(["", t("Figures"), t("Status"), t("Source")], [
                [r["name"], "; ".join(f"{t(label).split(' (')[0].split(':')[-1].strip().lower()}: {show(t, r[f], unit)}" for f, label, unit, *_ in fields if r[f] is not None), t(r["status"]), r["source"] or no_source]
                for r in model.tables[name]])
    left = [t(M.SPEC[k][1]) for k, e in model.entries.items() if e["status"] == "default"]
    if left:
        L += [t("Left at the model's default (nothing entered): {0}.", "; ".join(left)), ""]
    L += ["## " + t("How the model simplifies"), "",
          t("Customers are averages, so fractions appear. Yearly plans are earned in twelve equal parts. VAT follows the invoice date, not the payment. "
            "Corporate tax is calculated once a tax year without advance payments, reliefs or differences between accounting and tax. Costs of raising money are an expense. "
            "A convertible stays a debt until the month you gave for its conversion. Grants are earned evenly over the project. The accountant decides what the books will really show."), ""]
    return "\n".join(L)


# --- commands ---------------------------------------------------------------------------------------------------

def skeleton():
    data = {"_read_me": "Fill base, add low and no_raise where they differ. status: known, assumed or unknown. source: where you read it and when. 5 means 5%. Remove a line you do not need: the model then uses its default.",
            "company": None, "country": None, "currency": "EUR", "start": None, "prepared_on": None,
            "history": {"revenue": [], "source": ""}, "assumptions": {}}
    for title, group in M.ASSUMPTIONS:
        data["assumptions"]["_" + title.split(" (")[0]] = "---"
        for key, label, unit, default, *_, how in group:
            data["assumptions"][key] = {"_asks": f"{label} ({UNITS[unit].format(cur='money')}). {'Read it at the authority.' if how == 'read' else how}", "base": None, "status": "unknown", "source": ""}
    for name, (title, _, fields) in M.TABLES.items():
        data[name] = [{"_asks": title, "name": None, "status": "unknown", "source": "", **{f[0]: None for f in fields}}]
        data[name][0]["_choices"] = {f[0]: f[2] for f in fields if isinstance(f[2], list)}
    return data


def load(path, lang="en"):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"), parse_constant=lambda x: None)
    except (OSError, UnicodeDecodeError) as error:
        raise Problem(f"cannot read {path}: {error}")
    except (json.JSONDecodeError, RecursionError) as error:
        raise Problem(f"{path} is not valid JSON: {error}")
    model = Model(data, lang)
    if not model.gaps and not model.errors and not model.tables["headcount"] and not model.tables["costs"]:
        model.errors.append("no people and no costs: there is nothing to model")
    return model


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["start", "check", "report"])
    parser.add_argument("file")
    parser.add_argument("--out", help="report: Markdown file to write; the text is also printed")
    parser.add_argument("--month", type=int, default=24, help="report: month in which sensitivity is measured, 24")
    parser.add_argument("--lang", choices=["en", "pl"], default="en", help="language of the report and the notes, en")
    args = parser.parse_args(argv)
    try:
        if args.command == "start":
            path = Path(args.file)
            if path.exists():
                raise Problem(f"{path} exists already: nothing written")
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(skeleton(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(f"wrote {path}. Copy the look of assets/model.example.json, delete lines you do not need.")
            return 0
        if not 1 <= args.month <= M.MONTHS:
            raise Problem("--month: 1 to 36")
        model = load(args.file, args.lang)
        if model.errors or model.gaps:
            for line in model.errors:
                print(f"error: {line}", file=sys.stderr)
            for line in model.gaps:
                print(f"missing: {line}", file=sys.stderr)
            print("\nNothing calculated. If a value is unknown, enter a placeholder and the status \"unknown\": the report will name it.", file=sys.stderr)
            return 1
        try:
            notes = model.warnings()
            if args.command == "check":
                print("\n".join(f"note: {w}" for w in notes) or "nothing to note")
                print(f"\ncomplete, {len(notes)} notes. The script cannot tell whether an assumption is right.")
            else:
                text = report(model, args.month)
                print(text)
                if args.out:
                    Path(args.out).write_text(text, encoding="utf-8")
        except (OverflowError, ZeroDivisionError) as error:
            raise Problem(f"the numbers run out of range ({error}): check growth rates and amounts")
        return 0
    except (Problem, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
