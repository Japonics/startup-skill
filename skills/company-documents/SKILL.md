---
name: company-documents
description: "Works out which documents a European startup needs now, before its next step, or not at all, and keeps them in one register with state, reviewer, form of signature and gaps. Covers the founders' agreement and exit clause, incorporation documents, shareholders' agreement, cap table, ESOP, NDA, IP assignment, trademark, employment contracts, offer letters, HR policy, terms, privacy policy, compliance file, pitch deck, financial model and term sheet, and sends each to the skill that drafts it. Use when a founder asks \"what documents does a startup need\", \"which contracts are we missing\", \"legal checklist for my startup\", \"are our papers ready for investors\", \"jakie dokumenty musi mieć startup\" or \"welche Verträge braucht ein Startup\". Not for drafting one document (use the skill of that document), checking the website's texts (use legal-docs-audit), launch checks (use launch-compliance-check) or preparing the lawyer's visit (use specialist-review)."
license: MIT
metadata:
  author: Japonics
  version: "1.0.0"
  knowledge-date: "2026-12-27"
  stage: start
---

# Company documents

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

The founder leaves with a register: what is needed now, what before the next step, what can wait, and what is wrong with the papers they already have. This skill does not draft contracts and does not say that a document is valid. It finds the gaps and starts the skill that fills them, in the right order.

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

For this skill in addition:

- A long list frightens founders into doing nothing or into downloading thirty templates. Show what is needed now first. Say plainly which documents they can leave out.
- "We have that" is not evidence. Ask for the file, see who signed it and for whom, and read the date.
- Never mark a document as reviewed or signed because it looks finished.

## Before you start

Read `startup/brief.md`, `startup/decisions.md` and what lies in the other folders under `startup/`. Look at the repository and the live site: a sign-up form, a payment page or several committers answer questions the founder would otherwise have to answer. If `startup/documents/register.json` exists, update it and do not start again.

Then ask what is still missing, at most five questions in one message. `python3 scripts/documents.py questions` prints all the facts. These decide the most:

1. In which country is the company, or where will it be, and in which legal form?
2. How many founders are there, and who made the code, design and name, under which contract?
3. Who works for you now or in the next three months, and has anyone been promised shares?
4. What is live, and who buys: private persons, companies, nobody yet?
5. Are you talking to investors, and has anyone already sent terms?

## Workflow

### 1. Collect the facts

Create the register and fill in the facts with `yes`, `planned` (within about three months), `no` or `unknown`. An unknown stays unknown: the report then lists the question and hides nothing.

```bash
python3 scripts/documents.py start startup/documents/register.json --country ee --name "Example OÜ"
```

Done when each fact has an answer, or the founder knows who can give it.

### 2. Enter what already exists

For each paper found, add an entry with `id`, `state` (missing, draft, reviewed, signed, filed, published, in use), `file`, `date`, `reviewed_by`, `reviewed_on` and `next_check`. `assets/document-register.example.json` shows the format. Paths start from the folder given as `--root`.

Open every signed document and check four things: are the parties right (the company, not a founder in person), did everyone sign, did the person who signed for the company have the power to do it, and does the form fit. For the form load `references/forms.md`, then open the article it names (`references/official-sources.md` has the links) and note the page and the day. A contract with the wrong form can be void although both sides signed it.

Done when no entry rests on memory alone.

### 3. Read the report

```bash
python3 scripts/documents.py report startup/documents/register.json --root startup --out startup/documents/register.md
```

Start with "Problems in the set". They matter more than missing papers, because somebody already relies on them. The report comes in English and, with `--lang pl`, in Polish. Translate it for other languages.

Compare facts that appear in several documents: company name and number, holders and percentages, vesting dates, notice periods, governing law. `references/order-and-consistency.md` lists the pairs that contradict each other most often. The script cannot see this.

Done when each problem has a next step and a name beside it.

### 4. Put the work in order

Load `references/order-and-consistency.md`. Pick at most three documents for this week. What costs most if it stays open comes first, and a document that others build on comes before them: ownership before the round, cap table before options, company before contracts in its name.

Done when three documents have a skill, an owner and a date.

### 5. Draft, one at a time

Start the skill named in the report and pass on the facts. `references/document-map.md` says for each of the documents what the skill delivers, which facts it wants and what is not covered. Reuse data files where the skill says so, so that the same company does not have two names.

Done when the draft exists as a file, with its draft line in place.

### 6. Have it checked, sign, file

Hand the drafts to `specialist-review`. It makes one pack for one visit, which is cheaper than five. After the visit the founder says who checked what, and only then the register changes. Sign in the form named in `references/forms.md`, keep the signed file and the signing record together, and enter date and file.

Done when a needed document is signed, filed or published, has a named reviewer and can be opened from the register.

### 7. Keep it alive

Run the report again when something changes: a new person, a first customer, a round, a move, a new country, and at least twice a year. Update `next_check`.

## Tools

| Command | Use |
|---|---|
| `python3 scripts/documents.py questions --lang pl` | the facts and their questions, in English without `--lang` |
| `python3 scripts/documents.py map` | every document with its skill and templates |
| `python3 scripts/documents.py start <register.json> --country pl --name "..."` | an empty register |
| `python3 scripts/documents.py report <register.json> --root startup --lang pl --out <register.md>` | needed now, before, not needed, and problems |
| `python3 scripts/document.py render startup/documents/register.md --review none --out startup/documents/register --pdf` | the register as PDF for the founders' meeting |
| `python3 scripts/cookbook_tool.py show first-30-days-of-a-company` | tasks of the first month of a company |
| `python3 scripts/cookbook_tool.py run template-library doc="..." source="..." law="..."` | a short brief for a lawyer about a template from elsewhere |

`documents.py` works offline, uses `assets/documents.json` and changes nothing except the file you name. It exits with 1 when something needed now is missing or a serious problem was found. It checks that files exist, not what they say.

## Output

| File | Content |
|---|---|
| `startup/documents/register.json` | facts and state of every document |
| `startup/documents/register.md` | the report: problems, needed now, before the next step, unknown, not needed |
| `startup/decisions.md` | which documents wait, why and until when |

In the reply: the worst problem first, then at most three documents for this week with skill and date, then in one line what the founder does not need today. Say that the list is general information and that a lawyer or accountant in the company's country checks each document before anyone signs, files or publishes it.

## Quality bar

- Is the worst existing problem named before the missing papers?
- Are there at most three documents for this week, in an order you can justify?
- Did you say which documents are not needed now, with the reason?
- Has someone opened every document that is marked signed?
- Is the form of signature given for the company's country, read in the article itself on a day you name, or marked as open for the lawyer?
- Does nothing count as reviewed without a name and a date from the founder?
- Do company name, holders and percentages agree across the documents?
- Are there no US defaults (Delaware charter, 83(b), at-will employment, W-2) for a European company?

## When to bring in a specialist

- **Company lawyer or notary:** before founders split shares, before anything on shares is signed, and when a signed document has the wrong form or the wrong party. Bring the register, the articles and the register extract.
- **Employment lawyer:** before the first contract, and before a dismissal.
- **Tax adviser or accountant:** before shares or options go to the team, before a founder is paid or lends money, and before the model goes to a bank or a grant body.
- **Trademark attorney:** before the name goes on anything expensive.
- **At once, without a register:** a warning letter, a claim with a deadline, a data breach, unpaid debts.

`specialist-review` finds the person and prepares the visit.

## Related skills

- `founders-agreement`, `cofounder-conflict`: agreement between founders, exit clause, exit agreement
- `company-formation`, `corporate-compliance`: incorporation papers and the company's standing duties
- `cap-table-and-terms`, `shareholders-agreement`, `employee-options`: shares, term sheet, investors, team
- `ip-and-open-source`, `b2b-contracts`: rights, trademark, NDA, customer contracts
- `first-hire`, `employment-documents`: contractors, offers, employment contracts, HR policy
- `terms-of-service`, `privacy-policy`, `data-processing-agreement`, `returns-and-refunds`, `ai-act-check`, `ai-agent-liability`, `data-act-and-switching`, `cyber-resilience-act`: documents of the product
- `incident-and-breach-response`, `security-questionnaire`: the plan for a bad day, the overview customers ask for
- `cofounder-search`, `contract-review`, `partnerships-and-expansion`, `honest-marketing`: trial with a co-founder, changes to the customer's paper, partner contract, permission to quote
- `pitch-deck`, `financial-model`, `fundraising-strategy`: documents for investors and the data room
- `legal-docs-audit`, `launch-compliance-check`: checks of what is already public
- `specialist-review`: the lawyer's or accountant's check of all of them
- `startup-navigator`: when the question is what to do next, not which paper is missing

## Sources

Sources are in `references/sources.md` and `sources.extra.json`. The skill builds on two articles of the [Japonics Startup Cookbook](https://japonics.io/startups/cookbook): the [template library](https://japonics.io/startups/cookbook/template-library) and [the first 30 days of a company](https://japonics.io/startups/cookbook/first-30-days-of-a-company).
