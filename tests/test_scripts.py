"""The skills' own scripts: one test for each mistake that was found and repaired."""
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True


def path(skill, script):
    return ROOT / "skills" / skill / "scripts" / script


def module(skill, script):
    spec = importlib.util.spec_from_file_location(script[:-3], path(skill, script))
    loaded = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(path(skill, script).parent))
    try:
        spec.loader.exec_module(loaded)
    finally:
        sys.path.pop(0)
    return loaded


def run(skill, script, *arguments):
    done = subprocess.run([sys.executable, path(skill, script), *arguments], capture_output=True, text=True)
    return done.returncode, done.stdout + done.stderr


class Money(unittest.TestCase):
    def test_nobody_converts_below_their_preference(self):
        rows = [("Founders", 100, 0), ("Series A", 1000, 1900)] + [(f"Angel {i}", 9, 9) for i in range(5)]
        values = module("cap-table-and-terms", "cap_table.py").waterfall(rows, 2145, 1, False)
        self.assertAlmostEqual(values["Series A"], 1900, places=2)
        self.assertAlmostEqual(sum(values.values()), 2145, places=2)

    def test_a_negative_sale_price_is_refused(self):
        code, _ = run("cap-table-and-terms", "cap_table.py", str(ROOT / "skills/cap-table-and-terms/assets/cap-table.example.json"), "--exit=-5")
        self.assertNotEqual(code, 0)

    def test_profit_today_is_not_alive_when_costs_outgrow_revenue(self):
        for skill in ("runway-and-unit-economics", "fundraising-strategy"):
            growing = ("--cost-growth", "10") if "--cost-growth" in run(skill, "default_alive.py", "--help")[1] else None
            if growing:
                _, text = run(skill, "default_alive.py", "--cash", "1000", "--costs", "2000", "--revenue", "3000", "--growth", "0", *growing)
                self.assertRegex(text.lower(), "default dead|not alive|runs out", skill)

    def test_refund_without_information_is_full(self):
        common = ("amount", "--kind", "service", "--price", "120,50", "--completed", "yes", "--requested", "yes", "--acknowledged", "yes")
        self.assertIn("120.50", run("returns-and-refunds", "refund_calc.py", *common, "--informed", "no")[1])
        self.assertIn("C-97/22", run("returns-and-refunds", "refund_calc.py", *common, "--informed", "no")[1])
        self.assertIn("right of withdrawal ended", run("returns-and-refunds", "refund_calc.py", *common, "--informed", "yes")[1])

    def test_thresholds_are_not_built_in(self):
        with tempfile.TemporaryDirectory() as folder:
            sales = Path(folder) / "sales.csv"
            sales.write_text("date,customer_country,customer_type,kind,net_eur\n2031-02-01,DE,b2c,digital,4200.50\n", encoding="utf-8")
            self.assertIn("unchecked", run("startup-taxes-europe", "oss_threshold.py", str(sales), "--home", "PL", "--year", "2031")[1].lower())
        self.assertIn("unchecked", run("company-formation", "delaware_franchise_tax.py", "--authorized", "10000000", "--issued", "8000000", "--assets", "50000")[1].lower())

    def test_a_skipped_debt_is_an_error_code(self):
        with tempfile.TemporaryDirectory() as folder:
            debts = Path(folder) / "debts.csv"
            head = "creditor;kind;amount;due_date;related_party;personal_guarantee;disputed;notes\n"
            debts.write_text(head + "landlord;supplier;4200,50;2031-01-10;no;no;no;\n", encoding="utf-8")
            self.assertEqual(run("exit-or-shutdown", "liabilities_check.py", str(debts), "--cash", "8200", "--today", "2031-01-15")[0], 0)
            debts.write_text(head + "bank;loan;300;2031-01-20;no;no;no;\nlandlord;supplier;1,500;2031-01-10;no;no;no;\n", encoding="utf-8")
            self.assertEqual(run("exit-or-shutdown", "liabilities_check.py", str(debts), "--cash", "8200", "--today", "2031-01-15")[0], 1)


class Law(unittest.TestCase):
    def test_licence_expressions(self):
        classify = module("ip-and-open-source", "license_inventory.py").classify
        first = lambda text: classify(text)[0] if isinstance(classify(text), tuple) else classify(text)
        for text, expected in {"MIT": "permissive", "(MIT OR BSD-2-Clause) AND GPL-3.0-only": "strong-copyleft", "MIT OR GPL-3.0-only": "permissive",
                               "MIT AND (Apache-2.0 OR AGPL-3.0-only)": "permissive", "JSON": "not-open-source", "(MIT": "unknown"}.items():
            self.assertEqual(first(text), expected, text)

    def test_polish_act_names_the_right_article(self):
        found = str(module("legal-docs-audit", "site_scan.py").stale_in("Zgoda na podstawie art. 172 Prawa telekomunikacyjnego."))
        self.assertIn("398", found)

    def test_password_hashes_differ(self):
        facts = ("run", "personal_data=yes", "role=controller", "kind=confidentiality", "people=1200", "vulnerable=no", "recipient=attacker", "accessed=yes",
                 "protected=no", "backup=not-affected", "harm=identity", "ongoing=no")
        weak = run("incident-and-breach-response", "risk_triage.py", *facts, "data=passwords-weak-hash")
        strong = run("incident-and-breach-response", "risk_triage.py", *facts, "data=passwords-strong-hash")
        self.assertEqual((weak[0], strong[0]), (0, 0))
        self.assertNotEqual(weak[1], strong[1])
        self.assertNotEqual(run("incident-and-breach-response", "risk_triage.py", *facts, "data=passwords-hashed")[0], 0)

    def test_pay_history_in_a_job_form(self):
        with tempfile.TemporaryDirectory() as folder:
            page = Path(folder) / "apply.html"
            form = '<form><h1>Job application</h1><label for="s">{}</label><input id="s" name="{}"><button>Send application</button></form>'
            page.write_text(form.format("Current salary", "current_salary"), encoding="utf-8")
            self.assertIn("2023/970", run("consent-and-forms", "form_check.py", str(page))[1])
            page.write_text(form.format("Expected salary", "expected_salary"), encoding="utf-8")
            self.assertNotIn("2023/970", run("consent-and-forms", "form_check.py", str(page))[1])

    def test_irreversible_deletion_needs_a_field(self):
        source = json.loads((ROOT / "skills/ai-agent-liability/assets/agent-actions.example.json").read_text(encoding="utf-8"))
        self.assertIn("permanent_delete", json.dumps(source))


if __name__ == "__main__":
    unittest.main()
