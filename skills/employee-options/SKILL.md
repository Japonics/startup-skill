---
name: employee-options
description: "Takes a founder in Europe from the wish to give the team equity to a drafted plan for the lawyer and tax adviser: choice of instrument by country and legal form (options, virtual options, growth shares, BSPCE, free shares, EMI, Estonian options, Dutch SAR and STAK, German § 19a EStG, Polish PSA), option plan and virtual option plan, grant agreement, exercise notice, shareholders' and board resolutions, a one-page honest explanation for the employee, and a checked option book with vesting, pool, leavers and exit scenarios. English and Polish. Use when a founder says \"ESOP agreement\", \"give my team options\", \"VSOP or real options\", \"option grant letter\", \"bad leaver\", \"what are my options worth\", \"program opcyjny\", \"udziały dla pracowników\" or \"umowa opcji\". Not for founders' own vesting, use `founders-agreement`. Not for dilution and rounds, use `cap-table-and-terms`. Not for contracts of employment, use `employment-documents`. Not for whom to hire, use `first-hire`."
license: MIT
metadata:
  author: Japonics
  version: "1.0.0"
  knowledge-date: "2026-12-27"
  stage: team
---

# Employee options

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

Give the team a part of the outcome with papers that hold, and tell each person honestly that it may be worth nothing.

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

Read `startup/brief.md`, `startup/decisions.md`, and if they exist the cap table, the founders' and shareholders' agreements, the articles and every offer letter with a promise of equity. Ask only what is missing, at most these five:

1. Country and legal form of the company, and is another company its owner?
2. Who should get something: role, country of work, employee, board member or contractor? Codes, no names.
3. How many shares exist, how much do investors get first, and how many units do you want to give?
4. What was already promised, in which words?
5. When somebody leaves after two years, what do you want them to keep?

If the founder does not know the pool size, size it from the hiring plan with `cap-table-and-terms`, or draft with a marked assumption.

## Workflow

1. **Ask whether equity is right.** Read `references/choose-the-instrument.md`. If a bonus, a profit share or founder shares fit better, say so and stop here.
2. **Choose the instrument.** Use the table by country and legal form, then the conditions in `references/tax-by-country.md` for the country of the company and of each person. Open the act or page linked at each condition (more in `references/official-sources.md`), see whether the rule applies on the day of the grant, and write the page and the day next to the condition. A rule that is not in the text yet goes into the plan with its date, never into a promise. Write the choice, the runner-up and the conditions that are not confirmed. Done when each person has a line with instrument, tax moment and "confirmed by" (empty for now).
3. **Fix the terms.** Vesting, cliff, price, exercise, leaving, exit. Read `references/leavers-and-employment.md` before you write the leaver rule. The default keeps vested rights. If the founder or an investor wants to take them away, show the German judgment and mark it for the lawyer.
4. **Build the option book.** Copy `assets/option-book.example.json` to `startup/team/equity/book.json`, replace every value and run `check`. An error stops the work: a grant above the pool or without a board date is not a detail. Read `references/numbers-and-explaining.md` for the fields.
5. **Draft the set.** Start each document with `document.py start`, fill it from the book and the brief, run `check`. Use one plan, not both. Order and form: `references/form-by-country.md`. Leave a field empty rather than guess, and list it.
6. **Check securities law and data.** `references/securities-and-data.md`. Contractors need their own answer.
7. **Explain it.** Fill the employee page with `option_book.py explain`. It must show a sale at which the person gets zero. Read it as if you were the employee: would you feel misled in five years?
8. **Prepare the review.** Fill `assets/adviser-brief.md`, render the drafts with `--notes` for the advisers and without for everybody else.
9. **Give the order of signing.** Adviser's answers, shareholders, notary and register where needed, board, explanation and reading time, grant agreement, filing, update of the book and cap table. Nobody is told a number before the shareholders have voted. No paper gets an earlier date.

When the founder asks only for one document or one calculation, do that one and name what must exist before it.

## Tools

Run from this skill's directory.

```bash
# The option book
python3 scripts/option_book.py check    startup/team/equity/book.json
python3 scripts/option_book.py check    startup/team/equity/book.json --grants grants.csv
python3 scripts/option_book.py schedule startup/team/equity/book.json --grant G-001 --as-of 2028-12-31
python3 scripts/option_book.py pool     startup/team/equity/book.json --as-of 2028-12-31
python3 scripts/option_book.py exit     startup/team/equity/book.json --grant G-001 --as-of 2030-09-01 --price 1400000 --price 3000000 --price 20000000

# A document: fields, empty data file, check, draft
python3 scripts/document.py start  assets/virtual-option-plan.html startup/team/equity/plan.json
python3 scripts/document.py check  assets/virtual-option-plan.html startup/team/equity/plan.json
python3 scripts/document.py render assets/virtual-option-plan.html startup/team/equity/plan.json --out startup/team/equity/plan --md

# The employee page: start it, let the script write the scenarios, fill the rest
python3 scripts/document.py start assets/employee-explainer.html startup/team/equity/explainer-G-001.json
python3 scripts/option_book.py explain startup/team/equity/book.json --grant G-001 --as-of 2030-09-01 --price 1400000 --price 3000000 --price 20000000 --into startup/team/equity/explainer-G-001.json

# Cookbook tools
python3 scripts/cookbook_tool.py run stock-options answers=1,1,2
python3 scripts/cookbook_tool.py run cap-table mine=50 pre=4000000 inv=1000000 pool=10 nextsold=20 nextpool=5
```

Markdown is enough to read, correct and discuss. When the founder asks for a file to sign or send, use `--pdf` in place of `--md`; `--docx` makes a Word file if the other side wants one.

If the founder's project is elsewhere, use absolute paths. Amounts may be written `1.5` or `1,5`; `1,500` is refused. If units were exercised, give `exercised_on`. Without Python: fill the templates by hand, divide the units by the months of vesting for the schedule, and go through the error list in the head of `scripts/option_book.py`. A CSV of grants has the columns of `assets/grants.example.csv`.

| Template | For | Form |
|---|---|---|
| `assets/option-plan.html` | rules for real options | writing, attached to the shareholders' resolution |
| `assets/virtual-option-plan.html` | rules for a payment at an exit | writing, attached to the resolution |
| `assets/grant-agreement.html` | one person, both plans (`instrument`) | writing, both sign; Estonia digital or notary; GmbH shares need a notarial deed |
| `assets/exercise-notice.html` | using real options | writing; then the national step to become a shareholder |
| `assets/shareholders-resolution.html` | adopting the plan, the pool, the capital step | ordinary resolution for a virtual plan; notary, majority and register for capital |
| `assets/board-resolution.html` | valuation and grants | dated resolution or minutes |
| `assets/employee-explainer.html` | one page for the employee, not a contract | none |
| `assets/adviser-brief.md` | questions for both advisers | none |

Each HTML template has a Polish version `<name>.pl.html` with the same fields, written for Polish law: the option plan and the exercise notice for a PSA, the virtual plan for a sp. z o.o. or a PSA. Write Polish dates without "r.". Use the English set when the law is not Polish. Examples (`.example.json`) are invented and are not a recommendation.

## Output

In `startup/team/equity/`:

- `instrument.md`: choice, runner-up, conditions, one line per person, what is not confirmed. Starts with the status line of `assets/adviser-brief.md`.
- `book.json`: all grants, the single source of numbers.
- the plan, the resolutions, one grant agreement and one explanation per person, as JSON and Markdown, marked as drafts.
- `for-review/`: the same documents with drafting notes, and the filled adviser brief.

Add the choice, its reason and its open points to `startup/decisions.md`. In the reply give: the choice in two sentences, what one person would get in a modest sale, what is not confirmed, and who must check it before anyone signs.

## Quality bar

- [ ] The instrument fits the legal form and every person's country and contract.
- [ ] Each scheme condition has an official page, the day it was read, and "confirmed" or "not confirmed".
- [ ] `option_book.py check` shows no error, and every point to check was answered or passed to an adviser.
- [ ] Units, price and dates are the same in the book, the grant, the resolution and the explanation.
- [ ] Grants come after the shareholders' decision, the register entry where needed, and the board resolution.
- [ ] Vested rights survive an ordinary resignation, or the lawyer has been asked in writing.
- [ ] The employee page shows zero, the preferences and the total number of shares.
- [ ] No tax result is promised.
- [ ] Every document is still marked as a draft, and `_status` is empty unless the founder named the reviewer.

## When to bring in a specialist

Always, before the first grant. The **tax adviser** confirms tax per person, the scheme, the value and the filings. The **lawyer** confirms the resolutions, the leaver clause, securities law and form. A **notary** where shares or articles change. Bring the filled `assets/adviser-brief.md`, the drafts with notes, the cap table, the articles and the shareholders' agreement.

Go at once, before any draft, when: options were promised in writing and the person has left; somebody claims a payment; a sale of the company is being negotiated; people were granted something without a resolution; a grant was given an earlier date.

Refuse to put an earlier date on a grant or to hide preferences from the team. Explain what works instead: a grant today with an earlier start of vesting, and an open table.

## Related skills

- `first-hire`: whether to hire, how much equity is usual, contractor or employee.
- `employment-documents`: the offer letter and contract. Mention equity there only as "subject to the plan and approval".
- `cap-table-and-terms`: pool before or after the round, dilution, preferences.
- `founders-agreement`: vesting and leaving of founders.
- `shareholders-agreement`: investor consent, drag-along, joining by small holders.
- `company-documents`: where these papers sit in the full set.
- `startup-taxes-europe`: the tax calendar of the company.
- `exit-or-shutdown`: what happens to grants in a sale or a closure.

## Sources

`references/sources.md` lists the pages behind the references. Laws change: `references/official-sources.md` says where to read what applies on the day.
