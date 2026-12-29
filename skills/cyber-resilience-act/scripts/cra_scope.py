#!/usr/bin/env python3
"""Sorts one product under the Cyber Resilience Act, Regulation (EU) 2024/2847.

    python3 scripts/cra_scope.py questions
    python3 scripts/cra_scope.py start startup/legal/cra/scope-answers.json
    python3 scripts/cra_scope.py classify startup/legal/cra/scope-answers.json
    python3 scripts/cra_scope.py classify answers.json --reporting-from YYYY-MM-DD --main-from YYYY-MM-DD

The act applies in stages. The script does not know the dates: read them in
Art. 71(2) (the start of Art. 14, and the general start) in the consolidated text
on EUR-Lex and pass them. Without them the duties are listed as "start unchecked".

One file is one product. A product with a mobile app, a desktop app and a device
may be several products: run it for each. "unknown" is a valid answer and never
makes the result milder: the script then assumes the stricter case and lists the
question. The result is a working note for a lawyer, not a legal opinion.
Offline, standard library only, Python 3.9+.
"""
import argparse
import datetime
import json
import os
import sys

LAW = "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R2847"
READ_REPORTING = f"--reporting-from: the start of Art. 14, in Art. 71(2), second subparagraph. {LAW}"
READ_MAIN = f"--main-from: the general start of the regulation, in Art. 71(2), first subparagraph; the same day stands in Art. 69(2). {LAW}"

FORMS = {
    "hosted_only": "runs on your servers, used only in a browser or through an API, nothing to install",
    "mobile_app": "app installed on a phone or tablet",
    "desktop_app": "program installed on a computer, including web technology packed as an app",
    "browser_extension": "extension or plugin for a browser, editor or other host program",
    "self_hosted": "software the customer runs on its own servers, including container images",
    "library_sdk": "library, SDK, package or client that others build in",
    "source_code": "source code supplied to a customer under a licence",
    "device": "hardware with its firmware",
    "unknown": "not clear yet",
}
EXCLUDED = {
    "none": "",
    "medical_device": "Art. 2(2)(a): Regulation (EU) 2017/745 applies to it",
    "ivd": "Art. 2(2)(b): Regulation (EU) 2017/746 applies to it",
    "vehicle": "Art. 2(2)(c): Regulation (EU) 2019/2144 applies to it",
    "two_wheeler": "Delegated Regulation (EU) 2025/1535: Regulation (EU) 168/2013 applies to it, except L1e vehicles designed to pedal",
    "aviation": "Art. 2(3): certified under Regulation (EU) 2018/1139",
    "marine": "Art. 2(4): equipment under Directive 2014/90/EU",
    "spare_part": "Art. 2(6): identical spare part made to the same specification",
    "defence": "Art. 2(7): made or changed only for national security or defence, or to process classified information",
    "unknown": "",
}
ROLES = {
    "maker": "we develop it, or have it developed, and offer it under our name or brand",
    "own_brand": "another company makes it, we sell it under our name or brand",
    "modifier": "we changed someone else's product substantially and offer it",
    "importer": "we are in the EU and are first to place here a product branded by a company outside the EU",
    "reseller": "we pass on a product under its maker's brand and change nothing",
    "contributor": "we only send code to a project that others are responsible for",
    "unknown": "not clear yet",
}
CLASS_I = {
    "identity_management": "identity or privileged access management, access control readers (1)",
    "browser": "browser, standalone or embedded (2)",
    "password_manager": "password manager (3)",
    "anti_malware": "finds, removes or quarantines malicious software (4)",
    "vpn": "virtual private network (5)",
    "network_management": "network management system (6)",
    "siem": "security information and event management (7)",
    "boot_manager": "boot manager (8)",
    "pki": "public key infrastructure, certificate issuance (9)",
    "network_interface": "physical or virtual network interface (10)",
    "operating_system": "operating system (11)",
    "router_modem_switch": "router, internet modem, switch (12)",
    "secure_microprocessor": "microprocessor with security functions (13)",
    "secure_microcontroller": "microcontroller with security functions (14)",
    "asic_fpga": "ASIC or FPGA with security functions (15)",
    "home_assistant": "general purpose virtual assistant for the smart home (16)",
    "home_security": "smart home product with a security function: lock, camera, baby monitor, alarm (17)",
    "connected_toy": "internet connected toy that interacts, films or locates (18)",
    "health_or_child_wearable": "wearable that monitors health and is not a medical device, or wearable for children (19)",
}
CLASS_II = {
    "hypervisor_container_runtime": "hypervisor or container runtime (1)",
    "firewall_ids_ips": "firewall, intrusion detection or prevention (2)",
    "tamper_resistant_microprocessor": "tamper-resistant microprocessor (3)",
    "tamper_resistant_microcontroller": "tamper-resistant microcontroller (4)",
}
CRITICAL = {
    "security_box": "hardware device with a security box",
    "smart_meter_gateway": "smart meter gateway or similar device for advanced security purposes",
    "smartcard_secure_element": "smartcard, secure element or similar device",
}
CORE = {}
CORE.update(CLASS_I)
CORE.update(CLASS_II)
CORE.update(CRITICAL)
CORE["none"] = "none of these is what the product as a whole is for"
CORE["unknown"] = "not checked yet"

YNU = ("yes", "no", "unknown")
QUESTIONS = [
    ("product", "text", "Name of the product"),
    ("form", FORMS, "What does the customer get?"),
    ("eu_market", YNU, "Is it offered to users in the EU, or will it be?"),
    ("commercial", YNU, "Is it supplied in the course of a business activity? Free of charge counts too. "
                        "No means private hobby, or used only inside your own company"),
    ("network", YNU, "Can it connect, directly or indirectly, to a device or network? An app that opens a file from the internet or talks to an API: yes"),
    ("backend", YNU, "Is there a server side without which at least one function of the product stops, sign-in and sync included?"),
    ("backend_own", YNU, "Was the software of that server side designed or developed by you or for you to your specification?"),
    ("part_of_product", YNU, "Only for hosted_only: is this service the server side of an app, extension or device that you or your client offers?"),
    ("excluded", EXCLUDED, "Does one of these regimes apply to the product itself?"),
    ("role", ROLES, "What is your part?"),
    ("open_source", YNU, "Is it under a free and open-source licence AND is the source openly published?"),
    ("monetised", YNU, "Do you earn with it: a price, a paid edition, services sold through it, or personal data required beyond security, compatibility or interoperability?"),
    ("legal_person", YNU, "Is the one responsible for it a company, foundation or other legal person?"),
    ("sustained_support", YNU, "Does that legal person support the project continuously so that others can use it commercially?"),
    ("core_function", CORE, "Which of these is what the product as a whole is for? A built-in component does not count"),
    ("standards_applied", YNU, "Only for class I: are harmonised standards CITED IN THE OFFICIAL JOURNAL, common specifications or a certificate applied in full?"),
    ("placed_on", "date", "Day the current product was first offered in the EU, YYYY-MM-DD, or null if not yet"),
    ("substantial_change", YNU, "Changed substantially ON OR AFTER the general start of the regulation (Art. 69(2), Art. 71(2)): new purpose, or new risk that the risk assessment did not cover? A change before that day answers no. If that day is still ahead: no"),
    ("size", ("micro", "small", "medium", "large", "unknown"), "Size of the company under Recommendation 2003/361/EC, with linked companies"),
]


def stop(text):
    sys.exit("Error: " + text)


def allowed(spec):
    return list(spec) if not isinstance(spec, str) else None


def load(path):
    try:
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, UnicodeDecodeError) as error:
        stop(f"cannot read {path}: {error}")
    except json.JSONDecodeError as error:
        stop(f"{path} is not valid JSON: {error}")
    if not isinstance(data, dict):
        stop("the file must be one JSON object with one product")
    known = {q[0] for q in QUESTIONS}
    extra = [k for k in data if k not in known and not k.startswith("_")]
    if extra:
        stop("unknown keys: " + ", ".join(sorted(extra)) + ". Run 'questions' for the list")
    answers = {}
    for key, spec, _ in QUESTIONS:
        value = data.get(key)
        if key == "product":
            if not isinstance(value, str) or not value.strip():
                stop("'product' needs a name")
            answers[key] = value.strip()
        elif key == "placed_on":
            if value in (None, "", "unknown"):
                answers[key] = None if value != "unknown" else "unknown"
            else:
                try:
                    answers[key] = datetime.date.fromisoformat(value)
                except (TypeError, ValueError):
                    stop("'placed_on' must be YYYY-MM-DD, null or \"unknown\"")
        else:
            if value is None:
                value = "unknown"
            if isinstance(value, bool):
                value = "yes" if value else "no"
            if value not in allowed(spec):
                stop(f"'{key}' is {value!r}. Allowed: " + ", ".join(allowed(spec)))
            answers[key] = value
    return answers


def classify(a, on, reporting=None, main=None):
    r = {"product": a["product"], "checked_for": on.isoformat(), "reporting_from": reporting and reporting.isoformat(),
         "main_from": main and main.isoformat(), "read_first": [], "scope": None, "role": None, "class": None,
         "route": None, "reasons": [], "now": [], "later": [], "unchecked": [], "open_questions": [], "notes": []}
    why, ask, note = r["reasons"].append, r["open_questions"].append, r["notes"].append

    def due(start):
        """The list a duty belongs to: running, ahead, or not known because nobody read the date."""
        return r["unchecked"] if start is None else r["now"] if on >= start else r["later"]

    def out(reason):
        r["scope"] = "out"
        why(reason)
        return r

    if a["eu_market"] == "no":
        note("Selling into the EU later brings the product in. Outside the EU other rules apply: for the UK see references/uk-connectable-products.md.")
        return out("Not made available on the Union market (Art. 2(1), Art. 3(22)).")
    if a["excluded"] not in ("none", "unknown"):
        note("The exclusion covers the product to which that act applies. A companion product outside that act is checked on its own.")
        return out("Excluded. " + EXCLUDED[a["excluded"]] + ".")
    if a["commercial"] == "no":
        note("Free of charge does not mean outside a business activity: a free app of a company is inside (Art. 3(13), (22)).")
        return out("Not supplied for distribution or use in the course of a commercial activity (Art. 3(22)).")
    if a["role"] == "contributor":
        return out("Only contributes code to a project that is not under your responsibility (recital 18).")

    if a["form"] == "hosted_only":
        if a["part_of_product"] == "no":
            note("A cloud service can fall under NIS2, Directive (EU) 2022/2555, depending on type and size (recital 12): skill regulated-product-check. Switching rules: skill data-act-and-switching.")
            note("The answer changes on the day you ship something to install: an app, an extension, a local agent, a command line tool, an SDK.")
            return out("A service used only in a browser or through an API is not itself a product with digital elements (Art. 3(1) and (2), recital 12, Commission guidance points 20 and 21).")
        if a["part_of_product"] == "yes":
            r["scope"] = "part of a product"
            why("The service is examined as remote data processing of the product it belongs to (Art. 3(1) and (2)). Run this check for that product.")
            if a["backend_own"] != "yes":
                ask("Who designed the service, and for which manufacturer? Remote data processing needs both: the product loses a function without it, and it was developed by the manufacturer or under its responsibility.")
            return r
        r["scope"] = "unclear"
        why("Nothing to install points to 'out', but the service may be the server side of a product (Art. 3(2)).")
        ask("Is this service the server side of an app, extension or device that you or a client offers?")
        return r

    if a["network"] == "no":
        note("Check this answer twice. An update function, a sign-in, an import from a web address or a cable to another device is a data connection.")
        return out("No direct or indirect data connection in intended or foreseeable use (Art. 2(1)).")

    for key, text in (("eu_market", "Will users in the EU get it?"),
                      ("commercial", "Is it supplied in the course of a business activity?"),
                      ("network", "Does it connect to a device or network, directly or indirectly?"),
                      ("excluded", "Is the product itself a medical device, vehicle, aviation or marine equipment, or made only for defence?"),
                      ("form", "What exactly does the customer install or receive?")):
        if a[key] == "unknown":
            ask(text + " Counted as in scope until answered.")

    if a["open_source"] in ("yes", "unknown") and a["role"] in ("maker", "unknown"):
        if a["open_source"] == "unknown":
            ask("Is the licence a free and open-source one and is the source openly published? Both are needed (Art. 3(48)).")
        elif a["monetised"] == "no":
            if a["legal_person"] == "no":
                return out("Free and open-source software that is not monetised is not made available in the course of a commercial activity, and a natural person is not a steward (recital 18, Art. 3(14)).")
            if a["legal_person"] == "yes" and a["sustained_support"] == "no":
                return out("Free and open-source software that is not monetised, without sustained support for commercial use: neither manufacturer nor steward (recital 18, Art. 3(14)).")
            r["scope"] = "in, light regime"
            r["role"] = "open-source software steward"
            why("Not monetised, supported by a legal person for commercial use by others (Art. 3(14)).")
            if a["legal_person"] == "unknown":
                ask("Is the one responsible a legal person?")
            if a["sustained_support"] == "unknown":
                ask("Does it support the project continuously for commercial use by others?")
            if main is None:
                r["read_first"].append(READ_MAIN)
            due(main).extend(["Documented cybersecurity policy for the project (Art. 24(1))",
                           "Cooperation with market surveillance authorities on request (Art. 24(2))",
                           "Reporting of exploited vulnerabilities and severe incidents, to the extent you are involved (Art. 24(3)). Check on the Commission's reporting page from when stewards report"])
            note("No fines for stewards under this regulation (Art. 64(10)(b)). A paid edition makes you the manufacturer of that edition.")
            return r
        elif a["monetised"] == "unknown":
            ask("Do you earn with the open-source software? Counted as yes until answered. See references/open-source.md.")
        else:
            why("Open source, but monetised by you: supplied in the course of a commercial activity (recital 15).")

    r["scope"] = "in" if not r["open_questions"] else "in (assumed)"
    why("Software or hardware supplied to users with a data connection is a product with digital elements (Art. 2(1), Art. 3(1)): " + FORMS[a["form"]] + ".")

    if a["backend"] in ("yes", "unknown"):
        if a["backend"] == "yes" and a["backend_own"] == "yes":
            why("Your server side belongs to the product as remote data processing: requirements and documentation cover it too (Art. 3(1) and (2)).")
        elif a["backend"] == "yes" and a["backend_own"] == "no":
            why("The server side is another company's service: treat it as a component and check its supplier (Art. 13(5), Commission guidance section 8).")
        else:
            ask("Which functions stop without the server side, and who developed it? Counted as part of the product until answered.")

    role = {"maker": "manufacturer", "own_brand": "manufacturer", "modifier": "manufacturer",
            "importer": "importer", "reseller": "distributor", "unknown": "manufacturer (assumed)"}[a["role"]]
    r["role"] = role
    why({"maker": "You develop it or have it developed and market it under your name (Art. 3(13)).",
         "own_brand": "Your name or brand on it makes you the manufacturer (Art. 21).",
         "modifier": "A substantial modification makes you the manufacturer (Arts 21 and 22).",
         "importer": "You are in the Union and place on the market a product under the name of someone outside it (Art. 3(16)).",
         "reseller": "You make it available without changing it (Art. 3(17)).",
         "unknown": "Role not answered: the strictest one is assumed."}[a["role"]])
    if a["role"] == "unknown":
        ask("Under whose name is the product offered, and who made it?")

    core = a["core_function"]
    if core in CRITICAL:
        r["class"] = "critical (Annex IV)"
        r["route"] = "European cybersecurity certificate where a delegated act under Art. 8(1) requires it, otherwise the routes of class II (Art. 32(4)). Talk to a notified body now."
    elif core in CLASS_II:
        r["class"] = "important, class II (Annex III)"
        r["route"] = "Notified body: type examination plus production control (B+C), full quality assurance (H), or a certificate where available (Art. 32(3))."
    elif core in CLASS_I:
        r["class"] = "important, class I (Annex III)"
        if a["standards_applied"] == "yes":
            r["route"] = "Self-assessment (module A) is open, because cited standards, common specifications or a certificate are applied in full (Art. 32(2)). Prove that each reference is in the Official Journal."
        else:
            r["route"] = "Notified body for what is not covered by standards cited in the Official Journal, common specifications or a certificate (B+C or H, Art. 32(2))."
            if a["standards_applied"] == "unknown":
                ask("Is a harmonised standard for this product cited in the Official Journal, and do you apply it in full?")
    elif core == "none":
        r["class"] = "default"
        r["route"] = "Self-assessment by the manufacturer (module A, Art. 32(1))."
    else:
        r["class"] = "not decided"
        r["route"] = "Decide the class first. Until then plan for a notified body."
        ask("Compare the product as a whole with Annexes III and IV and the technical descriptions in Implementing Regulation (EU) 2025/2392.")
    if core in CORE and core not in ("none", "unknown"):
        why("Core function: " + CORE[core] + ". Built-in components do not decide (Art. 7(1)).")
        if a["open_source"] == "yes":
            note("Open-source products of Annex III may use self-assessment if the technical documentation is public when they are placed on the market (Art. 32(5)).")

    placed, changed = a["placed_on"], a["substantial_change"]
    old = isinstance(placed, datetime.date) and main is not None and placed < main
    manufacturer = role.startswith("manufacturer")
    if main is None:
        r["read_first"].append(READ_MAIN)
    if manufacturer:
        if reporting is None:
            r["read_first"].append(READ_REPORTING)
        report = "Report actively exploited vulnerabilities and severe incidents through the single reporting platform, also for products already on the market (Art. 14, Art. 69(3))"
        due(reporting).append(report)
        duties = ["Risk assessment kept current and used in design (Art. 13(2) to (4))",
                  "Essential requirements of Annex I Part I, by risk",
                  "Vulnerability handling of Annex I Part II with an SBOM, for the whole support period (Art. 13(8))",
                  "Checks on components, open source included (Art. 13(5))",
                  "Technical documentation (Art. 31, Annex VII), conformity route, EU declaration (Art. 28), CE marking (Art. 30)",
                  "User information, contact point and end date of support at purchase (Art. 13(16) to (19), Annex II)"]
        if main is None and isinstance(placed, datetime.date):
            note("Old products: one placed on the market before the general start and not substantially modified on or after it has only the reporting duty (Art. 69(2) and (3)). Pass --main-from to have this checked.")
        if old and changed == "yes" and on < main:
            ask("'substantial_change' is yes, but the day in Art. 69(2) is still ahead. Only a change on or after it counts: is the answer about a planned change?")
        if old and changed == "no":
            note(f"Offered before {main.isoformat()} and not substantially modified on or after that day: only the reporting duty applies (Art. 69(2) and (3)). A substantial modification after that day brings everything. Another build or edition may be another product (Commission guidance, points 13 to 15).")
            r["later"] += [d + " [only after a substantial modification]" for d in duties]
        else:
            due(main).extend(duties)
            if placed == "unknown" or (old and changed == "unknown"):
                ask("When was this product first offered in the EU, and was it changed substantially on or after the general start (Art. 69(2))?")
    elif role == "importer":
        due(main).append(
            "Before placing it: check conformity route, documentation, CE marking, user information; put your contact on it; keep the declaration; act and inform on faults (Art. 19)")
    else:
        due(main).append(
            "Before passing it on: check CE marking, manufacturer's and importer's duties; stop and inform on faults (Art. 20)")
    if manufacturer and a["size"] in ("micro", "small"):
        note("Small and micro companies are not fined for missing the 24 hour early warning. The duty itself stays, and so do the 72 hour and final reports (Art. 64(10)(a), corrected text).")
    elif manufacturer and a["size"] == "unknown":
        ask("Which size class is the company, linked companies included?")
    if r["scope"] == "in" and r["open_questions"]:
        r["scope"] = "in, details open"
    return r


def show(r):
    print(f"{r['product']}: {r['scope'].upper()}")
    print(f"Compared with the calendar on {r['checked_for']}. Start of reporting: {r['reporting_from'] or 'UNCHECKED'}. "
          f"General start: {r['main_from'] or 'UNCHECKED'}.")
    if r["read_first"]:
        print("Read in the act and pass:")
        for line in r["read_first"]:
            print("  - " + line)
    for label, key in (("Role", "role"), ("Class", "class"), ("Conformity route", "route")):
        if r[key]:
            print(f"{label}: {r[key]}")
    for label, key in (("Why", "reasons"), ("Applies today", "now"), (f"Applies later (from {r['main_from']} unless said otherwise)" if r["main_from"] else "Applies later", "later"),
                       ("Start UNCHECKED: compare the date in the act with today", "unchecked"),
                       ("Open questions, counted against you until answered", "open_questions"), ("Notes", "notes")):
        if r[key]:
            print(f"\n{label}:")
            for line in r[key]:
                print("  - " + line)
    print("\nDraft for a lawyer. Not a legal opinion.")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("questions", help="list the questions and allowed answers")
    p = sub.add_parser("start", help="write an answers file with every question set to unknown")
    p.add_argument("file")
    p = sub.add_parser("classify", help="classify the product in an answers file")
    p.add_argument("file")
    p.add_argument("--reporting-from", metavar="DATE", help="start of the reporting duty of Art. 14, as read in Art. 71(2)")
    p.add_argument("--main-from", metavar="DATE", help="general start of the regulation, as read in Art. 71(2)")
    p.add_argument("--on", help="day to compare with, YYYY-MM-DD, default today")
    p.add_argument("--json", action="store_true", help="machine-readable output")
    args = parser.parse_args()

    if args.command == "questions":
        for key, spec, text in QUESTIONS:
            print(f"{key}: {text}")
            if isinstance(spec, dict):
                for value, meaning in spec.items():
                    print(f"    {value}" + (f": {meaning}" if meaning else ""))
            elif not isinstance(spec, str):
                print("    " + " | ".join(spec))
        return
    if args.command == "start":
        if os.path.exists(args.file):
            stop(f"{args.file} exists. Edit it, or choose another name")
        blank = {k: ("" if k == "product" else "unknown") for k, _, _ in QUESTIONS}
        folder = os.path.dirname(args.file)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(args.file, "w", encoding="utf-8") as handle:
            json.dump(blank, handle, indent=2, ensure_ascii=False)
            handle.write("\n")
        print(f"Wrote {args.file}. Run 'questions' for the allowed answers.")
        return
    def day(value, name):
        try:
            return datetime.date.fromisoformat(value) if value is not None else None
        except ValueError:
            stop(f"{name} must be YYYY-MM-DD")
    on = day(args.on, "--on") or datetime.date.today()
    reporting, main_from = day(args.reporting_from, "--reporting-from"), day(args.main_from, "--main-from")
    if reporting and main_from and reporting > main_from:
        stop("--reporting-from is later than --main-from. Read Art. 71(2) again: the two may be swapped")
    result = classify(load(args.file), on, reporting, main_from)
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        show(result)


if __name__ == "__main__":
    main()
