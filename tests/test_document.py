"""python3 -m unittest discover tests"""
import importlib.util
import io
import json
import re
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("document", ROOT / "scripts/document.py")
document = importlib.util.module_from_spec(spec)
spec.loader.exec_module(document)

TEMPLATE = """<!doctype html><html lang="en"><head><meta name="review" content="lawyer"><title>T</title></head><body><h1>Deal with {{them.name|their name}}</h1>
<section class="clause" id="fee" data-if="paid" data-label="is it paid"><h2>Fee</h2><p>The fee is {{fee|amount}}.</p></section>
<section class="clause" id="end"><h2>End</h2><p id="notice">Notice takes {{days}} days.</p><aside class="note">SECRET NOTE</aside>
<p>See clause <a data-ref="notice"></a><span data-if="paid"> and <a data-ref="fee"></a></span>.</p><ol><li>one<ol><li>deep</li></ol></li><li>two</li></ol></section>
<table><tr><th>Name</th></tr><tr data-each="vendors"><td>{{.name|vendor}}</td></tr></table></body></html>"""
FULL = {"them": {"name": "A & <B>"}, "paid": False, "fee": "1", "days": 30, "vendors": [{"name": "V1"}, {"name": "V2"}]}


class Documents(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.path = Path(self.folder.name) / "t.html"
        self.path.write_text(TEMPLATE, encoding="utf-8")

    def tearDown(self):
        self.folder.cleanup()

    def text(self, data):
        return "\n".join(document.flat(document.blocks(document.prepare(self.path, data)["body"])))

    def test_skeleton_lists_everything(self):
        data = document.skeleton(document.load(self.path))
        self.assertEqual(data["them"], {"name": None})
        self.assertEqual(data["vendors"], [{"name": None}])
        self.assertIn("paid", data)

    def test_open_decisions_and_gaps_are_reported(self):
        doc = document.prepare(self.path, {})
        self.assertEqual(doc["open"], ["paid"])
        self.assertIn("days", doc["gaps"])
        self.assertFalse(doc["reviewed"])

    def test_numbers_follow_the_chosen_clauses(self):
        self.assertIn("See clause 1.1.", self.text(FULL))
        self.assertIn("See clause 2.1 and 1.", self.text({**FULL, "paid": True}))

    def test_reference_to_a_dropped_clause_is_an_error(self):
        self.path.write_text(TEMPLATE.replace('<span data-if="paid">', "<span>"), encoding="utf-8")
        self.assertTrue(document.prepare(self.path, FULL)["errors"])

    def test_notes_stay_out_unless_asked(self):
        self.assertNotIn("SECRET", self.text(FULL))
        self.assertIn("SECRET", document.page_html(document.prepare(self.path, FULL, notes=True), True))

    def test_values_are_escaped_and_not_expanded(self):
        doc = document.prepare(self.path, {**FULL, "them": {"name": "<b>{{days}}</b>"}})
        page = document.page_html(doc, False)
        self.assertIn("&lt;b&gt;{{days}}&lt;/b&gt;", page)

    def test_no_double_full_stop(self):
        self.path.write_text(TEMPLATE.replace("{{days}} days.", "{{days}}."), encoding="utf-8")
        self.assertIn("Notice takes 2026 r.\n", self.text({**FULL, "days": "2026 r."}) + "\n")

    def test_typos_in_data_are_reported(self):
        self.assertEqual(document.unknown_keys(self.path, {**FULL, "dayz": 3}), ["dayz"])

    def test_active_content_is_refused(self):
        for bad in ("<script>x</script>", '<img src="https://x/y.png">', '<p onclick="x">a</p>', '<a href="javascript:x">a</a>'):
            self.path.write_text(TEMPLATE.replace("<h1>", bad + "<h1>"), encoding="utf-8")
            with self.assertRaises(document.Problem):
                document.load(self.path)

    def test_draft_mark_needs_a_named_reviewer(self):
        self.assertIn("DRAFT", document.page_html(document.prepare(self.path, FULL), False))
        done = {**FULL, "_status": {"reviewed_by": "R", "reviewed_on": "today"}}
        self.assertNotIn("DRAFT", document.page_html(document.prepare(self.path, done), False))

    def test_word_file_reads_back_the_same(self):
        doc = document.prepare(self.path, FULL)
        word, page = Path(self.folder.name) / "a.docx", Path(self.folder.name) / "a.html"
        word.write_bytes(document.docx(doc, False))
        page.write_text(document.page_html(doc, False), encoding="utf-8")
        self.assertEqual(document.compare(page, word)[1], 0, document.compare(page, word)[0])

    def test_untracked_and_tracked_changes_are_found(self):
        doc = document.prepare(self.path, FULL)
        word, page, other = (Path(self.folder.name) / n for n in ("a.docx", "a.html", "b.docx"))
        word.write_bytes(document.docx(doc, False))
        page.write_text(document.page_html(doc, False), encoding="utf-8")
        with zipfile.ZipFile(word) as source, zipfile.ZipFile(other, "w") as target:
            for name in source.namelist():
                raw = source.read(name).decode()
                if name == "word/document.xml":
                    raw = raw.replace(">30<", ">90<")
                    raw = re.sub(r"<w:r>(<w:t[^>]*>)V1</w:t></w:r>", '<w:del w:author="X"><w:r><w:delText>V1</w:delText></w:r></w:del><w:ins w:author="X"><w:r><w:t>V9</w:t></w:r></w:ins>', raw)
                target.writestr(name, raw)
        text, count = document.compare(page, other)
        self.assertEqual(count, 3, text)
        self.assertIn("[-30-] {+90+}", text)
        self.assertIn("added by X: V9", text)

    def test_markdown_output(self):
        text = document.md(document.prepare(self.path, FULL), False)
        self.assertTrue(text.startswith("Status: draft. Not reviewed by a lawyer."))
        self.assertRegex(text, r"(?m)^# ")
        self.assertRegex(text, r"(?m)^## 1\. ")
        self.assertNotIn("SECRET", text)
        self.assertIn("SECRET", document.md(document.prepare(self.path, FULL, notes=True), True))
        self.assertIn("[", document.md(document.prepare(self.path, {}), False))
        path = Path(self.folder.name) / "back.md"
        path.write_text(text + "\n| a |\n|---|\n| one<br>two |\n", encoding="utf-8")
        self.assertEqual(document.prepare(path, {})["gaps"], [])

    def test_markdown_documents(self):
        path = Path(self.folder.name) / "m.md"
        path.write_text("Status: draft. Not reviewed.\n\n# Title\n\n- one\n  - deep\n- [ ] box\n\n| A | B |\n|---|---|\n| 1 | [your name] |\n\n1. first\n2. **second** [link](https://example.org)\n", encoding="utf-8")
        doc = document.prepare(path, {})
        self.assertEqual(doc["gaps"], ["[your name]"])
        self.assertEqual(doc["title"], "Title")
        done = document.prepare(path, {"_status": {"reviewed_by": "R", "reviewed_on": "d"}})
        self.assertNotIn("Status", done["body"].text())

    def test_markdown_gaps_and_notes(self):
        path = Path(self.folder.name) / "g.md"
        path.write_text("# T\n\n[n] days, [a [b] c], <company name>, note [2], [x](https://e.org)\n\n## Notes for the drafter\n\nSECRET\n\n### more\n\nSECRET\n\n## Next\n\nkept\n", encoding="utf-8")
        doc = document.prepare(path, {})
        self.assertEqual(doc["gaps"], ["[n]", "[a [b] c]", "<company name>"])
        self.assertNotIn("SECRET", doc["body"].text())
        self.assertIn("kept", doc["body"].text())


if __name__ == "__main__":
    unittest.main()
