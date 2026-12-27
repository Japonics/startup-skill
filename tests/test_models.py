"""python3 -m unittest discover tests: the financial model, the cap table and the deck linter."""
import ast
import contextlib
import copy
import functools
import io
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
MODEL, CAPS, DECK = (ROOT / "skills" / name for name in ("financial-model", "cap-table-and-terms", "pitch-deck"))
for folder in (MODEL, CAPS, DECK):
    sys.path.insert(0, str(folder / "scripts"))
import build_model  # noqa: E402
import cap_table  # noqa: E402
import deck_check  # noqa: E402
import labels  # noqa: E402
import model as engine  # noqa: E402

EXAMPLE = json.loads((MODEL / "assets/model.example.json").read_text(encoding="utf-8"))
TABLE = json.loads((CAPS / "assets/cap-table.example.json").read_text(encoding="utf-8"))


def quiet(function, *arguments):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = function(*arguments)
    return code, out.getvalue(), err.getvalue()


def plain_case(**assumptions):
    """A company with nothing but what the test names."""
    return {"start": "2027-01", "assumptions": {"opening_cash": {"base": 1000, "status": "known"}, **{k: {"base": v, "status": "known", "source": "test"} for k, v in assumptions.items()}},
            "costs": [{"name": "c", "category": "office", "amount": 0, "start": 1, "needs_round": "no", "status": "known", "source": "test"}]}


@functools.lru_cache(maxsize=None)
def example(lang="en"):
    return solved(EXAMPLE, lang)


def solved(data, lang="en"):
    model = build_model.Model(copy.deepcopy(data), lang)
    if model.errors or model.gaps:
        raise AssertionError(model.errors + model.gaps)
    return model


class FinancialModel(unittest.TestCase):
    def test_balance_sheet_balances(self):
        model = example()
        for name in build_model.NAMES:
            for m in range(37):
                self.assertAlmostEqual(model.run(name).value("check", m), 0, places=1)

    def test_vat_waits_for_the_period(self):
        # 100 a month at 20% VAT, quarter, paid one month later: 60 leaves in April, July, October
        run = solved({**plain_case(vat_sales_rate=20, vat_sales_share=100, vat_period=3, vat_pay_lag=1),
                      "other_revenue": [{"name": "s", "amount": 100, "start": 1, "status": "known", "source": ""}]}).run()
        self.assertEqual([round(x, 6) for x in run.row("out_vat", 1, 7)], [0, 0, 0, -60, 0, 0, -60])
        self.assertAlmostEqual(run.value("cash", 3), 1360)
        self.assertAlmostEqual(run.value("state", 3), 60)

    def test_yearly_plan_is_cash_now_and_revenue_later(self):
        run = solved(plain_case(new_first=1, new_max=1, price=10, annual_share=100, annual_renewal=0)).run()
        self.assertAlmostEqual(run.value("in_customers", 1), 120)
        self.assertAlmostEqual(run.value("revenue", 1), 10)
        self.assertAlmostEqual(run.value("b_deferred", 1), 110)
        self.assertAlmostEqual(run.value("annual", 36), 12)
        self.assertAlmostEqual(run.value("revenue", 36), 120)

    def test_grant_money_comes_after_the_cost(self):
        grant = {"name": "g", "total": 1200, "rate": 50, "start": 1, "end": 12, "advance": 10, "retained": 20, "interval": 6, "delay": 2, "final_delay": 6, "signed": "yes", "status": "known", "source": ""}
        run = solved({**plain_case(), "grants": [grant]}).run()
        self.assertEqual({m: round(x) for m, x in enumerate(run.row("in_grants"), 1) if abs(x) > 0.01}, {1: 120, 8: 420, 14: 420, 18: 240})
        self.assertAlmostEqual(run.sum("grant_income", 1, 36), 1200)

    def test_tax_uses_old_losses_up_to_the_limit(self):
        run = solved({**plain_case(tax_rate=10, tax_losses=1000, tax_loss_limit=50, tax_pay_lag=3), "other_revenue": [{"name": "s", "amount": 100, "start": 1, "status": "known", "source": ""}]}).run()
        self.assertAlmostEqual(run.value("tax", 12), 60)
        self.assertAlmostEqual(run.value("out_tax", 15), -60)
        self.assertAlmostEqual(run.value("losses", 12), 400)

    def test_loan_and_convertible(self):
        rows = [{"name": "l", "kind": "loan", "amount": 1200, "month": 1, "interest": 12, "grace": 2, "term": 12, "signed": "yes", "status": "known", "source": ""},
                {"name": "c", "kind": "convertible", "amount": 1000, "month": 0, "interest": 12, "converts": 6, "signed": "yes", "status": "known", "source": ""}]
        model = solved({**plain_case(), "funding": rows})
        run = model.run()
        self.assertAlmostEqual(run.value("f_interest", 2, 0), 12)
        self.assertEqual([round(x) for x in run.row("out_loans", 3, 5)], [0, -100, -100])
        self.assertAlmostEqual(run.value("b_loans", 15), 0)
        self.assertAlmostEqual(run.value("f_balance", 5, 1), 1000 * 1.01 ** 5)
        self.assertAlmostEqual(run.value("b_convertibles", 6), 0)
        self.assertGreater(model.run("no_raise").value("b_convertibles", 36), 1000)

    def test_no_raise_drops_the_round_and_its_hires(self):
        run = example().run("no_raise")
        self.assertEqual(run.sum("in_equity", 1, 36), 0)
        self.assertEqual(run.value("team", 36), 3)

    def test_report_starts_with_the_bad_news(self):
        text = build_model.report(example())
        self.assertTrue(text.startswith("Status: draft. Not reviewed by an accountant."))
        self.assertLess(text.index("Without new money the cash ends"), text.index("## Three scenarios"))
        self.assertIn("placeholder: the value is unknown", text)

    def test_bad_input(self):
        def problems(change):
            data = copy.deepcopy(EXAMPLE)
            change(data)
            model = build_model.Model(data)
            return " ".join(model.errors + model.gaps)
        self.assertIn("price", problems(lambda d: d["assumptions"].update(price={"base": "149", "status": "known"})))
        self.assertIn("does not know", problems(lambda d: d["assumptions"].update(prise={"base": 1, "status": "known"})))
        self.assertIn("churn", problems(lambda d: d["assumptions"].update(churn={"base": 250, "status": "known"})))
        self.assertIn("opening_cash", problems(lambda d: d["assumptions"].pop("opening_cash")))
        self.assertIn("must be 0", problems(lambda d: d["assumptions"].update(round_on={"base": 1, "no_raise": 1, "status": "assumed"})))
        self.assertIn("team", problems(lambda d: d["headcount"][0].update(team="wizards")))
        self.assertIn("start", problems(lambda d: d.update(start="January")))
        self.assertIn("term", problems(lambda d: d["funding"][2].update(term=None)))
        self.assertIn("status", problems(lambda d: d["costs"][0].pop("status")))
        with self.assertRaises(build_model.Problem):
            build_model.Model([])

    def test_commands(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "model.json"
            self.assertEqual(quiet(build_model.main, ["start", str(path)])[0], 0)
            code, _, errors = quiet(build_model.main, ["report", str(path)])
            self.assertEqual(code, 1)
            self.assertIn("missing: opening_cash", errors)
            self.assertEqual(quiet(build_model.main, ["start", str(path)])[0], 2)
            path.write_text("{", encoding="utf-8")
            self.assertEqual(quiet(build_model.main, ["check", str(path)])[0], 2)

    def test_report_has_statements_and_every_month(self):
        text = build_model.report(example())
        for part in ("### Profit and loss", "### Cash flow", "### Balance sheet", "## Cash at the end of each month", "| 36. December 2029 |"):
            self.assertIn(part, text)
        self.assertRegex(text, r"\| Check: assets - liabilities - equity \(must be 0\) \| 0 \| 0 \| 0 \|")

    def test_templates_name_every_assumption(self):
        for lang, name in (("en", "financial-model-template.md"), ("pl", "financial-model-template.pl.md")):
            t, text = labels.Language(lang), (MODEL / "assets" / name).read_text(encoding="utf-8")
            self.assertEqual([label for _, group in engine.ASSUMPTIONS for _, label, *_ in group if f"| {t(label)} |" not in text], [])


class Polish(unittest.TestCase):
    def test_every_text_has_a_translation(self):
        def texts(path):
            for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
                if isinstance(node, ast.Call) and getattr(node.func, "id", getattr(node.func, "attr", "")) == "t" and node.args:
                    for part in (node.args[0], getattr(node.args[0], "body", None), getattr(node.args[0], "orelse", None)):
                        if isinstance(part, ast.Constant) and part.value:
                            yield part.value
        for path, table in ((MODEL / "scripts/build_model.py", labels.PL), (CAPS / "scripts/cap_table.py", cap_table.PL)):
            self.assertEqual([x for x in texts(path) if x not in table], [])
            for english, polish in table.items():
                if isinstance(polish, str):
                    self.assertEqual(sorted(re.findall(r"\{\w*\}", english)), sorted(re.findall(r"\{\w*\}", polish)))
                    self.assertNotIn('"', polish)

    def test_report(self):
        english, polish = (build_model.report(example(lang)) for lang in ("en", "pl"))
        self.assertEqual(len(english.splitlines()), len(polish.splitlines()))
        self.assertTrue(polish.startswith("Status: draft (projekt). Niesprawdzone przez księgowego."))
        self.assertIn("Bez nowego finansowania środki skończą się w lutym 2028", polish)
        self.assertEqual([x for x in english.splitlines() if x.strip("|- ") and x in polish.splitlines()], [])

    def test_unknown_language(self):
        for main, arguments in ((build_model.main, ["report", str(MODEL / "assets/model.example.json")]), (cap_table.main, ["x.json"])):
            with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
                main([*arguments, "--lang", "xx"])


class CapTable(unittest.TestCase):
    def table(self, **change):
        return copy.deepcopy({**TABLE, **change})

    def load(self, data):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "t.json"
            path.write_text(json.dumps(data), encoding="utf-8")
            return cap_table.load(path)

    def test_bad_input(self):
        for change in ({"holders": []}, {"holders": TABLE["holders"] * 2}, {"holders": [{"name": "x", "class": "king", "shares": 1}]}):
            with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
                self.load({**TABLE, **change})

    def test_promises_and_missing_papers_are_shown(self):
        data = self.table(promises=[{"to": "Developer", "what": "2%"}])
        data["holders"][0].update(document="articles", in_register="yes")
        text = cap_table.report(self.load(data))
        self.assertIn("| Developer | 2% | - | **none** |", text)
        self.assertIn("| articles | yes |", text)
        self.assertTrue(text.startswith("Status: draft."))

    def test_polish_report(self):
        for change in ({}, {"round": None}):
            data = self.load(self.table(**change))
            english, polish = cap_table.report(copy.deepcopy(data)), cap_table.report(data, lang="pl")
            self.assertEqual(len(english.splitlines()), len(polish.splitlines()))
            self.assertEqual([x for x in english.splitlines() if x.strip("|- ") and x in polish.splitlines()], [])

    def test_a_sale_is_shared_out_completely(self):
        text = cap_table.report(self.load(self.table()), [5000000])
        paid = [int(x.replace(",", "")) for x in re.findall(r"^\| .+? \| ([\d,]+) \| [\d.]+% \| [\d.]+% \|$", text.split("## 4.")[1], re.M)]
        self.assertAlmostEqual(sum(paid), 5000000, delta=len(paid))


class Deck(unittest.TestCase):
    def run_check(self, text):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "d.md"
            path.write_text(text, encoding="utf-8")
            return quiet(deck_check.main, [str(path)])

    def test_examples_are_clean_and_equal(self):
        counts = set()
        for name in ("deck.example.md", "deck.pl.example.md"):
            text = (DECK / "assets" / name).read_text(encoding="utf-8")
            self.assertIn("No form problems found.", self.run_check(text)[1])
            slides = deck_check.parse(text)
            self.assertTrue(all(s["slide"] and s["notes"] and s["evidence"] for s in slides))
            counts.add(len(slides))
        self.assertEqual(len(counts), 1)

    def test_a_customer_without_permission_is_a_failure(self):
        text = (DECK / "assets/deck.pl.example.md").read_text(encoding="utf-8")
        code, out, _ = self.run_check(text.replace("| właścicielka piekarni, e-mailem | 2026-11-20 |", "| | |"))
        self.assertEqual(code, 1)
        self.assertIn("slide 2: 'Piekarnia Przykładowa' is named without a recorded permission", out)

    def test_blank_templates_have_ten_slides(self):
        for name in ("deck-outline-template.md", "deck-outline-template.pl.md"):
            self.assertEqual(len(deck_check.parse((DECK / "assets" / name).read_text(encoding="utf-8"))), 10)


if __name__ == "__main__":
    unittest.main()
