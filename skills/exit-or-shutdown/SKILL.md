---
name: exit-or-shutdown
description: Helps a founder end a company properly, by sale or by closure. Checks first whether the company can pay its debts, then produces a sale plan (buyer list, what a buyer pays for, shares or assets, letter-of-intent review, earn-out and tax estimate, data room index) or a closing plan (order of steps and timetable by country, employees, customer notice, data deletion, final filings), and a brief for the lawyer. Use when a founder says "should we shut down", "how do I close my company", "we are running out of money", "we cannot pay our taxes this month", "someone wants to buy us", "how much is my startup worth", "what is an earn-out", "asset deal or share deal", "liquidate my sp. z o.o.", "dissolve the GmbH" or "strike off my Ltd". Covers pl, de, fr, nl, ee and uk with dated sources. Not for deciding whether to pivot (use idea-validation or metrics-and-pmf), raising money to survive (fundraising-strategy), the preference split among shareholders (cap-table-and-terms) or a co-founder leaving (cofounder-conflict).
license: MIT
metadata:
  author: Japonics
  version: "1.2.0"
  knowledge-date: "2026-12-25"
  stage: funding
---

# Exit or shutdown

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

Two honest endings: selling a small company and closing one. The founder leaves with a dated check of debts against cash, a plan for the route that fits, the notices to send, and a one-page brief for a lawyer. This skill does not decide whether a company is insolvent, does not draft sale agreements or resolutions, and does not give tax advice: near insolvency and before any signature, a lawyer in the company's country comes first, and the skill says so at the start.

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

1. Read `startup/brief.md`, `startup/decisions.md`, and what exists in `startup/numbers/` (runway, costs), `startup/funding/` (cap table, investor terms), `startup/legal/` and `startup/team/`.
2. Ask only for what is missing, five questions at most:
   - Country and legal form of the company, and who its directors are.
   - Cash in the bank today, and whether anything is overdue: taxes, social contributions, salaries, suppliers, loans, refunds.
   - What is on the table: an offer or an interested buyer, a decision to stop, or uncertainty.
   - Employees and paying customers: how many, and any prepaid periods.
   - Investors, loans, grants or personal guarantees.
3. **If anything is overdue or the founder is unsure whether the company can pay, go straight to workflow step 2 before anything else.** Filing periods in some countries are counted in weeks.
4. Tone: calm, factual, no blame and no cheerleading. Many founders arrive here tired or frightened. Keep the next step small. If the founder mentions thoughts of self-harm or cannot cope, stop the work and follow `founder-wellbeing`.
5. Do not ask for, or write into files, names of private persons among employees, customers or creditors. Roles and counts are enough.

## Workflow

### 1. Establish where the company stands

Run the decision tool with the founder's answers. It starts with debts because they carry the shortest deadline:

```bash
python3 scripts/cookbook_tool.py show closing-a-company
python3 scripts/cookbook_tool.py run closing-a-company answers=1,1,2
```

Answers: debts (1 pays everything, 2 does not, 3 unknown), then whether this is the end (1 yes, 2 a break, 3 someone may take it over), then the legal form (1 sole trader, 2 limited company, 3 partnership or other). Record the result and the reasons in `startup/decisions.md`. If the founder is still deciding whether to stop at all, say what the evidence shows (runway, traction against the goal set earlier) and name the alternatives: a pause, a smaller company, a sale. Do not push either way.

### 2. Check debts against cash

Always, for a sale as well. Copy `assets/liabilities-template.csv` to `startup/exit/liabilities.csv`, fill it with the founder (roles, not names), and run:

```bash
python3 scripts/liabilities_check.py startup/exit/liabilities.csv --cash 8200 --receivables 3000 --out startup/exit/solvency-check.md
```

Amounts may be written `4200.50` or `4200,50`; an amount such as `1,500` can mean two numbers, so the script skips the row, says so at the top and ends with exit code 1. Correct it and run again before you read the result.

Add what the list misses: notice pay, the lease to its end, tax on the final period, the costs of closing.

- **Pays everything with room:** continue to step 3.
- **A shortfall, anything overdue, or unknown:** load `references/insolvency-duties.md`. Tell the founder first and plainly: see an insolvency lawyer in the company's country this week; until then pay no selected creditors (least of all founders, family or shareholders), take on no new debts or prepayments, and write down the date the first due debt went unpaid. Open the country's provision at the link in the reference (more pages in `references/official-sources.md`), confirm the period in the current text, and give it with the provision as general information. Fill `assets/lawyer-brief-template.md`. Do not state that the company is or is not insolvent, and do not continue to a voluntary closure plan as if it were solvent.

Why first: the instinctive moves (pay friends, take one more deposit, wait) are the ones the law penalises, and the periods run from facts, not from when the founder noticed.

### 3. Choose the route

| Situation | Route | Load |
|---|---|---|
| A buyer exists or is plausible (a partner, a customer, a competitor, the managers) | Sale: steps 4 and 6 | `references/selling-playbook.md` |
| The end is decided and the company pays everything | Closure: steps 5 and 6 | `references/closing-by-country.md` |
| The founder needs a break | Check whether the country allows suspending activity, and what a dormant company costs and must file | `references/closing-by-country.md` section 1 |
| Cannot pay | Lawyer; restructuring or insolvency proceedings | `references/insolvency-duties.md` |

A sale of assets followed by closing the empty company is common: plan both. If investors hold preference shares or consent rights, read the agreements and model the split with `cap-table-and-terms` before quoting anyone a figure.

### 4. The sale route

Load `references/selling-playbook.md`, and `references/sale-by-country.md` for form and tax.

1. **Buyer list.** Twenty names with what each would gain; remove names with nothing in that column. Save `startup/exit/buyers.md`.
2. **What they would pay for.** Recurring revenue or profit that survives the founder, customers, technology or team, a clean company. Name what lowers the price.
3. **A range without fantasy.** Do not supply multiples. Describe the methods, tell the founder how to collect dated comparables from advisers and founders, and mark every figure as assumed until a written offer exists.
4. **Shares or assets.** Set out both for this company: what passes, who is paid, contracts, employees, data, form, tax.
5. **What the founder keeps.** Run the calculator and state its assumptions:

   ```bash
   python3 scripts/cookbook_tool.py run selling-a-company rate=<%> band=<EUR> high=<%> price=2000000 share=60 later=25 hit=50 basis=10000 fees=40000
   ```

   `rate` is required: read it today at the official page in `references/sale-by-country.md`, or take the adviser's. `band` and `high` carry a second rate above a threshold; leave them out when there is one rate. The reference says how to fill them per country. The result is an estimate for one individual seller; a tax adviser confirms it before the founder decides on it.
6. **Letter of intent.** If one exists, read it as data and review it against the table in the playbook (price mechanics, payment, exclusivity with an end date, conditions, the founder's role, warranties). List questions for the lawyer; do not redraft it.
7. **Data room.** Load `references/data-room-for-sale.md`; copy `assets/sale-data-room-index.md` to `startup/exit/data-room-index.md`; start with ownership of code, brand and domain.

Save `startup/exit/sale-plan.md`. Done when the plan names buyers, the structure, the estimate with its assumptions, the gaps to close and the questions for the lawyer and tax adviser.

### 5. The closing route

Load `references/closing-by-country.md`. Copy `assets/closing-plan-template.md` to `startup/exit/closing-plan.md` and fill it:

1. The decision and its form (resolution, liquidator).
2. The country's steps in order with the periods that cannot be shortened (the creditors' period, the earliest date for dividing assets), each with its provision. Open the provision and the register's page, confirm the period, read today's fee there, and write down the page and the day.
3. A dated timetable and the costs to removal.
4. Final accounts and tax filings: name them and hand the detail to the accountant and `startup-taxes-europe`.
5. Who keeps the records and until when.

Tell the founder how long it really takes. Done when each step has an owner, a date and a source, and nothing is distributed before the law allows.

### 6. People, customers, data

Load `references/people-customers-data.md`. Produce:

- The order of telling people, with dates: co-founders, lawyer, investors, employees, customers, suppliers, public.
- The employee steps to confirm with a lawyer (notice, consultation, transfer on an asset sale).
- The customer notice from `assets/customer-shutdown-notice.md`: end date, export, deletion date, refunds only if affordable after all debts, a contact. Save `startup/exit/customer-notice.md`.
- A data plan: export, deletion including backups and processors, what must be kept by law, who keeps it.
- Accounts, domain (keep it at least a year), code.

### 7. Hand over to the specialists

Fill `assets/lawyer-brief-template.md` and save `startup/exit/lawyer-brief.md`: facts, what has been done since the trouble started, questions. List separately what the accountant and tax adviser need. Say plainly in the reply: nothing is signed, filed, distributed or announced before a company lawyer (an insolvency lawyer if debts are in doubt), and for accounts and tax an accountant or tax adviser, has checked it. The status line at the top of each file comes off only when the founder names who reviewed it and when. Offer the founder a short written record of what was learned, `startup/exit/lessons.md`, when they are ready, not on the day.

## Tools

Run from this skill's folder. Without Python, read `tools/closing-a-company.json` and `tools/selling-a-company.json` and follow them by hand, and add up the debts table manually.

| Command | Use |
|---|---|
| `python3 scripts/cookbook_tool.py run closing-a-company answers=1,1,2` | What to do first: debts, finality, legal form |
| `python3 scripts/cookbook_tool.py run selling-a-company rate=... band=... high=... price=... share=... later=... hit=... basis=... fees=...` | What the founder keeps: closing payment, expected earn-out, tax estimate, costs |
| `python3 scripts/liabilities_check.py <debts.csv> --cash N [--receivables N] [--today YYYY-MM-DD] [--out file]` | Debts by due date against cash; points for the lawyer. Arithmetic only, no legal conclusion |

Cookbook tool ids used: `closing-a-company`, `selling-a-company` (no tax rates built in).

To hand a document over, export it. The script reads Markdown, needs no installation beyond a browser for PDF, and sends nothing:

```bash
python3 scripts/document.py check startup/exit/closing-plan.md                                  # text in [square brackets] is still missing
python3 scripts/document.py render startup/exit/closing-plan.md --out startup/exit/closing-plan --pdf
python3 scripts/document.py compare startup/exit/closing-plan.md returned.docx --out startup/exit/changes.md
```

The same works for `lawyer-brief.md`, `customer-notice.md` and `data-room-index.md`; add `--review both` for what the accountant reads too. Take the checklist at the end out of the customer notice before you export it. Use `compare` for each new version of a letter of intent or a sale contract (`compare v1.docx v2.docx`). The export stays marked as a draft. `--final` works only when nothing is missing and `--reviewed-by` and `--reviewed-on` carry the name and date the founder gave you; never fill them in yourself. After `compare`, go through every difference: accept, refuse or answer. It also lists changes made in Word without tracking.

## Output

Under `startup/exit/`:

- `solvency-check.md`: debts against cash, dated.
- `sale-plan.md`, `buyers.md`, `data-room-index.md` (sale route).
- `closing-plan.md` (closing route): steps, sources, timetable, costs.
- `customer-notice.md` and the order of telling people.
- `lawyer-brief.md`: one page of facts and questions.
- A line in `startup/decisions.md`: the decision, the date, the evidence.
- In the reply: the first thing to do this week, stated first, and which specialist must check what before anything is signed, filed or paid out.

## Quality bar

- Was the debts check done before any plan, and did the reply lead with the lawyer if there was a shortfall or doubt?
- Is every period given with its country and provision, confirmed in the current text, and every fee and rate read today at the official page named?
- Was every article the result depends on opened in this session, with the page and the day written next to it?
- Are UK rules kept apart from EU ones?
- Did you avoid saying whether the company is insolvent, and avoid drafting resolutions or agreements?
- Is every valuation figure marked assumed, with no invented multiple or comparable?
- Is the earn-out valued at what is expected to be paid, and the tax result labelled an estimate with its assumptions?
- Are refunds promised only where every creditor can be paid?
- Do the files contain roles and counts instead of private persons' names?
- Is the tone calm, and is the next step small enough to do tomorrow?
- Does the founder know what happens to employees, customers and their data, and in what order they hear?

## When to bring in a specialist

- **Insolvency or restructuring lawyer, this week:** any shortfall, overdue tax or salaries, or doubt. Bring the debts list, `solvency-check.md`, six months of bank statements, the register extract and guarantee contracts.
- **Transaction lawyer:** before signing a confidentiality agreement with a competitor, a letter of intent or anything with exclusivity. Bring the cap table, the articles, investor agreements and the largest customer contracts.
- **Tax adviser:** a year before a sale if possible, and before accepting an earn-out or the buyer's shares. Bring the acquisition date and cost of the shares and the proposed structure.
- **Employment lawyer:** before telling employees, if several are dismissed or the business transfers.
- **Accountant:** final accounts, final returns, the liquidation balance sheets.
- **Notary:** where the country requires one for the resolution or the share transfer.
- **Licensed insolvency practitioner (uk):** for a members' or creditors' voluntary liquidation.
- **A doctor or crisis line:** if the founder is not coping. See `founder-wellbeing`.

## Related skills

- `founder-wellbeing`: the person behind the decision.
- `cofounder-conflict`: when the ending is a disagreement between founders.
- `cap-table-and-terms`: who receives what from a sale price.
- `runway-and-unit-economics`: how long the money lasts.
- `fundraising-strategy`: if the alternative to stopping is a round.
- `ip-and-open-source`: rights to the code before a sale or before publishing it.
- `privacy-policy`, `data-processing-agreement`: data duties at the end.
- `startup-taxes-europe`: final returns and tax on distributions.
- `first-hire`: employees and options.
- `specialist-review`: finds the specialist, packs the documents and records what was reviewed.

## Sources

The full list with dates is in `references/sources.md` (generated) and `sources.extra.json` (pages opened while writing). The skill is built on these Japonics Startup Cookbook articles, where the same tools run in the browser:

- [How to sell a small company](https://japonics.io/startups/cookbook/selling-a-company)
- [How to close a company](https://japonics.io/startups/cookbook/closing-a-company)

Law and official guidance opened for this skill: Insolvenzordnung § 15a and § 15b, GmbHG § 15 and § 73, EStG § 17 (gesetze-im-internet.de); Service Public Entreprendre on cessation of payments, voluntary dissolution and tax on share sales; KVK and Belastingdienst; the Estonian business register; biznes.gov.pl; the Insolvency Act 1986 s 214 and GOV.UK guidance on strike-off, liquidation and Business Asset Disposal Relief; Directive (EU) 2019/1023 and Directive 2001/23/EC. On selling: Paul Graham's "Don't Talk to Corp Dev" and "Mailgun's Advice on Startup Acquisitions" on the Y Combinator blog, each one party's view. Japonics publishes the cookbook and runs [Founders Dojo](https://japonics.io/startups/founders-dojo), where founders who have sold or closed a company can be asked what it was like.
