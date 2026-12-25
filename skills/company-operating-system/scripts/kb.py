#!/usr/bin/env python3
"""Create and check a small company knowledge base of plain Markdown files.

Two commands:

  init   Create the skeleton in a folder. Never overwrites an existing file.
  check  Read the folder and report: pages without an owner or a checked date,
         pages not checked for a long time, pages the home page does not link to,
         and lines that look like passwords, keys or other secrets.

Works on local files only. Sends nothing anywhere. `check` changes nothing.

Examples:
    python3 scripts/kb.py init knowledge-base --company "Clinic Calendar" --owner "Freya" --dry-run
    python3 scripts/kb.py init knowledge-base --company "Clinic Calendar" --owner "Freya"
    python3 scripts/kb.py check knowledge-base --stale-days 120
"""
import argparse
import os
import re
import sys
from datetime import date

HEADER_LINES = 12
OWNER_RE = re.compile(r"^\s*(?:\*\*)?Owner(?:\*\*)?\s*:\s*(.+?)\s*$", re.IGNORECASE)
CHECKED_RE = re.compile(r"^\s*(?:\*\*)?Checked(?:\*\*)?\s*:\s*(\d{4}-\d{2}-\d{2})", re.IGNORECASE)
LINK_RE = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")

SECRET_PATTERNS = [
    ("private key block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("AWS access key id", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("API key or token", re.compile(r"\b(?:sk|pk|rk)_(?:live|test)_[0-9A-Za-z]{16,}\b")),
    ("API key or token", re.compile(r"\bsk-[A-Za-z0-9_\-]{20,}\b")),
    ("GitHub token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b")),
    ("Slack token", re.compile(r"\bxox[abprs]-[A-Za-z0-9\-]{10,}\b")),
    ("JSON web token", re.compile(r"\beyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{5,}\b")),
    ("password or secret written out", re.compile(
        r"(?i)\b(?:password|passwort|hasło|haslo|mot de passe|wachtwoord|parool|passwd|pwd|secret|api[_ -]?key|token)\b\s*[:=]\s*[\"'`]?(?!<)[^\s\"'`<>|]{6,}")),
    ("URL with credentials", re.compile(r"\b[a-z][a-z0-9+.\-]*://[^\s/:@]+:[^\s/@]+@")),
    ("IBAN", re.compile(r"\b[A-Z]{2}\d{2}(?: ?[A-Z0-9]{4}){3,7}(?: ?[A-Z0-9]{1,4})?\b")),
]
# Phrases that say where a secret lives instead of giving it.
ALLOW_HINTS = re.compile(r"(?i)password manager|menedżer haseł|passwortmanager|in the vault|stored in|see the|never|do not|no passwords|placeholder|\.\.\.|xxxx")


def skeleton(company, owner, today):
    head = f"Owner: {owner}\nChecked: {today}\n"
    return {
        "README.md": f"""# {company}: knowledge base

{head}
One folder the whole team can open. Every page starts with its owner and the date it was last checked. If you ask the same thing twice, the answer becomes a page here.

## Start here

- [How we work](how-we-work.md): who decides what, spending limits, what we are not doing now, the weekly meeting
- [What we do, for whom, and this quarter's goal](company/what-we-do.md)
- [Decision log](decisions.md)
- [Not now](not-now.md)

## Customers

- [Offer and prices](customers/offer-and-prices.md)
- [The five most common customer questions](customers/common-questions.md)

## How to

- [Template for a how-to page](how-to/_template.md)

## Running the company

- [Accounts and services](company/accounts-and-services.md): purpose, who pays, who has access. No passwords
- [Weekly updates](updates/README.md)
- [For new people: your first week](company/first-week.md)

## Rules of this folder

1. A page title is a question or an action.
2. Owner and checked date at the top of every page.
3. A fact that can expire (a price, a limit, a deadline) carries its source and date.
4. No passwords, keys, ID scans, contracts, pay or health information here. See [what stays out](company/what-stays-out.md).
5. Two pages that disagree: flag it at the top of both; the owner settles it.
6. Outdated pages move to [archive](archive/README.md). Assistants do not read the archive.
""",
        "AGENTS.md": f"""# Instructions for AI assistants reading this folder

{head}
This folder is the knowledge base of {company}. People wrote it for people; you may read it to answer questions and to draft pages.

- Start at `README.md`. Read `how-we-work.md` before proposing any action.
- Every page has an owner and a checked date. If the date is older than 120 days, say so when you use the page.
- A fact with a source and date is to be quoted with them. Do not repeat a price, limit or deadline without its date.
- Do not read or quote anything under `archive/`. It is outdated on purpose.
- If two pages disagree, do not choose. Report both and name the owners.
- Never write passwords, keys, personal data of customers or employees, pay, contracts or health information into this folder, and do not ask for them.
- Draft changes as proposals. A person follows a new how-to page step by step before it counts as checked; only then is the checked date updated.
- Decisions are made by the owners named in `how-we-work.md`, not by you.
""",
        "how-we-work.md": f"""# How we work

{head}
Paste the two-page document here (the skill's `assets/how-we-work.md` is the outline).
""",
        "decisions.md": f"""# Decision log

{head}
Newest first. Four lines per decision.

## <YYYY-MM-DD>: <the decision in one sentence>

- **Why:** <the reason and the evidence>
- **What we rejected:** <the alternative, and why not>
- **Who decided:** <owner>, after asking <whom>
- **When we return to it:** <date, or the event that reopens it>
""",
        "not-now.md": f"""# Not now

{head}
Things we have decided not to do this quarter. Reviewed once a quarter; an entry without a review date is removed.

| What | Who asked | Why not now | What they can do meanwhile | Review on |
|---|---|---|---|---|
| | | | | |
""",
        "company/what-we-do.md": f"""# What we do, for whom, and this quarter's goal

{head}
- **What we do, in one sentence:**
- **For whom:**
- **What we refuse:**
- **Goal for this quarter (one number, one date):**
""",
        "company/accounts-and-services.md": f"""# Accounts and services

{head}
No passwords here. They live in the password manager.

| Service | What for | Registered to (company account) | Who pays, how much | Who has access | Holds customer data? | Review on |
|---|---|---|---|---|---|---|
| | | | | | | |
""",
        "company/first-week.md": f"""# For new people: your first week

{head}
1. Read [how we work](../how-we-work.md) and [what we do](what-we-do.md).
2. Your accounts: see [accounts and services](accounts-and-services.md); ask the owner for access.
3. Your first task: <a small one that can be finished this week>.
4. Do one recurring job using only its how-to page. Note every point where you had to ask, and fix the page.
5. Conversations: after one week, two weeks and one month, with <name>.
""",
        "company/what-stays-out.md": f"""# What stays out of this folder

{head}
| Never here | Where it lives | Who can open it |
|---|---|---|
| Passwords, API keys, recovery codes | The password manager | As set per entry |
| Customers' personal data, exports, support transcripts with names | The product and the CRM | Those who need it for their work |
| Employment contracts, pay, performance notes, sick notes, ID scans | A restricted HR location | One or two people |
| Candidate CVs and interview notes | The restricted recruitment folder, until their deletion date | Interviewers |
| Bank details, signed contracts | The accountant's and the legal folder | Founders |

If you find any of these here: remove it, change the secret if it was one, and tell the owner of the page.
""",
        "customers/offer-and-prices.md": f"""# Offer and prices

{head}
| Plan | Price | Includes | Valid from | Source |
|---|---|---|---|---|
| | | | | |
""",
        "customers/common-questions.md": f"""# The five most common customer questions

{head}
## 1. <question in the customer's words>

Answer: <..>

Last asked: <date>. If the answer changes, change it here first.
""",
        "how-to/_template.md": f"""# How to <do one thing>

{head}
When you need this: <the situation>

1. <step someone can follow without asking>
2. <step>
3. <step>

What you may decide alone: <limit>
Exception: <case>, then ask <name>.

Tested by: <someone other than the author>, on <date>.
""",
        "updates/README.md": f"""# Weekly updates

{head}
One file per week, named `YYYY-MM-DD.md`, written by <name> before the weekly meeting.

1. The number for this quarter's goal: last week, this week.
2. What we learned from customers.
3. What is blocked, and who can unblock it.
4. Bad news that should be said today.
5. Decisions made (also added to the [decision log](../decisions.md)).
""",
        "archive/README.md": f"""# Archive

{head}
Outdated pages move here with the date and the reason at the top. Nothing in this folder is current. Assistants are told not to read it.
""",
    }


def cmd_init(args):
    root = args.folder
    today = date.today().isoformat()
    files = skeleton(args.company, args.owner, today)
    created, skipped = [], []
    for rel, text in files.items():
        path = os.path.join(root, rel)
        if os.path.exists(path):
            skipped.append(rel)
            continue
        created.append(rel)
        if args.dry_run:
            continue
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "x", encoding="utf-8") as handle:
            handle.write(text)
    verb = "Would create" if args.dry_run else "Created"
    print(f"{verb} {len(created)} file(s) in {root}:")
    for rel in created:
        print(f"  + {rel}")
    if skipped:
        print(f"Left untouched, already there ({len(skipped)}):")
        for rel in skipped:
            print(f"  = {rel}")
    if args.dry_run:
        print("Dry run: nothing was written.")
    else:
        print("Next: fill in how-we-work.md, then run `check`.")


def md_files(root):
    for base, dirs, names in os.walk(root):
        dirs[:] = sorted(d for d in dirs if not d.startswith("."))
        for name in sorted(names):
            if name.lower().endswith(".md"):
                yield os.path.join(base, name)


def cmd_check(args):
    root = args.folder
    if not os.path.isdir(root):
        sys.exit(f"{root} is not a folder.")
    today = date.today()
    pages = list(md_files(root))
    if not pages:
        sys.exit(f"No Markdown files in {root}.")
    home = os.path.join(root, "README.md")
    no_owner, no_date, stale, secrets, placeholders = [], [], [], [], []
    linked = set()
    current = 0
    for path in pages:
        rel = os.path.relpath(path, root)
        in_archive = rel.split(os.sep)[0] == "archive"
        try:
            with open(path, encoding="utf-8", errors="replace") as handle:
                lines = handle.read().splitlines()
        except OSError as err:
            print(f"Cannot read {rel}: {err.strerror}")
            continue
        for number, line in enumerate(lines, start=1):
            for label, pattern in SECRET_PATTERNS:
                if pattern.search(line) and not ALLOW_HINTS.search(line):
                    secrets.append((rel, number, label))
                    break
        for target in LINK_RE.findall("\n".join(lines)):
            if "://" in target or target.startswith("mailto:"):
                continue
            linked.add(os.path.normpath(os.path.join(os.path.dirname(path), target)))
        if in_archive:
            continue
        current += 1
        owner = checked = None
        for line in lines[:HEADER_LINES]:
            m = OWNER_RE.match(line)
            if m and owner is None:
                owner = m.group(1)
            m = CHECKED_RE.match(line)
            if m and checked is None:
                checked = m.group(1)
        if not owner or owner.startswith("<"):
            no_owner.append(rel)
        if not checked:
            no_date.append(rel)
        else:
            try:
                age = (today - date.fromisoformat(checked)).days
                if age > args.stale_days:
                    stale.append((rel, checked, age))
            except ValueError:
                no_date.append(rel)
        body = "\n".join(lines)
        if os.path.basename(path) != "_template.md" and body.count("<..>") + body.count("<name>") >= 3:
            placeholders.append(rel)

    unlinked = []
    if os.path.exists(home):
        # Follow links from the home page through linked pages.
        reach, queue = set(), [os.path.normpath(home)]
        link_map = {}
        for path in pages:
            with open(path, encoding="utf-8", errors="replace") as handle:
                text = handle.read()
            link_map[os.path.normpath(path)] = {
                os.path.normpath(os.path.join(os.path.dirname(path), t))
                for t in LINK_RE.findall(text) if "://" not in t and not t.startswith("mailto:")
            }
        while queue:
            node = queue.pop()
            if node in reach:
                continue
            reach.add(node)
            queue.extend(link_map.get(node, ()))
        for path in pages:
            rel = os.path.relpath(path, root)
            if rel.split(os.sep)[0] == "archive" or rel in ("README.md", "AGENTS.md"):
                continue
            if os.path.normpath(path) not in reach:
                unlinked.append(rel)

    print(f"# Knowledge base check: {root} ({today.isoformat()})")
    print()
    print(f"Pages: {current} current, {len(pages) - current} in archive.")
    print()

    def section(title, rows, fmt, why):
        print(f"## {title}: {len(rows)}")
        if rows:
            print(why)
            for row in rows:
                print("- " + fmt(row))
        print()

    section("Possible secrets", secrets, lambda r: f"{r[0]} line {r[1]}: {r[2]}",
            "Remove them, move them to the password manager, and change any real secret: it must be treated as exposed. The matching text is not printed here on purpose.")
    section("No owner", no_owner, str, "When things change, nobody will fix a page without an owner. Add `Owner: <name>` in the first lines.")
    section("No checked date", no_date, str, "Add `Checked: YYYY-MM-DD` in the first lines, after someone has followed the page.")
    section(f"Not checked for more than {args.stale_days} days", stale, lambda r: f"{r[0]}: checked {r[1]}, {r[2]} days ago",
            "The owner follows the page again, then updates the date or moves the page to archive/.")
    section("Not reachable from the home page", unlinked, str, "A page nobody can find is not read. Link it from README.md or from a page that is linked there.")
    section("Still mostly placeholders", placeholders, str, "Fill in or delete. An empty page teaches people that the folder is not kept.")
    if not os.path.exists(home):
        print("There is no README.md home page. Create one that lists all the others.")
        print()
    if current > args.max_pages:
        print(f"{current} pages. Start with ten; more than {args.max_pages} is hard to keep current in a small team. Archive what nobody opened this quarter.")
        print()
    problems = len(secrets) + len(no_owner) + len(no_date) + len(stale) + len(unlinked)
    print("This check looks for patterns. It cannot tell whether a page is true, and it cannot see personal data written in plain sentences: a person reads for that.")
    return 1 if (secrets or (args.strict and problems)) else 0


def main():
    p = argparse.ArgumentParser(
        description="Create and check a small company knowledge base of plain Markdown files. Local files only; nothing is sent anywhere.")
    sub = p.add_subparsers(dest="command", required=True)
    i = sub.add_parser("init", help="create the skeleton; never overwrites an existing file")
    i.add_argument("folder", help="folder to create the knowledge base in")
    i.add_argument("--company", default="<Company>", help="company name for the page titles")
    i.add_argument("--owner", default="<name>", help="first owner of every page; change per page afterwards")
    i.add_argument("--dry-run", action="store_true", help="show what would be created and write nothing")
    i.set_defaults(func=cmd_init)
    c = sub.add_parser("check", help="report missing owners and dates, stale pages, unlinked pages and possible secrets; changes nothing")
    c.add_argument("folder", help="the knowledge base folder")
    c.add_argument("--stale-days", type=int, default=120, help="report pages not checked for more than this many days; default 120")
    c.add_argument("--max-pages", type=int, default=40, help="warn above this number of current pages; default 40")
    c.add_argument("--strict", action="store_true", help="exit with status 1 on any finding, not only on possible secrets")
    c.set_defaults(func=cmd_check)
    args = p.parse_args()
    code = args.func(args)
    sys.exit(code or 0)


if __name__ == "__main__":
    main()
