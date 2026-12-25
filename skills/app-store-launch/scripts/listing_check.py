#!/usr/bin/env python3
"""Checks store listing texts against the length limits in listing_limits.json and a few store rules.

Input is a JSON file: one block per language, field names as in listing_limits.json.
    {"brand": "Example App", "listings": {"pl": {"apple.name": "...", "google.title": "..."}}}
An example is assets/listing.example.json. The script changes nothing and makes no network request.

    listing_check.py listing.json
    listing_check.py listing.json --format json
    listing_check.py --limits            show the limits, their source and the date of the last check

Results: error (the store form refuses it, or a written rule is broken), check (a person decides), ok.
Exit code: 0 no error, 1 at least one error, 2 wrong use. Python 3.9 or newer, standard library only.
"""
import argparse
import datetime
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
META = "https://support.google.com/googleplay/android-developer/answer/9898842"
APPLE = "https://developer.apple.com/app-store/review/guidelines/#accurate-metadata"
SEARCH = "https://developer.apple.com/app-store/search/"
EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\uFE0F]")
RANK = re.compile(r"(^|\W)(#\s?1|no\.?\s?1|nr\.?\s?1|number one|best|top|najleps\w+|beste[rsn]?|meilleur\w*|parim)(\W|$)", re.I)
PRICE = re.compile(r"(^|\W)(free|sale|discount|\d+\s?% off|darmow\w+|za darmo|promocj\w+|kostenlos\w*|gratis|gratuit\w*|tasuta)(\W|$)|[€$£]\s?\d|\d\s?(€|zł|eur|pln)(\W|$)", re.I)
CALL = re.compile(r"(^|\W)(download now|install now|try now|play now|pobierz teraz|zainstaluj teraz|jetzt (laden|installieren)|installer maintenant)(\W|$)", re.I)
PRAISE = re.compile(r"\b\d[\d., ]*\s*(million|thousand|mln|tys)?\+?\s*(happy |satisfied )?(users|downloads|customers|reviews|użytkownik\w*|pobra[nń]\w*|nutzer\w*|utilisateurs)\b|\b[45][.,]\d\s*(stars|/\s?5|gwiazd\w*|sterne)|★", re.I)
PLACEHOLDER = re.compile(r"lorem ipsum|\bTODO\b|\bTBD\b|\[[^\]\n]{2,}\]|\{\{|<[a-z_ ]+>", re.I)
OTHER_STORE = {"apple": re.compile(r"\b(android|google play|play store|samsung|huawei)\b", re.I)}


def load(path, parser, what):
    try:
        if os.path.getsize(path) > 2_000_000:
            parser.error(f"{what}: file is larger than 2 MB")
        with open(path, encoding="utf-8-sig") as handle:
            return json.load(handle)
    except OSError as error:
        parser.error(f"{what}: {error.strerror}")
    except (ValueError, RecursionError) as error:
        parser.error(f"{what}: not valid JSON: {error}")


def size(text, unit):
    return len(text.encode("utf-8")) if unit == "bytes" else len(text)


def check_language(texts, limits, brand):
    rows, stores = [], {name.split(".")[0] for name in texts}

    def say(level, field, message, source=""):
        rows.append({"level": level, "field": field, "message": message, "source": source})

    for field, rule in limits.items():
        if field.split(".")[0] in stores and rule.get("required") and not str(texts.get(field) or "").strip():
            say("error", field, "missing", rule["source"])
    for field, text in texts.items():
        rule = limits.get(field)
        if rule is None:
            say("error", field, "unknown field. Known: " + ", ".join(limits))
            continue
        if not isinstance(text, str):
            say("error", field, "must be a text")
            continue
        text = text.replace("\r\n", "\n").strip()
        if not text:
            continue
        used = size(text, rule["unit"])
        if used > rule["max"]:
            say("error", field, f"{used} of {rule['max']} {rule['unit']}: {used - rule['max']} too many", rule["source"])
        elif used < rule.get("min", 0):
            say("error", field, f"{used} {rule['unit']}, at least {rule['min']}", rule["source"])
        else:
            say("ok", field, f"{used} of {rule['max']} {rule['unit']}")
        store, name = field.split(".", 1)
        if PLACEHOLDER.search(text):
            say("error", field, "placeholder or bracket left in the text")
        if name == "review_notes":
            continue
        if store in OTHER_STORE and OTHER_STORE[store].search(text):
            say("check", field, "names another platform. Apple 2.3.10 allows it only for real interactive functionality", APPLE)
        if name in ("title", "name", "subtitle", "short_description"):
            source = META if store == "google" else APPLE
            hard = "error" if name == "title" else "check"
            if EMOJI.search(text):
                say("error" if store == "google" and name == "title" else "check", field, "emoji or symbol", source)
            if RANK.search(text):
                say(hard, field, "claims a ranking or superlative", source)
            if PRICE.search(text):
                say(hard, field, "mentions a price or a promotion", source)
            if CALL.search(text):
                say("check", field, "tells people to install", source)
            words = [w for w in re.findall(r"[^\W\d_]{4,}", text) if w.isupper() and w.lower() != brand.lower()]
            if words:
                say("error" if store == "google" and name == "title" else "check", field, "capitals: " + ", ".join(words) + ". Fine only for a brand written so", source)
        if PRAISE.search(text):
            say("check", field, "user numbers or ratings: keep only if true today and you can prove it", source_of(store))
        if name == "keywords":
            check_keywords(text, texts, field, say)
    return rows


def source_of(store):
    return META if store == "google" else APPLE


def check_keywords(text, texts, field, say):
    raw = text.split(",")
    keys = [k.strip() for k in raw]
    if any(k != k.strip() for k in raw):
        say("check", field, "spaces after commas use up room", SEARCH)
    if any(not k for k in keys):
        say("check", field, "empty keyword (double or trailing comma)", SEARCH)
    small = [k for k in keys if k and len(k) <= 2]
    if small:
        say("error", field, "each keyword needs more than two characters: " + ", ".join(small), SEARCH)
    lower = [k.lower() for k in keys if k]
    twice = sorted({k for k in lower if lower.count(k) > 1})
    if twice:
        say("check", field, "listed twice: " + ", ".join(twice), SEARCH)
    shown = set(re.findall(r"\w+", (str(texts.get("apple.name") or "") + " " + str(texts.get("apple.subtitle") or "")).lower()))
    again = sorted(k for k in set(lower) if k in shown)
    if again:
        say("check", field, "already in the name or subtitle: " + ", ".join(again), SEARCH)
    say("check", field, "read by a person: no trademark, competitor or celebrity name, nothing unrelated", APPLE)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file", nargs="?", help="JSON file with the texts")
    parser.add_argument("--limits", action="store_true", help="show the limits and stop")
    parser.add_argument("--format", choices=["text", "json"], default="text")
    options = parser.parse_args()
    data = load(os.path.join(HERE, "listing_limits.json"), parser, "listing_limits.json")
    limits, today = data["fields"], datetime.date.today()
    old = sorted({r["checked"] for r in limits.values() if (today - datetime.date.fromisoformat(r["checked"])).days > data["recheck_after_days"]})
    warning = f"The limits were last checked on {old[0]}. Open the sources again (--limits) before you rely on them." if old else ""
    if options.limits:
        for name, rule in limits.items():
            print(f"{name}: {rule['max']} {rule['unit']}, checked {rule['checked']}, {rule['source']}" + (f"\n    {rule['note']}" if rule.get("note") else ""))
        if warning:
            print(warning)
        return 0
    if not options.file:
        parser.error("give a JSON file, or --limits")
    listing = load(options.file, parser, options.file)
    languages = listing.get("listings") if isinstance(listing, dict) else None
    if not isinstance(languages, dict) or not languages or not all(isinstance(v, dict) and v for v in languages.values()):
        parser.error('expected {"listings": {"en": {"apple.name": "...", ...}}}')
    brand = str(listing.get("brand") or "")
    result = {lang: check_language(texts, limits, brand) for lang, texts in languages.items()}
    errors = sum(r["level"] == "error" for rows in result.values() for r in rows)
    if options.format == "json":
        print(json.dumps({"errors": errors, "warning": warning, "languages": result}, ensure_ascii=False, indent=2))
        return int(errors > 0)
    for lang, rows in result.items():
        print(f"## {lang}\n")
        for level in ("error", "check", "ok"):
            for row in (r for r in rows if r["level"] == level):
                print(f"- {level}: {row['field']}: {row['message']}" + (f" ({row['source']})" if row["source"] else ""))
        print()
    print(f"{errors} error(s). Length and wording only: a person checks that every sentence is true and the language is natural.")
    if warning:
        print(warning)
    return int(errors > 0)


if __name__ == "__main__":
    sys.exit(main())
