"""The overview of documents has to match what the skills really ship."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills/company-documents"
DATA = json.loads((SKILL / "assets/documents.json").read_text(encoding="utf-8"))


def report(register, tmp):
    tmp.write_text(json.dumps(register), encoding="utf-8")
    return subprocess.run([sys.executable, SKILL / "scripts/documents.py", "report", tmp], capture_output=True, text=True)


class CompanyDocuments(unittest.TestCase):
    def test_files_and_references_exist(self):
        ids = {d["id"] for d in DATA["documents"]}
        for d in DATA["documents"]:
            for name in d["files"]:
                self.assertTrue((ROOT / "skills" / d["skill"] / "assets" / name).is_file(), f"{d['id']}: {name}")
            self.assertLessEqual(set(d["after"]), ids)
            self.assertLessEqual(set(d["all"]) | set(d.get("any", [])), set(DATA["facts"]))

    def test_every_contract_template_is_listed(self):
        listed = {(d["skill"], name) for d in DATA["documents"] for name in d["files"] + d.get("files_pl", [])}
        for path in sorted((ROOT / "skills").glob("*/assets/*.html")):
            if '<meta name="review"' in path.read_text(encoding="utf-8") and path.name != "review-brief.html":
                self.assertIn((path.parts[-3], path.name), listed, "add it to skills/company-documents/assets/documents.json")

    def test_both_languages(self):
        self.assertEqual(set(DATA["facts"]), set(DATA["facts_pl"]))
        for d in DATA["documents"]:
            self.assertTrue(d["form_pl"] and d["why_pl"], d["id"])

    def test_map_page_matches_data(self):
        printed = subprocess.run([sys.executable, SKILL / "scripts/documents.py", "map"], capture_output=True, text=True).stdout.strip()
        self.assertIn(printed, (SKILL / "references/document-map.md").read_text(encoding="utf-8"))

    def test_levels_and_bad_input(self):
        import tempfile
        with tempfile.TemporaryDirectory() as folder:
            tmp = Path(folder) / "r.json"
            no = {name: "no" for name in DATA["facts"]}
            self.assertEqual(report({"facts": no}, tmp).returncode, 0)
            result = report({"facts": {**no, "several_founders": "yes"}}, tmp)
            self.assertEqual(result.returncode, 1)
            self.assertIn("| Founders' agreement | missing", result.stdout)
            signed = {"facts": {**no, "company": "yes", "team_equity": "yes"}, "documents": [{"id": "esop", "state": "signed"}]}
            self.assertIn("nobody is named as the reviewer", report(signed, tmp).stdout)
            self.assertEqual(report({"facts": {"company": "maybe"}}, tmp).returncode, 2)


if __name__ == "__main__":
    unittest.main()
