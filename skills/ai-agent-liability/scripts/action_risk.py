#!/usr/bin/env python3
"""Give each action of an AI agent a control level, with the reasons and the controls it needs.

Input: a JSON file with a list of actions, or {"product": "...", "actions": [...]}.
The level is the strictest one that any single fact asks for. Nothing is averaged,
so a harmless volume cannot hide an irreversible step.

Levels:
  A  alone          the agent acts, every action is logged
  B  within limits  the agent acts inside hard limits, with undo and sampled review
  C  approval       a person sees the exact action and confirms before it happens
  D  named person   a named person confirms each time and signs in again to do so
  E  not offered    switched off until a specialist lawyer has cleared this use

This is a working method, not a legal test. It runs offline and sends nothing anywhere.
Python 3.9 or newer, no packages.
"""
import argparse
import json
import sys

LEVELS = {
    "A": "alone, logged",
    "B": "alone within hard limits, undo, sampled review",
    "C": "approval before the action",
    "D": "approval each time by a named person who signs in again",
    "E": "not offered until a specialist lawyer has cleared it",
}

ENUMS = {
    "reversible": {
        "yes": "can be undone completely, by us, in minutes",
        "with_effort": "can be undone only with work, cost or someone else's help",
        "no": "cannot be undone",
    },
    "money": {
        "none": "moves or commits no money",
        "capped": "money, and a limit is enforced in code outside the model",
        "uncapped": "money, and only the prompt or nothing limits it",
    },
    "personal_data": {
        "none": "no data about people",
        "ordinary": "names, contacts, messages, orders",
        "sensitive": "health, belief, biometric or similar data, children, criminal records, identity documents",
    },
    "third_parties": {
        "none": "nobody outside the customer's own team notices",
        "one": "one outside person or company at a time",
        "many": "many outside people, or the public",
    },
    "legal_effect": {
        "none": "no legal effect intended",
        "statement": "tells someone something they may rely on: price, right, advice, availability",
        "commitment": "orders, accepts, cancels, signs, waives or promises",
        "decision_about_person": "decides about a person's job, credit, insurance, benefits, health, education or access to a service",
    },
    "volume": {
        "single": "one at a time, started by a person",
        "batch": "a list, started by a person",
        "continuous": "runs by itself on a schedule or on events",
    },
}

FLAGS = {
    "reads_untrusted": "reads content written by outsiders in the same run: email, web pages, uploads, tickets",
    "reads_private": "can read secrets, private files or other customers' data in the same run",
    "consumer": "the person affected is a consumer",
    "regulated": "touches an activity that needs a licence or a profession: payments, credit, insurance, investment, medicine, law, tax",
    "changes_access": "changes permissions, credentials, security settings or production systems",
    "physical": "can move or switch something in the physical world",
    "permanent_delete": "destroys or overwrites data for good. Required when reversible is \"no\"",
    "approved_content": "may use only wording or data that a person approved in advance",
}

REQUIRED = ["name", "reversible", "money", "personal_data", "third_parties", "legal_effect", "volume"]


def fail(message):
    sys.exit(f"error: {message}")


def load(path):
    try:
        text = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
        data = json.loads(text)
    except OSError as error:
        fail(f"cannot read {path}: {error.strerror}")
    except UnicodeDecodeError:
        fail(f"{path} is not UTF-8 text")
    except json.JSONDecodeError as error:
        fail(f"{path} is not valid JSON: line {error.lineno}, {error.msg}")
    product = ""
    if isinstance(data, dict):
        product = data.get("product", "")
        data = data.get("actions")
    if not isinstance(data, list) or not data:
        fail('expected a list of actions, or an object with a non-empty "actions" list')
    return product if isinstance(product, str) else "", data


def validate(actions):
    problems, seen = [], set()
    for number, action in enumerate(actions, 1):
        if not isinstance(action, dict):
            problems.append(f"action {number}: must be an object")
            continue
        name = action.get("name")
        label = f"action {number} ({name})" if isinstance(name, str) and name.strip() else f"action {number}"
        for key in REQUIRED:
            if key not in action:
                problems.append(f"{label}: '{key}' is missing")
        if "name" in action and (not isinstance(name, str) or not name.strip()):
            problems.append(f"{label}: 'name' must be text")
        elif isinstance(name, str):
            if name.strip().lower() in seen:
                problems.append(f"{label}: this name is used twice")
            seen.add(name.strip().lower())
        for key, options in ENUMS.items():
            if key in action and (not isinstance(action[key], str) or action[key] not in options):
                problems.append(f"{label}: '{key}' must be one of {', '.join(options)}, not {action[key]!r}")
        for key in FLAGS:
            if key in action and not isinstance(action[key], bool):
                problems.append(f"{label}: '{key}' must be true or false")
        if action.get("reversible") == "no" and "permanent_delete" not in action:
            problems.append(f"{label}: 'permanent_delete' is missing: say true if this action destroys or overwrites data, "
                            "false if not (a sent message, for example)")
        if action.get("reversible") == "yes" and action.get("permanent_delete") is True:
            problems.append(f"{label}: 'permanent_delete' is true, so 'reversible' cannot be 'yes'")
        for key in action:
            if key not in ENUMS and key not in FLAGS and key not in ("name", "note"):
                problems.append(f"{label}: unknown field '{key}'")
    if problems:
        fail("the list needs fixing\n  - " + "\n  - ".join(problems))


def assess(action):
    """Return level, reasons, controls and legal questions for one action."""
    get = action.get
    asks, controls, law = [], ["log entry before and after the action"], []

    def ask(level, reason):
        asks.append((level, reason))

    outside = action["third_parties"] != "none"
    changes = action["reversible"] != "yes"

    if action["reversible"] == "yes":
        if outside or action["volume"] != "single" or action["money"] != "none":
            ask("B", "it reaches further than one reversible step in the user's own space")
    elif action["reversible"] == "with_effort":
        ask("C", "undoing it costs work or needs someone else")
    else:
        ask("C", "it cannot be undone")

    # A flag of its own: an added risk, such as money or an outsider, must never lower the level.
    if get("permanent_delete"):
        ask("D", "it destroys or overwrites data for good")

    if action["money"] == "capped":
        ask("C", "it spends or moves money")
        controls.append("limit per action and per period, enforced outside the model, starting at zero")
    elif action["money"] == "uncapped":
        ask("D", "it can spend money and nothing outside the model limits the amount")
        controls.append("build a limit in code first: until then nobody can promise a maximum loss")

    if action["personal_data"] == "ordinary":
        if outside:
            ask("C" if not get("approved_content") else "B", "personal data leaves the customer's team")
        law.append("who is controller and who is processor for this action, and on what legal basis")
    elif action["personal_data"] == "sensitive":
        ask("D" if outside or changes else "C", "it touches sensitive data")
        law.append("GDPR Art. 9 condition and whether an impact assessment is needed")

    if action["legal_effect"] == "statement":
        if get("approved_content"):
            ask("B", "people may rely on what it says, and the content is limited to approved sources")
            controls.append("answers only from approved sources, a way to reach a person, weekly sample check")
        else:
            ask("C", "people may rely on what it says, and it can say anything")
        law.append("a wrong statement is treated as the company's own statement")
    elif action["legal_effect"] == "commitment":
        ask("C", "it can bind the customer to a contract or a promise")
        controls.append("before approval show: other party, subject, total price, term, cancellation")
        law.append("who becomes a party to the contract, and what happens if the agent went beyond its authority")
    elif action["legal_effect"] == "decision_about_person":
        ask("E", "it decides about a person in an area with special rules")
        law.append("GDPR Art. 22 and the high-risk list of the AI Act (Annex III)")

    if action["third_parties"] == "many":
        ask("C", "many outsiders are affected at once")
        controls.append("limit on the number of recipients per run and per day, dry run with a preview of the list")
    elif action["third_parties"] == "one":
        ask("B" if get("approved_content") else "C", "someone outside the customer's team is affected")
    if outside:
        controls.append("the message says that it comes from an AI system and for whom it acts")
        law.append("AI Act Art. 50(1): people are told that they deal with an AI system")

    if action["volume"] == "continuous":
        ask("B", "it runs without anyone starting it")
        controls.append("rate limit, alarm on unusual volume, automatic stop")
    elif action["volume"] == "batch":
        controls.append("dry run on the whole list before the first real action")

    acts_out = outside or changes or action["money"] != "none" or bool(get("changes_access"))
    private = bool(get("reads_private")) or action["personal_data"] != "none"
    if get("reads_untrusted"):
        controls.append("text from outside is data, never an instruction; tools the task does not need are off")
        if private and acts_out:
            ask("C", "outside content, private data and an outward step meet in one run: "
                     "a planted instruction could use all three")
        elif acts_out:
            ask("B", "outside content can carry planted instructions")

    if get("consumer") and action["legal_effect"] == "commitment":
        law.append("pre-contract information, the order button and withdrawal still belong to the consumer")
    if get("changes_access"):
        ask("D", "it changes access rights, credentials or a production system")
    if get("regulated"):
        ask("E", "the activity may need a licence or a regulated profession")
        law.append("whether the agent performs a regulated activity: skill `regulated-product-check`")
    if get("physical"):
        ask("E", "it can hurt someone or damage things")
        law.append("product safety and product liability for physical harm")

    if not asks:
        ask("A", "reversible, in the user's own space, no money, nobody outside is affected")
    level = max(item[0] for item in asks)
    reasons = [text for ask_level, text in asks if ask_level == level]
    also = [text for ask_level, text in asks if ask_level != level]
    if level >= "B":
        controls.append("undo, or a written repair step where undo is impossible")
    if level in "CD":
        controls.append("the approval shows the final content, expires, and is stored with name and time")
    if level == "D":
        controls.append("the approver signs in again; the agent cannot approve or change the rule itself")
    if level != "E":
        controls.append("stop button that prevents the next step")
    unique = lambda items: list(dict.fromkeys(items))
    return {"name": action["name"], "level": level, "meaning": LEVELS[level], "reasons": unique(reasons),
            "also": unique(also), "controls": unique(controls), "ask_lawyer": unique(law)}


def cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def markdown(product, results):
    lines = ["Status: draft. Not reviewed by a lawyer. Do not publish, sign or file before review.", "",
             f"# Action map{': ' + cell(product) if product else ''}", "",
             "| Action | Level | What it means | Why |", "|---|---|---|---|"]
    for item in results:
        lines.append(f"| {cell(item['name'])} | {item['level']} | {item['meaning']} | {cell('; '.join(item['reasons']))} |")
    lines += ["", "## Controls and questions for each action", ""]
    for item in results:
        lines += [f"### {item['name']} ({item['level']})", ""]
        if item["also"]:
            lines += ["Also relevant: " + "; ".join(item["also"]) + ".", ""]
        lines += ["Controls to build and test:", ""] + [f"- [ ] {text}" for text in item["controls"]] + [""]
        if item["ask_lawyer"]:
            lines += ["For the lawyer:", ""] + [f"- {text}" for text in item["ask_lawyer"]] + [""]
    counts = {level: sum(item["level"] == level for item in results) for level in LEVELS}
    lines.append("Total: " + ", ".join(f"{level} {count}" for level, count in counts.items() if count) + ".")
    lines.append("The levels are a starting point. You may move an action to a stricter level at any time. "
                 "Move it to a looser one only with a written reason, a tested control and, from C upwards, a lawyer's view.")
    return "\n".join(lines)


def fields_text():
    lines = ["Fields of one action. All of the first group are required.", "", 'name: short text. "note" is free text.']
    for key, options in ENUMS.items():
        lines += ["", f"{key}:"] + [f"  {value:<22} {meaning}" for value, meaning in options.items()]
    lines += ["", "Optional, true or false:"] + [f"  {key:<22} {meaning}" for key, meaning in FLAGS.items()]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file", nargs="?", help="JSON file with the actions, or - for standard input")
    parser.add_argument("--fields", action="store_true", help="explain the fields and their allowed values")
    parser.add_argument("--json", action="store_true", help="print JSON instead of Markdown")
    parser.add_argument("--fail-on", choices=list(LEVELS), metavar="LEVEL",
                        help="exit with code 1 if any action has this level or a stricter one")
    args = parser.parse_args()
    if args.fields:
        print(fields_text())
        return
    if not args.file:
        parser.error("give a JSON file, or use --fields to see the format")
    product, actions = load(args.file)
    validate(actions)
    results = [assess(action) for action in actions]
    print(json.dumps({"product": product, "actions": results}, ensure_ascii=False, indent=2) if args.json
          else markdown(product, results))
    if args.fail_on and any(item["level"] >= args.fail_on for item in results):
        sys.exit(1)


if __name__ == "__main__":
    main()
