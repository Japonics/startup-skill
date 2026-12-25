#!/usr/bin/env python3
"""Lint interface strings for the faults that can be found mechanically.

Reads UI strings from a JSON file (flat or nested key/value, as used by most
i18n libraries), a CSV file with "key,text" rows, or a plain text file with one
string per line, and flags:

  - vague button labels (OK, Submit, Yes, Continue ...) when the key or the
    length suggests a button
  - error messages that say nothing ("Something went wrong", "Invalid input")
  - blame, jokes and exclamation marks in errors
  - technical words shown to users (null, exception, 500 ...)
  - plural hacks: "item(s)", "1 files", a count placeholder with no plural form
  - strings built by concatenation (leading or trailing spaces, fragments)
  - shaming decline texts ("No thanks, I prefer ...")
  - ALL CAPS
  - short strings that will not fit after translation (expected growth)

It cannot judge whether a text is true, kind or clear in context. English
patterns only: for other languages it still checks plurals, concatenation,
caps and length.

Examples:
  python3 scripts/copy_lint.py locales/en.json
  python3 scripts/copy_lint.py strings.csv --json
  python3 scripts/copy_lint.py en.json --max-button 24

No network use. Nothing is written.
"""

import argparse
import csv
import json
import re
import sys

VAGUE_BUTTONS = {"ok", "okay", "submit", "yes", "no", "continue", "next", "confirm", "done",
                 "click here", "go", "send", "proceed", "apply", "accept"}
BUTTON_KEY = re.compile(r"(button|btn|cta|action|submit|confirm)", re.I)
ERROR_KEY = re.compile(r"(error|err|fail|invalid|warning)", re.I)
EMPTY_ERRORS = [
    r"something went wrong", r"an? (unknown |unexpected )?error (has )?occurr?ed", r"^oops", r"^whoops", r"^uh[- ]oh",
    r"invalid (input|data|value|request)\.?$", r"^error\.?$", r"please try again\.?$",
    r"fill in all (the )?fields correctly", r"illegal (value|character|operation)", r"operation failed",
    r"bad request", r"^failed\.?$",
]
BLAME = [r"\byou (failed|forgot|entered (a |an )?(wrong|invalid|incorrect))", r"\byour (mistake|error|fault)\b",
         r"\byou did not\b", r"\byou didn't\b"]
TECH = [r"\bnull\b", r"\bundefined\b", r"\bexception\b", r"\bstack ?trace\b", r"\b(4|5)\d\d\b(?= error| -|:|$)",
        r"\berror (code )?\d{3,}\b", r"\bNaN\b", r"\bsyntax error\b", r"\btimeout exceeded\b", r"\bpayload\b"]
SHAME = [r"^no,? thanks?,? i\b", r"^no,? i (don't|do not) (want|like|need)", r"i('d| would) rather (not|lose|pay)"]
PLACEHOLDER = r"(\{\{?\s*\w+\s*\}?\}|%\(?\w*\)?[sd]|\$\{\w+\}|%[sd@])"
COUNT_PH = re.compile(r"(\{\{?\s*(count|n|num|number|total|qty|quantity)\s*\}?\}|%d)", re.I)

# Average growth when translating from English, by source length (W3C i18n
# article "Text size in translation", citing IBM's guidelines).
GROWTH = [(10, 3.0), (20, 2.0), (30, 1.8), (50, 1.6), (70, 1.7), (10**9, 1.3)]


def growth(n):
    for limit, factor in GROWTH:
        if n <= limit:
            return factor
    return 1.3


def flatten(obj, prefix=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from flatten(v, f"{prefix}.{k}" if prefix else str(k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from flatten(v, f"{prefix}[{i}]")
    elif isinstance(obj, str):
        yield prefix, obj


def load(path):
    with open(path, encoding="utf-8-sig") as f:
        raw = f.read()
    if path.lower().endswith(".json"):
        return list(flatten(json.loads(raw)))
    if path.lower().endswith(".csv"):
        rows = list(csv.reader(raw.splitlines()))
        out = []
        for i, r in enumerate(rows):
            if len(r) >= 2:
                if i == 0 and r[0].strip().lower() in ("key", "id", "name"):
                    continue
                out.append((r[0].strip(), r[1]))
            elif len(r) == 1 and r[0].strip():
                out.append((f"line {i + 1}", r[0]))
        return out
    return [(f"line {i + 1}", line.rstrip("\n")) for i, line in enumerate(raw.splitlines()) if line.strip()]


def lint(key, text, max_button):
    out = []
    t = text.strip()
    low = t.lower()
    is_button = bool(BUTTON_KEY.search(key)) or (len(t) <= 12 and low.rstrip(".") in VAGUE_BUTTONS)
    is_error = bool(ERROR_KEY.search(key)) or any(re.search(p, low) for p in EMPTY_ERRORS)

    if is_button and low.rstrip(".!") in VAGUE_BUTTONS:
        out.append(("medium", "vague-button", f'"{t}" does not say what happens. Name the action and its object: '
                    '"Delete invoice", "Send message".'))
    if any(re.search(p, low) for p in EMPTY_ERRORS):
        out.append(("high", "empty-error", "Says nothing the person can act on. Write: what failed, why if it helps, "
                    "what happened to their data or money, what to do now."))
    if is_error and any(re.search(p, low) for p in BLAME):
        out.append(("medium", "blame", "Blames the person. Describe the problem and the fix instead."))
    if any(re.search(p, t) for p in TECH):
        out.append(("medium", "technical", "Technical wording shown to a user. Keep codes in small print for support."))
    if "!" in t and is_error:
        out.append(("medium", "exclamation-in-error", "Exclamation mark in an error. Nobody enjoys being shouted at in a bad moment."))
    elif t.count("!") > 1:
        out.append(("low", "exclamation", "Several exclamation marks."))
    if any(re.search(p, low) for p in SHAME):
        out.append(("high", "shaming-decline", "A decline option that shames the person. Use a neutral \"No thanks\"."))
    if re.search(r"\w\(s\)|\w\(es\)", t):
        out.append(("medium", "plural-hack", '"(s)" cannot be translated. Use the plural forms of your i18n library.'))
    if re.search(r"\b1 \w+s\b", t) and not re.search(r"\b1 (minus|plus|times|vs|versus)\b", low):
        out.append(("medium", "plural-wrong", 'Looks like "1 files". Use plural forms.'))
    if COUNT_PH.search(t) and not re.search(r"plural|one\s*\{|other\s*\{|=0|=1", t):
        out.append(("medium", "plural-missing", "A count placeholder without plural forms. English needs two forms, "
                    "Polish three or four, Slovenian four. Use ICU plural syntax or your library's plural keys."))
    if text != t and (text.startswith(" ") or text.endswith(" ")):
        out.append(("medium", "concatenation", "Leading or trailing space: the string is probably glued to another. "
                    "Word order differs between languages. Use one full sentence with placeholders."))
    if re.fullmatch(r"(and|or|of|to|from|by|in|on|at|the|a|an|for|with|has|have|was|were)\b.*", low) and len(t.split()) <= 3 \
            and not is_button:
        out.append(("low", "fragment", "Looks like a sentence fragment. Fragments cannot be translated reliably."))
    letters = [c for c in t if c.isalpha()]
    if len(letters) >= 6 and all(c.isupper() for c in letters) and not re.fullmatch(PLACEHOLDER, t):
        out.append(("low", "all-caps", "All capitals are harder to read and are read letter by letter by some screen "
                    "readers. Use sentence case and style capitals in CSS if you must."))
    n = len(t)
    if is_button and n:
        projected = round(n * growth(n))
        if n > max_button:
            out.append(("low", "long-button", f"{n} characters. Long for a button on a phone."))
        elif projected > max_button:
            out.append(("low", "growth", f"{n} characters in English, about {projected} after translation "
                        f"(average growth for short strings). Check the button at that width."))
    return out


def main():
    ap = argparse.ArgumentParser(description="Lint interface strings (JSON, CSV or one per line) for vague buttons, "
                                             "empty errors, plural and concatenation problems, and translation growth.",
                                 epilog="It cannot judge meaning or tone in context. Read the screens as well.")
    ap.add_argument("file", help="JSON i18n file, CSV with key,text columns, or text file with one string per line")
    ap.add_argument("--max-button", type=int, default=28, help="character budget for a button label (default 28)")
    ap.add_argument("--json", action="store_true", help="print findings as JSON")
    args = ap.parse_args()
    try:
        strings = load(args.file)
    except (OSError, json.JSONDecodeError, UnicodeDecodeError) as e:
        print(f"Could not read {args.file}: {e}", file=sys.stderr)
        return 2
    findings = []
    seen = {}
    for key, text in strings:
        for sev, rule, msg in lint(key, text, args.max_button):
            findings.append({"key": key, "text": text, "severity": sev, "rule": rule, "message": msg})
        norm = re.sub(r"\s+", " ", text.strip().lower())
        if norm:
            seen.setdefault(norm, []).append(key)
    order = {"high": 0, "medium": 1, "low": 2}
    findings.sort(key=lambda f: (order[f["severity"]], f["rule"], f["key"]))
    if args.json:
        print(json.dumps({"file": args.file, "strings": len(strings), "findings": findings}, indent=2, ensure_ascii=False))
        return 0
    print(f"Copy lint: {args.file} ({len(strings)} strings, {len(findings)} findings)\n")
    for f in findings:
        print(f"[{f['severity'].upper()}] {f['rule']}  {f['key']}")
        print(f"  \"{f['text']}\"")
        print(f"  {f['message']}\n")
    if not findings:
        print("No mechanical faults found. Now read each screen as a stranger would.\n")
    print("Not checked: whether a text is true, clear in its place on the screen, consistent with the glossary, "
          "or right in tone. Patterns are English: other languages get the plural, concatenation, caps and length checks only.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
