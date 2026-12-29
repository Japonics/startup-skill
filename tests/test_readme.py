"""The numbers in both READMEs are the numbers of the repository."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"


def counts():
    templates = [p for p in SKILLS.glob("*/assets/*.html") if '<meta name="review"' in p.read_text(encoding="utf-8")]
    programmes = json.loads((ROOT / "data/programmes.json").read_text(encoding="utf-8"))
    return {
        "skills": len(list(SKILLS.glob("*/SKILL.md"))),
        "tools": len([p for p in (ROOT / "tools").glob("*.json") if p.stem != "catalog"]),
        "templates": len(templates),
        "polish": len([p for p in templates if p.name.endswith(".pl.html")]),
        "programmes": len(programmes if isinstance(programmes, list) else programmes["programmes"]),
        "references": len(list(SKILLS.glob("*/references/*.md"))),
        "cases": sum(len(json.loads(p.read_text(encoding="utf-8"))["cases"]) for p in SKILLS.glob("*/evals/evals.json")),
    }


class Readme(unittest.TestCase):
    def test_numbers(self):
        number = counts()
        wanted = {
            "README.md": ["{skills} agent skills, {tools} working tools, {templates} contract and document templates ({polish} of them Polish) and a neutral catalogue of {programmes} funding",
                          "({skills} skills, {references} reference files, {cases} test cases)"],
            "README.pl.md": ["{skills} skilli dla agentów AI, {tools} działających narzędzi, {templates} szablony umów i dokumentów (w tym {polish} polskich) oraz neutralny katalog {programmes} programów",
                             "({skills} skilli, {references} plików z materiałami, {cases} "],
        }
        for name, sentences in wanted.items():
            text = (ROOT / name).read_text(encoding="utf-8")
            for sentence in sentences:
                self.assertIn(sentence.format(**number), text, name)

    def test_links_to_japonics(self):
        """Addresses are those of the website's own routes and articles, exported to data/cookbook-index.json."""
        index = (ROOT / "data/cookbook-index.json").read_text(encoding="utf-8")
        site = r"https?://(?:www\.)?japonics\.io[^\s)\"'<>`|\\\]]*"
        pages = {"https://japonics.io" + page for page in ("", "/", "/startups", "/startupy", "/startups/cookbook", "/startupy/cookbook",
                                                           "/startups/founders-dojo", "/startupy/founders-dojo")}
        known = pages | set(re.findall(site, index))
        for folder in ("skills", "tools", "scripts", "docs", "."):
            for path in (ROOT / folder).glob("*" if folder == "." else "**/*"):
                if path.suffix in (".md", ".json", ".py", ".html", ".ts") and path.name != "fixes.md":
                    for url in re.findall(site, path.read_text(encoding="utf-8")):
                        self.assertIn(url.rstrip(".,;:"), known, path)

    def test_same_sections_and_skills(self):
        english, polish = ((ROOT / name).read_text(encoding="utf-8") for name in ("README.md", "README.pl.md"))
        heads = lambda text: [len(h) for h in re.findall(r"^(#+) ", re.sub(r"```.*?```", "", text, flags=re.S), re.M)]
        linked = lambda text: set(re.findall(r"\(skills/([a-z0-9-]+)/", text))
        self.assertEqual(heads(english), heads(polish))
        self.assertEqual(linked(english), linked(polish))
        self.assertEqual(linked(english), {p.parent.name for p in SKILLS.glob("*/SKILL.md")})


if __name__ == "__main__":
    unittest.main()
