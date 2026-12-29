#!/usr/bin/env python3
"""Filters the Startup Cookbook catalogue of accelerators, grants, funds and other programmes.

The catalogue is the one behind https://japonics.io/startups/cookbook/accelerator-or-incubator.
Standard library only, no network access. The catalogue has no amounts, percentages or dates on
purpose: it says what kind of support each programme gives, what it takes, who it is for, how
applications work and what to read first on the official page.

    programmes.py                               everything, by region and name
    programmes.py --region eu,pl --stage idea   EU-wide and Polish programmes that take ideas
    programmes.py --kind grant,loan             money without equity
    programmes.py --search "open source"
    programmes.py --id eic-accelerator          one entry in full

Regions: eu us pl de fr nl ee uk other, or a country's name in English or Polish: --region poland,latvia,belgia.
Stages: idea mvp traction.
Kinds: accelerator incubator fellowship grant fund loan relief credits visa.
Options: --lang en|pl, --json, --data FILE.
"""
import argparse
import json
import sys
from pathlib import Path


REGIONS = {"eu": "european union|europe|unia europejska|unia|europa", "us": "united states|usa|stany zjednoczone", "pl": "poland|polska",
           "de": "germany|deutschland|niemcy", "fr": "france|francja", "nl": "netherlands|the netherlands|holland|holandia|niderlandy",
           "ee": "estonia|eesti", "uk": "united kingdom|great britain|britain|england|gb|wielka brytania|anglia", "other": "inne|inny kraj"}
LABELS = {"en": ("Gives", "Takes", "For", "Applications", "Read first on the page", "Official page", "Cookbook article",
                 "{n} of {all} programmes. The catalogue has no amounts or dates on purpose. Whether a call is open now, and on what terms, "
                 "is on the official page: open it and say when you read it.",
                 "No programme matches. Loosen a filter, or check the country pages listed in the skill."),
          "pl": ("Daje", "W zamian", "Dla kogo", "Nabór", "Sprawdź najpierw na stronie", "Oficjalna strona", "Artykuł w Cookbooku",
                 "{n} z {all} programów. Katalog celowo nie podaje kwot ani dat. Czy nabór jest teraz otwarty i na jakich warunkach, "
                 "mówi oficjalna strona: otwórz ją i zapisz, kiedy.",
                 "Żaden program nie pasuje. Poluzuj filtr albo sprawdź strony krajowe wymienione w skillu.")}


def places(entry):
    """Every name an entry's region answers to: ee, estonia; other, belgium, belgia, belgium (flanders)."""
    names = {entry["region"], *REGIONS.get(entry["region"], "").split("|")}
    for name in (entry.get("country") or {}).values():
        names |= {name.lower(), name.lower().split(" (")[0]}
    return names - {""}


def find_data(explicit):
    if explicit:
        return Path(explicit)
    here = Path(__file__).resolve().parent
    for candidate in (here.parent / "data" / "programmes.json", here.parent / "tools" / "programmes.json",
                      here / "programmes.json"):
        if candidate.is_file():
            return candidate
    sys.exit("error: programmes.json not found. Pass --data FILE.")


def text(node, lang):
    return (node.get(lang) or node.get("en") or "") if isinstance(node, dict) else (node or "")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for name in ("region", "stage", "kind"):
        parser.add_argument(f"--{name}", help="comma-separated")
    parser.add_argument("--search", help="words that must appear in the entry")
    parser.add_argument("--id")
    parser.add_argument("--lang", choices=["en", "pl"], default="en")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--data")
    options = parser.parse_args()
    entries = json.loads(find_data(options.data).read_text(encoding="utf-8"))
    wanted = lambda value: {part.strip().lower() for part in value.split(",")} if value else None
    regions, stages, kinds = wanted(options.region), wanted(options.stage), wanted(options.kind)
    known = set().union(*(places(entry) for entry in entries))
    for region in sorted((regions or set()) - known):
        print(f"note: no programme for '{region}'. Known: {', '.join(REGIONS)} or a country name.", file=sys.stderr)
    words = options.search.lower().split() if options.search else []

    chosen = []
    for entry in entries:
        haystack = json.dumps(entry, ensure_ascii=False).lower()
        if options.id and entry["id"] != options.id:
            continue
        if regions and not regions & places(entry):
            continue
        if stages and not stages & set(entry.get("stages", [])):
            continue
        if kinds and entry["kind"] not in kinds:
            continue
        if any(word not in haystack for word in words):
            continue
        chosen.append({
            **{key: entry.get(key) for key in ("id", "name", "region")},
            "country": text(entry.get("country"), options.lang) or None,
            "kind": entry["kind"], "stages": entry.get("stages", []),
            **{key: text(entry.get(key), options.lang) for key in ("gives", "takes", "who", "calls", "check")},
            "url": entry["url"], "article": entry.get("article"),
        })
    order = ["eu", "pl", "de", "fr", "nl", "ee", "uk", "other", "us"]
    chosen.sort(key=lambda item: (order.index(item["region"]) if item["region"] in order else len(order), item["country"] or "", item["name"].lower()))

    if options.json:
        print(json.dumps(chosen, ensure_ascii=False, indent=2))
        return
    *labels, footer, nothing = LABELS[options.lang]
    if not chosen:
        print(nothing)
        return
    for item in chosen:
        place = item["region"] + (f" ({item['country']})" if item["country"] else "")
        print(f"## {item['name']}  [{place} · {item['kind']} · {', '.join(item['stages'])}] `{item['id']}`")
        for label, key in zip(labels, ("gives", "takes", "who", "calls", "check", "url")):
            print(f"- {label}: {item[key]}")
        if item["article"]:
            print(f"- {labels[-1]}: `{item['article']}`")
        print()
    print(footer.format(n=len(chosen), all=len(entries)))


if __name__ == "__main__":
    main()
