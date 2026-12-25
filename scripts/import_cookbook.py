#!/usr/bin/env python3
"""Re-exports the tools and sources of the Japonics Startup Cookbook.

    python3 scripts/import_cookbook.py /path/to/japonics-platform
    python3 scripts/import_cookbook.py --overrides      only apply data/tool-overrides.json to tools/

The skills carry no figures that go stale. data/tool-overrides.json replaces texts and whole tools
that quote prices, programme amounts or deadlines, and marks calculators with built-in rates as
historical. data/programmes.json is maintained here by hand, without amounts and dates; the import
only reports programmes that the cookbook has and the catalogue does not.

Maintainers only. Reads src/Japonics.Website/Content/Cookbook and rewrites tools/ and data/.
Nothing here is needed to use the skills.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://japonics.io"
LANGS = ("en", "pl")


def resolve(node, facts):
    """Replaces {{fact-key}} in every text of a tool with the fact in the same language."""
    if isinstance(node, dict):
        if set(node) <= set(LANGS) and node:
            return {lang: re.sub(r"\{\{([a-z0-9-]+)\}\}",
                                 lambda m, lang=lang: facts.get(m.group(1), {}).get(lang, m.group(0)), text)
                    for lang, text in node.items()}
        return {key: resolve(value, facts) for key, value in node.items()}
    if isinstance(node, list):
        return [resolve(value, facts) for value in node]
    return node


def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def apply_overrides():
    """{"tool-id": {"historical": true, "replace": {...whole tool...}, "set": {"/results/0/body": {"en": "", "pl": ""}}}}"""
    path = ROOT / "data" / "tool-overrides.json"
    overrides = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    for tool_id, change in overrides.items():
        target = ROOT / "tools" / f"{tool_id}.json"
        tool = json.loads(target.read_text(encoding="utf-8"))
        if change.get("replace"):
            tool = {"id": tool_id, **change["replace"], "article": tool["article"]}
        for pointer, value in change.get("set", {}).items():
            *parents, last = [int(p) if p.isdigit() else p for p in pointer.strip("/").split("/")]
            node = tool
            for part in parents:
                node = node[part]
            node[last]  # fails when the cookbook has changed shape
            node[last] = value
        if change.get("historical"):
            article = tool.pop("article")
            tool = {**tool, "historical": True, "article": article}
        dump(target, tool)
    print(f"{len(overrides)} tools overridden")


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] == "--overrides":
        return apply_overrides()
    content = Path(sys.argv[1]) / "src/Japonics.Website/Content/Cookbook"
    read = lambda path: json.loads(path.read_text(encoding="utf-8"))

    facts = {}
    for path in sorted((content / "facts").glob("*.json")):
        for key, value in read(path).items():
            facts[key] = {**value, "chapter": path.stem}
    chapters = {chapter["id"]: chapter for chapter in read(content / "chapters.json")}

    for old in (ROOT / "tools").glob("*.json"):
        old.unlink()

    index, catalog = [], []
    for folder in sorted((content / "articles").iterdir()):
        article = read(folder / "article.json")
        meta = {
            "id": folder.name,
            "chapter": article["chapter"],
            "order": article["order"],
            "title": article["title"],
            "url": {"en": f"{SITE}/startups/cookbook/{article['slug']['en']}",
                    "pl": f"{SITE}/startupy/cookbook/{article['slug']['pl']}"},
            "checkedOn": article["checkedOn"],
            "validUntil": article["validUntil"],
            "review": article.get("review"),
            "related": article.get("related", []),
            "sources": article["sources"],
        }
        index.append(meta)
        tool = resolve(article["tool"], facts)
        if tool["type"] == "programmes":
            continue
        dump(ROOT / "tools" / f"{folder.name}.json", {
            "id": folder.name,
            **tool,
            "article": {key: meta[key] for key in ("title", "url", "chapter", "checkedOn", "validUntil", "review")},
        })
        catalog.append({"id": folder.name, "type": tool["type"], "chapter": article["chapter"],
                        "title": tool["title"], "validUntil": article["validUntil"]})

    stages = read(content / "stages.json")
    dump(ROOT / "tools" / "stage-quiz.json", {
        "id": "stage-quiz", "type": "decision",
        "title": {"en": "Which stage are you at", "pl": "Na jakim jesteś etapie"},
        **resolve(stages, facts),
        "article": {"title": {"en": "Startup Cookbook", "pl": "Startup Cookbook"},
                    "url": {"en": f"{SITE}/startups/cookbook", "pl": f"{SITE}/startupy/cookbook"},
                    "chapter": "start", "checkedOn": max(a["checkedOn"] for a in index),
                    "validUntil": None, "review": None},
    })
    catalog.append({"id": "stage-quiz", "type": "decision", "chapter": "start",
                    "title": {"en": "Which stage are you at", "pl": "Na jakim jesteś etapie"}, "validUntil": None})

    index.sort(key=lambda a: a["order"])
    dump(ROOT / "tools" / "catalog.json", sorted(catalog, key=lambda t: t["id"]))
    dump(ROOT / "data" / "cookbook-index.json", {
        "site": SITE,
        "cookbook": {"en": f"{SITE}/startups/cookbook", "pl": f"{SITE}/startupy/cookbook"},
        "chapters": [{"id": c["id"], "title": c["title"], "summary": c["summary"]} for c in chapters.values()],
        "articles": index,
    })
    known = {p["id"] for p in json.loads((ROOT / "data" / "programmes.json").read_text(encoding="utf-8"))}
    for programme in read(content / "programmes.json"):
        if programme["id"] not in known:
            print(f"not in data/programmes.json: {programme['id']} {programme['url']}")
    apply_overrides()
    dump(ROOT / "data" / "countries.json", read(content / "countries.json"))
    print(f"{len(catalog)} tools, {len(index)} articles, {sum(len(a['sources']) for a in index)} sources")


if __name__ == "__main__":
    main()
