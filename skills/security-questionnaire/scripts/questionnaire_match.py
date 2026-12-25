#!/usr/bin/env python3
"""Matches the questions of a security questionnaire with the company's answer bank.

    python3 scripts/questionnaire_match.py questions.csv --bank answer-bank.json --out startup/security/acme
    python3 scripts/questionnaire_match.py --check-bank --bank answer-bank.json

Writes two files into the --out folder:
    answers.csv    the customer's columns plus Answer and Comment. A cell stays empty when the answer is not safe to send
    review.csv     internal: the matched entry, the score, the evidence and every reason to look again

It never writes a "yes" that has no evidence, no date or no owner. It never invents an answer. A match is
a guess about words: a person reads every line before the file goes out, because a customer relies on it.

The questions come as CSV (save the spreadsheet as CSV first, one file per sheet). The bank is JSON or CSV
with the fields: id, domain, questions, keywords, status, answer, evidence, owner, reviewed_on, due, share, favourable.
status: yes, partial, no, planned, not_applicable, unknown.  share: public, nda, internal.
status answers the questions listed in the same entry, so all of them must point the same way.
favourable is "no" where "no" is the good answer ("Is our data used for training?"). The good answer always needs evidence.
Nothing leaves the computer. Python 3.9+, standard library only.
"""
import argparse
import csv
import datetime
import io
import json
import math
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

STATUSES = {"yes", "partial", "no", "planned", "not_applicable", "unknown"}
LABEL = {"yes": "Yes", "partial": "Partly", "no": "No", "planned": "Not yet", "not_applicable": "Not applicable"}
FIELDS = ["id", "domain", "questions", "keywords", "status", "answer", "evidence", "owner", "reviewed_on", "due", "share", "favourable"]
QUESTION_NAMES = ("question", "questions", "requirement", "control question", "pytanie", "wymaganie", "wymog", "frage", "anforderung", "exigence", "vraag", "kysimus", "control", "description", "opis")
STOP = set("""a an the and or of to in on for with by is are be do does did you your yours have has had your company organisation organization any all that this it its as at from
which what how when who if please describe provide explain state whether there their they we our us can will would should must been being such other etc not
czy jest sa i w z na do oraz lub dla przez od firma firmy panstwa panstwo posiada posiadaja prosze opisac jaki jakie jak ktore ktory sie nie to
der die das und oder ist sind ein eine einen einer sie ihr ihre ihres im in mit von zu auf fur wird werden haben hat bitte beschreiben wie welche unternehmen
le la les des du de et ou est sont un une vous votre vos avez dans pour par sur avec quel quelle quels quelles comment veuillez decrire entreprise""".split())
STRICT = re.compile(r"\b(all|always|every|any|never|24/7|24x7|at least|annual(?:ly)?|yearly|quarterly|monthly|continuous(?:ly)?|real[- ]?time|within \d+|independent|certified|formal(?:ly)?|"
                    r"wszyst\w+|kazd\w+|zawsze|nigdy|co najmniej|corocz\w+|w ciagu \d+|niezalezn\w+|certyfik\w+|alle\w*|jede\w*|immer|mindestens|jahrlich\w*|innerhalb|unabhangig\w*|zertifizier\w*|"
                    r"tou[st]e?s?|chaque|toujours|jamais|au moins|annuel\w*|independant\w*|certifie\w*)\b")
NEGATIVE = re.compile(r"\b(without|lack|lacking|absence|fail(?:ed|s|ure)?|not|no|ever (?:had|been|suffered|experienced)|in the (?:last|past) \d+|bez|brak\w*|nie|w ciagu ostatnich|ohne|kein\w*|nicht|sans|aucun\w*)\b")


OPEN = re.compile(r"\s*(?:please\s+)?(?:how|what|where|which|when|who|within|list|describe|provide|explain|state|jak\w*|gdzie|kiedy|kto|co|w jaki\w*|prosze|wie|wo|was|wann|wer|welche\w*|innerhalb|ou|quel\w*|comment|combien|quand|qui|veuillez)\b")


class Problem(Exception):
    pass


def fold(text):
    text = str(text).lower().replace("\u0142", "l").replace("\u00df", "ss").replace("\u2019", "'")
    return "".join(c for c in unicodedata.normalize("NFKD", text) if not unicodedata.combining(c))


def stem(word):
    if len(word) <= 4 or word.isdigit():
        return word
    for ending in ("ations", "ation", "ingen", "ungen", "ments", "ment", "ung", "ing", "ies", "ied", "ed", "es", "s", "en", "er", "e", "y"):
        if word.endswith(ending) and len(word) - len(ending) >= 4:
            word = word[:-len(ending)]
            break
    return word[:7]


def tokens(text):
    return [stem(w) for w in re.findall(r"[a-z0-9]+", fold(text)) if w not in STOP and len(w) > 1]


def table(path):
    """Rows of a CSV with an unknown separator and encoding."""
    path = Path(path)
    if path.suffix.lower() in (".xlsx", ".xls", ".ods"):
        raise Problem(f"{path.name} is a spreadsheet file. Save each sheet as CSV (UTF-8) and pass that file.")
    if not path.is_file():
        raise Problem(f"no such file: {path}")
    raw = path.read_bytes()
    for encoding in ("utf-8-sig", "utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8", "cp1250"):
        try:
            text = raw.decode(encoding)
            break
        except UnicodeError:
            continue
    else:
        text = raw.decode("utf-8", "replace")
    if not text.strip():
        raise Problem(f"{path.name} is empty")
    best = max(",;\t|", key=lambda mark: sum(len(row) - 1 for row in list(csv.reader(io.StringIO(text), delimiter=mark))[:20]))
    rows = [[cell.strip() for cell in row] for row in csv.reader(io.StringIO(text), delimiter=best)]
    return [row for row in rows if any(row)], best


def split(value):
    if isinstance(value, list):
        return [str(v).strip() for v in value if str(v).strip()]
    return [part.strip() for part in re.split(r"[|\n]", str(value or "")) if part.strip()]


def load_bank(path):
    path = Path(path)
    if not path.is_file():
        raise Problem(f"no such file: {path}")
    if path.suffix.lower() == ".json":
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except ValueError as error:
            raise Problem(f"{path.name} is not valid JSON: {error}")
        entries = data.get("entries") if isinstance(data, dict) else data
        if not isinstance(entries, list) or not all(isinstance(e, dict) for e in entries):
            raise Problem(f"{path.name} needs a list called 'entries'")
    else:
        rows, _ = table(path)
        head = [fold(c).replace(" ", "_") for c in rows[0]]
        missing = {"id", "questions", "status", "answer"} - set(head)
        if missing:
            raise Problem(f"{path.name} has no column {', '.join(sorted(missing))}")
        entries = [dict(zip(head, row + [""] * (len(head) - len(row)))) for row in rows[1:]]
    bank, seen = [], set()
    for number, entry in enumerate(entries, 1):
        clean = {key: entry.get(key) or "" for key in FIELDS}
        clean["id"] = str(clean["id"]).strip()
        if not clean["id"]:
            raise Problem(f"entry {number} of the bank has no id")
        if clean["id"] in seen:
            raise Problem(f"the id {clean['id']} occurs twice in the bank")
        seen.add(clean["id"])
        clean["questions"], clean["keywords"] = split(clean["questions"]), split(clean["keywords"])
        if not clean["questions"]:
            raise Problem(f"entry {clean['id']} has no question to match")
        clean["evidence"] = "; ".join(split(clean["evidence"]))
        clean["status"] = fold(clean["status"] or "unknown").strip().replace(" ", "_")
        if clean["status"] not in STATUSES:
            raise Problem(f"entry {clean['id']}: status '{clean['status']}' is not one of {', '.join(sorted(STATUSES))}")
        for key in ("answer", "owner", "reviewed_on", "due"):
            clean[key] = str(clean[key]).strip()
        clean["share"] = fold(clean["share"] or "internal").strip()
        if clean["share"] not in ("public", "nda", "internal"):
            raise Problem(f"entry {clean['id']}: share '{clean['share']}' is not public, nda or internal")
        clean["favourable"] = fold(clean["favourable"] or "yes").strip()
        if clean["favourable"] not in ("yes", "no"):
            raise Problem(f"entry {clean['id']}: favourable must be yes or no")
        bank.append(clean)
    if not bank:
        raise Problem("the bank is empty")
    return bank


def day(text):
    try:
        return datetime.date.fromisoformat(text)
    except ValueError:
        return None


def entry_problems(entry, today, max_age):
    """(blocking, notes): what stops the answer from being sent, and what a person should look at."""
    block, notes, status = [], [], entry["status"]
    if status == "unknown":
        return ["no answer in the bank yet"], notes
    if not entry["answer"]:
        block.append("the bank has no wording")
    if "[" in entry["answer"]:
        block.append("the wording still has a [gap]")
    if entry["answer"][:1] in "=+-@" and entry["answer"]:
        block.append("the wording starts with a sign a spreadsheet reads as a formula")
    if status in (entry["favourable"], "partial") and not entry["evidence"]:
        block.append(f"'{status}' without evidence")
    if not entry["owner"]:
        block.append("no owner")
    checked = day(entry["reviewed_on"])
    if not checked:
        block.append("no valid review date (YYYY-MM-DD)")
    elif checked > today:
        block.append("the review date is in the future")
    elif (today - checked).days > max_age:
        block.append(f"stale: last checked {entry['reviewed_on']}, more than {max_age} days ago")
    if status == "planned":
        due = day(entry["due"])
        if not due:
            block.append("'planned' without a due date")
        elif due < today:
            block.append(f"the planned date {entry['due']} has passed")
    if (status == "partial" or status == "no" != entry["favourable"]) and not entry["due"]:
        notes.append("no date for closing this gap: is the risk accepted?")
    if entry["share"] == "nda":
        notes.append("send only under a confidentiality agreement")
    if entry["share"] == "internal":
        notes.append("marked internal: decide whether the customer may see this wording")
    return block, notes


class Matcher:
    def __init__(self, bank):
        self.bank = bank
        self.variants = [(entry, text, Counter(tokens(text))) for entry in bank for text in entry["questions"]]
        self.keys = {entry["id"]: [tokens(k) for k in entry["keywords"]] for entry in bank}
        frequency = Counter()
        for entry in bank:
            words = set(tokens(" ".join(entry["questions"] + entry["keywords"])))
            frequency.update(words)
        size = len(bank)
        self.weight = lambda word: math.log(1 + size / (0.5 + frequency.get(word, 0)))

    def score(self, question):
        words = Counter(tokens(question))
        if not words:
            return []
        flat = tokens(question)
        # A word the bank does not know counts for little against a match: customers phrase things in many ways.
        known = {w for _, _, v in self.variants for w in v} | {w for keys in self.keys.values() for k in keys for w in k}
        total = sum(self.weight(w) * (1 if w in known else 0.35) for w in words)
        best, closest = {}, {}
        for entry, text, variant in self.variants:
            shared = sum(self.weight(w) for w in words if w in variant)
            own = sum(self.weight(w) for w in variant)
            value = 2 * shared / (total + own) if total + own else 0
            if value >= best.get(entry["id"], 0):
                best[entry["id"]], closest[entry["id"]] = value, text
        for entry in self.bank:
            hits = [k for k in self.keys[entry["id"]] if k and all(w in flat for w in k)]
            if hits:
                strength = sum(self.weight(w) for w in {w for k in hits for w in k}) / total
                best[entry["id"]] = max(best[entry["id"]], min(0.95, best[entry["id"]] + 0.5 * min(1, strength) + 0.1))
        order = sorted(self.bank, key=lambda e: -best[e["id"]])
        return [(entry, round(best[entry["id"]], 2), closest[entry["id"]]) for entry in order[:3]]


def find_question_column(rows, wanted):
    """(header row, column). Questionnaires often start with a title and instructions."""
    if wanted:
        for index, row in enumerate(rows[:30]):
            for column, cell in enumerate(row):
                if fold(cell) == fold(wanted):
                    return index, column
        if wanted.isdigit() and 1 <= int(wanted) <= max(map(len, rows)):
            return 0, int(wanted) - 1
        raise Problem(f"no column '{wanted}' in the first 30 rows")
    for name in QUESTION_NAMES:
        for index, row in enumerate(rows[:30]):
            for column, cell in enumerate(row):
                if fold(cell).strip(" :*") == name or (len(cell) < 40 and fold(cell).startswith(name) and len(row) > 1):
                    return index, column
    raise Problem("cannot tell which column holds the questions. Name it: --question-column \"Question\" (or its number)")


def write(path, rows, mark):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        csv.writer(handle, delimiter=mark).writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("questions", nargs="?", help="the customer's questionnaire as CSV")
    parser.add_argument("--bank", required=True, help="answer bank, .json or .csv")
    parser.add_argument("--out", help="folder for answers.csv and review.csv")
    parser.add_argument("--question-column", help="name or number of the column with the questions")
    parser.add_argument("--max-age", type=int, default=180, help="days after which an answer is stale (default 180, a rule of thumb)")
    parser.add_argument("--sure", type=float, default=0.55, help="score from which a match counts as sure (default 0.55)")
    parser.add_argument("--maybe", type=float, default=0.3, help="score below which a question counts as unanswered (default 0.3)")
    parser.add_argument("--today", help="date to count from, YYYY-MM-DD (default: today)")
    parser.add_argument("--check-bank", action="store_true", help="only check the bank itself")
    parser.add_argument("--force", action="store_true", help="overwrite earlier output")
    args = parser.parse_args()
    try:
        today = day(args.today) if args.today else datetime.date.today()
        if not today:
            raise Problem("--today must look like 2026-12-25")
        if args.max_age < 1 or not 0 < args.maybe <= args.sure <= 1:
            raise Problem("--max-age must be at least 1, and 0 < --maybe <= --sure <= 1")
        bank = load_bank(args.bank)
        if args.check_bank:
            bad = 0
            for entry in bank:
                block, notes = entry_problems(entry, today, args.max_age)
                bad += bool(block)
                if block or notes:
                    print(f"{'HOLD' if block else 'look'} {entry['id']}: {'; '.join(block + notes)}")
            print(f"{len(bank)} entries, {len(bank) - bad} ready to use, {bad} held back")
            sys.exit(1 if bad else 0)
        if not args.questions or not args.out:
            raise Problem("give the questionnaire and --out, or use --check-bank")
        rows, mark = table(args.questions)
        header, column = find_question_column(rows, args.question_column)
        out = Path(args.out)
        targets = [out / "answers.csv", out / "review.csv"]
        for target in targets:
            if target.resolve() in (Path(args.questions).resolve(), Path(args.bank).resolve()):
                raise Problem(f"{target} would overwrite an input file")
            if target.exists() and not args.force:
                raise Problem(f"{target} exists, perhaps with edits made by hand. Use another folder or --force")
        matcher, width = Matcher(bank), max(map(len, rows))
        answers = [row + [""] * (width - len(row)) for row in rows[:header]]
        answers.append(rows[header] + [""] * (width - len(rows[header])) + ["Answer (supplier)", "Comment (supplier)"])
        review = [["Row", "Question", "Result", "Bank id", "Match", "Second guess", "Status", "Proposed answer", "Evidence", "Owner", "Last checked", "Look again because"]]
        count = Counter()
        for number, row in enumerate(rows[header + 1:], header + 2):
            row = row + [""] * (width - len(row))
            question = row[column]
            alone = not any(cell for index, cell in enumerate(row) if index != column)
            if "?" not in question and (len(tokens(question)) < 2 or (alone and len(tokens(question)) < 5)):
                answers.append(row + ["", ""])      # a heading or an empty line
                continue
            ranked = matcher.score(question)
            entry, value, known = ranked[0] if ranked else (None, 0, "")
            folded = fold(question)
            if not entry or value < args.maybe:
                count["unanswered"] += 1
                answers.append(row + ["", ""])
                guess = f"{entry['id']} ({value})" if entry and value > 0.15 else ""
                review.append([number, question, "UNANSWERED", "", "", guess, "", "", "", "", "", "not in the bank: write an answer and add it"])
                continue
            block, notes = entry_problems(entry, today, args.max_age)
            if value < args.sure:
                block.append("weak match: is this the same question?")
            second = ranked[1] if len(ranked) > 1 else None
            if second and value - second[1] < 0.08:
                block.append(f"{second[0]['id']} fits almost as well")
            strict = sorted({m.group(1) for m in STRICT.finditer(folded)} - {m.group(1) for m in STRICT.finditer(fold(entry["answer"] + " " + known))})
            if strict:
                warning = f"strict wording in the question ({', '.join(strict)}): does the answer cover it fully?"
                (block if entry["status"] == "yes" else notes).append(warning)
            if NEGATIVE.search(folded):
                notes.append("the question is negative or asks about the past: check that yes and no are the right way round")
                if entry["status"] in ("yes", "no") and not NEGATIVE.search(fold(known)):
                    block.append("yes or no may be reversed")
            if question.count("?") > 1 or re.search(r"\b(and/or|and|oraz|und|et)\b", folded):
                notes.append("more than one thing is asked: answer each part")
            result = "HOLD" if block else "READY"
            count[result] += 1
            label = "" if OPEN.match(folded) and entry["status"] in ("yes", "no") else LABEL.get(entry["status"], "")
            comment = entry["answer"] + (f" Planned for {entry['due']}." if entry["status"] == "planned" and entry["due"] and entry["due"] not in entry["answer"] else "")
            answers.append(row + ([label, comment] if result == "READY" else ["", ""]))
            review.append([number, question, result, entry["id"], value, f"{second[0]['id']} ({second[1]})" if second else "", entry["status"], entry["answer"], entry["evidence"], entry["owner"], entry["reviewed_on"], "; ".join(block + notes)])
        asked = sum(count.values())
        if not asked:
            raise Problem("no questions found in that column. Name another one with --question-column")
        write(targets[0], answers, mark)
        write(targets[1], review, mark)
        print(f"{asked} questions: {count['READY']} filled in, {count['HOLD']} held back, {count['unanswered']} not in the bank")
        print(f"for the customer, after a person has read every line: {targets[0]}")
        print(f"internal, do not send: {targets[1]}")
        if count["HOLD"] or count["unanswered"]:
            print("Not ready to send. Empty answers are listed in review.csv with the reason.")
    except (Problem, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
