---
name: specialist-review
description: "Prepares the visit to a lawyer, tax adviser, accountant, notary, patent attorney or insurance broker, so that it is short and useful, and records the result. Says which specialist and why, how to find and check one in Poland, Germany, France, the Netherlands, Estonia, the UK and elsewhere, where free or cheaper help exists, how to ask for a fixed price and what comes first when money is short. Produces a review pack for one or many documents: a two-page brief as PDF, facts sheet, decisions with reasons, numbered questions by risk, an index with file fingerprints, and later a review record. Use when a founder says \"I need a lawyer\", \"which lawyer do I need\", \"prepare everything for the lawyer\", \"potrzebuję prawnika\", \"Anwalt für Startup finden\", \"trouver un avocat\", \"advocaat zoeken\", \"the lawyer sent it back, what now\", \"is this still the reviewed version\". Not for finding errors in website documents (use `legal-docs-audit`) or reading the other side's contract (use `contract-review`)."
license: MIT
metadata:
  author: Japonics
  version: "1.2.0"
  knowledge-date: "2026-12-25"
  stage: legal
---

# Specialist review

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

Most skills in this collection end with the sentence "a lawyer or accountant must check this". For many founders that is where it stops: they do not know whom to ask, fear the bill, send forty pages with the question "is this OK?", and get an expensive answer to a question they did not have. Or they skip the review.

This skill makes the visit cheap and useful. The founder leaves with the right kind of specialist, a pack that can be read in minutes, a fair way to ask for a price, and afterwards a record of who checked which version.

## Why this skill works the way it does

- **A reviewer's time goes into what you failed to prepare.** Gaps, contradictions and missing facts cost the most and need no lawyer.
- **A question gets an answer. A document gets a bill.** Five numbered questions with a working answer each are worth more than "please look at everything".
- **Not everything needs a lawyer now, and some things never go without one.** The order follows harm, not the calendar.
- **A review belongs to one version.** Change one number afterwards and nobody has reviewed the document. The script notices.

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

- Never write a reviewer's name into `_status`, into a "Reviewed by" line or into the record unless the founder says that this person checked this version. Never say that you, an AI, have done the review.
- Never recommend a named law firm or person. Give the register and the method.
- No prices, not even "usually around". Fees differ and change. Ask for quotes.
- Tell the founder before they paste a lawyer's letter or a delicate story here that an AI chat is not protected like a talk with a lawyer.

## Before you start

Look into the `startup/` folder first: `profile.md`, `decisions.md`, and the drafts. Run the scan in step 1. Then ask only what is missing, at most five questions:

1. Which document or decision is urgent, and what happens on which day?
2. In which country is the company, where are the customers, where do the people work?
3. Has anything already been signed, published, filed or paid?
4. How much can you spend on this in the next month: nothing, one hour, one document, several?
5. Do you already have a lawyer or accountant, and for what?

**Emergency first.** If a deadline runs (claim, warning letter, data breach, possible insolvency, dismissal), skip the pack. Say which specialist to call today, what to bring, and what not to write or sign before. For a breach: `incident-and-breach-response`.

## Workflow

### 1. See what there is

```bash
python3 scripts/review_pack.py scan startup --out startup/legal/reviews/index.md --json startup/legal/reviews/pack-<date>.json
```

The index lists each draft with its state, urgency, specialist, gaps and age. Look first at two states: **changed after review** and **marked reviewed, no record**. The script reads names, status lines and gaps. It does not understand the text. Correct its guesses with `references/documents-index.md` and with what you know.

No folder yet? Then list the documents and decisions with the founder by hand.

**Done when** each document has an owner, a state and a specialist, and the founder agrees with the list.

### 2. Choose the specialist

Load `references/which-specialist.md`. Name the profession and the field, and the country where the person must be admitted. Say why in one sentence. If two are needed, say who leads and in which order.

**Done when** the founder can say: "I need a contract lawyer for Estonian law, because ...".

### 3. Decide the order

Load `references/priority-order.md`. Five things never go without review: share transfers and founder rights, employment, regulated activity, terms for consumers, funding documents. For all others: what may wait, what makes the risk smaller meanwhile, until when. Write it into `startup/decisions.md`.

If the founder wants to sign one of the five unreviewed, say no plainly, show the harm, and offer the smallest review that covers it.

**Done when** there is one list with the first visit on top.

### 4. Make the drafts ready

- Close the gaps the index shows. What only the founder knows, ask in one go.
- Check each contract: `python3 scripts/document.py check <template> <data.json>`.
- Remove contradictions between related documents: `legal-docs-audit` for website documents, by hand for others (`references/documents-index.md`, section 3).
- Take open decisions, or turn them into one question.

**Done when** the scan shows no gaps in the documents that go out, or each remaining gap is a question for the specialist.

### 5. Write the pack

Before you write a legal rule into the brief, or tell the founder what a profession keeps secret, open the article through the link in the reference or `references/official-sources.md`, and note page and day. A rule you could not open goes into the brief as a question.

| Part | Template | Rule |
|---|---|---|
| brief, two pages | `assets/review-brief.html` | task in one sentence, deadline with reason, what **not** to spend time on |
| facts sheet | `assets/facts-sheet.md` | known, assumed, unknown |
| decisions with reasons | `assets/decisions-with-reasons.md` | attack the dangerous ones, leave the rest |
| questions | `assets/question-list.md`, or the list of the skill that made the document | most expensive risk first, with document, version and clause |
| documents | PDF to read, Markdown or the format the reviewer asks for to change | one version, with SHA-256 in the index |

Many skills have their own hand-off file. Use it and do not write a second one: `references/documents-index.md`, section 2.

```bash
python3 scripts/document.py start  assets/review-brief.html startup/legal/reviews/<name>/brief.json
python3 scripts/document.py render assets/review-brief.html startup/legal/reviews/<name>/brief.json --out startup/legal/reviews/<name>/00-review-brief --pdf
```

The questions decide the value of the visit. Test each one: can it be answered with yes, no or a changed sentence? Does it say where it arises, what you think, and what changes if you are wrong?

**Done when** a stranger could start work after five minutes with the brief.

### 6. Find, check and ask for a price

Load `references/find-and-check.md` for registers and free help in the country, and `references/scope-and-fee.md` for the forms of payment and the points of an engagement. Fill `assets/request-for-quote.md`. It contains nothing confidential. Send it to three.

Let the founder send. Do not contact anyone yourself.

**Done when** one person is chosen, found in the register, free of conflict, and has confirmed scope and price form in writing.

### 7. Send only what may leave

Load `references/what-to-send.md`. Check other NDAs, personal data, the channel. Explain the difference between secrecy and privilege if the matter is delicate: a tax adviser or accountant is not protected like a lawyer in every country. A delicate matter goes to a lawyer first, by word of mouth.

Keep the JSON of the scan. It proves which version was sent.

**Done when** the pack is in one folder and the founder has looked at each file in it.

### 8. Work through the answer and record it

Load `references/record-the-review.md`. Compare the returned file with yours, also for unmarked changes. Sort comments into must, should and taste. Apply, or decline with a reason. Send the clean version back for a final yes.

Then record with `review_pack.py record`, let the **founder** fill in `_status`, render with `--final`, and scan again. The state must be "reviewed".

**Done when** the record names person, version, scope, remaining risks and the next date, and the final PDF exists.

## Variants

**One hour only.** One document or one decision. Brief, three questions, documents sent three days before. Plan of the hour: `references/scope-and-fee.md`, section 5. Do not ask for approval of a long contract in one hour.

**No money at all.** Rank the harm, switch off what creates the worst risk (`references/priority-order.md`, section 3), use free first help from `references/find-and-check.md`, section 3, and set the date from which there is money. Say honestly that free help is usually orientation, not approval.

**The accountant instead of the lawyer.** Same method. Bring real numbers: one invoice, one contract, one month of bank movements with names removed. The questions are in `startup-taxes-europe`.

**"The lawyer sent it back with 40 comments."** Start at step 8. Count how many are must. If the reviewer did not sort them, that is the first question.

**"Is this still the version the lawyer saw?"** Scan with `--only <name>`. If changed, compare and use the table in `references/record-the-review.md`, section 5.

**An investor asks for proof of reviews.** The index and the record show what was reviewed and what was not. Do not send the lawyer's advice itself before asking the lawyer: passing it on can end its protection.

**Two founders in conflict.** The company's lawyer cannot advise both. Each needs an own adviser: `cofounder-conflict`.

## Country layer

Registers, free help and secrecy differ. In short:

| Country | Point founders miss |
|---|---|
| Poland | two kinds of full lawyers with two registers; tax advisers have their own list; free legal help covers some sole traders, not companies |
| Germany | out-of-court legal services need a permission by law (RDG § 3); tax advisers are bound to secrecy and may refuse testimony like lawyers; fee agreement in text form |
| France | written fee agreement is the rule; free consultations exist whatever your situation; accountants advise on law only beside their own work |
| Netherlands | "jurist" and "belastingadviseur" are not proof of admission: check the bar's search and the membership registers |
| Estonia | only members of the bar may offer services as an advocate; the chamber of commerce gives its members some free advice |
| UK | tax advice from an accountant is not covered by legal advice privilege; the three jurisdictions have separate bodies |
| Other | European e-Justice Portal for lawyers and notaries, the national chamber for the rest |

Details with links: `references/find-and-check.md`, `references/what-to-send.md`.

## Tools

```bash
python3 scripts/review_pack.py scan startup                      # index on the screen
python3 scripts/review_pack.py scan startup --fail-on-changed    # exit code 1 if a reviewed document was changed
python3 scripts/review_pack.py record --help                     # all fields of a review
python3 scripts/review_pack.py hash <file>                       # SHA-256, whole and without the status
python3 scripts/document.py compare <ours.html> <returned.docx>  # what the reviewer changed, marked or not
python3 scripts/cookbook_tool.py run template-library            # short brief for adapting a template
python3 scripts/cookbook_tool.py run documents-your-site-needs   # which documents should exist
```

`review_pack.py` works offline with Python 3.9 and changes none of your documents. It writes only the index, the pack JSON and the record. Its limits: urgency and specialist come from folder names; gaps are found by brackets and empty fields; a wrong clause without a bracket looks complete.

## Output

| File | Content |
|---|---|
| `startup/legal/reviews/index.md` | all drafts, most harmful first, with gaps and fingerprints |
| `startup/legal/reviews/pack-<date>.json` | the same for the script: proof of what was sent |
| `startup/legal/reviews/<name>/brief.json`, `00-review-brief.pdf` | the brief |
| `startup/legal/reviews/<name>/` facts, decisions, questions | the other parts of the pack |
| `startup/legal/reviews/request-for-quote.md` | text for three specialists |
| `startup/legal/reviews/review-record.json`, `review-record.md` | who checked which version, what remains, next date |
| `startup/decisions.md` | what waits, why, until when |

In the conversation: which specialist, for which document first, the three most expensive questions, what is missing before anything can be sent.

## Quality bar

- Is the specialist named by profession, field and country, with a reason?
- Is the most harmful document first, and does nothing from the five forbidden cases wait silently?
- Is the brief two pages, with a deadline that has a reason?
- Can each question be answered with yes, no or a changed sentence, and does it name document, version and clause?
- Does the pack say what not to spend time on?
- Are gaps closed or turned into questions?
- Does each legal rule in the pack name the page and the day it was read, or stand there as a question?
- Are there no prices, no named law firms and no invented register entries?
- Has the founder been told what the profession may keep secret and what not?
- Is there no reviewer's name anywhere that the founder did not confirm?
- Does the scan say "reviewed" for each document that is used?

## When to bring in a specialist

This skill prepares the review and never replaces it. Tell the founder plainly: until a lawyer or accountant in the right country has checked the document, it is a draft, however good the pack looks.

**Today, without a pack:** a claim or a warning letter with a deadline; a data breach; signs that the company cannot pay its debts; a dismissal; a search or a letter from an authority; a request to sign "by tonight".

**Two specialists before signing:** transfers of shares, options for staff, a founder who moves abroad.

**Ask the specialist about this skill's own points** if they matter in the case: whether your communication is protected in that country, and whether passing advice to an investor changes that.

Other founders can say how they found their lawyer and what they would ask first today. A [Founders Dojo](https://japonics.io/startups/founders-dojo) Circle is one place to ask. Treat a recommendation as a candidate, not as a check.

## Related skills

- `legal-docs-audit`: finds errors and contradictions in website documents before a lawyer is paid to
- `contract-review`: reads the other side's contract and prepares the talk
- `b2b-contracts`, `terms-of-service`, `privacy-policy`, `data-processing-agreement`, `ai-agent-liability`: make the drafts
- `founders-agreement`, `cap-table-and-terms`, `first-hire`, `company-formation`, `exit-or-shutdown`: documents that never go unreviewed
- `startup-taxes-europe`: the questions for the tax adviser
- `regulated-product-check`: whether a licence question exists at all
- `incident-and-breach-response`: when a deadline is already running
- `community-and-support`: mentors, programmes and other help that is not legal advice
- `startup-navigator`: which step comes next

## Sources

Built on the Startup Cookbook articles [Template library](https://japonics.io/startups/cookbook/template-library) and [Documents your site needs](https://japonics.io/startups/cookbook/documents-your-site-needs). They are not yet reviewed by a lawyer.

Rules on secrecy and fees were read in the acts for Poland, Germany and the Netherlands, in the UK Supreme Court's judgment on privilege, and on official guides for France and England. The links next to each rule and register lead to the page to read on the day. The full list is in `references/sources.md`.
