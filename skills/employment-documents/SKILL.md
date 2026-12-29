---
name: employment-documents
description: "Drafts the papers for employing someone in Europe and checks them against the country's rules: offer letter, employment contract, the Polish information on conditions and separate non-compete, contract amendment, staff handbook (HR policy) and privacy notice for staff. English and Polish templates, and a checker for mandatory items, probation, fixed terms and non-competes in Poland, Germany, France, the Netherlands, Estonia, the United Kingdom and other EU countries. Use when a founder says \"write an offer letter\", \"we need an employment contract\", \"is an offer binding\", \"how long can probation be\", \"do we need an HR policy\", \"employee handbook\", \"umowa o pracę\", \"regulamin pracy\", \"list ofertowy\" or \"Arbeitsvertrag\". Not for deciding whether to hire, interviews, contractor agreements or dismissal talks (use first-hire), option plans (use employee-options), or owning a freelancer's code (use ip-and-open-source)."
license: MIT
metadata:
  author: Japonics
  version: "1.0.0"
  knowledge-date: "2026-12-27"
  stage: team
---

# Employment documents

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

The founder leaves with a set of papers for one person: an offer that says what it means, a contract with every item the law asks for, what must be handed over before and after the first day, and house rules the team can keep. All are drafts for an employment lawyer in the country where the person works.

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

- **The country of work decides**, not the country of the company. Ask for it first and draft under that law.
- **Mandatory law beats the contract.** A clause worse than the statute is void in most countries, even if both signed. Never suggest that a signature fixes it.
- **No dismissal letter.** If the founder wants to end a contract, stop drafting, load `references/limits-by-country.md` section 5 and send them to a lawyer first.
- **No clauses to frighten people**: no unpaid non-compete, no fine for resigning, no ban on talking about pay, no blanket ban on second jobs. Say why and offer the lawful version.
- Never ask for or enter health data, a national identity number or a private life. The founder fills in names and addresses in their own file.

## Before you start

Read `startup/brief.md`, `startup/decisions.md`, `startup/team/<role>/` (role sheet, `offer-terms.md`, `contract-type.md` from `first-hire`) and any contract or handbook the company already uses. Then ask at most five questions, only what the files do not answer:

1. In which country will the person work, and where do they live? Is anything remote from another country?
2. What is the job, the start date, the gross pay and its range, the hours and the place?
3. Indefinite or fixed term, with probation or without? If fixed: for what reason, and has the person worked for you before?
4. How many employees do you have now, and does a collective agreement or a staff representative exist?
5. Which paper do you need today: offer, contract, change, handbook, or all of them? What has already been promised, in writing or not?

If nobody has checked whether the work is a job or a genuine contract, that comes first: `first-hire`.

## Workflow

1. **Fix the facts.** Write the agreed terms into `startup/team/<role>/offer-terms.md` if it does not exist. Mark each as agreed, proposed or open. If the founder has already promised something by email or chat, quote it: the contract has to match, or the change has to be discussed. Done when pay, start, place, hours and contract type are known or marked open.

2. **Offer letter.** Load `references/offers-and-contracts-by-country.md`, section 1. Ask whether the letter is meant to bind. Explain in one sentence that an accepted offer is already a contract in many countries. Fill in `assets/offer-letter.html` or, for Poland, `assets/offer-letter.pl.html`. Check that the pay or its range reached the candidate before, where the law asks for it, and that no condition touches a forbidden subject. Done when the letter exists and the founder can say what happens if the candidate signs tomorrow.

3. **Choose the contract route.** Poland: `assets/employment-contract.pl.html` with `assets/employment-conditions.pl.html`, and `assets/non-compete.pl.html` only if needed. Other EU countries and the United Kingdom: `assets/employment-contract.html` as a draft and checklist. Say plainly that a German, French, Dutch or Estonian lawyer may replace it with a local text, and which language the contract has to be in (section 3 of the same reference). Done when template, language and form of signature are decided.

4. **Draft and check.** Fill in the JSON file with the founder's facts. Unknown values stay null. Load `references/limits-by-country.md` for probation, fixed term, notice and non-compete. For rights to the work choose the model of the country: transfer, licence (Germany) or a signed list per work (France). Open every article the draft depends on (probation, fixed term, form, non-compete, rights) through the links in the reference or `references/official-sources.md`, and write article, page and day into `contract-check.md`. If the text differs from the reference or the script, the text decides; if a page does not open, write "unchecked" with the link. Then run `scripts/check_contract.py` and `document.py check`. Fix each error or write down why it stands. In Poland, if the person sits on the management board, the board does not sign for the company: follow the note on KSH Art. 210 in the template. Done when the checker has no error, or the lawyer's list explains the ones left.

5. **House rules.** Load `references/handbook-and-headcount.md`. Start from the headcount: what the law requires at this size, what at the next threshold, what can wait. A team of three gets the short set. Fill in `assets/staff-handbook.html` or `.pl.html`; delete rules the founder will not keep. In Poland from 10 employees the annex on bullying and discrimination is compulsory, and from 50 a lawyer writes the work and pay regulations. Fill in the staff privacy notice. If there is monitoring or AI in hiring, load `references/staff-data-monitoring-and-ai.md` first. Done when each rule has an owner and the two contact people for complaints have agreed to do it.

6. **Before the first day.** Load `references/before-the-first-day.md`. Write the checklist with dates: registration, medical and right-to-work checks, safety training, information within 7 days and a month, file, equipment. If the person works in another country, go through section 5 before anything is signed. Done when every line has a date and a person.

7. **Hand over to the specialists.** Write `lawyer-questions.md`: open points, checker output, choices the founder made against the advice. Employment lawyer for the texts, payroll accountant for registration, deductions and benefits. Package it with `specialist-review`. Record the decisions in `startup/decisions.md`. The draft marking stays until the founder names who reviewed what and when.

**Later changes.** A raise, new hours or remote work by agreement: `assets/contract-amendment.html` or `.pl.html`. A change the person does not agree to is not an amendment: lawyer.

## Tools

Run from this skill's folder. `<out>` is `startup/team/<role>`.

```bash
# Contract: start an empty data file, see what is missing, write the document
python3 scripts/document.py start assets/employment-contract.html <out>/employment-contract.json
python3 scripts/document.py check assets/employment-contract.html <out>/employment-contract.json
python3 scripts/document.py render assets/employment-contract.html <out>/employment-contract.json --out <out>/employment-contract --md

# Mandatory items and limits, with the article for each finding
python3 scripts/check_contract.py <out>/employment-contract.json --country de --verbose
python3 scripts/check_contract.py <out>/umowa.json --country pl --conditions <out>/informacja.json
python3 scripts/check_contract.py <out>/employment-contract.json --country nl --contracts 2 --total-months 18
python3 scripts/check_contract.py --limits
```

Markdown is enough to read, correct and discuss. When the founder asks for a file to sign or send, use `--pdf` in place of `--md`; `--docx` makes a Word file if the other side wants one.

The same three `document.py` commands work for every template. Each has a filled `.example.json` next to it with invented people.

| Template | Language | Main decisions |
|---|---|---|
| `offer-letter` | EN, PL | `offer_effect` binding or invitation; conditions; equity |
| `employment-contract` | EN, PL | type and length, probation, remote work, pattern of hours, `ip_model`, non-compete (EN only), options |
| `employment-conditions` | PL | art. 29 § 3 KP; with or without work regulations; remote work |
| `non-compete` | PL | during and after employment |
| `contract-amendment` | EN, PL | changes, extension, remote work |
| `staff-handbook` | EN, PL | remote work, monitoring, whistleblowing channel, annex from 10 employees (PL) |
| `employee-privacy-notice` | EN, PL | monitoring, transfers, data protection officer |

`check_contract.py` knows periods and percentages fixed in the acts it names, not later amendments. It does not know the collective agreement, the minimum wage or case law, and "0 errors" does not mean valid. Pass `--category` for France, `--new-company` for a German company in its first four years, `--contracts` and `--total-months` when there were earlier fixed terms (`30,5` and `30.5` both work). In Poland an exception from the 33 months needs `fixed_ground`: `replacement`, `seasonal`, `term_of_office` or `objective`; only the last is reported to the labour inspector.

`--notes` prints an internal copy with the reasons and fallbacks. It never goes to the candidate. Never fill in `_status.reviewed_by` yourself. If Python is missing, read the template and fill it in by hand from the example.

For a problem with someone already employed, `python3 scripts/cookbook_tool.py show feedback-and-letting-go` prepares the conversation; the process is in `first-hire`.

## Output

| File | Outline |
|---|---|
| `startup/team/<role>/offer-letter.json`, `.md` | Job, main terms, conditions, effect of acceptance, deadline |
| `startup/team/<role>/employment-contract.json`, `.md` | The contract for the country of work |
| `startup/team/<role>/employment-conditions.*`, `non-compete.*` | Poland only |
| `startup/team/<role>/contract-check.md` | Output of the checker, date, what was changed, what is left and why |
| `startup/team/<role>/first-day.md` | Checklist: task, legal deadline, date, person, done |
| `startup/team/<role>/lawyer-questions.md` | Open points for the employment lawyer and the payroll accountant, and what to bring |
| `startup/team/handbook/handbook.*`, `staff-privacy-notice.*` | House rules and the notice for staff |

Every document keeps the draft line at the top. These files contain personal data: keep the folder out of a public repository and limit access. If `startup/documents/register.json` exists, tell the founder to update it with `company-documents`.

**Form of signature.** Poland: contract, amendment and non-compete by hand or with qualified electronic signatures. Germany: fixed term and non-compete likewise, the non-compete with an original handed over; notice only on paper. France: fixed term in writing, handed over within two working days. Netherlands: probation and non-compete in writing. Offer letters, handbook and notices: a PDF with proof of receipt.

## Quality bar

- Is the country of work named, and is the draft under its law and in the right language?
- Does the offer say whether it binds, and did the founder understand the answer?
- Is every item of the mandatory list there, and did the checker run on the final data?
- Are probation, fixed term and non-compete inside the limits, with the article named?
- Was every article the draft rests on opened, with page and day in `contract-check.md`, or marked unchecked?
- Do contract, offer and earlier promises say the same about pay, hours and equity?
- Does the rights clause fit the country, and are the person's earlier works listed?
- Is each non-compete paid, narrow and justified, or left out?
- Does the handbook contain only rules that will be kept, with two contact people for complaints and one outside?
- Is it clear what is compulsory at this headcount and what was skipped?
- Do the documents carry the draft line, and does the reply say that an employment lawyer checks the texts and a payroll accountant the pay and registrations before anyone signs?

## When to bring in a specialist

- **Employment lawyer in the country of work**: before the first contract is signed; for every fixed term with a history, non-compete, collective agreement or work from another country; before work regulations; before monitoring; before any termination or a change the person refuses; after any complaint of harassment. Bring the drafts, the checker output, the offer and messages with promises, the headcount and the list of earlier contracts.
- **Payroll accountant**: before the first day, for registration, minimum wage on the day, tax treatment of benefits and remote work costs, sick pay. In Poland also before any copyright-based tax deduction on pay.
- **Tax adviser**: before someone works from another country, and for options.
- **Data protection lawyer**: before monitoring, and before software that filters candidates or scores staff.

## Related skills

- `first-hire`: whether to hire, the role, interviews, contractor or employee, the contractor agreement, feedback and parting.
- `employee-options`: the option plan and the grant that the contract points to.
- `ip-and-open-source`: rights in work from before the job or from freelancers.
- `corporate-compliance`: whistleblowing channel and the company's compliance file.
- `ai-act-check`: AI that filters candidates or evaluates staff.
- `data-map-and-vendors`: the record of processing behind the staff notice.
- `incident-and-breach-response`: what happens after a report under the security rules.
- `company-operating-system`: how the team decides and meets, which does not belong in a contract.
- `company-documents`: the register of all company papers.
- `specialist-review`: finds the lawyer and packs the files.

## Sources

Built on these Japonics Startup Cookbook articles:

- [Your first hire](https://japonics.io/startups/cookbook/first-hire)
- [Contractor or employee](https://japonics.io/startups/cookbook/contractor-or-employee)
- [Feedback and letting someone go](https://japonics.io/startups/cookbook/feedback-and-letting-go)

Law: Directives (EU) 2019/1152, 2019/1158, 2019/1937 and 2023/970, the GDPR, the AI Act, Rome I, and national acts for each country. What each source contributed is in `references/sources.md`; where to read the text that applies today is in `references/official-sources.md`.
