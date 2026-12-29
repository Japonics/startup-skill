---
name: corporate-compliance
description: Sorts the standing legal duties of a small European company by size and activity, then produces the obligations register, a dated calendar and only the documents it needs, in English or Polish. Covers annual accounts resolution, beneficial owner record, signing authority matrix, conflict of interest declaration, gifts and bribery rule, whistleblowing procedure, sanctions and export check, contract, insurance and retention registers. Use when a founder asks "what compliance documents does our company need", "are we covered by NIS2 or CSRD", "do we need a whistleblowing procedure", "approve the annual accounts", "zatwierdzenie sprawozdania", "CRBR", "UBO register", "who may sign", or an investor asks for corporate records. Not for a product or website before launch (use `launch-compliance-check`), not for registering a company (use `company-formation`), not for checking existing website documents (use `legal-docs-audit`), not for tax (use `startup-taxes-europe`).
license: MIT
metadata:
  author: Japonics
  version: "1.0.0"
  knowledge-date: "2026-12-27"
  stage: founders
---

# Corporate compliance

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

The founder leaves with a short list of what this company must do, a longer list of what it can ignore and why, dates for the year, and the few documents that are really needed, ready for a lawyer. The value is in the second list: small companies waste money on policies written for groups and forget the resolution that approves last year's accounts. This skill does not declare a company compliant, does not file anything and does not decide open legal questions: those go to a named specialist.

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

1. Read `startup/brief.md`, `startup/decisions.md`, `startup/company/` (form, share register, resolutions), and if they exist `startup/contracts/`, `startup/funding/`, `startup/team/` and `startup/legal/`. Do not ask for anything written there.
2. Ask only what is missing, five questions at most, in one message:
   - Country and legal form, number of shareholders, and does a shareholder hold 25 percent or more, or own shares through another company?
   - How many people work for pay, employees and others, and are there other companies in the group?
   - Last day of the financial year, turnover and balance sheet total, roughly? Were last year's accounts approved and filed?
   - Who are the customers: consumers, companies, public bodies, in which countries? Anything licensed, health data, AI, own encryption?
   - Who asked for this and why now: an investor, a customer, a bank, a letter from an authority?
3. If there is a letter with a deadline, unpaid creditors or an investigation, stop sorting. Go to "When to bring in a specialist" first.
4. References state rules with their article, not today's figures. Before a deadline or a threshold goes into the register, open the text through `references/official-sources.md` and note the page and the day.

## Workflow

### 1. Sort

The script holds no thresholds for audit, NIS2 and sustainability reporting, because they change and differ by country. Print the list of figures to read, open each page it names, and fill the file:

```bash
python3 scripts/obligations.py --country pl --limits-template > startup/compliance/limits.json
```

Write the figures (money in millions) and, in `read`, the article, the page and the day. Leave `null` what you could not open. Then run from this skill's folder with the founder's facts:

```bash
python3 scripts/obligations.py --country pl --employees 6 --shareholders 2 --turnover 0.4 --assets 0.2 --saas --ai --year-end 2026-12-31 --limits startup/compliance/limits.json
```

Without the file the script still sorts everything else and marks those lines "unchecked" with the article and page. `--turnover` and `--assets` are in millions, in the currency the law uses. `--employees` counts everybody who works for pay, in the whole group. Set a flag only for a fact: `--consumers --ai --health --regulated --transport-env --investors --saas --digital --telecom --hardware --exports --crypto --public --related` (`--help` explains each). Leave money figures out if unknown: the script then says what it could not decide.

Load `references/sorting-rule.md` and go through the three lists with the five questions there. Read "does not apply" aloud: a wrong fact shows up there first. If the founder asked for a document that does not apply, say so in the first sentence, give the threshold and the article, and offer the smaller thing that does the job. For the line on the EU regulation on beneficial owners, open Art. 90 of Regulation (EU) 2024/1624, compare the day with today and move the line to "applies" or give it a date. Done when each line has a reason, no line says "unchecked" without a cause, and no "ask" line hides a fact the founder could give today.

### 2. Repair the basics before writing anything new

Check four things for the past, because this is what investors and banks find: were the accounts of every closed year approved and filed; are the beneficial owners in the register the current ones; does the share register agree with the cap table and with the official register; does every contract with an owner or board member have the right signatory and consent. Load `references/annual-cycle.md` for accounts and records and `references/beneficial-owners.md` for owners.

A gap is repaired with a new paper dated today and a late filing, never with an old date. List each gap with what a late step costs or risks, and mark which ones the lawyer must handle.

### 3. Write the register and the calendar

```bash
python3 scripts/obligations.py --country pl --employees 6 --saas --year-end 2026-12-31 --limits startup/compliance/limits.json --format file --company "Example sp. z o.o." --out startup/compliance/compliance-file.json
python3 scripts/document.py check assets/compliance-file.html startup/compliance/compliance-file.json
```

Use `assets/compliance-file.pl.html` for a Polish company. The script writes English rows: translate them into the language of the document. Put a name in every "who" cell, add contracts and policies the founder has, and delete a pointer row only if its reason is recorded. Dates come from the year end by statute; tax dates come from the accountant. Dates are not moved for weekends.

### 4. Prepare only the documents that apply

| Template (English and `.pl.html`) | Prepare when | Form |
|---|---|---|
| `assets/annual-resolution.html` | every year, every company (UK: only if the articles or a dividend need it) | ordinary writing or text form, in the minute book |
| `assets/beneficial-owners.html` | every company, at once and each year | internal record; the filing is online |
| `assets/signing-authority.html` | someone other than the founders can bind or pay, or an investor asks | board decision; powers for others need their own document |
| `assets/conflict-declaration.html` | investors, ten people, or an owner who deals with the company | ordinary writing or email |
| `assets/sanctions-check.html` | first customer outside the EU, unclear owners, own encryption | internal record |
| `assets/integrity-policy.html` | public customers, agents abroad, a contract that asks | board decision, sent to all |
| `assets/whistleblowing-procedure.html` | 50 people; at any size under the EU acts on finance, money laundering, transport safety and the environment (Directive (EU) 2019/1937 Art. 8(4)) | board act after consulting staff where the law says so |

Load `references/people-and-integrity.md` for the last two and for conflicts, `references/sanctions-and-export.md` for the check. Start each with `document.py start`, fill from the founder's facts, leave unknown fields as marked gaps. The Polish versions are drafted under Polish law and share the keys. The English versions are a base for a lawyer in the company's country.

For the annual resolution take the figures from the signed accounts, never from the founder's memory, and check who may vote on what: nobody votes on their own discharge in Poland and Germany.

Then render:

```bash
python3 scripts/document.py render assets/annual-resolution.html startup/compliance/annual-resolution.json --out startup/compliance/annual-resolution --md --notes
```

Markdown is enough to read, correct and discuss. When the founder asks for a file to sign or send, use `--pdf` in place of `--md`; `--docx` makes a Word file if the other side wants one.

A copy with `--notes` goes to the lawyer. Without it, to everyone else. Never fill `_status`.

### 5. Hand over what belongs elsewhere

Some lines point to another skill. Do not write a thin version here: employment papers, health and safety and working time go to `employment-documents`; the record of processing to `data-map-and-vendors`; the product to `launch-compliance-check`, `ai-act-check` or `cyber-resilience-act`; incidents to `incident-and-breach-response`. Name the skill and the reason in the register.

### 6. Set the rhythm and log it

Agree one hour a month after the year end for the accounts, one hour a year to sort again, and the events that trigger it earlier (last section of `references/sorting-rule.md`). Append to `startup/decisions.md`: date, what was found to apply, what was left out and why, who confirms, next review.

## Tools

| Command | Use |
|---|---|
| `python3 scripts/obligations.py --country de --employees 12 --year-end 2026-12-31` | three lists with article, owner, evidence and reason, dates from the year end and the pages to open; `--format json` or `file` |
| `python3 scripts/obligations.py --country de --limits-template` | empty file for the thresholds you read in the law, with article and page for each |
| `python3 scripts/document.py start assets/beneficial-owners.html data.json` | empty data file for a template; also `fields`, `check`, `render`, `compare` |
| `python3 scripts/cookbook_tool.py run first-30-days-of-a-company done=1,2,3` | twelve first-month items, useful to find old gaps |

Standard library only, no network calls. Only a PDF needs an installed Chrome or Chromium. Without Python, use the tables in `references/sorting-rule.md` by hand.

## Output

Write to `startup/compliance/`:

- `compliance-file.json` and `.md`: what applies, open questions, what does not apply with the reason, dates, contracts, insurance, retention.
- one data file and one Markdown draft for each document from step 4 that applies.
- `gaps.md`, only if step 2 found any: gap, risk, repair, who, by when.

In the reply: first what is late or missing, then how many duties apply and how many do not, the three next dates, the questions for the lawyer and the accountant, and what you refused to write and why. Then plainly: this is a draft; a lawyer must check the legal side and an accountant the accounts and dates before anything is signed or filed.

## Quality bar

- Does every line that applies name an article or a contract clause, a person, a date or trigger, and evidence?
- Does every line that does not apply give the reason with the threshold?
- Did you leave out each document the company does not need, even though a template exists?
- Were gaps of past years checked before new policies were written?
- Is the beneficial owner check done for the national threshold and for the one in Regulation (EU) 2024/1624 Art. 52, with the day from Art. 90?
- Did you open the articles this result depends on, and does each threshold and deadline show the page and the day?
- Do the figures in the annual resolution equal the signed accounts, and does nobody vote on their own discharge?
- Does the signing matrix say what the register says about representation?
- Is every point you could not open marked "unchecked", with the link and the person who answers it?
- Is no document backdated and no `_status` filled in?
- Does the reply say who must check what?

## When to bring in a specialist

| Trigger | Who | What the founder brings |
|---|---|---|
| The company cannot pay its debts, or losses passed the capital limit | lawyer, the same day | cash forecast, list of creditors, last accounts |
| Accounts of an earlier year not approved or filed | accountant, then lawyer | accounts, register extract, letters from the register |
| A contract with an owner or board member signed by the wrong person | lawyer | contract, resolutions, register extract of that day |
| Owners through a holding, trust or nominee | lawyer | ownership chart, agreements between shareholders |
| 50 people within the next year | lawyer | headcount by contract type on the days the act names |
| NIS2 sector and medium size, or a licence question | lawyer with the sector | description of the service, customers, group structure |
| Sanctions hit, Russia or Belarus, unusual encryption | lawyer for sanctions and export | the check page, technical description |
| A report of a breach was made | lawyer, before anyone talks to the person named | the report, who knows about it |
| Letter from an authority | lawyer | the letter, the envelope or delivery record, the deadline |

## Related skills

- `company-formation`: registration documents, first resolutions, share register, contracts with a board member.
- `launch-compliance-check`: product and website before launch.
- `legal-docs-audit`: terms, privacy policy and cookies that are already published.
- `data-map-and-vendors`: record of processing and vendors.
- `ai-act-check`, `cyber-resilience-act`, `regulated-product-check`: duties from the product.
- `incident-and-breach-response`: what to do and whom to tell when something happened.
- `security-questionnaire`: when a customer passes NIS2 on to you.
- `employment-documents`: contracts, internal rules, health and safety, harassment.
- `startup-taxes-europe`: tax and social insurance dates.
- `cap-table-and-terms`, `shareholders-agreement`: shares, rounds and investors' consents.
- `exit-or-shutdown`: when the company should stop.
- `specialist-review`: finding and briefing the lawyer and accountant.

## Sources

Built on [The first 30 days of a company](https://japonics.io/startups/cookbook/first-30-days-of-a-company) from the Japonics Startup Cookbook, and on the statutes listed in `references/sources.md` with what each gave and the day it was opened. `references/official-sources.md` says where to read each law as it applies on the day.
