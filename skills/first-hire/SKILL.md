---
name: first-hire
description: Takes a founder in Europe through the first hire and produces a role sheet defined by outcomes, a job ad, an interview plan with a scorecard, a 12-month cost comparison of employee against contractor, a misclassification check for the country, an equity decision, an onboarding plan and questions for the employment lawyer. Also prepares feedback and a decent parting. Covers Poland, Germany, France, the Netherlands, Estonia and the United Kingdom. Use when a founder says "should I hire someone", "write a job ad", "what can I ask a candidate", "contractor or employee", "B2B or employment contract", "what does an employee cost", "options or shares", "ESOP, VSOP, BSPCE, EMI", "how do I give feedback" or "how do I let someone go". Not for the offer letter, employment contract or handbook, use `employment-documents`. Not for a co-founder, use `cofounder-search`. Not for option pools, use `cap-table-and-terms`. Not for who owns code, use `ip-and-open-source`. Not for team rules, use `company-operating-system`.
license: MIT
metadata:
  author: Japonics
  version: "1.3.0"
  knowledge-date: "2026-12-27"
  stage: team
---

# First hire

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

The founder leaves with a decision on whether to hire at all and, if yes, the papers to do it properly: a role sheet, an ad that describes the work, an interview plan that treats candidates equally, a cost comparison that includes everything on top of gross pay, the right kind of contract for how the work will really be done, and the questions to take to an employment lawyer. This skill refuses to dress up a job as a contractor arrangement because it is cheaper, to promise equity in a chat message, and to draft a dismissal letter without the country's rules being checked by a lawyer.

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

Read, if they exist: `startup/brief.md`, `startup/decisions.md`, `startup/numbers/` (runway and monthly costs), `startup/operations/` (how the team works, who decides what), `startup/founders/` (founders' agreement, vesting), `startup/funding/` (cap table, investor terms on an option pool) and anything in `startup/team/`.

Ask only what the files do not answer, five questions at most:

1. In which country is the company registered, and in which country will this person live and work? (If they differ, the rules of the place of work usually count as well.)
2. What work would this person take over, how often does it come back, and what would be different after three months?
3. How many months of runway are there today, and what can the company pay per month for this role, everything included?
4. How will the work really be done: who sets the hours and the place, who hands out tasks, would they work for others too?
5. Is the task now to decide and hire, to check an existing arrangement, to settle equity, or to handle a problem with someone already on the team?

**Everything here with legal or tax effect is a draft for a specialist.** An employment lawyer in the country where the person works checks the contract type, the contract and any parting before it is signed or said; a payroll accountant checks the rates before the first payday; a tax adviser checks equity before it is promised. Tell the founder so in the reply, each time. The references give mechanisms and statutory periods; every wage, rate and limit is read at the official page on the day.

**Never put a real candidate's or employee's name, CV, health information or performance notes into a prompt, a search or a published file.** Work with roles and initials; the founder fills in names in their own document.

## Workflow

1. **Decide whether to hire at all.** Load `references/decide-and-define.md`. Check four things: the work comes back every week and the founder already knows how to do it; the cause of the work cannot be removed (fix the login screen before hiring support for login questions); it is not a one-off project (contract it out) or simple repetitive work (try AI first, see `ai-for-founders`); and the runway holds with the full cost for twelve months. Paul Graham's warning is the canon here: hiring too fast is what most often kills startups that have raised money. If the check fails, say so first and stop with what to do instead. Done when `startup/team/<role>/decision.md` says hire, do not hire, or contract out, with the reasons.

2. **Define the role by outcomes.** Copy `assets/role-sheet.md` and fill it in: the result after three months, three things done every week, what is needed on day one and what will be learned, who the person reports to, what they decide alone. Then build the ad with the tool (see Tools). A field the founder cannot fill in means it is too early to hire. Done when the role sheet has no empty line and the ad states the pay range.

3. **Choose the kind of contract from how the work will be done.** Load `references/contractor-or-employee.md`. Run the scorecard for an ordinary week (see Tools); better still, the founder and the other person each answer it and compare. Then open the act or page linked in the country row, check the test in the text that applies today, and write the page and the day into `contract-type.md`. If the company will direct the work and set the place and hours, it is employment whatever the contract is called. Use the authority's own tool where there is one (the United Kingdom's CEST, Germany's status determination). Done when the decision and its reasons are written down, with a review date six months out. If it is genuine contract work, fill in `assets/contractor-agreement.html` (see Tools) and send it to the employment lawyer and the accountant. Do not fill it in for work that failed the scorecard: a better contract does not cure a job.

4. **Work out what it costs.** Load the country table in `references/hiring-law-by-country.md` for what comes on top of gross pay, open the pages named in its last column, read the rates for the contract's start date, and run `scripts/hire_cost.py` (see Tools) with the founder's figures. Compare employee and contractor over twelve months, then test the runway with the new cost (`runway-and-unit-economics`). A lower contractor cost is not a reason to choose a contractor: if the work is a job in practice, the risk of back payments stays with the company. Done when `startup/team/<role>/cost-comparison.md` shows both totals, the assumptions, and the months of runway after the hire.

5. **Find people and interview them fairly.** Load `references/find-and-interview.md`. Copy `assets/interview-plan.md`: the same steps, the same questions and the same scoring for everyone; a paid work sample of two hours at most on invented data; scores written separately before discussion; references only with the candidate's permission. Give candidates the privacy information (`assets/candidate-privacy-notice.md`), collect only what the role needs, and set a deletion date for unsuccessful candidates' data. Check the list of what may not be asked. Done when the plan, the scorecard and the notice are ready before the first candidate is contacted.

6. **Make the offer.** Load `references/hiring-law-by-country.md` (what must be in writing, by when; trial periods; registration), open each linked article the terms depend on (more pages in `references/official-sources.md`) and note page and day in `offer-terms.md`, and, if equity is on the table, `references/employee-equity-europe.md`. Run the stock-options decision tool (see Tools). State equity as a number of options or shares, the percentage of the fully diluted total, the vesting, what happens on leaving, and three sale prices including a poor one; never as "a percentage one day". A lawyer writes the plan and a tax adviser checks it before the first promise. Once the terms are settled, `employment-documents` drafts the offer letter, the employment contract and the papers for the first day, and checks the contract against the country's limits; a lawyer reviews all of them. This skill produces the term list and the questions, see `references/onboarding-feedback-letting-go.md` section 1. Done when `startup/team/<role>/offer-terms.md` lists the terms and `lawyer-questions.md` lists what the lawyer must answer.

7. **Plan the first 30 days.** From `references/onboarding-feedback-letting-go.md`: accounts and equipment ready before day one, one small task that can be finished in the first week, three conversations (after one week, two weeks, a month), and the pages of the knowledge base the person reads first (`company-operating-system`). Done when `startup/team/<role>/onboarding.md` has dates.

8. **Feedback, and parting if it comes to that.** For a problem at work, prepare the conversation with the tool (see Tools): one fact with a date, its effect, a question, a measurable expectation, what the founder will provide, a date to come back. Raise it the same week. If a fair attempt changes nothing, load the parting section of the reference and answer the five questions for the country (reason, notice, form, special protection, payments) before anything is said. Call a lawyer before handing over a letter if the person is protected, on sick leave, has reported wrongdoing or harassment, or if the founder wants to end the contract without notice. A person decides about a person's job; an AI may summarise notes the founder then checks. Done when the conversation plan exists, or the lawyer has the file.

9. **Hand over the specialist list.** Fill `assets/lawyer-questions.md` with the open points gathered in steps 3 to 8 and what to bring. Append each decision to `startup/decisions.md`.

## Tools

Run from this skill's folder. Pass the founder's own answers and say which inputs were defaults.

```bash
# Job ad that describes the work (text builder)
python3 scripts/cookbook_tool.py show first-hire
python3 scripts/cookbook_tool.py run first-hire role="..." company="..." result="..." tasks="..." must="..." pay="..." place="..." test="..."

# Is this really a contractor (scorecard, 10 answers: y yes, p partly, n no), for an ordinary week
python3 scripts/cookbook_tool.py run contractor-or-employee answers=y,y,p,n,n,y,y,p,n,y

# Which equity model fits (decision tree; run with fewer answers to see the next question)
python3 scripts/cookbook_tool.py show stock-options
python3 scripts/cookbook_tool.py run stock-options answers=2

# Plan for a conversation about a problem at work (text builder)
python3 scripts/cookbook_tool.py run feedback-and-letting-go name="..." fact="..." effect="..." expect="..." help="..." date="..."

# 12-month cost of an employee against a contractor (own script; arithmetic only, no built-in rates, sends nothing anywhere)
python3 scripts/hire_cost.py --help      # amounts may be written 4200.50 or 4200,50; 1,500 is refused
python3 scripts/hire_cost.py --gross 3000 --employer-rate 33.8 --monthly-extras 150 --one-off 1800 \
    --contractor-day-rate 280 --contractor-days 18 --cash 60000 --burn 6500
```

The agreement with a contractor:

```bash
python3 scripts/document.py start assets/contractor-agreement.html startup/team/<role>/contractor-agreement.json     # empty data file with every field
python3 scripts/document.py check assets/contractor-agreement.html startup/team/<role>/contractor-agreement.json     # what is missing
python3 scripts/document.py render assets/contractor-agreement.html startup/team/<role>/contractor-agreement.json --out startup/team/<role>/contractor-agreement --md
```

Markdown is enough to read, correct and discuss. When the founder asks for a file to sign or send, use `--pdf` in place of `--md`; `--docx` makes a Word file if the other side wants one.

For a sole trader in Poland, use the Polish agreement `assets/contractor-agreement.pl.html` in all three commands: `python3 scripts/document.py render assets/contractor-agreement.pl.html startup/team/<role>/contractor-agreement.json --out startup/team/<role>/contractor-agreement --md`. It has no `law` and adds `contract_type` (dzielo: a defined result, ends by withdrawal; uslugi: services with a record of hours, ends by notice). Dates are written out (`20 grudnia 2026 roku`), so that a sentence does not end with two full stops.

Decisions: `law` (the contractor's country), substitute allowed or not, fixed or time-based fee, when the rights pass, AI tools, access to personal data. The filled example next to the template shows every field; its companies are invented. Take values from the founder, leave unknown ones null, and never fill in `_status.reviewed_by` yourself. `--notes` prints an internal copy with the explanations: it does not go to the other side.

Tool ids used: `first-hire`, `contractor-or-employee`, `stock-options`, `feedback-and-letting-go`. Where a tool prints a warning about rates or review, repeat it to the founder. If Python is not available, read `tools/<id>.json` and follow it by hand.

## Output

All files go to `startup/team/<role>/` unless stated.

| File | Outline |
|---|---|
| `decision.md` | Hire, do not hire, or contract out; the four checks; what was tried first |
| `role-sheet.md` | Result after three months; weekly work; needed on day one; reports to; decides alone; pay range; place and hours (from `assets/role-sheet.md`) |
| `job-ad.md` | Output of the `first-hire` tool, with the pay range |
| `contract-type.md` | Scorecard answers from both sides; the country's tests; the decision; review date |
| `contractor-agreement.json`, `.md` | Only for genuine contract work: results with a test for done, independence, fee, rights, confidentiality, end. For the lawyer and the accountant |
| `cost-comparison.md` | Employee and contractor over twelve months; assumptions with the official page and the day read; runway after the hire |
| `interview-plan.md` | Steps, questions, work sample, scorecard, who scores, what is not asked (from `assets/interview-plan.md`) |
| `candidate-privacy-notice.md` | Who the controller is, purposes and lawful basis, recipients, retention, rights |
| `offer-terms.md` | Pay, contract type, start, trial period, hours and place, equity terms if any, IP and confidentiality points for the lawyer |
| `onboarding.md` | Before day one; first week task; three conversations with dates |
| `lawyer-questions.md` | Questions for the employment lawyer and the tax adviser, and what to bring |
| `startup/team/feedback/<date>-<initials>.md` | Output of the feedback tool. Keep this folder restricted to the founders |

`offer-terms.md`, `contract-type.md`, `cost-comparison.md` and `candidate-privacy-notice.md` start with: "Status: draft. Not reviewed by a lawyer or an accountant. Do not sign, send, promise or pay before review." It comes off only when the founder names who reviewed the file and when.

## Quality bar

- Is the decision to hire, or not to, stated first with its reasons?
- Is the role defined by a result after three months, not by a list of traits?
- Does the ad give the pay range, and does the plan avoid asking about earlier pay?
- Do all candidates get the same steps, questions and scoring, with a paid work sample of two hours at most?
- Is the contract type chosen from how the work will be done, with the country's tests named?
- Was every legal rule the result depends on opened on its official page, with the page and the day written down, or marked unchecked?
- If there is a contractor agreement: does it describe results rather than hours, match the ordinary week, and still carry its draft marking?
- Does the cost comparison include employer contributions and extras, with each rate read today on an official page that is named, and the runway after the hire?
- Is any equity stated as a number, a percentage of the fully diluted total, vesting, leaver terms and three sale prices, with tax treatment marked as unconfirmed until an adviser has checked it?
- Do the offer terms, contract-type note and cost comparison start with the draft status line, and does the reply say which lawyer, accountant and tax adviser must check what before signing, promising or paying?
- Do the lawyer's questions exist as a file, with what to bring?
- Are real people's names and sensitive details absent from prompts and published files?

## When to bring in a specialist

- **Employment lawyer in the country where the person works:** before the first employment contract is signed; when several people work long-term on invoices; when hiring in another country; when a letter from an authority arrives; before any dismissal of a protected person, a person on sick leave, or a person who has reported wrongdoing or harassment; before ending a contract without notice; before several dismissals at once. Bring the contracts, sample invoices, the meeting calendar, a description of each person's ordinary week, notes from conversations, and the draft of the reason.
- **Tax adviser:** before the first promise of equity; when someone will work from another country (employer registration, permanent establishment); when a contractor is to receive shares or options. Bring the articles of association, the list of people with country and contract type, the last valuation and the investor's terms. Ask whether the tax office can confirm the valuation or the tax treatment in advance.
- **Payroll accountant:** before the first payday, for registration, contributions and payslips.
- **Data protection adviser:** before using automated tools to rank candidates, before background checks, and before screening candidates' public profiles.

## Related skills

- `employment-documents`: offer letter, employment contract, information on conditions, handbook and staff privacy notice, once this skill has settled the terms.
- `employee-options`: the option plan and the grant letter.
- `runway-and-unit-economics`: the runway with the new salary.
- `ai-for-founders`: what to hand to AI before hiring for it.
- `company-operating-system`: decision rights, spending limits and the knowledge base the new person reads.
- `ip-and-open-source`: who owns what an employee or contractor creates.
- `cap-table-and-terms`: the option pool in the cap table and investor terms.
- `founders-agreement`: when the person is closer to a co-founder than to an employee.
- `privacy-policy` and `data-processing-agreement`: candidate and employee data in the company's records and tools.
- `founder-wellbeing`: when the founder is the one who cannot go on.
- `specialist-review`: finds the specialist, packs the documents and records what was reviewed.

## Sources

Built on these Japonics Startup Cookbook articles, where the founder can read the human version and use the same tools in the browser:

- [Your first hire](https://japonics.io/startups/cookbook/first-hire)
- [Contractor or employee](https://japonics.io/startups/cookbook/contractor-or-employee)
- [Stock options for your team](https://japonics.io/startups/cookbook/stock-options)
- [Feedback and letting someone go](https://japonics.io/startups/cookbook/feedback-and-letting-go)

Method, in our own words: Paul Graham's "Default Alive or Default Dead?" on hiring too fast; Harj Taggar's Y Combinator guide to hiring a first engineer; Sam Altman's essay on employee equity; Max Hodak's and Max Junestrand's Startup School 2026 talks. These describe US practice (at-will employment, ISOs, 90-day exercise windows); the references say what changes in Europe. European equity practice: the Not Optional campaign and Index Ventures' "Rewarding Talent". Law: Directives (EU) 2023/970, (EU) 2019/1152 and 2000/78/EC, the GDPR, and national statutes and government portals for each country. The full list with what each source contributed is in `references/sources.md`.
