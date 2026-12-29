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
    Only when sent:
    - explanation left out on stage (optional)
    Speaker notes:
    What you say or what the reader needs to know.
    Evidence: where each number comes from

In Polish: "## Slajd 1:", "Na slajdzie:", "Tylko w wersji do wysłania:",
"Notatki:", "Źródła:". A table under "## Customers named in this deck"
("## Klienci wymienieni w decku") records who agreed to be named: a customer
without a name and a date there must not appear on a slide. Other forms of a
name go into the same cell after " / ".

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
          "our solution", "demo", "roadmap", "financials", "summary", "thank you", "contact",
          "tytuł", "rozwiązanie", "produkt", "postępy", "trakcja", "wyniki", "rynek", "model biznesowy", "konkurencja",
          "zespół", "runda", "finansowanie", "finanse", "dlaczego teraz", "wizja", "nasz zespół", "nasze rozwiązanie",
          "nasz produkt", "plan rozwoju", "podsumowanie", "dziękujemy", "dziękujemy za uwagę", "kontakt"}
EMPTY = ["innovative", "revolutionary", "disruptive", "disrupt", "world-class", "cutting-edge",
         "game-changing", "game changer", "synergy", "next-generation", "best-in-class",
         "state-of-the-art", "ai-powered", "unique solution", "leading provider", "paradigm",
         "holistic", "end-to-end solution", "one-stop", "empower", "unlock", "ecosystem",
         # Polish, as stems, because the ending changes with the case
         "innowacyjn", "rewolucyjn", "przełomow", "unikaln", "unikatow", "kompleksow", "holistyczn", "synergi", "wiodąc",
         "lider rynku", "liderem rynku", "światowej klasy", "najwyższej jakości", "najnowocześniejsz", "nowej generacji",
         "ekosystem", "oparte na ai", "oparta na ai", "oparty na ai"]
MONTHS = ("january february march april may june july august september october november december "
          "jan feb mar apr jun jul aug sep sept oct nov dec q1 q2 q3 q4 "
          "styczeń stycznia luty lutego marzec marca kwiecień kwietnia maj maja czerwiec czerwca lipiec lipca sierpień sierpnia wrzesień września październik października listopad listopada grudzień grudnia "
          "januar februar märz mai juni juli oktober dezember "
          "janvier février mars avril juin juillet août septembre octobre novembre décembre").split()
NUMBER = re.compile(r"(?:[€$£]\s?\d|\d[\d.,\s]*\s?(?:%|eur|usd|gbp|pln|zł|k\b|m\b|tys|mln|customers|clients|users|klient))", re.I)
MONEY = re.compile(r"(?:[€$£]\s?\d|\d[\d.,\s]*\s?(?:eur|usd|gbp|pln|zł|k\b|m\b|tys|mln|million|thousand))", re.I)
DURATION = re.compile(r"\d+\s*(?:months?|years?|miesi\w*|lat|monate|jahre|mois|ans)\b", re.I)


# Markers of an outline in English and in Polish.
SLIDE = re.compile(r"^##\s+(?:Slide|Slajd)\s+(\d+)\s*[:.]\s*(.*)$", re.I)
PARTS = [("slide", ("on the slide", "na slajdzie")), ("sent", ("only when sent", "tylko w wersji do wysłania")),
         ("notes", ("speaker notes", "notatki")), ("evidence", ("evidence", "źródła"))]
CUSTOMERS = ("customers named in this deck", "klienci wymienieni w decku")


def parse(text):
    slides, cur, part = [], None, None
    for line in text.splitlines():
        line = line.strip()
        m = SLIDE.match(line)
        if m:
            cur, part = {"n": int(m.group(1)), "heading": m.group(2).strip(), "slide": [], "sent": [], "notes": [], "evidence": []}, None
            slides.append(cur)
            continue
        if re.match(r"##?\s", line):
            cur, part = None, None
        if cur is None or not line or re.fullmatch(r"\|[\s:|-]+\|", line):
            continue
        name = next((key for key, starts in PARTS if ":" in line and line.lower().startswith(starts)), None)
        if name:
            part, line = name, line.split(":", 1)[1].strip()
        if part and line:
            cur[part].append(line)
    return slides


def customers(text):
    """Rows of the table of named customers: (name, who agreed, when)."""
    rows, inside = [], False
    for line in text.splitlines():
        if line.startswith("#"):
            inside = line.strip("# ").lower() in CUSTOMERS
        elif inside and line.strip().startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 4 and cells[0] and not cells[0].startswith("(") and set(cells[0]) - set("-: "):
                rows.append((cells[0], cells[2], cells[3]))
    return rows[1:] if rows else []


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
        n = words([x for x in s["slide"] if not x.startswith("|")])  # tables are judged by eye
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
        if re.search(r"no (?:real |direct )?competit", low) or re.search(r"(?:brak|nie mamy|nie ma)(?: \w+)? konkurencji", low):
            fails.append(f"{tag}: 'no competition'. Name what customers use today, including a spreadsheet or doing nothing.")
        if re.search(r"\b\d+(?:[.,]\d+)?\s?% of (?:the |a )?(?:[\w$€£.,]+ ){0,4}market|\b\d+(?:[.,]\d+)?\s?(?:%|procent) (?:[\w$€£.,]+ ){0,3}rynku", low):
            warns.append(f"{tag}: a per cent of a large market. Count customers you can name times price.")
        if re.search(r"\[[^\]\d][^\]]*\]|\[\]|\bTODO\b|\bTBD\b|\.\.\.|…", h + " " + on + " " + " ".join(s["notes"])):
            warns.append(f"{tag}: a placeholder is left in the text.")
    for name, who, when in customers(text):
        if who.strip("-") and re.search(r"\d{4}", when):
            continue
        for s in slides:
            text_of = " ".join([s["heading"], *s["slide"], *s["sent"], *s["notes"]]).lower()
            if any(form.strip().lower() in text_of for form in name.split(" / ") if form.strip()):
                fails.append(f"slide {s['n']}: '{name.split(' / ')[0]}' is named without a recorded permission. Use the other wording or get the permission first.")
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
