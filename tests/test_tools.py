"""The shared scripts: numbers and rates in the calculators, the programme filter, the draft line, the validator."""
import argparse
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True


def module(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / f"scripts/{name}.py")
    loaded = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(loaded)
    return loaded


def run(script, *arguments):
    return subprocess.run([sys.executable, ROOT / "scripts" / script, *arguments], capture_output=True, text=True)


tool, document, validate = module("cookbook_tool"), module("document"), module("validate")


class Calculators(unittest.TestCase):
    def test_numbers(self):
        for raw, value in {"1500": 1500, "6500,50": 6500.5, "5,5": 5.5, "0,125": 0.125, "1 500,50": 1500.5, "1.500,50": 1500.5,
                           "1,500.50": 1500.5, "1,500,000": 1.5e6, "1.500.000": 1.5e6, "-3": -3, "1.25": 1.25, "0.125": 0.125, "7.": 7}.items():
            self.assertEqual(tool.parse_number(raw), value, raw)
        for raw in ("1,500", "1.500", "10.000"):
            with self.assertRaises(tool.Problem):
                tool.parse_number(raw)
        for raw in ("abc", "1,2,3", "1.2.3", ""):
            with self.assertRaises(ValueError):
                tool.parse_number(raw)

    def test_numbers_in_the_skills(self):
        """Each script carries its own copy, so each copy is held to the same rule."""
        for path in sorted((ROOT / "skills").glob("*/scripts/*.py")):
            source = path.read_text(encoding="utf-8")
            if path.name not in ("cookbook_tool.py", "check_sha.py") and "can mean two numbers" in source:
                name = "parse_number" if "def parse_number" in source else "number"
                spec = importlib.util.spec_from_file_location(path.stem, path)
                loaded = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(loaded)
                read = getattr(loaded, name)
                with self.subTest(path.parts[-3]):
                    for raw, value in {"1500": 1500, "4200,50": 4200.5, "1.500,50": 1500.5, "0,125": 0.125, "0.5": 0.5}.items():
                        self.assertEqual(float(read(raw)), value)
                    for raw in ("1,500", "1.500", "abc"):
                        with self.assertRaises((ValueError, argparse.ArgumentTypeError)):
                            read(raw)

    def test_no_built_in_rates(self):
        for path in (ROOT / "tools").glob("*.json"):
            if path.stem != "catalog":
                self.assertFalse(json.loads(path.read_text(encoding="utf-8")).get("historical"), path.stem)
        result = run("cookbook_tool.py", "run", "company-taxes", "profit=100000")
        self.assertEqual(result.returncode, 2)
        self.assertIn("citrate", result.stderr)

    def outputs(self, *arguments):
        data = json.loads(run("cookbook_tool.py", "run", *arguments, "--json").stdout)
        return {o["id"]: o["value"] for o in data["outputs"]}, (data["verdict"] or {}).get("tone")

    def test_taxes_with_steps(self):
        values, _ = self.outputs("company-taxes", "profit=100000", "share=100", "citrate=20", "citlow=10", "citband=50000",
                                 "divrate=10", "divband=20000", "divhigh=30", "owners=2")
        self.assertEqual((values["cit"], values["paid"], values["divtax"]), (15000, 85000, 4000 + 13500))
        values, _ = self.outputs("company-taxes", "profit=100000", "share=50", "citrate=22", "divrate=0", "onpayout=1")
        self.assertEqual((values["cit"], values["paid"]), (11000, 39000))

    def test_two_contributions_at_once(self):
        values, _ = self.outputs("founder-social-insurance", "income=2000", "rate=10", "flat=300", "crate=15", "cfree=500")
        self.assertEqual((values["own"], values["company"], values["total"]), (500, 225, 725))

    def test_a_finished_test_without_buyers_failed(self):
        self.assertEqual(self.outputs("honest-validation", "test=100", "paid=0")[1], "good")
        self.assertEqual(self.outputs("honest-validation", "test=100", "paid=0", "done=1")[1], "bad")

    def test_every_calculator_runs(self):
        for path in (ROOT / "tools").glob("*.json"):
            item = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(item, dict) and item.get("type") == "calculator":
                values = {i["id"]: "10" for i in item["inputs"] if i.get("required")}
                for lang in ("en", "pl"):
                    _, data = tool.run_calculator(item, values, lang)
                    self.assertTrue(data["verdict"] or not item.get("verdicts"), path.stem)


class Programmes(unittest.TestCase):
    def test_country_names(self):
        count = lambda region: len(json.loads(run("programmes.py", "--region", region, "--json").stdout))
        self.assertEqual(count("poland"), count("pl"))
        self.assertEqual(count("Polska"), count("pl"))
        self.assertEqual(count("belgia"), count("Belgium (Flanders)"))
        self.assertGreater(count("łotwa"), 0)
        self.assertEqual(count("atlantis"), 0)
        self.assertIn("Dla kogo", run("programmes.py", "--region", "ee", "--lang", "pl").stdout)


class DraftLine(unittest.TestCase):
    def test_polish_markdown_reads_back(self):
        source = ROOT / "skills/b2b-contracts/assets/nda.pl.html"
        data = json.loads(source.with_suffix(".example.json").read_text(encoding="utf-8"))
        text = document.md(document.prepare(source, data), False)
        self.assertTrue(text.startswith("Status: projekt. Wymaga sprawdzenia"), text[:80])
        with tempfile.TemporaryDirectory() as folder:
            page = Path(folder) / "nda.md"
            page.write_text(text, encoding="utf-8")
            self.assertTrue(document.prepare(page, {})["own_status"])
            self.assertFalse([line for line in document.read_any(page)[0] if line.startswith("Status")])


class Validator(unittest.TestCase):
    def test_yaml_and_dates(self):
        page = '---\nname: x\ndescription: "say \\\\"hello\\" to"\n---\n'
        self.assertTrue(validate.strict_yaml(page))
        self.assertFalse(validate.strict_yaml(page.replace('\\\\"', '\\"')))
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "a.md"
            path.write_text("The button is mandatory since 19 June 2026.\nExample: signed on 19 June 2026.\nSee Regulation (EU) 2016/679.\n"
                            "Ustawa weszła w życie 1 stycznia 2025 r.\n", encoding="utf-8")
            self.assertEqual([line for line, _ in validate.stale(path)], [1, 4])


if __name__ == "__main__":
    unittest.main()
