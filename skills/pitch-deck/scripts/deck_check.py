#!/usr/bin/env python3
"""Lint a pitch deck outline written in markdown.

It checks form, not truth: slide count, headings that are labels instead of
conclusions, too many words on a slide, numbers without a date, empty
phrases, a missing ask, leftover placeholders. It cannot tell whether a
number is real. Standard library only; reads one local file, sends nothing.

Expected format (see assets/deck-outline-template.md):

    ## Slide 1: Heading written as a full sentence
    On the slide:
    - short line
    Speaker notes:
    What you say or what the reader needs to know.
    Evidence: where each number comes from

Usage:
  deck_check.py startup/funding/pitch/deck-outline.md
  deck_check.py deck-outline.md --stage        stricter word limit for a deck shown on stage
  deck_check.py deck-outline.md --max-words 50
Exit code: 0 no failures, 1 at least one failure, 2 cannot read the file.
"""
import argparse
import re
import sys

LABELS = {"title", "problem", "solution", "product", "progress", "traction", "market", "model",
          "business model", "competition", "team", "ask", "funding", "why now", "vision",
          "the problem", "the solution", "the team", "the ask", "the market", "our team",
          "our solution", "demo", "roadmap", "financials", "summary", "thank you", "contact"}
EMPTY = ["innovative", "revolutionary", "disruptive", "disrupt", "world-class", "cutting-edge",
         "game-changing", "game changer", "synergy", "next-generation", "best-in-class",
         "state-of-the-art", "ai-powered", "unique solution", "leading provider", "paradigm",
         "holistic", "end-to-end solution", "one-stop", "empower", "unlock", "ecosystem"]
MONTHS = ("january february march april may june july august september october november december "
          "jan feb mar apr jun jul aug sep sept oct nov dec q1 q2 q3 q4 "
          "styczeń stycznia luty lutego marzec marca kwiecień kwietnia maj maja czerwiec czerwca lipiec lipca sierpień sierpnia wrzesień września październik października listopad listopada grudzień grudnia "
          "januar februar märz mai juni juli oktober dezember "
          "janvier février mars avril juin juillet août septembre octobre novembre décembre").split()
NUMBER = re.compile(r"(?:[€$£]\s?\d|\d[\d.,\s]*\s?(?:%|eur|usd|gbp|pln|zł|k\b|m\b|tys|mln|customers|clients|users|klient))", re.I)
MONEY = re.compile(r"(?:[€$£]\s?\d|\d[\d.,\s]*\s?(?:eur|usd|gbp|pln|zł|k\b|m\b|tys|mln|million|thousand))", re.I)
DURATION = re.compile(r"\d+\s*(?:months?|years?|miesi|lat|monate|jahre|mois|ans)\b", re.I)


def parse(text):
    slides, cur, part = [], None, None
    for line in text.splitlines():
        m = re.match(r"^##\s+Slide\s+(\d+)\s*[:.]\s*(.*)$", line.strip(), re.I)
        if m:
            cur = {"n": int(m.group(1)), "heading": m.group(2).strip(), "slide": [], "notes": [], "evidence": []}
            slides.append(cur)
            part = None
            continue
        if cur is None:
            continue
        low = line.strip().lower()
        if low.startswith("on the slide"):
            part = "slide"
            rest = line.split(":", 1)[1].strip() if ":" in line else ""
            if rest:
                cur["slide"].append(rest)
        elif low.startswith("speaker notes"):
            part = "notes"
            rest = line.split(":", 1)[1].strip() if ":" in line else ""
            if rest:
                cur["notes"].append(rest)
        elif low.startswith("evidence"):
            part = "evidence"
            rest = line.split(":", 1)[1].strip() if ":" in line else ""
            if rest:
                cur["evidence"].append(rest)
        elif line.startswith("# ") or line.startswith("## "):
            cur, part = None, None
        elif part and line.strip():
            cur[part].append(line.strip())
    return slides


def words(lines):
    return len(re.findall(r"[^\W_]+(?:[-'][^\W_]+)*", " ".join(lines), re.U))


def has_date(text):
    low = text.lower()
    return bool(re.search(r"\b20\d\d\b", low)) or any(re.search(r"\b" + re.escape(m) + r"\b", low) for m in MONTHS)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("outline", help="markdown deck outline")
    ap.add_argument("--stage", action="store_true", help="deck shown on stage: at most 20 words on a slide")
    ap.add_argument("--max-words", type=int, help="words allowed on a slide, heading not counted (default 40, or 20 with --stage)")
    a = ap.parse_args(argv)
    limit = a.max_words or (20 if a.stage else 40)
    try:
        with open(a.outline, encoding="utf-8") as fh:
            text = fh.read()
    except OSError as err:
        print(f"Cannot read {a.outline}: {err}", file=sys.stderr)
        return 2
    slides = parse(text)
    fails, warns = [], []
    if not slides:
        print("FAIL: no slides found. Each slide must start with '## Slide N: heading'.")
        return 1
    if len(slides) > 14:
        fails.append(f"deck: {len(slides)} slides. Ten is the target; move the rest to an appendix.")
    elif len(slides) > 12 or len(slides) < 8:
        warns.append(f"deck: {len(slides)} slides. Ten is the target (8 to 12 is workable).")
    for s in slides:
        tag = f"slide {s['n']}"
        h = s["heading"]
        hw = words([h])
        on = " ".join(s["slide"])
        both = h + " " + on
        if not h or h.lower().strip(" .:") in LABELS or hw <= 2:
            fails.append(f"{tag}: heading '{h}' is a label. Write the conclusion as a sentence.")
        elif hw > 16:
            warns.append(f"{tag}: heading has {hw} words. Aim for one line.")
        n = words(s["slide"])
        if n > limit:
            warns.append(f"{tag}: {n} words on the slide (limit {limit}). One idea per slide; move detail to the notes.")
        if not s["slide"]:
            warns.append(f"{tag}: nothing under 'On the slide'.")
        if not s["notes"]:
            warns.append(f"{tag}: no speaker notes.")
        if NUMBER.search(both) and not has_date(both):
            warns.append(f"{tag}: a number without a date. Add the month and year it was measured.")
        if NUMBER.search(both) and not s["evidence"]:
            warns.append(f"{tag}: numbers but no 'Evidence:' line saying where they come from.")
        low = both.lower()
        for w in EMPTY:
            if w in low:
                warns.append(f"{tag}: '{w}' carries no information. Say what it does instead.")
        if re.search(r"no (?:real |direct )?competit", low) or "brak konkurencji" in low:
            fails.append(f"{tag}: 'no competition'. Name what customers use today, including a spreadsheet or doing nothing.")
        if re.search(r"\b\d+(?:[.,]\d+)?\s?% of (?:the |a )?(?:[\w$€£.,]+ ){0,4}market", low):
            warns.append(f"{tag}: a per cent of a large market. Count customers you can name times price.")
        if re.search(r"\[[^\]]*\]|\bTODO\b|\bTBD\b|\.\.\.|…", h + " " + on + " " + " ".join(s["notes"])):
            warns.append(f"{tag}: a placeholder is left in the text.")
    first, last = slides[0], slides[-1]
    if words([first["heading"]]) < 5:
        warns.append("slide 1: the title should say what the company does and for whom, in one sentence.")
    ask = last["heading"] + " " + " ".join(last["slide"])
    if not MONEY.search(ask):
        fails.append(f"slide {last['n']}: the last slide should be the ask with an amount.")
    if not DURATION.search(ask):
        warns.append(f"slide {last['n']}: the ask has no period (for example 12 months).")

    print(f"Deck outline check: {len(slides)} slides, word limit {limit} per slide")
    print()
    print("Headings read in order (they should tell the story alone):")
    for s in slides:
        print(f"  {s['n']:>2}. {s['heading']}")
    print()
    for f in fails:
        print("FAIL  " + f)
    for w in warns:
        print("WARN  " + w)
    if not fails and not warns:
        print("No form problems found.")
    print()
    print("This checks form only. Whether each number is true and each claim is supported is for you and the founder to confirm.")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
