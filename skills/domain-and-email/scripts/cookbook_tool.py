#!/usr/bin/env python3
"""Runs the interactive tools of the Japonics Startup Cookbook from a terminal or an agent.

The same calculators, decision trees, scorecards, checklists and text builders as on
https://japonics.io/startups/cookbook, as plain JSON files in ../tools. Standard library only,
no network access, nothing is written unless you pass --out.

    cookbook_tool.py list [--type calculator]
    cookbook_tool.py show runway                      what it asks and its defaults
    cookbook_tool.py run runway cash=40000 burn=5000  calculator: inputs by id
    cookbook_tool.py run mvp answers=1,2              decision: number of the answer at each step
    cookbook_tool.py run pitch-deck answers=y,p,n,... scorecard: y yes, p partly, n no
    cookbook_tool.py run website done=1,2,5           checklist: numbers of the finished items
    cookbook_tool.py run headline who="..." ...       builder: fields by id

Options: --lang en|pl (default en), --json, --out FILE, --tools DIR.
"""
import argparse
import json
import math
import re
import sys
from pathlib import Path

COUNTRIES = {"pl": 1, "de": 2, "fr": 3, "nl": 4, "ee": 5, "uk": 6, "other": 7}
SYMBOLS = {"EUR": "€", "USD": "$", "GBP": "£", "PLN": "PLN "}
FUNCTIONS = {"min": min, "max": max, "floor": math.floor, "ceil": math.ceil, "pow": pow,
             "round": lambda value: math.floor(value + 0.5)}
LEVELS = [
    {"||": lambda a, b: float(bool(a) or bool(b))},
    {"&&": lambda a, b: float(bool(a) and bool(b))},
    {"==": lambda a, b: float(a == b), "!=": lambda a, b: float(a != b)},
    {"<=": lambda a, b: float(a <= b), ">=": lambda a, b: float(a >= b),
     "<": lambda a, b: float(a < b), ">": lambda a, b: float(a > b)},
    {"+": lambda a, b: a + b, "-": lambda a, b: a - b},
    {"*": lambda a, b: a * b, "/": lambda a, b: a / b if b else math.nan},
]
TOKEN = re.compile(r"\d+(?:\.\d+)?|[a-z][a-z0-9]*|&&|\|\||[<>=!]=|[-+*/()<>?:,]")


class Problem(Exception):
    """A mistake in the request: unknown tool, missing or wrong value."""


def evaluate(formula, scope):
    """The cookbook's formula language, without eval: numbers, ids, + - * / ( ), comparisons,
    && ||, a ? b : c and min max round floor ceil pow. True is 1, false is 0."""
    tokens = TOKEN.findall(formula)
    position = 0

    def take(token):
        nonlocal position
        if position < len(tokens) and tokens[position] == token:
            position += 1
            return True
        return False

    def primary():
        nonlocal position
        if take("-"):
            return -primary()
        if take("("):
            value = choice()
            take(")")
            return value
        token = tokens[position] if position < len(tokens) else ""
        position += 1
        if token[:1].isdigit():
            return float(token)
        if token == "true":
            return 1.0
        if take("("):
            values = [choice()]
            while take(","):
                values.append(choice())
            take(")")
            if token not in FUNCTIONS or any(math.isnan(value) for value in values):
                return math.nan
            return float(FUNCTIONS[token](*values))
        return float(scope.get(token, math.nan))

    def binary(level):
        nonlocal position
        if level == len(LEVELS):
            return primary()
        value = binary(level + 1)
        while position < len(tokens) and tokens[position] in LEVELS[level]:
            operation = LEVELS[level][tokens[position]]
            position += 1
            value = operation(value, binary(level + 1))
        return value

    def choice():
        condition = binary(0)
        if not take("?"):
            return condition
        yes = choice()
        take(":")
        no = choice()
        return yes if condition and not math.isnan(condition) else no

    return choice()


def tools_dir(explicit):
    if explicit:
        return Path(explicit)
    here = Path(__file__).resolve().parent
    for candidate in (here.parent / "tools", here / "tools"):
        if candidate.is_dir():
            return candidate
    raise Problem("No tools folder next to this script. Pass --tools DIR.")


def load(folder, tool_id):
    path = folder / f"{tool_id}.json"
    if not path.is_file() or tool_id == "catalog":
        known = ", ".join(sorted(p.stem for p in folder.glob("*.json") if p.stem != "catalog"))
        raise Problem(f"Unknown tool '{tool_id}'. Available: {known}")
    return json.loads(path.read_text(encoding="utf-8"))


def text(node, lang):
    if isinstance(node, dict):
        return node.get(lang) or node.get("en") or ""
    return node or ""


def number(value, digits=0):
    if value is None or math.isnan(value) or math.isinf(value):
        return "n/a"
    rounded = round(value, digits)
    return f"{rounded:,.{digits}f}"


def show_value(output, value, lang):
    kind = output.get("format", "number")
    digits = output.get("digits", 0)
    if kind == "money":
        currency = output.get("currency", "EUR")
        amount = number(value, digits)
        if lang == "pl":
            return f"{amount.replace(',', ' ')} {currency}"
        return f"{SYMBOLS.get(currency, currency + ' ')}{amount}"
    if kind == "percent":
        return f"{number(value, digits)}%"
    return " ".join(part for part in (number(value, digits), text(output.get("unit"), lang)) if part)


def freshness(tool, lang):
    article = tool.get("article") or {}
    lines = []
    if article.get("url"):
        lines.append(f"Source article: {text(article['title'], lang)} — {text(article['url'], lang)}")
    if tool.get("historical"):
        when = f" as of {article['checkedOn'][:7]}" if article.get("checkedOn") else ""
        lines.append(f"HISTORICAL RATES{when}, built into this tool to show the method. They are not current rates. "
                     "Open the official source, compare every rate and threshold, and correct the result before using it.")
    if article.get("review"):
        who = {"lawyer": "a lawyer", "tax": "a tax adviser", "psychologist": "a psychologist or doctor"}
        lines.append(f"Must be checked by {who.get(article['review'], article['review'])} before you act on it. "
                     "General information, not advice for your case.")
    return lines


def pairs(arguments):
    values = {}
    for argument in arguments:
        if "=" not in argument:
            raise Problem(f"Expected key=value, got '{argument}'.")
        key, value = argument.split("=", 1)
        values[key.strip()] = value
    return values


# ── show ──────────────────────────────────────────────────────────────────────

def show(tool, lang):
    lines = [f"# {text(tool['title'], lang)}", f"Tool `{tool['id']}`, type: {tool['type']}"]
    if tool.get("intro"):
        lines += ["", text(tool["intro"], lang)]
    lines.append("")
    kind = tool["type"]
    if kind == "calculator":
        lines += ["| Input id | Question | Default | Range / options |", "|---|---|---|---|"]
        for item in tool["inputs"]:
            if item.get("options"):
                limits = "; ".join(f"{option['value']:g} = {text(option['label'], lang)}" for option in item["options"])
            else:
                limits = f"{item.get('min', '')}–{item.get('max', '')} {text(item.get('unit'), lang)}".strip()
            label = text(item["label"], lang)
            if item.get("hint"):
                label += f" ({text(item['hint'], lang)})"
            lines.append(f"| `{item['id']}` | {label} | {item['value']:g} | {limits} |")
        lines += ["", "Outputs: " + ", ".join(text(output["label"], lang) for output in tool["outputs"])]
        lines.append(f"Run: `run {tool['id']} " + " ".join(f"{i['id']}=…" for i in tool["inputs"][:3]) + "`")
    elif kind == "decision":
        for question in tool["questions"]:
            lines.append(f"**{question['id']}** {text(question['text'], lang)}")
            if question.get("hint"):
                lines.append(f"  _{text(question['hint'], lang)}_")
            for index, answer in enumerate(question["answers"], 1):
                lines.append(f"  {index}. {text(answer['text'], lang)} → {answer['next']}")
        lines += ["", "Results: " + ", ".join(f"{r['id']} ({text(r['title'], lang)})" for r in tool["results"])]
        lines.append(f"Run: `run {tool['id']} answers=1,2,…` (one number per step; run with fewer to see the next question)")
    elif kind == "scorecard":
        for index, statement in enumerate(tool["statements"], 1):
            hint = f" _{text(statement['hint'], lang)}_" if statement.get("hint") else ""
            lines.append(f"{index}. {text(statement['text'], lang)}{hint}")
        lines += ["", f"Run: `run {tool['id']} answers=y,p,n,…` ({len(tool['statements'])} answers: y yes, p partly, n no)"]
    elif kind == "checklist":
        count = 0
        for group in tool["groups"]:
            lines.append(f"**{text(group['title'], lang)}**")
            for item in group["items"]:
                count += 1
                hint = f" _{text(item['hint'], lang)}_" if item.get("hint") else ""
                lines.append(f"{count}. {text(item['text'], lang)}{hint}")
        lines += ["", f"Run: `run {tool['id']} done=1,3,…` (numbers of the finished items)"]
    elif kind == "builder":
        lines += ["| Field id | What to write | Example |", "|---|---|---|"]
        for field in tool["fields"]:
            lines.append(f"| `{field['id']}` | {text(field['label'], lang)} | {text(field.get('placeholder'), lang)} |")
        lines += ["", "Template:", "", "```", text(tool["template"], lang), "```",
                  f"Run: `run {tool['id']} " + " ".join(f'{f["id"]}="…"' for f in tool["fields"][:2]) + " …`"]
    lines += [""] + freshness(tool, lang)
    return "\n".join(lines), None


# ── run ───────────────────────────────────────────────────────────────────────

def run_calculator(tool, values, lang):
    scope, used = {}, []
    known = {item["id"] for item in tool["inputs"]}
    unknown = set(values) - known
    if unknown:
        raise Problem(f"Unknown input(s): {', '.join(sorted(unknown))}. Inputs: {', '.join(sorted(known))}")
    for item in tool["inputs"]:
        raw = values.get(item["id"])
        if raw is None:
            value, origin = float(item["value"]), "default"
        else:
            origin = "given"
            if item["id"] == "country" and raw.lower() in COUNTRIES:
                raw = str(COUNTRIES[raw.lower()])
            try:
                value = float(raw.replace(",", "").replace(" ", "").replace("_", ""))
            except ValueError:
                raise Problem(f"Input '{item['id']}' has to be a number, got '{raw}'.")
            if item.get("options"):
                allowed = [float(option["value"]) for option in item["options"]]
                if value not in allowed:
                    choices = "; ".join(f"{o['value']:g} = {text(o['label'], lang)}" for o in item["options"])
                    raise Problem(f"Input '{item['id']}' takes one of: {choices}")
            else:
                low, high = item.get("min"), item.get("max")
                if (low is not None and value < low) or (high is not None and value > high):
                    origin = f"given, outside the tool's range {low}–{high}"
        scope[item["id"]] = value
        label = text(item["label"], lang)
        shown = f"{value:g}"
        if item.get("options"):
            shown = next((text(o["label"], lang) for o in item["options"] if float(o["value"]) == value), shown)
        elif item.get("unit"):
            shown += f" {text(item['unit'], lang)}"
        used.append({"id": item["id"], "label": label, "value": value, "shown": shown, "origin": origin})
    results = []
    for output in tool["outputs"]:
        value = evaluate(output["formula"], scope)
        scope[output["id"]] = value
        results.append({"id": output["id"], "label": text(output["label"], lang), "value": None if math.isnan(value) else value,
                        "shown": show_value(output, value, lang), "primary": bool(output.get("primary"))})
    verdict = None
    for candidate in tool.get("verdicts", []):
        if evaluate(candidate["when"], scope):
            verdict = {"tone": candidate["tone"], "text": text(candidate["text"], lang)}
            break
    lines = [f"# {text(tool['title'], lang)}", "", "| Input | Value | |", "|---|---|---|"]
    lines += [f"| {item['label']} (`{item['id']}`) | {item['shown']} | {item['origin']} |" for item in used]
    lines += ["", "| Result | Value |", "|---|---|"]
    lines += [f"| {'**' + r['label'] + '**' if r['primary'] else r['label']} | {'**' + r['shown'] + '**' if r['primary'] else r['shown']} |"
              for r in results]
    if verdict:
        lines += ["", f"Verdict ({verdict['tone']}): {verdict['text']}"]
    if tool.get("note"):
        lines += ["", f"Note: {text(tool['note'], lang)}"]
    defaults = [item["id"] for item in used if item["origin"] == "default"]
    if defaults:
        lines += ["", f"Defaults used for: {', '.join(defaults)}. Replace them with the founder's own numbers."]
    return "\n".join(lines), {"inputs": used, "outputs": results, "verdict": verdict}


def run_decision(tool, values, lang):
    answers = [part for part in values.get("answers", "").split(",") if part.strip()]
    questions = {question["id"]: question for question in tool["questions"]}
    results = {result["id"]: result for result in tool["results"]}
    current, trail = tool["questions"][0]["id"], []
    for raw in answers:
        if current not in questions:
            raise Problem(f"Too many answers: the path already ended at '{current}'.")
        question = questions[current]
        if not raw.strip().isdigit() or not 1 <= int(raw) <= len(question["answers"]):
            raise Problem(f"Question '{current}' has answers 1–{len(question['answers'])}, got '{raw}'.")
        answer = question["answers"][int(raw) - 1]
        trail.append({"question": text(question["text"], lang), "answer": text(answer["text"], lang)})
        current = answer["next"]
    lines = [f"# {text(tool['title'], lang)}", ""]
    lines += [f"- {step['question']} **{step['answer']}**" for step in trail]
    if current in questions:
        question = questions[current]
        lines += ["", f"Next question (`{current}`): {text(question['text'], lang)}"]
        if question.get("hint"):
            lines.append(f"_{text(question['hint'], lang)}_")
        lines += [f"{index}. {text(answer['text'], lang)}" for index, answer in enumerate(question["answers"], 1)]
        lines += ["", f"Continue with: answers={','.join(answers + ['N'])}"]
        return "\n".join(lines), {"trail": trail, "next": current, "result": None}
    if current not in results:
        raise Problem(f"The tool points to '{current}', which does not exist.")
    result = results[current]
    lines += ["", f"## {text(result['title'], lang)}", "", text(result["body"], lang)]
    if result.get("articles"):
        lines += ["", "Related cookbook articles (ids): " + ", ".join(f"`{a}`" for a in result["articles"])]
    return "\n".join(lines), {"trail": trail, "next": None,
                              "result": {"id": result["id"], "title": text(result["title"], lang),
                                         "body": text(result["body"], lang), "articles": result.get("articles", [])}}


def run_scorecard(tool, values, lang):
    marks = {"y": 2, "yes": 2, "2": 2, "p": 1, "partly": 1, "1": 1, "n": 0, "no": 0, "0": 0}
    answers = [part.strip().lower() for part in values.get("answers", "").split(",") if part.strip()]
    statements = tool["statements"]
    if len(answers) != len(statements):
        raise Problem(f"This scorecard has {len(statements)} statements, got {len(answers)} answers. "
                      "Use y (yes), p (partly), n (no). Something not checked counts as n.")
    try:
        points = [marks[answer] for answer in answers]
    except KeyError as error:
        raise Problem(f"Unknown answer {error}. Use y, p or n.")
    score = 100 * sum(points) / (2 * len(points))
    result = max((r for r in tool["results"] if score >= r["min"]), key=lambda r: r["min"])
    weak = sorted(((p, text(s["text"], lang)) for p, s in zip(points, statements) if p < 2), key=lambda item: item[0])
    lines = [f"# {text(tool['title'], lang)}", ""]
    lines += [f"- [{'x' if p == 2 else '~' if p == 1 else ' '}] {text(s['text'], lang)}" for p, s in zip(points, statements)]
    lines += ["", f"Score: **{score:.0f}%** — {text(result['title'], lang)}", "", text(result["body"], lang)]
    if weak:
        lines += ["", "Weakest points first:"] + [f"- {item}" for _, item in weak[:3]]
    return "\n".join(lines), {"score": round(score), "result": text(result["title"], lang),
                              "body": text(result["body"], lang), "weak": [item for _, item in weak]}


def run_checklist(tool, values, lang):
    done = {int(part) for part in values.get("done", "").split(",") if part.strip().isdigit()}
    lines, count, items = [f"# {text(tool['title'], lang)}", ""], 0, []
    for group in tool["groups"]:
        lines.append(f"## {text(group['title'], lang)}")
        for item in group["items"]:
            count += 1
            hint = f" ({text(item['hint'], lang)})" if item.get("hint") else ""
            lines.append(f"- [{'x' if count in done else ' '}] {count}. {text(item['text'], lang)}{hint}")
            items.append({"number": count, "text": text(item["text"], lang), "done": count in done})
        lines.append("")
    finished = sum(item["done"] for item in items)
    lines.append(f"Done: {finished} of {count}.")
    return "\n".join(lines), {"done": finished, "total": count, "items": items}


def run_builder(tool, values, lang):
    known = [field["id"] for field in tool["fields"]]
    unknown = set(values) - set(known)
    if unknown:
        raise Problem(f"Unknown field(s): {', '.join(sorted(unknown))}. Fields: {', '.join(known)}")
    missing = [field for field in tool["fields"] if not values.get(field["id"], "").strip()]
    body = re.sub(r"\[\[([a-z0-9]+)\]\]",
                  lambda match: values.get(match.group(1), "").strip() or f"[{match.group(1).upper()}: to fill in]",
                  text(tool["template"], lang))
    lines = [f"# {text(tool['title'], lang)}", "", body]
    if missing:
        lines += ["", "Still missing:"] + [f"- `{field['id']}`: {text(field['label'], lang)}" for field in missing]
    return "\n".join(lines), {"text": body, "missing": [field["id"] for field in missing]}


RUNNERS = {"calculator": run_calculator, "decision": run_decision, "scorecard": run_scorecard,
           "checklist": run_checklist, "builder": run_builder}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["list", "show", "run"])
    parser.add_argument("tool", nargs="?")
    parser.add_argument("values", nargs="*", help="key=value")
    parser.add_argument("--lang", choices=["en", "pl"], default="en")
    parser.add_argument("--type", help="list: only this type")
    parser.add_argument("--json", action="store_true", help="machine-readable result")
    parser.add_argument("--out", help="also write the result to this file")
    parser.add_argument("--tools", help="folder with the tool files")
    options = parser.parse_args()
    try:
        folder = tools_dir(options.tools)
        if options.command == "list":
            rows = []
            for path in sorted(folder.glob("*.json")):
                if path.stem == "catalog":
                    continue
                tool = json.loads(path.read_text(encoding="utf-8"))
                if not options.type or tool["type"] == options.type:
                    rows.append({"id": tool["id"], "type": tool["type"], "title": text(tool["title"], options.lang)})
            output = "\n".join(f"{row['id']:<34} {row['type']:<11} {row['title']}" for row in rows)
            data = rows
        else:
            if not options.tool:
                raise Problem("Name a tool. See: cookbook_tool.py list")
            tool = load(folder, options.tool)
            if options.command == "show":
                output, data = show(tool, options.lang)
                data = tool
            else:
                output, data = RUNNERS[tool["type"]](tool, pairs(options.values), options.lang)
                notes = freshness(tool, options.lang)
                output += "\n\n" + "\n".join(notes)
                data = {"tool": tool["id"], "type": tool["type"], **data, "notes": notes}
        if options.json:
            output = json.dumps(data, ensure_ascii=False, indent=2)
        if options.out:
            Path(options.out).write_text(output + "\n", encoding="utf-8")
        print(output)
    except Problem as problem:
        print(f"error: {problem}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
