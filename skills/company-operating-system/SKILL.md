---
name: company-operating-system
description: Produces a two-page "how we work" document for a company of two to ten people and a knowledge base skeleton created in the founder's repository or workspace. The document settles who decides what, how much anyone may spend without asking, what the team is not doing now, one weekly meeting, written updates and what counts as urgent. The knowledge base is a small folder of pages with an owner and a date, a decision log, rules that let an AI assistant read it safely, a first-week page for onboarding and a checker for stale pages and leaked secrets. Use when a founder says "everything goes through me", "who decides this", "do we need a process", "how much can people spend", "how do I say no to feature requests", "we need a wiki", "set up a knowledge base", "document how we work" or "what goes in an investor update". Not for the agreement between founders, use `founders-agreement`. Not for hiring or dismissal, use `first-hire`. Not for a founder conflict, use `cofounder-conflict`.
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: team
---

# Company operating system

<!-- review:start -->
> **Review required.** This skill makes a base to work from, not a document ready to use, and it does not replace a lawyer and an accountant or tax adviser. Never call a result final, safe, compliant or ready to sign. Keep the draft status line at the top of each document until the founder names who reviewed it and when.
>
> **End every reply that has a legal, tax or accounting side with this note**, in the founder's language, also when you only answer a question and write no file. Fill in the brackets:
>
> - English: "This is a starting point, not legal or tax advice and not a document ready to use. Confirm it with a lawyer and an accountant or tax adviser in [country] before you publish, sign, file or pay. Ask first about: [the points that matter most here]."
> - Polish: "To baza do dalszej pracy, a nie porada prawna ani podatkowa i nie dokument gotowy do użycia. Potwierdź to z prawnikiem oraz księgowością lub doradcą podatkowym ([kraj]), zanim coś opublikujesz, podpiszesz, złożysz lub zapłacisz. Zapytaj najpierw o: [najważniejsze punkty]."
>
> **Check the law on the day.** This skill gives rules, article numbers and places, not the state of the law today. Before you rely on a rule, open its text through `references/official-sources.md`, see whether it applies and since when, and write the page and the day into the result.
<!-- review:end -->

The founder leaves with two things in use: a "how we work" document of two pages that the whole team has agreed to, and a knowledge base of about ten pages in a folder the company owns, with a decision log and a page for the next person who joins. This skill refuses to write a handbook of fifty pages, to copy a large company's rules, and to put passwords, customer data or HR records into the knowledge base.

## Ground rules

1. **Work in the founder's language.** Reply in the language they write in. Write documents in the language of the market they are for.
2. **Europe first.** Ask which country the company and its customers are in before anything that depends on law, tax or money. Amounts in euro unless the country section says otherwise. Never present US practice as the default.
3. **Known, assumed, unknown.** Mark every important statement as one of the three. An assumption is never written as a fact.
4. **Say the uncomfortable thing.** If the evidence says stop, wait or start over, say so first and plainly, then show the evidence.
5. **Nothing invented.** No made-up numbers, quotes, customers, statistics, legal provisions or links. If you cannot support it, say what to check and where.
6. **Nothing stale.** Laws, rates, fees, deadlines, prices, programme terms and platform rules change, so this skill gives the rule and the place to read it, not today's state. Before you say that a rule applies now, or name a current figure, open the official page and say where and when you read it. If you cannot open it, give the link and say the point is unchecked.
7. **A base, not a finished document.** Everything here is general information and working material, not legal, tax, financial or medical advice, and never ready to use as it is. Whenever an answer has a legal, tax or accounting side, a short answer in chat included, end it with a note in the founder's language: this is a starting point, a lawyer, tax adviser or accountant in the right country must confirm it before they publish, sign, file or pay, and these are the points to ask about.
8. **Protect people's data.** Do not put customers' or employees' personal data, secrets or credentials into prompts, searches or files you publish.
9. **Do the work.** Ask at most five questions, then produce the result. Prefer a finished draft with marked gaps over a list of things the founder could do.

## Before you start

Read, if they exist: `startup/brief.md`, `startup/decisions.md` (it becomes the seed of the decision log), `startup/founders/` (the founders' agreement already settles some decisions; do not contradict it), `startup/team/` (roles), `startup/numbers/` (monthly costs, to size the spending limit) and anything in `startup/operations/`. Look at the project itself: is there a repository, a `docs/` folder, an existing wiki, an `AGENTS.md` or similar file for assistants? Build on what is there.

Ask only what the files do not answer, five questions at most:

1. How many people work in the company, and who looks after what today (product, sales, money, support)?
2. What went wrong that made you ask: a decision that waited, two different promises to a customer, a purchase nobody knew about, a question asked for the third time?
3. What is the one goal for this quarter, as a number and a date?
4. Where should the knowledge base live: a repository with text files, or shared documents (which tool)? Is that account owned by the company?
5. If you vanished for two weeks, which five questions would the team ask on the first day?

A solo founder gets a shorter version: the decision log, the "not now" list, the spending rule for themselves, and the knowledge base. Say so and skip the meeting and decision rights. A team above about ten people needs more than this skill gives; say that too.

## Workflow

1. **Name the problem before the cure.** From question 2, write one or two sentences on what actually hurts. Every rule in the document must answer a problem that has happened at least twice; the cookbook's rule is to add a rule when the problem comes back a second time. Load `references/what-not-to-formalise.md` and tell the founder what you will leave out and why. Done when the founder agrees on the two or three problems the document must solve.

2. **Decision rights.** Load `references/decisions-and-rhythm.md`. List the areas (product, sales and prices, money and contracts, support, hiring) and give each exactly one owner. The owner asks others, decides alone and writes down why. Sort decisions into three kinds: easy to undo (owner decides at once), hard to undo (owner gathers views and takes a day or two), cannot be undone without others (founders together, in writing: shares, loans, contracts with penalties, and whatever the founders' agreement reserves). Agree what happens when the owners disagree. Done when every area has one name and the three kinds each have two examples from this company.

3. **The spending rule.** Load `references/spending-and-saying-no.md`. Set an amount that needs no approval, separately for a one-off purchase and for a subscription; a shared sheet (what, who, how much, what for, review date); one person who answers on larger amounts by the next day; a monthly review that switches off what nobody uses. Tools that will hold customer or employee data are outside the limit: someone checks the data rules first. Size the amounts from the company's real monthly costs, not from a talk by a founder with other money. Done when the limit is a number and the approver is a name.

4. **The "not now" list.** With the founder, write what the team is not doing this quarter and the reply for a customer and for a teammate who asks. Each entry gets a review date. Done when the list has at least three entries and a quarterly review is in the calendar.

5. **One weekly meeting and written updates.** Thirty minutes, three questions (what did we learn from customers, what is blocked, what bad news should be said today), decisions written down in the meeting. Add a short written update before it so the meeting is for decisions. Load `references/written-updates.md` for the team update and, if there are investors, the investor update. Define what is urgent and how it is reported; everything else waits for an answer the same day. Done when the day, time, writer of the update and the urgent rule are fixed.

6. **Write the two pages.** Build the core with the tool (see Tools), then extend it with `assets/how-we-work.md` to cover decision kinds, updates and where things are written down. Two pages at most. Save to `startup/operations/how-we-work.md`. Read it aloud to the founder's own made-up test: the last person who joined wants a €25 tool; can they tell from the page what to do? Done when the answer is yes and each co-founder has confirmed the page.

   If a page states something the law requires (written terms, working time, monitoring, personal data), open the article through `references/official-sources.md` and write the page and the day next to it. Do not state it from memory.

7. **Create the knowledge base skeleton.** Load `references/knowledge-base.md`. Choose the place: text files in a repository, or shared documents; one place only. For text files, run the script first with `--dry-run`, show the founder the list, then create it (see Tools). It never overwrites existing files. For shared documents, create the same structure by hand from the reference. The folder must sit on a company-owned account. Done when the home page lists every other page and the "what stays out" page is in place.

8. **Fill the first ten pages.** In this order: how we work (paste from step 6); what we do, for whom and the quarter's goal; accounts and services (purpose, who pays, who has access, no passwords); offer and prices; the five most common customer questions; one how-to page for a job that comes back every week; the decision log with its first three entries taken from `startup/decisions.md`; not now; the first-week page; what stays out. Draft from what the founder tells you and from the workspace; mark every gap. A how-to page counts as checked only after someone other than its author has done the job from it. Done when the cookbook checklist (see Tools) shows items 1 to 9 ticked.

9. **Make it readable for an AI assistant, safely.** Keep the `AGENTS.md` the script wrote (or add its rules to the existing one): facts carry source and date, contradictions are flagged for a person, the archive is not read, no personal data or secrets go in. Before any assistant is connected to pages about customers or employees, send the founder to `ai-for-founders` and `privacy-policy`. Done when the rules are in the folder and the founder knows which pages an assistant must not see.

10. **Test and set the upkeep.** Someone else does one job using only its page; every point where they had to ask is fixed. Run the checker (see Tools) and clear its findings; any real secret found is changed, not only deleted. Put a quarterly review in the calendar: each owner re-reads their pages, the "not now" list is reviewed, stale pages move to the archive. Append to `startup/decisions.md` that the rules were adopted and when they will be reviewed.

## Tools

Run from this skill's folder. Pass the founder's own answers.

```bash
# Working rules on one page (text builder)
python3 scripts/cookbook_tool.py show how-you-work
python3 scripts/cookbook_tool.py run how-you-work goal="..." owners="..." limit="..." approver="..." no="..." meeting="..." urgent="..."

# A knowledge base in the first week (checklist; pass the numbers of the finished items)
python3 scripts/cookbook_tool.py show company-knowledge-base
python3 scripts/cookbook_tool.py run company-knowledge-base done=1,2,3,4

# Knowledge base skeleton and checker (own script; local files only, sends nothing anywhere)
python3 scripts/kb.py --help
python3 scripts/kb.py init <path-in-the-founder's-project>/knowledge-base --company "<name>" --owner "<name>" --dry-run
python3 scripts/kb.py init <path-in-the-founder's-project>/knowledge-base --company "<name>" --owner "<name>"
python3 scripts/kb.py check <path-in-the-founder's-project>/knowledge-base --stale-days 120
```

Tool ids used: `how-you-work`, `company-knowledge-base`. `kb.py init` creates 14 small files and never overwrites; always run it with `--dry-run` first and get the founder's agreement on the location, because it writes into their project. `kb.py check` changes nothing; it reports pages without an owner or date, pages not checked for 120 days, pages the home page does not reach, and lines that look like secrets (without printing them). It cannot see personal data written in plain sentences; a person reads for that. If Python is not available, read `tools/<id>.json` and build the folder by hand from `references/knowledge-base.md`.

## Output

| File | Outline |
|---|---|
| `startup/operations/how-we-work.md` | Two pages: goal for the quarter; who decides what; three kinds of decision; purchases; not now; the weekly meeting and the written update; urgent matters; where things are written down; review date |
| `startup/operations/problems.md` | The two or three problems the rules answer, and what was deliberately left out |
| `<project>/knowledge-base/` (or the chosen workspace) | `README.md` home page; `AGENTS.md`; `how-we-work.md`; `decisions.md`; `not-now.md`; `company/` (what we do, accounts and services, first week, what stays out); `customers/` (offer and prices, common questions); `how-to/` (template and the first page); `updates/`; `archive/` |
| `startup/operations/investor-update-template.md` | Only if there are investors: the outline from `references/written-updates.md` |

Append to `startup/decisions.md`: the adoption of the rules, the spending limit, the owners, and the review date.

## Quality bar

- Does the how-we-work document fit on two pages?
- Does every area have exactly one owner, by name?
- Is the spending limit a number, with a separate one for subscriptions and a named approver who answers by the next day?
- Does every rule answer a problem that has already happened, and is what was left out written down?
- Could the last person who joined buy a €25 tool, or refund a customer, from the pages alone?
- Does every knowledge base page start with an owner and a checked date, and is every page reachable from the home page?
- Are there about ten pages, not fifty?
- Does the checker find no possible secrets, and has a person looked for customer and employee data?
- Is the folder on a company-owned account, in one place only?
- Is a quarterly review in the calendar?
- If a page states a legal duty, does it name the article, the official page and the day it was read?

## When to bring in a specialist

- **Lawyer:** when the document would change who may sign contracts, take loans or issue shares. Those powers come from the articles of association and the founders' agreement, not from a how-we-work page. Bring both documents.
- **Employment lawyer:** before the rules become binding work regulations for employees, before monitoring of work or tools is introduced, and before performance notes are kept in any system. Some countries require written work rules or consultation with employee representatives above a certain size. Bring the draft and the headcount.
- **Data protection adviser:** before an AI assistant or any new tool is connected to pages or systems that hold customer or employee data, and before the knowledge base is opened to people outside the company. Bring the list of pages and tools.
- **Accountant:** to confirm how purchases under the spending rule are documented (invoices in the company's name, who may use the company card).

## Related skills

- `founders-agreement`: decisions between founders, vesting, deadlock.
- `cofounder-conflict`: when the problem is the relationship, not the rules.
- `first-hire`: the role sheet and onboarding that use these pages.
- `launch-readiness`: the accounts the company should own, backups and access.
- `ai-for-founders` and `skill-authoring`: what to hand to an assistant and how to write skills that read the knowledge base.
- `privacy-policy` and `data-processing-agreement`: customer data in tools and assistants.
- `data-map-and-vendors`: which tools receive customer or employee data.
- `fundraising-strategy`: who the investor update is for.
- `runway-and-unit-economics`: the monthly costs behind the spending limit.
- `customer-support`: shared inbox and rota.
- `incident-and-breach-response`: roles and plan for a bad day.

## Sources

Built on these Japonics Startup Cookbook articles, where the founder can read the human version and use the same tools in the browser:

- [How you work: decisions, purchases, saying no](https://japonics.io/startups/cookbook/how-you-work)
- [A company knowledge base](https://japonics.io/startups/cookbook/company-knowledge-base)

Method, in our own words: Kevin Hale's Y Combinator Startup School talk "How to Work Together"; the Startup School 2026 talks by Max Hodak, Max Junestrand and Garry Tan; Paul Graham's "Maker's Schedule, Manager's Schedule"; Amazon's 2015 letter to shareholders on reversible and irreversible decisions; 37signals' guide "How we communicate"; GitLab's handbook as an example of a company that writes things down (an example to learn from, not to copy: it is the work of a company of thousands). These come from US companies, some of them very large; `references/what-not-to-formalise.md` says what a team of five in Europe should take and leave. The full list with what each source contributed is in `references/sources.md`.

Japonics builds software for startups. Nothing in this skill requires any particular tool: a folder of text files is enough.
