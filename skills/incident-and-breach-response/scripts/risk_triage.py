#!/usr/bin/env python3
"""Personal data breach: record only, notify the authority, or also tell the people. A reasoned recommendation, not a decision.

    python3 scripts/risk_triage.py questions
    python3 scripts/risk_triage.py run personal_data=yes role=controller kind=confidentiality data=contact,passwords-strong-hash \\
        people=1200 vulnerable=no recipient=attacker accessed=yes protected=no backup=not-affected harm=identity ongoing=no
    python3 scripts/risk_triage.py run --file facts.json --json

Leave out what you do not know, or write unknown. Doubt never lowers the result: GDPR Art. 33(1) asks for a
notification unless a risk is unlikely, and the EDPB says to notify when in doubt (Guidelines 9/2022, para 119).
The rules follow the criteria in paras 105 to 119 of those guidelines and the examples in Guidelines 01/2021.
A named person decides, writes down why, and a lawyer checks. Type no names or other personal data here.
Python 3.9+, standard library only, nothing is sent anywhere.
"""
import argparse
import json
import sys

LIST = {"kind", "data", "harm"}
QUESTIONS = {
    "personal_data": ("Is information about identifiable people involved?", ["yes", "no"]),
    "role": ("Your role for this data. controller: you decide why it is used. processor: you hold it for customers", ["controller", "processor", "both"]),
    "kind": ("What happened to the data. Several allowed: confidentiality (seen or taken), integrity (changed), availability (lost or out of reach)",
             ["confidentiality", "integrity", "availability"]),
    "data": ("What data. Several allowed. contact: name, email, phone, address. account: user name and settings without contact details. "
             "passwords-strong-hash: a current password hash with a salt for each user, and the salts did not leak. passwords-weak-hash: "
             "anything else that is hashed, or you do not know the method",
             ["contact", "account", "usage", "passwords-strong-hash", "passwords-weak-hash", "passwords-readable", "financial", "identity-documents",
                                            "health-or-special", "location", "private-content", "employment", "criminal", "already-public"]),
    "people": ("How many people, about. A number", None),
    "vulnerable": ("Children, patients, people in danger or others who would be hurt more?", ["yes", "no"]),
    "recipient": ("Who has or had it. trusted: known, bound to you or to secrecy, cooperates. known-other: known, but you cannot rely on them",
                  ["nobody", "trusted", "known-other", "attacker", "public"]),
    "accessed": ("Was it really seen or copied? no: only if logs or other evidence show it", ["yes", "no"]),
    "deleted": ("Did the recipient confirm deletion in writing?", ["yes", "no"]),
    "protected": ("Encrypted with a current method AND the key is safe? partly: only some of it, or the device was unlocked", ["yes", "partly", "no"]),
    "backup": ("If data was lost or blocked: restored-in-time (no effect on people), late (restored, people felt it), none", ["not-affected", "restored-in-time", "late", "none"]),
    "harm": ("What could realistically happen to them. Several allowed", ["none", "nuisance", "money", "identity", "reputation", "discrimination", "safety"]),
    "ongoing": ("Is it still going on?", ["yes", "no"]),
}
SENSITIVE = {"passwords-readable", "passwords-weak-hash", "financial", "identity-documents", "health-or-special", "private-content", "criminal", "location"}
SEVERE = {"money", "identity", "reputation", "discrimination", "safety"}
HOW = {
    "personal_data": "look at the affected tables, files or mailbox, not at the plan of the database",
    "role": "whose customers are these people? Look at the contracts",
    "kind": "ask three questions: could someone read it, change it, or is it gone",
    "data": "list the columns and file types that were reachable, free-text fields and attachments included",
    "people": "count distinct people in the affected records. An estimate is enough for the notice",
    "vulnerable": "think about who your users are: children, patients, people looking for work or help",
    "recipient": "logs, the address on the wrong email, the message from the person who reported it",
    "accessed": "access logs, download logs and object storage logs for the whole period, including before you noticed",
    "deleted": "ask the recipient for a written confirmation",
    "protected": "which layer was encrypted, was the system unlocked or the key on the same machine",
    "backup": "can you restore, how old is the copy, what did people miss meanwhile",
    "harm": "for one typical and one worst-placed person: what could a stranger do with exactly this set of data",
    "ongoing": "is the hole closed, are the sessions and keys revoked, and did you test it",
}


class Problem(Exception):
    pass


def read(pairs, path):
    raw = {}
    if path:
        try:
            with open(path, encoding="utf-8") as handle:
                raw = json.load(handle)
        except (OSError, ValueError) as error:
            raise Problem(f"cannot read {path}: {error}")
        if not isinstance(raw, dict):
            raise Problem(f"{path} has to be a JSON object with the question names as keys")
    for pair in pairs:
        key, sign, value = pair.partition("=")
        if not sign:
            raise Problem(f"'{pair}': write question=answer")
        raw[key.strip()] = value.strip()
    facts = {}
    for key, value in raw.items():
        if key not in QUESTIONS:
            raise Problem(f"unknown question '{key}'. Choose from: {', '.join(QUESTIONS)}")
        allowed = QUESTIONS[key][1]
        items = [str(item).strip() for item in (value if isinstance(value, list) else str(value).split(","))]
        items = [item for item in items if item]
        if "unknown" in items or not items:
            if len(set(items)) > 1:
                facts[key + "_partial"] = {item for item in items if item != "unknown"}
                bad = facts[key + "_partial"] - set(allowed or [])
                if key not in LIST or bad:
                    raise Problem(f"{key}: 'unknown' together with {sorted(bad) or items} makes no sense here")
            facts[key] = None
            continue
        if key == "people":
            if len(items) != 1 or not items[0].isdigit():
                raise Problem("people: write a whole number, 1200, or unknown")
            facts[key] = int(items[0])
            continue
        if key == "data" and "passwords-hashed" in items:
            raise Problem("data: say which kind of hash. passwords-strong-hash: current method, a salt for each user, salts not leaked. "
                          "passwords-weak-hash: anything else, or not known")
        for item in items:
            if item not in allowed:
                raise Problem(f"{key}: '{item}' is not an answer. Choose from: {', '.join(allowed)}, unknown")
        if key not in LIST and len(items) > 1:
            raise Problem(f"{key}: one answer only")
        if key == "harm" and "none" in items and len(items) > 1:
            raise Problem("harm: 'none' cannot stand next to another harm")
        facts[key] = set(items) if key in LIST else items[0]
    return facts


def assess(facts):
    """Returns level (none, record, authority, people), reasons and what is missing."""
    get = facts.get
    up, down = [], []
    if get("personal_data") == "no":
        return "none", ["No information about identifiable people is involved, so GDPR Art. 33 and 34 do not apply."], [], []

    kind, data, harm = get("kind"), get("data") or get("data_partial") or set(), get("harm") or get("harm_partial") or set()
    exposure_possible = kind is None or bool(kind & {"confidentiality", "integrity"})
    loss_possible = kind is None or "availability" in kind
    # one typed answer must not hide another: "available" problems also exist when a backup had to be used
    loss_possible = loss_possible or get("backup") in ("late", "none")
    needed = ["personal_data", "role", "kind", "data", "people", "vulnerable", "harm", "ongoing"]
    if exposure_possible:
        needed += ["recipient", "accessed", "protected"] + (["deleted"] if get("recipient") in ("trusted", "known-other") else [])
    if loss_possible:
        needed.append("backup")
    missing = [key for key in needed if get(key) is None]
    sensitive = data & SENSITIVE

    # --- can a risk to people be called unlikely? Each way needs positive facts, nothing is assumed.
    exposed, lost = True, True
    if not exposure_possible:
        exposed = False
        down.append("Nobody could read or change the data: only its availability was affected.")
    elif kind and "integrity" not in kind:
        if get("protected") == "yes":
            exposed = False
            down.append("The data was encrypted with a current method and the key is safe (Guidelines 9/2022, paras 76 to 79). If the key turns out to be exposed, assess again.")
        elif get("accessed") == "no" and get("recipient") in ("nobody", "trusted"):
            exposed = False
            down.append("Evidence shows that nobody unauthorised saw or copied the data. Keep that evidence: the authority can ask for it.")
        elif data == {"already-public"} and get("vulnerable") == "no":
            exposed = False
            down.append("Everything exposed was lawfully public before (Guidelines 9/2022, para 75).")
        elif (get("data") and "passwords-strong-hash" in data and data <= {"passwords-strong-hash", "account"} and get("vulnerable") == "no"
              and get("harm") is not None and not harm & SEVERE):
            exposed = False
            down.append("Only user names and well-hashed passwords, no contact data (compare case 6 in Guidelines 01/2021). Check that the site itself "
                        "says nothing sensitive about its users. Tell them to change the password all the same: the EDPB strongly advises it.")
        elif (get("recipient") == "trusted" and get("deleted") == "yes" and get("data") and not sensitive and get("vulnerable") == "no"
              and isinstance(get("people"), int) and get("people") <= 50 and get("harm") is not None and not harm & SEVERE):
            exposed = False
            down.append("Few people, no sensitive data, and one trusted recipient who confirmed deletion in writing (compare cases 9 and 15 in Guidelines 01/2021). "
                        "The limit of 50 people is this script's rule of thumb, not law.")
    if not loss_possible:
        lost = False
    elif get("backup") in ("restored-in-time", "not-affected"):
        lost = False
        if get("backup") == "restored-in-time":
            down.append("The data was restored before anyone felt the gap.")

    critical = [key for key in ("personal_data", "kind", "ongoing") if get(key) is None]
    unlikely = not exposed and not lost and not critical and get("ongoing") == "no" and not (get("harm") and harm & SEVERE)
    if not exposed and not lost and harm & SEVERE:
        up.append("You ticked a serious harm although the exposure looks contained. The two do not fit: check the facts, and notify until they do.")
    if unlikely:
        return "record", down, up, missing

    # --- the default is a notification. Is the risk high as well?
    high = []
    hostile = get("recipient") in ("attacker", "public", "known-other")
    open_recipient = get("recipient") is None
    if exposed:
        if get("recipient") == "public":
            up.append("The data was open to anyone. You cannot call it back.")
        if get("recipient") == "attacker":
            up.append("Somebody took it on purpose. Assume they will use it.")
        if sensitive and get("recipient") != "trusted":
            high.append(f"Sensitive data ({', '.join(sorted(sensitive))}) reached "
                        + ("someone you cannot rely on." if hostile else "a recipient you do not know yet. The worse case counts until you do."))
        elif sensitive:
            up.append(f"Sensitive data ({', '.join(sorted(sensitive))}), although the recipient is trusted. Ask the lawyer whether the people must be told.")
        if "contact" in data and data & {"passwords-strong-hash", "passwords-weak-hash", "account", "employment"} and hostile:
            up.append("Contact details together with other account data make convincing phishing possible.")
        if "passwords-weak-hash" in data:
            up.append("A weak or unknown hash can be turned back into the password. The script counts it like a readable one.")
        if data & {"passwords-strong-hash", "passwords-weak-hash"}:
            up.append("Passwords were involved. Tell the users even if you need not: they may use the same one elsewhere (Guidelines 01/2021, case 6).")
        if get("vulnerable") == "yes" and get("recipient") != "trusted":
            high.append("The people are vulnerable, so the same leak hurts them more.")
        if get("data") is None and not sensitive and (hostile or open_recipient):
            high.append("You do not know yet which data was exposed, and the recipient is hostile or unknown. Treat it as high until you know.")
        if kind and "integrity" in kind:
            up.append("Data was changed. People may be treated on the basis of wrong data: compare with a backup.")
    if lost and get("backup") == "none":
        up.append("The data is gone and there is no copy.")
    if lost and get("backup") == "late":
        up.append("People were without their data or the service for a while.")
    if lost and get("backup") is None:
        up.append("It is not clear whether the data can be restored.")
    if harm & SEVERE and not (get("recipient") == "trusted" and not lost):
        high.append(f"Serious harm is realistic: {', '.join(sorted(harm & SEVERE))}.")
    elif get("harm") is None and ((exposed and get("recipient") != "trusted") or lost):
        high.append("Nobody has worked out yet what this could do to people. Until someone does, a serious harm is not ruled out.")
    if isinstance(get("people"), int) and get("people") >= 1000:
        up.append("Many people are affected, which raises the risk (para 118).")
    if get("ongoing") == "yes":
        up.append("It is still going on. Contain it first, then assess again: the picture will change.")
    if get("ongoing") is None:
        up.append("It is not confirmed that it has stopped.")
    if get("protected") == "partly":
        up.append("Only part was encrypted, or the device was unlocked. That part does not count as protected.")
    if high:
        return "people", high + up, down, missing
    if not up:
        up.append("Nothing in the answers shows that a risk is unlikely, and that is what an exception from the notification needs.")
    return "authority", up, down, missing


TITLES = {
    "none": "NOT A PERSONAL DATA BREACH. Record it as a security incident",
    "record": "RECORD ONLY. A risk to people looks unlikely",
    "authority": "NOTIFY THE AUTHORITY. Telling the people is not clearly required",
    "people": "NOTIFY THE AUTHORITY AND TELL THE PEOPLE. A high risk is likely or cannot be ruled out",
}


def title(level, facts):
    role = facts.get("role")
    if level == "none" or role not in ("processor", "both"):
        return TITLES[level]
    if role == "both":
        return "TELL YOUR CUSTOMERS NOW about their data. For the data you control yourself: " + TITLES[level]
    return "TELL YOUR CUSTOMERS NOW. The rest is their decision; on these facts it would be: " + TITLES[level]


def steps(level, facts):
    result = []
    role = facts.get("role")
    if role in ("processor", "both") and level != "none":
        result.append("Tell every customer whose data is affected now, without undue delay (Art. 33(2)). No risk assessment is needed first. "
                      "The customer decides about the authority and the people: give this assessment to help, not as a verdict.")
    if role != "processor":
        if level in ("authority", "people"):
            result.append(("For the data you control: " if role == "both" else "") + "Notify the competent authority without undue delay, at the latest 72 hours after you became aware. Facts that are missing follow in phases.")
        if level == "people":
            result.append("Tell the affected people without undue delay, each one directly, with what they can do now (Art. 34). Before you rely on an "
                          "exception in Art. 34(3) (unreadable data, risk removed afterwards, disproportionate effort), ask the lawyer.")
    if role is None and level != "none":
        result.append("Find out your role today. If you hold the data for customers, they must hear from you first.")
    if level == "record":
        result.append("Write the entry in the breach register with the reasons and the evidence (Art. 33(5)). Name what would change the decision.")
    elif level != "none":
        result.append("Write the entry in the breach register, whatever you decide (Art. 33(5)).")
    result.append("Check the other duties: contracts, NIS2, Cyber Resilience Act, insurer, police. They have their own thresholds.")
    result.append("A named person decides and signs the reasons. A lawyer checks before anything is sent. The clock does not wait for the lawyer: call now.")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("questions", help="list the questions and the answers they take")
    run = commands.add_parser("run", help="assess the facts")
    run.add_argument("facts", nargs="*", metavar="question=answer")
    run.add_argument("--file", help="JSON file with the same names")
    run.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if args.command == "questions":
        for key, (text, allowed) in QUESTIONS.items():
            print(f"{key}\n    {text}\n    answers: {', '.join(allowed) if allowed else 'a number'}, unknown" + ("  (several with commas)" if key in LIST else ""))
        return
    try:
        facts = read(args.facts, args.file)
        if not facts:
            raise Problem("no facts given. See: python3 scripts/risk_triage.py questions")
    except Problem as error:
        sys.exit(f"error: {error}")
    level, reasons, against, missing = assess(facts)
    todo = steps(level, facts)
    if args.json:
        print(json.dumps({"recommendation": level, "title": title(level, facts), "reasons": reasons, "other_side": against,
                          "missing": missing, "next": todo, "decision": None}, indent=2))
        return
    print(f"Recommendation: {title(level, facts)}" + (" (provisional: facts are missing)" if missing and level != "none" else "") + "\n")
    print("Why\n" + "\n".join(f"- {line}" for line in reasons))
    if against:
        print("\nOn the other side\n" + "\n".join(f"- {line}" for line in against))
    if missing:
        print("\nFind out, and run again")
        print("\n".join(f"- {key}: {HOW[key]}" for key in missing))
    print("\nNext\n" + "\n".join(f"{n}. {line}" for n, line in enumerate(todo, 1)))
    print("\nThis is a recommendation from fixed rules. It does not decide and it does not see what you did not type.")


if __name__ == "__main__":
    main()
