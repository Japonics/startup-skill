---
name: grants-and-programmes
description: Finds the European grants, public loans, tax reliefs and support programmes that fit one founder (country, stage, sector, team), screens eligibility (SME status, de minimis, TRL, company age), and produces a shortlist with fit and effort, a back-planned calendar, an application draft and a blind review against the programme's published criteria, including the honest answer "do not apply". Use when a founder asks "what grants can I get", "is there EU funding for my startup", "EIC Accelerator", "EIC Pre-Accelerator", "EIT", "Women TechEU", "NLnet", "EXIST", "Bpifrance", "WBSO", "PARP", "SMART path", "dotacja z urzędu pracy", "review my grant application", "what is TRL or de minimis", or "should I hire a grant consultant". Covers pl, de, fr, nl, ee, uk and the rest of Europe. Not for choosing an accelerator that takes equity (use `accelerator-selection`), a Y Combinator application (`yc-application`), investors and rounds (`fundraising-strategy`) or tax planning (`startup-taxes-europe`).
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: funding
---

# Grants and programmes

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

The founder leaves with a shortlist of public and non-dilutive money that fits their company, a calendar that says when to start, and, for the programme they choose, an application draft with a review sheet scored against the funder's own criteria. This skill does not invent eligibility, does not promise an award, does not paper over a failed condition, and says "do not apply" when that is the result.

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

Three rules are specific to this skill, because programme terms change faster than anything else in the collection:

- **The catalogue and the references hold no current terms.** They say who runs a programme, what kind of help it gives, what it takes, whom it is for and how it selects. Amounts, rates, deadlines and whether a call is open come from the official page only.
- **Read the page now, and record it.** Open the official page of every programme you shortlist, in this session. Write "read on <date>, at <url>" beside every term you took from it. If you cannot open the page, give the link, state no figure, mark the line "not confirmed" and ask the founder to open it and paste the text. A search result, a news site or your memory does not replace the page. Where the page contradicts this skill, the page wins, and you tell the founder.
- **The founder is the applicant and the author.** Statements in an application become obligations in a grant agreement, and a false declaration (SME status, de minimis, TRL) has legal consequences. You interview, structure, check and review. Some funders restrict or forbid AI: check the programme's policy before you touch any text.

Read first, if they exist: `startup/brief.md`, `startup/decisions.md`, `startup/funding/` (earlier shortlists, the fundraising plan, the cap table), `startup/validation/` or customer-interview notes (evidence of demand), and any runway file. Do not ask for what is already there.

Ask only what is missing, five questions at most:

1. Where is the company registered (or where will it be), where does the team live and work, and since when does the company exist?
2. What are you building, what in it is technically new, and what is the strongest proof it works (a test, a pilot, paying customers)?
3. Who owns the company and the technology: holders above 25%, the founders' other companies, any university or employer involved?
4. What public support has the company or a related company already had in the last three years (grants, free accelerator packages, subsidised loans)?
5. How many months of cash are left, and how many weeks can one person spend on an application?

If the founder wants a review of a finished application only, go to step 7 after a short version of step 1.

## Workflow

### 1. Eligibility screen

Load `references/eligibility-and-state-aid.md`. Fill `assets/eligibility-screen.md` with the founder's answers, each marked known, assumed or unknown.

- Run the SME test with `python3 scripts/sme_status.py` (ceilings from Art. 2 are inputs) whenever anyone holds 25% or more or a founder has another company. Ownership turns a six-person startup into a large enterprise more often than founders expect.
- Run the de minimis calculator (`grant-glossary`) with the founder's own totals, linked companies included.
- Check the undertaking-in-difficulty test. The exemption for young companies depends on which version of the General Block Exemption Regulation the scheme rests on: see section 4 of the reference. Check whether any project work has started.
- Open the articles the result depends on before you write it: Art. 2, 3 and 6 of the SME definition, Art. 3 of the de minimis regulation, the difficulty test of the GBER the scheme rests on. The links are in the reference, further official pages in `references/official-sources.md`. Write the page and the day next to every ceiling.
- State the TRL the founder can prove with a dated document, not the one they feel.

Done when: each screening question has an answer with its evidence, you have written which groups of programmes this rules out, and every unknown on SME status, de minimis, difficulty or started work has an owner and a date. Do not move on with those four unknown.

### 2. Find the candidates

Query the catalogue, then load the reference for the founder's country and the EU reference.

```bash
python3 scripts/programmes.py --region eu,<country code> --stage <stage> --kind grant,loan,relief,fellowship,incubator
```

- Country references: `references/poland.md`, `references/germany.md`, `references/france.md`, `references/netherlands.md`, `references/estonia-and-baltics.md`, `references/united-kingdom.md`, `references/rest-of-europe.md`. EU level: `references/eu-programmes.md`.
- Use the decision tools where the country has one (`germany-programmes`, `estonia-and-baltics-programmes`, `poland-idea-stage`, `katowice-and-silesia`, `eit`).
- Start with the country where the founder lives. Do not propose moving a company for a programme.
- For each candidate that survives the screen, open the official page and read the items under "Read there now" in the reference, or "Read first on the page" in the catalogue: status of the call, amount, rate and own share, conditions, payment mode, deadline with hour and time zone.
- Enter each in the page log of `assets/shortlist.md`: read on <date>, at <url>, what it said. A programme whose page you could not open stays "not confirmed" and never gets the verdict "apply now".
- Check that the call belongs to the current programme period. EU and national schemes are renamed and replaced when a period ends, and old guides stay online.
- A programme that takes equity is an accelerator or a fund: list it under "other routes" and hand it to `accelerator-selection` or `fundraising-strategy`.

Done when: you have up to eight candidates, each with a reading date and address or marked "not confirmed", or a clear statement that nothing fits.

### 3. Shortlist with fit and effort

Load `references/fit-cost-and-when-not-to-apply.md`. For each candidate score fit on its five questions (formal fit, purpose fit, would do it anyway, can carry it, timing), label effort low, medium or high, and name what the programme gives and takes.

Then apply the "do not apply" list in section 5 of that reference to every candidate and to the whole exercise. If the company needs cash within three months, has no evidence of demand, cannot fund the own share, or has nobody free for the weeks, say so first. A founder with no customer conversations is sent to `customer-interviews` before any grant.

Done when: `shortlist.md` holds a ranked table with a verdict per programme (apply now, prepare for the next round, drop), the dropped ones with reasons, and one paragraph of recommendation that starts with the uncomfortable part.

### 4. Calendar

Back-plan from the deadlines you have just read:

```bash
python3 scripts/grant_calendar.py "<id>=<deadline>,read=<date read>,weeks=<n>,time=<hour and zone>,url=<page>"
```

The planner dates each task back from the deadline and warns when a reading is missing or older than 14 days. When it warns, open the page again and rerun. For a call without a closing date use `rolling`, then choose a submission date with the founder.

Add the lead-time items that are not writing (portal registration, eligibility pre-checks, signatures, letters of intent, accountant's statements, translation) and the dates after submission (decision, agreement, first payment, first report). Lay the result over the runway. "Too late" means the next round. Where attempts are limited, as in the EIC Accelerator, a rushed draft costs more than waiting.

Done when: `calendar.md` shows a reading date, a start-by date and a verdict for each programme, at most two applications in preparation at once, and a paragraph on whether the first payment arrives before the cash runs out.

### 5. The cost of the money

For the programme the founder leans towards, fill the cost table from the call text and the model grant agreement: own share, payment mode and bridge cash, reporting, audit, security, IP and licence conditions, equity or financial return, staying in the region and durability, de minimis room used, what it blocks later (a change of ownership, a move abroad), repayment triggers, tax. Use the calculators (`eic-pre-accelerator`, `smart-path`, `france-programmes`, `employment-office-grant`, `uk-programmes`) with the founder's numbers and the rates and ceilings read on the official page. The defaults are invented examples: say so if any stayed in.

Done when: the founder has seen, month by month, cash in, cash out and founder-weeks, and has decided to apply, wait or drop. Append the decision to `startup/decisions.md`.

### 6. The application

Load `references/application-craft.md`. Copy `assets/application-draft.md` and start with its call sheet: who may apply, the evaluation criteria in the funder's exact words with weights and thresholds, limits, eligible costs, earliest start, AI policy.

Then build the six blocks with the founder: problem, innovation, technology readiness with TRL evidence, impact, implementation, team, plus "why public money" in EU calls, and the budget split into eligible and non-eligible costs. Interview for each block; ask for the document behind each claim. Draft prose only where the programme allows it and the founder asks, mark it, and tell the founder to rewrite it in their own words. Where the funder forbids generative AI, as NLnet does, write, restructure, shorten, translate and suggest nothing: explain the rules, check formal conditions and stop there.

Fill the table of promises: every milestone, job, patent and indicator, with "can we reach it" and "how will we prove it".

Done when: every section answers the funder's question in the funder's order, every number has a source, the budget adds up under the call's rules, and the gaps are listed with owners.

### 7. Blind review

Follow section 6 of `references/application-craft.md` and fill `assets/review-sheet.md`:

1. Review with only the call's criteria and the application in view. Use a fresh context or sub-agent if you can; otherwise reread from the page alone and log each place where you needed the conversation to understand the text.
2. Formal check first. One unmet condition stops the review.
3. Score each published criterion on the funder's scale, with the strongest and weakest points tied to sections.
4. Audit evidence, consistency across documents, and deliverability of every promise.
5. Give one verdict: submit, submit after the listed fixes, or do not submit this round.

Say that your score is an estimate, not the funder's. If the estimated total is below the programme's threshold, the verdict is "do not submit this round".

Done when: the review sheet has a verdict, scores per criterion, the three audits and an ordered list of fixes.

### 8. Advisers

If the founder is considering a grant consultant or the application is large, load `references/advisers.md`. Name the free help first (the funder, National Contact Points, Enterprise Europe Network). Score any offer with `grant-adviser`. Tell the founder plainly when you see a warning sign: a guaranteed result, a fee up front before any view on fit, a commission on the amount awarded, a document they cannot read in full, a suggestion to inflate figures, the adviser as supplier in the project, the only login held by the adviser.

Done when: the founder knows whether they need paid help, what a fair contract ties the fee to, and which points go to a lawyer.

### 9. Hand over

Write the files in Output, list what is known, assumed and unknown, and name the next three actions with dates. If the result is "do not apply", write what would have to be true to apply next round and by when.

## Tools

Run every command from this skill's directory. Pass the founder's own numbers and the terms you have just read on the official page. All values below are invented examples. If Python is not available, read the JSON files in `tools/` and follow them by hand.

Catalogue of accelerators, grants, funds, loans, reliefs, credits and visas, without amounts or dates:

```bash
python3 scripts/programmes.py --region eu,pl --stage idea --kind grant,loan,relief
python3 scripts/programmes.py --search "open source"
python3 scripts/programmes.py --id eic-accelerator
python3 scripts/programmes.py --region de --json
```

Regions: `eu us pl de fr nl ee uk other`. Stages: `idea mvp traction`. Kinds: `accelerator incubator fellowship grant fund loan relief credits visa`.

This skill's own scripts:

```bash
# ceilings as STAFF,TURNOVER,BALANCE, read today in Art. 2 of the SME definition; without them the class stays "unchecked"
python3 scripts/sme_status.py --staff 6 --turnover 300000 --balance 250000 --linked 400,90000000,60000000 --micro <...> --small <...> --medium <...>
# a 30% holder and the parent company behind it (partner number 1); add --public-25 when public bodies control 25% or more
python3 scripts/sme_status.py --staff 6 --turnover 300000 --balance 250000 --partner 30,80,12000000,9000000 --partner-linked 1,500,70000000,40000000
python3 scripts/grant_calendar.py "<id>=YYYY-MM-DD,read=YYYY-MM-DD,weeks=5,time=17:00 CET,url=https://..."
python3 scripts/grant_calendar.py --csv deadlines.csv --out calendar.md   # columns: id,deadline,read,url,weeks,time,name
```

Cookbook tools, by purpose:

```bash
# Eligibility and money
python3 scripts/cookbook_tool.py run grant-glossary own=40000 linked=0 plan=75000 limit=<ceiling read on EUR-Lex>
python3 scripts/cookbook_tool.py run eic-pre-accelerator eligible=1 cost=1100000 months=20 have=200000 rate=<%> cap=<EUR> floor=<EUR> advance=<%>
python3 scripts/cookbook_tool.py run smart-path cost=5000000 aid=<%> extra=300000 have=800000 floor=<PLN> cap=<PLN>
python3 scripts/cookbook_tool.py run employment-office-grant plan=45000 limit=<office limit> vat=1 vatrate=<%>
python3 scripts/cookbook_tool.py run france-programmes costs=80000 benefit=15000 cash=5000 cover=<%> cap=<EUR> lump=<%>
python3 scripts/cookbook_tool.py run uk-programmes round=300000 used=20000 pre=1500000 cap=<GBP> seisrate=<%> eisrate=<%>

# Which route
python3 scripts/cookbook_tool.py run eit answers=2,1
python3 scripts/cookbook_tool.py run germany-programmes answers=1,1
python3 scripts/cookbook_tool.py run estonia-and-baltics-programmes answers=3,4
python3 scripts/cookbook_tool.py run poland-idea-stage answers=2,1
python3 scripts/cookbook_tool.py run katowice-and-silesia answers=2,1

# Readiness scorecards (y yes, p partly, n no)
python3 scripts/cookbook_tool.py run eic-accelerator answers=y,p,n,y,p,y,n,y
python3 scripts/cookbook_tool.py run programmes-for-women-founders answers=y,y,y,y,y,y,y,y,y
python3 scripts/cookbook_tool.py run netherlands-programmes answers=y,y,y,y,p,y,y,p
python3 scripts/cookbook_tool.py run grant-adviser answers=y,y,y,p,y,n,y,y,y,p

# Text builders and checklists
python3 scripts/cookbook_tool.py run open-source-grants name="..." what="..." why="..." past="..." tasks="..." compare="..." licence="..."
python3 scripts/cookbook_tool.py run rest-of-europe-programmes programme="..." product="..." stage="..." company="..." people="..." costs="..." name="..."
python3 scripts/cookbook_tool.py run startup-booster-poland operator="..." company="..." product="..." since="..." stage="..." aid="..." goal="..."
python3 scripts/cookbook_tool.py run warsaw done=1,2
```

Use `python3 scripts/cookbook_tool.py show <id>` to see a tool's questions before running it. Replace each `<...>` with the value read on the official page.

## Output

Write to `startup/funding/programmes/`:

| File | From | Holds |
|---|---|---|
| `eligibility.md` | `assets/eligibility-screen.md` | The screen with known, assumed, unknown and what it rules out |
| `shortlist.md` | `assets/shortlist.md` | Recommendation, ranked table with fit, effort and verdict, the page log (read on, at which address), dropped programmes, cost of the money |
| `calendar.md` | `assets/calendar.md` | Deadlines with reading date and address, dated tasks, lead-time items, dates after submission, the runway check |
| `<programme>/application-draft.md` | `assets/application-draft.md` | Call sheet, the blocks, budget, promises, evidence file, gaps |
| `<programme>/review-sheet.md` | `assets/review-sheet.md` | Verdict, formal check, scores per published criterion, three audits, fixes, what the agent wrote |

Append to `startup/decisions.md`: the decision (apply, wait, drop), the reason, the evidence and who decided. Update `startup/brief.md` if the screen produced facts it lacks (SME class, de minimis total, TRL).

## Quality bar

- Does every shortlisted programme have "read on <date>, at <url>" from this session, or the mark "not confirmed" with no figure?
- Is every amount, rate and deadline in the files taken from an official page, and none from this skill, memory or a news site?
- Was every reading older than 14 days repeated before the calendar was handed over?
- Was every legal article the result depends on opened in this session, with the page and the day written next to it?
- Are SME status, de minimis total, difficulty test and "has work started" each marked known with a document, or flagged as blocking?
- Does the shortlist say what each programme takes, not only what it gives?
- Does the recommendation start with the uncomfortable part, and is "do not apply" stated where the list in the reference applies?
- Is every deadline given with hour and time zone, and does the calendar check the first payment against the runway?
- Was the review done against the funder's published criteria, word for word, and does it end in one verdict?
- Does every number in the application have a source, and do the figures agree across documents?
- Is it clear which text the founder wrote and which the agent drafted, and was the programme's AI policy checked?
- Is every amount in a made-up example marked as made up, and nothing else invented?

## When to bring in a specialist

- **Accountant**: before signing any SME or de minimis declaration when ownership is not simple; for the undertaking-in-difficulty calculation; for the budget, VAT and tax treatment of the grant. Bring the cap table, the founders' other companies, three years of accounts, aid certificates.
- **Lawyer**: before signing a grant agreement, a consortium agreement, a contribution or financial-return agreement with an EIT community, an adviser's contract with a success fee, and any rights agreement with a university. Bring the model agreement, the call text and the application.
- **Tax adviser**: before registering a company in a country where the founder does not live (Estonia, the UK), for SEIS and EIS, for JEI, and for any change of the share split made to meet a programme's condition.
- **Grant adviser**: for the SMART path and EIC applications if nobody on the team has the weeks. Choose with `references/advisers.md`.
- **The funder itself**: any doubt about eligibility, in writing, before applying. Keep the answer.

## Related skills

- `accelerator-selection`: programmes that take equity or a fee, and their contracts.
- `yc-application`: the Y Combinator application.
- `fundraising-strategy`: whether to raise at all, and from whom.
- `cap-table-and-terms`: equity, convertible loans, and the effect of the EIC Fund or a regional fund as shareholder.
- `runway-and-unit-economics`: whether the company survives until the money arrives.
- `customer-interviews` and `idea-validation`: the evidence of demand every application needs.
- `company-formation` and `startup-taxes-europe`: where and when to register, and what it costs in tax.
- `ip-and-open-source`: who owns the technology, and licences for open-source grants.
- `pitch-deck`: the deck and video for the EIC short proposal.

## Sources

Built on these Startup Cookbook articles, each with the same tool in the browser:

- [Glossary: TRL, de minimis, SME](https://japonics.io/startups/cookbook/grant-glossary) and [How to choose a grant adviser](https://japonics.io/startups/cookbook/grant-adviser)
- [EIC Pre-Accelerator](https://japonics.io/startups/cookbook/eic-pre-accelerator), [EIC Accelerator](https://japonics.io/startups/cookbook/eic-accelerator), [EIT explained](https://japonics.io/startups/cookbook/eit), [programmes for women founders](https://japonics.io/startups/cookbook/programmes-for-women-founders), [open source grants](https://japonics.io/startups/cookbook/open-source-grants)
- [Germany](https://japonics.io/startups/cookbook/germany-programmes), [France](https://japonics.io/startups/cookbook/france-programmes), [Netherlands](https://japonics.io/startups/cookbook/netherlands-programmes), [Estonia and the Baltics](https://japonics.io/startups/cookbook/estonia-and-baltics-programmes), [United Kingdom](https://japonics.io/startups/cookbook/uk-programmes), [the rest of Europe](https://japonics.io/startups/cookbook/rest-of-europe-programmes)
- Poland: [you only have an idea](https://japonics.io/startups/cookbook/poland-idea-stage), [Startup Booster Poland](https://japonics.io/startups/cookbook/startup-booster-poland), [the SMART path](https://japonics.io/startups/cookbook/smart-path), [grants from the employment office](https://japonics.io/startups/cookbook/employment-office-grant), [Warsaw](https://japonics.io/startups/cookbook/warsaw), [Katowice and Silesia](https://japonics.io/startups/cookbook/katowice-and-silesia)

The official pages opened for this skill are listed, with the date, in `references/sources.md`: the programme pages of the EIC, the EIT, Women TechEU, NLnet and the national agencies; Regulation (EU) 2023/2831 on de minimis aid; Recommendation 2003/361/EC on the SME definition; the General Block Exemption Regulation in its old and new versions; the UK Subsidy Control Act 2022. The method for clear applications draws on Y Combinator's "How to apply" and on Paul Graham's "Default Alive or Default Dead?", both translated to grant practice in Europe.

Japonics, which publishes this skill, builds software for startups and is based in Katowice, so the Katowice section rests on local knowledge and carries a local bias.
