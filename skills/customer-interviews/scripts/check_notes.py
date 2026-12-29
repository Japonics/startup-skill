#!/usr/bin/env python3
"""Checks a folder of interview notes for personal data and missing consent lines.

    check_notes.py startup/interviews/notes
    check_notes.py startup/interviews/notes --today 2027-03-01
    check_notes.py startup/interviews --ext .md .txt --quiet

Interview notes with a name, an email address or a phone number in them are personal data
under the GDPR. The simplest way to stay safe is to keep contact details in one private
list and write the notes under a code (P01, P02). This script reads the notes and reports:

  - email addresses, phone numbers and links to personal profiles left in a note,
  - notes without the header lines of the note template (code, date, privacy notice given,
    consent to notes, consent to record, delete by),
  - a recording mentioned where consent to record is not a clear yes,
  - a "Delete by" date that has passed,
  - words that hint at special categories of data (health, religion, trade union, politics,
    sexual orientation). These are hints for a human to check. No list of words can find
    everything.

It reads notes in English, Polish, German, French, Dutch and Estonian. In another language,
or with other labels, it reports the header lines as missing: use the labels from LABELS below.

It only reads. It changes and deletes nothing, sends nothing anywhere, and prints the place
of each finding without repeating the personal data itself.

Standard library only. Exit code 0 when nothing was found, 1 when there are findings,
2 on a usage error.
"""
import argparse
import datetime
import pathlib
import re
import sys

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE = re.compile(r"(?<![\w/.-])(?:\+|00)?\d[\d\s().-]{7,16}\d(?![\w/-])")
PROFILE = re.compile(r"https?://(?:[a-z]+\.)?(?:linkedin\.com/in/|facebook\.com/|instagram\.com/|x\.com/|twitter\.com/)\S+", re.I)
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
# Header labels: English, Polish, German, French, Dutch, Estonian. The first of each is the template's.
LABELS = {
    "code": ["code", "kod", "kürzel", "kood"],
    "date": ["date", "data", "datum", "kuupäev"],
    "privacy notice given": [
        "privacy notice given", "informacja o prywatności przekazana", "klauzula informacyjna przekazana",
        "datenschutzhinweis gegeben", "datenschutzhinweise gegeben", "information sur les données remise",
        "notice de confidentialité remise", "privacyverklaring gegeven", "privaatsusteade antud"],
    "consent to notes": [
        "consent to notes", "zgoda na notatki", "zgoda na notowanie", "einwilligung in notizen",
        "zustimmung zu notizen", "accord pour les notes", "consentement aux notes",
        "toestemming voor notities", "toestemming voor aantekeningen", "nõusolek märkmeteks"],
    "consent to record": [
        "consent to record", "zgoda na nagranie", "zgoda na nagrywanie", "einwilligung in aufnahme",
        "einwilligung in die aufnahme", "zustimmung zur aufnahme", "accord pour l'enregistrement",
        "consentement à l'enregistrement", "toestemming voor opname", "nõusolek salvestamiseks"],
    "delete by": [
        "delete by", "usunąć do", "usuń do", "löschen bis", "supprimer avant le", "à supprimer avant le",
        "verwijderen vóór", "verwijderen voor", "kustutada hiljemalt"],
}
HEADER = {name: re.compile(r"^\W*(?:" + "|".join(re.escape(label) for label in labels) + r")\W*?:\W*(\w.*)$", re.I | re.M)
          for name, labels in LABELS.items()}
YES = re.compile(r"(?:yes|tak|ja|jah|oui)\b(?!\s*/)", re.I)  # "yes / no" is the unfilled template, not an answer
RECORDING = re.compile(r"\b(recording|recorded|transcript|nagranie|nagrałe[mś]|transkrypcj\w*|aufnahme|aufgezeichnet|"
                       r"enregistrement|enregistré|opname|opgenomen|nagrani[aeu]\w*|nagrywa\w*|salvestis\w*|salvestat\w*|lindistus\w*)\b", re.I)
SPECIAL = re.compile(
    r"\b(diagnos\w+|illness|disease|disabilit\w+|pregnan\w+|therapy|medication|depress\w+|religio\w+|trade union|"
    r"political party|sexual orientation|"
    r"chorob\w+|diagnoz\w+|niepełnosprawn\w+|ciąż\w+|wyznani\w+|związ\w+ zawodow\w+|"
    r"krankheit\w*|diagnose\w*|behinderung\w*|schwanger\w*|gewerkschaft\w*|"
    r"maladie\w*|handicap\w*|enceinte|syndicat\w*|"
    r"ziekte\w*|zwanger\w*|vakbond\w*|"
    r"haigus\w*|diagnoos\w*|puue|puude\w*|rase|raseda\w*|rasedus\w*|ravim\w*|usuli\w*|ametiühing\w*)\b", re.I)


def looks_like_date(text):
    return bool(re.fullmatch(r"[\d\s./-]+", text)) and bool(re.search(r"\d{1,4}[./-]\d{1,2}[./-]\d{1,4}", text))


def check(path, today):
    text = path.read_text(encoding="utf-8", errors="replace").replace("\u2019", "'")
    findings = []
    for number, line in enumerate(text.splitlines(), 1):
        if EMAIL.search(line):
            findings.append((number, "email address in the note: move it to the private contact list"))
        if PROFILE.search(line):
            findings.append((number, "link to a personal profile: move it to the private contact list"))
        for match in PHONE.finditer(line):
            digits = re.sub(r"\D", "", match.group())
            if len(digits) >= 9 and not looks_like_date(match.group().strip()):
                findings.append((number, "what looks like a phone number: move it to the private contact list"))
                break
        if SPECIAL.search(line):
            findings.append((number, "a word that may point to special-category data (GDPR Art. 9): "
                                     "check by hand, remove it unless it is needed and explicitly agreed"))
    values = {}
    for name, pattern in HEADER.items():
        match = pattern.search(text)
        if match:
            values[name] = match.group(1).strip()
        else:
            findings.append((0, f"header line missing: '{name.capitalize()}:'"))
    consent_notes = values.get("consent to notes", "")
    if "consent to notes" in values and not YES.match(consent_notes):
        findings.append((0, "consent to notes is not 'yes': do not keep this note in a form that identifies the person"))
    notice = values.get("privacy notice given", "")
    if "privacy notice given" in values and not YES.match(notice):
        findings.append((0, "privacy notice not given: send it now (GDPR Art. 13) or delete the note"))
    record = values.get("consent to record", "")
    body = "\n".join(line for line in text.splitlines()
                     if not any(pattern.search(line) for pattern in HEADER.values()))
    if RECORDING.search(body) and "consent to record" in values and not YES.match(record):
        findings.append((0, "a recording or transcript is mentioned but consent to record is not 'yes': "
                            "delete the recording, keep only your own notes"))
    if "delete by" in values:
        found = DATE.search(values["delete by"])
        if not found:
            findings.append((0, "'Delete by' has no date in the form YYYY-MM-DD"))
        else:
            try:
                due = datetime.date.fromisoformat(found.group())
                if due < today:
                    findings.append((0, f"'Delete by' date {due} has passed: delete or strip the note of everything that identifies the person"))
            except ValueError:
                findings.append((0, "'Delete by' is not a real date"))
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folder", help="folder with interview notes (searched with its subfolders)")
    parser.add_argument("--ext", nargs="+", default=[".md"], help="file extensions to read (default: .md)")
    parser.add_argument("--today", help="date to compare 'Delete by' against, YYYY-MM-DD (default: today)")
    parser.add_argument("--quiet", action="store_true", help="print only files with findings and the summary")
    args = parser.parse_args()
    root = pathlib.Path(args.folder)
    if not root.is_dir():
        print(f"{root} is not a folder.", file=sys.stderr)
        sys.exit(2)
    try:
        today = datetime.date.fromisoformat(args.today) if args.today else datetime.date.today()
    except ValueError:
        print("--today must look like 2027-03-01.", file=sys.stderr)
        sys.exit(2)
    files = sorted(p for p in root.rglob("*") if p.is_file() and p.suffix.lower() in args.ext
                   and p.name.lower() not in ("readme.md", "synthesis.md", "plan.md"))
    if not files:
        print(f"No notes with extension {' '.join(args.ext)} under {root}.")
        sys.exit(0)
    total = 0
    for path in files:
        findings = check(path, today)
        total += len(findings)
        if findings:
            print(f"\n{path}")
            for number, message in findings:
                print(f"  {'line ' + str(number) if number else 'header'}: {message}")
        elif not args.quiet:
            print(f"\n{path}\n  nothing found")
    print(f"\n{len(files)} note(s) read, {total} finding(s). Checked against {today}.")
    print("A clean result means the patterns found nothing. Names written in the text are not detected: read the notes once yourself.")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
