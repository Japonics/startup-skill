#!/usr/bin/env python3
"""Creates and checks a security.txt file (RFC 9116). Offline.

    python3 scripts/security_txt.py create --contact mailto:security@example.eu \\
        --policy https://example.eu/security --canonical https://example.eu/.well-known/security.txt \\
        --languages en,pl --days 330 --out startup/legal/cra/security.txt
    python3 scripts/security_txt.py check public/.well-known/security.txt

Publish it at https://<your domain>/.well-known/security.txt, as text/plain, over
HTTPS. The check reads the file only: whether the mailbox works and the links
open, you test by hand. Standard library only, Python 3.9+.
"""
import argparse
import datetime
import os
import re
import sys
from urllib.parse import urlsplit

FIELDS = {"contact": "Contact", "expires": "Expires", "encryption": "Encryption", "acknowledgments": "Acknowledgments",
          "preferred-languages": "Preferred-Languages", "canonical": "Canonical", "policy": "Policy", "hiring": "Hiring", "csaf": "CSAF"}
ONCE = ("expires", "preferred-languages")
URIS = ("contact", "encryption", "acknowledgments", "canonical", "policy", "hiring", "csaf")
LANGUAGE = re.compile(r"^[A-Za-z]{2,8}(-[A-Za-z0-9]{1,8})*$")
STAMP = re.compile(r"^\d{4}-\d{2}-\d{2}[Tt]\d{2}:\d{2}:\d{2}(\.\d+)?([Zz]|[+-]\d{2}:\d{2})$")


def parse_stamp(value):
    if not STAMP.match(value):
        return None
    text = value.upper().replace("Z", "+00:00")
    text = re.sub(r"\.\d+", "", text)
    try:
        return datetime.datetime.fromisoformat(text)
    except ValueError:
        return None


def uri_problem(name, value):
    if re.search(r"\s", value):
        return "contains a space"
    parts = urlsplit(value)
    scheme = parts.scheme.lower()
    if name == "contact":
        if scheme == "mailto":
            return None if re.match(r"^[^@\s]+@[^@\s]+\.[^@\s.]+$", parts.path) else "is not a complete email address"
        if scheme == "tel":
            return None if re.match(r"^\+?[0-9().-]{5,}$", parts.path) else "is not a phone number"
        if not scheme:
            return "needs a scheme: mailto:, tel: or https://"
    if scheme == "http":
        return "must use https://, a web address over http is not allowed"
    if scheme == "https":
        return None if parts.netloc else "has no host name"
    if name == "encryption" and scheme in ("dns", "openpgp4fpr"):
        return None
    return "needs an https:// address" if name != "contact" else "has an unusual scheme"


def check(text, now):
    errors, warnings, seen = [], [], {}
    if text.startswith("\ufeff"):
        errors.append("The file starts with a byte order mark. Save as plain UTF-8.")
        text = text.lstrip("\ufeff")
    lines = text.splitlines()
    signed = bool(lines) and lines[0].startswith("-----BEGIN PGP SIGNED MESSAGE-----")
    if signed:
        body, started = [], False
        for line in lines[1:]:
            if line.startswith("-----BEGIN PGP SIGNATURE-----"):
                break
            if not started:
                started = line.strip() == ""
                continue
            body.append(line[2:] if line.startswith("- ") else line)
        lines = body
        warnings.append("Signed file: the signature itself is not verified here.")
    for number, line in enumerate(lines, 1):
        if not line.strip() or line.startswith("#"):
            continue
        if ":" not in line:
            errors.append(f"Line {number} is neither a comment (#) nor 'Field: value'.")
            continue
        name, value = line.split(":", 1)
        name, value = name.strip().lower(), value.strip()
        if name not in FIELDS:
            hint = " The RFC spells it Acknowledgments." if name == "acknowledgements" else ""
            warnings.append(f"Line {number}: unknown field '{name}'. Readers ignore it.{hint}")
            continue
        if not value:
            errors.append(f"Line {number}: {FIELDS[name]} is empty.")
            continue
        seen.setdefault(name, []).append(value)
        if name in URIS:
            problem = uri_problem(name, value)
            if problem:
                errors.append(f"Line {number}: {FIELDS[name]} {problem}.")
    if "contact" not in seen:
        errors.append("No Contact field. At least one is required.")
    for name in ONCE:
        if len(seen.get(name, [])) > 1:
            errors.append(f"{FIELDS[name]} appears more than once.")
    if "expires" not in seen:
        errors.append("No Expires field. It is required.")
    else:
        moment = parse_stamp(seen["expires"][0])
        if moment is None:
            errors.append("Expires is not a full date and time such as 2027-11-30T22:59:00Z.")
        elif moment <= now:
            errors.append("Expires is in the past: readers should not use the file.")
        else:
            left = (moment - now).days
            if left > 366:
                warnings.append("Expires is more than a year away. The RFC recommends less than a year.")
            if left < 30:
                warnings.append(f"Expires in {left} days. Renew it.")
    for value in seen.get("preferred-languages", [])[:1]:
        bad = [p.strip() for p in value.split(",") if not LANGUAGE.match(p.strip())]
        if bad:
            errors.append("Preferred-Languages has invalid codes: " + ", ".join(repr(b) for b in bad))
    if "canonical" not in seen:
        warnings.append("No Canonical field. Recommended, so that a copy on another address can be recognised.")
    elif not any(urlsplit(v).path == "/.well-known/security.txt" for v in seen["canonical"]):
        warnings.append("No Canonical address ends in /.well-known/security.txt, the place where people look.")
    if "policy" not in seen:
        warnings.append("No Policy field. Link the disclosure policy: the Cyber Resilience Act expects you to have one.")
    return errors, warnings


def create(args, now):
    if args.expires:
        moment = parse_stamp(args.expires)
        if moment is None:
            sys.exit("Error: --expires must look like 2027-11-30T22:59:00Z")
        expires = args.expires
    else:
        if not 1 <= args.days <= 365:
            sys.exit("Error: --days must be between 1 and 365")
        expires = (now + datetime.timedelta(days=args.days)).strftime("%Y-%m-%dT%H:%M:%SZ")
    contacts = [c if ":" in c or "@" not in c else "mailto:" + c for c in args.contact]
    lines = ["# Report a security problem in our products or website"]
    lines += [f"Contact: {c}" for c in contacts]
    lines.append(f"Expires: {expires}")
    for flag, name in (("encryption", "Encryption"), ("acknowledgments", "Acknowledgments")):
        lines += [f"{name}: {v}" for v in getattr(args, flag)]
    if args.languages:
        lines.append("Preferred-Languages: " + ", ".join(p.strip() for p in args.languages.split(",")))
    for flag, name in (("canonical", "Canonical"), ("policy", "Policy"), ("hiring", "Hiring")):
        lines += [f"{name}: {v}" for v in getattr(args, flag)]
    return "\n".join(lines) + "\n"


def report(errors, warnings):
    for line in errors:
        print("ERROR   " + line)
    for line in warnings:
        print("warning " + line)
    print("Valid against the RFC 9116 rules checked here." if not errors else f"{len(errors)} error(s).")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--now", help="date and time to check against, for tests, such as 2026-12-25T00:00:00Z")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("create", help="write a new file")
    p.add_argument("--contact", action="append", required=True, help="email, mailto:, tel: or https:// address, best first; repeatable")
    p.add_argument("--expires", help="full date and time")
    p.add_argument("--days", type=int, default=330, help="days until it expires if --expires is not given, default 330")
    p.add_argument("--languages", help="comma-separated codes, such as en,de")
    for name in ("policy", "canonical", "encryption", "acknowledgments", "hiring"):
        p.add_argument("--" + name, action="append", default=[], help="https:// address; repeatable")
    p.add_argument("--out", help="file to write, default: print")
    p.add_argument("--force", action="store_true", help="overwrite an existing file")
    p = sub.add_parser("check", help="check a file")
    p.add_argument("file")
    args = parser.parse_args()
    now = datetime.datetime.now(datetime.timezone.utc)
    if args.now:
        now = parse_stamp(args.now)
        if now is None:
            sys.exit("Error: --now must look like 2026-12-25T00:00:00Z")
    if args.command == "create":
        text = create(args, now)
        errors, warnings = check(text, now)
        if errors:
            report(errors, warnings)
            sys.exit("Nothing written.")
        if args.out:
            if os.path.exists(args.out) and not args.force:
                sys.exit(f"Error: {args.out} exists. Use --force to overwrite")
            folder = os.path.dirname(args.out)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(args.out, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(text)
            print(f"Wrote {args.out}")
            report(errors, warnings)
        else:
            print(text, end="")
        return
    try:
        with open(args.file, encoding="utf-8") as handle:
            text = handle.read()
    except (OSError, UnicodeDecodeError) as error:
        sys.exit(f"Error: cannot read {args.file}: {error}")
    errors, warnings = check(text, now)
    report(errors, warnings)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
