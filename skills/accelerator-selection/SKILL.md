---
name: accelerator-selection
description: Produces a shortlist of accelerators, incubators, fellowships or studios compared like for like (equity at several next-round valuations, fees, cash that really stays, weeks away, where the company must be registered) with a recommendation that may be "none of them yet", and a clause-by-clause review of an accelerator contract for a lawyer. Use when a founder asks "should we join an accelerator", "accelerator or incubator", "is this accelerator worth the equity", "YC vs a European accelerator", "how much equity does an accelerator take", "they charge a programme fee, is that normal", "check this accelerator agreement", "is this accelerator a scam", or "what should I ask alumni". Not for writing the Y Combinator application or interview practice (use `yc-application`), grants, deadlines and the full programme catalogue (use `grants-and-programmes`), choosing between investors or raising a round (use `fundraising-strategy`), or a fund's term sheet (use `cap-table-and-terms`).
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: funding
---

# Accelerator selection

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

The founder leaves with a written comparison of the programmes that could close their gap, counted the same way for each, and a recommendation with reasons. If a contract is on the table, they also leave with a clause-by-clause review and a list of questions for a lawyer. This skill does not tell a founder a contract is safe to sign, and it says "none of them yet" when that is what the evidence shows.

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

Read, if they exist: `startup/brief.md`, `startup/decisions.md`, `startup/funding/` (earlier comparisons, an answer bank, a YC decision), and the outputs of `runway-and-unit-economics`, `fundraising-strategy`, `cap-table-and-terms` and `grants-and-programmes`.

Work out which job the founder came for:

| The founder says | Start at |
|---|---|
| "Should we join an accelerator?", "which type?" | Step 1 |
| "Compare these programmes", "is X worth it?" | Step 3, after a short pass through steps 1 and 2 |
| "We got an offer", "check this agreement" | Step 5, then step 4 for the cost |

Ask only what is missing, five questions at most:

1. Which country is the company in (or will be), where do the founders live, and where are the customers?
2. What exists today: team, product, paying customers, months of runway?
3. What is the one thing missing that stops the company moving this quarter?
4. Which programmes are you considering, and do you hold a written offer or contract from any?
5. How many weeks can every founder give full time, and can you leave the country for them?

## Workflow

### 1. Name the gap and test whether any programme closes it

Load `references/programme-types.md`.

1. Get the gap in one sentence. If the founder answers with a description of a programme ("mentoring", "exposure", "a deadline"), ask again what is stuck.
2. Match the gap to what closes it (section 3 of the reference). Often it is not a programme: customer conversations, a co-founder, an angel, a grant.
3. Run the "none of them yet" signs (section 4). If one holds, say so now, before any comparison, with the thing to do instead and the date or condition for looking again.
4. If a programme does fit, state the type and what should be different at the end, as a number or a fact.

Done when the gap, the matching type and the end goal are written down, or "none yet" is stated with its reason.

### 2. Build a shortlist of at most five

1. Start with the programmes the founder named. Add candidates of the matching type: first from the founder's country and region, then Europe-wide, then abroad. `references/terms-compared.md` section 4 links the official terms pages of ten programmes and says what type of deal to expect at each. For anything else, incubators and public programmes included, use `grants-and-programmes`, which holds the catalogue with official links. Whether a call is open is only on the programme's own page.
2. Drop programmes the team is not eligible for: stage, age, sector, country of the company, presence required. Say why each was dropped.
3. Aim for the cookbook's three: one ambitious, one realistic, one the team can apply to this month. Keep "no programme" as a column of its own.
4. A seed fund or an angel belongs in the table as the alternative price of the same money, not as a programme.

Done when each programme on the list has a reason to be there that refers to the gap.

### 3. Read the current terms at the source

Load `references/terms-compared.md`. It explains the types of deal and holds no amounts, percentages or dates, because these change by cohort. For each programme open its own terms or FAQ page today, name the type, fill the ten cells of section 3 and record, with the link and the day: fixed money and percentage, instrument, second part and what prices it, fees in cash and in equity, later-round rights, weeks and place, where the company must be registered, whether any part is public aid. If you cannot open a page, give the link and no figure.

Where the page is silent, write "not published" and add the question to a list for the programme (section 5 of `references/alumni-questions.md` has the wording). Jurisdiction is the question most often left open and the one that costs a European company most.

If the founder holds a written offer, the offer replaces the page.

Done when every cell of the comparison is a dated fact, "not published, asked on [date]" or "does not apply".

### 4. Count the cost the same way for each

Load `references/true-cost-method.md`.

1. Copy `assets/programmes.example.json` to the founder's workspace as `startup/funding/accelerators/offers.json`. The programmes in it are invented and show how to fill each type: delete them and enter the shortlisted ones with the terms from step 3, the link in `source` and the day in `read_on`.
2. Ask the founders for their own costs of taking part (travel, months abroad, lawyers and tax advice for a new parent company) as quotes, not guesses. Put them in `own_costs`. If they have no quotes yet, leave zero and say the net cash is overstated.
3. Ask for three next-round caps: what the team could get today, what it hopes for, and one between. Do not borrow the example cap from a programme's page.
4. Run `python3 scripts/programme_cost.py --file <offers.json> --cap <low,mid,high> --sold 20`. For a single offer with no fee, `python3 scripts/cookbook_tool.py run what-you-give-up equity=... cash=... safe=... cap=... sold=...` gives the same sum with a verdict.
5. Report for each: total equity at each cap, net cash, net cash per 1%, weeks away. Say which inputs were assumptions. Flag any offer whose net cash is zero or negative as equity for services.
6. Add what cannot be counted: a required new parent company and the tax question it raises, public aid used up, rights taken.

Done when the table in `assets/comparison.md` is filled and the founder can see why two offers with the same headline percentage differ.

### 5. Read the contract, if there is one

Load `references/contract-red-flags.md`. Work from the founder's copy of every document.

1. List the documents and what is referred to but missing. Ask for the missing ones.
2. Read in the order of section 2: definitions, fees, equity, intellectual property, control, exclusivity, ending, liability, law, deadline.
3. For every clause that matters, record the clause number, a paraphrase and a grade of normal, ask or stop, using the table in section 4. Record what a good contract would state and this one does not.
4. Find every fee under every name and put it into the cost table.
5. Run the scorecard with the founder, ticking only what the documents say: `python3 scripts/cookbook_tool.py run accelerator-red-flags answers=...`. Report the score and say that the scorecard has not been reviewed by a lawyer. Then check the items the scorecard does not cover: ratchets, preferences, rights of first refusal, a share of future fundraising, sponsor exclusivity.
6. Ask which instrument and formalities apply to the founder's company form and country (section 6) and mark what needs a local lawyer. Open every act you name before you write it down, at the link in the reference or from `references/official-sources.md`, and put the page and the day beside it.
7. Note the behaviour: time given, answers in writing, alumni named.
8. Draft the email asking for changes (section 9), one request per clause.

Fill `assets/contract-review.md`. State the founders' position as one of three: sign after a lawyer confirms, sign only if named clauses change, do not sign. Never write that a contract is safe.

Done when every "stop" and "ask" item has a clause number and a requested change, and the lawyer's brief is complete.

### 6. Check with alumni

Load `references/alumni-questions.md`. This step is the founder's to do. Your part is to make it easy and to read the answers.

1. Help find three alumni per serious candidate: one recent, one older, one whose company did not do well or left early. At least one is found by the founder, not offered by the programme.
2. Draft the first message and the call questions for this founder's gap.
3. After each call, fill the notes template and classify the evidence: named results, or adjectives.
4. Send the programme the written questions that are still open.

If the founder has not spoken to anyone, the comparison says so and the recommendation is provisional.

### 7. Recommend

1. Lead with the recommendation: join one, apply to two, none of them yet, or see a lawyer first. "None yet" carries a date or a condition for looking again.
2. Give three reasons that refer to the gap, the cost table and the alumni evidence.
3. Say what you do not know and what would change the answer.
4. Apply Y Combinator's own test to every candidate with the total percentage, not the headline: is the programme likely to improve the company's outcome by more than it takes?
5. Append the decision to `startup/decisions.md`.

## Tools

Run every command from this skill's folder. If Python is unavailable, read `tools/<id>.json` and follow it by hand.

| Command | Use |
|---|---|
| `python3 scripts/cookbook_tool.py run what-you-give-up equity=6 cash=100 safe=300 cap=8 sold=20` | calculator for one offer with the terms you read (invented example values). `equity` percent given at once, `cash` and `safe` in thousands (`safe` is the part priced later, 0 if none), `cap` in millions, `sold` in percent |
| `python3 scripts/cookbook_tool.py run accelerator-red-flags answers=y,y,n,p,y,y,n,y,n,y` | scorecard: ten statements about the contract, `y` yes, `p` partly, `n` no |
| `python3 scripts/programme_cost.py --file offers.json --cap 4,8,15 --sold 20` | any number of offers side by side at several caps, with fees, warrants and own costs: total equity, net cash, net cash per 1%, share the team keeps (`--only`, `--json`). `--cap` is required: it is the founders' estimate |
| `python3 scripts/programme_cost.py --name "Local accelerator" --currency EUR --fixed-cash 50000 --fixed-pct 6 --fee-cash 15000 --own-costs 4000 --cap 4,8` | one offer from flags |
| `python3 scripts/programme_cost.py --template` | prints an empty offers file |

`programme_cost.py` uses the standard library only, makes no network calls and writes nothing. It has no programme's terms built in, keeps each offer in its own currency and says so when a row has no source or was read before today. Both tools treat the cap as post-money, add percentages and ignore option pools: good for comparing offers, not for a cap table. Always pass the founder's own numbers and say which inputs were defaults.

The cookbook's programme catalogue with filters ships with `grants-and-programmes`, not with this skill.

## Output

| File | Outline |
|---|---|
| `startup/funding/accelerators/comparison.md` | From `assets/comparison.md`: the gap and the end goal; the recommendation first; the like-for-like table with the link and reading day of every term, including a "no programme" column; caps assumed; what the numbers do not show; known, assumed, unknown; next steps |
| `startup/funding/accelerators/offers.json` | The terms used for the calculation, each with its source and the day it was read |
| `startup/funding/accelerators/alumni-notes.md` | One block per call, from the template in `references/alumni-questions.md` |
| `startup/funding/accelerators/contract-review.md` | From `assets/contract-review.md`: documents, the deal in a paragraph, cost, scorecard, clauses graded with numbers, what is missing, behaviour, questions for the programme and for the lawyer, the founders' position. Only when there is a contract |
| `startup/decisions.md` | Appended: date, decision, reason, evidence, who decided |

## Quality bar

Each is a yes or no.

- Is the gap written in one sentence, and does each shortlisted programme say how it closes that gap?
- Was "none of them yet" tested before the comparison, and stated first if it holds?
- Were every programme's terms read at its own page or in the written offer today, with the date and link in the table?
- Is every unknown written as "not published" with the question sent, and none filled from memory?
- Does the table show total equity at three caps the founders chose, and net cash after fees and own costs?
- Are currencies kept apart, or converted once with the rate, source and date stated?
- Is the required country of registration shown for each programme, with the consequence for this company?
- Does the comparison include a "no programme" or "angel" column?
- Has the founder spoken to alumni, or does the recommendation say it is provisional?
- For a contract: does every flagged item carry a clause number, and does the review say that the scorecard has not been reviewed by a lawyer?
- Does every legal rule in the review carry its article, the official page and the day it was read?
- Does the output avoid saying a contract is safe or fine to sign?
- Is the recommendation free of any push towards a programme, a service or Japonics itself?

## When to bring in a specialist

| Trigger | Who | What to bring |
|---|---|---|
| Any programme takes equity or a right to it | A lawyer who has handled startup investments in the company's country | All documents and annexes, the rules, articles of association, shareholder list, founders' agreement, `contract-review.md`, the programme's written answers |
| Documents under foreign law, or a foreign court | The same lawyer, who says whether a second one abroad is needed | The same |
| The programme requires a new parent company abroad | Tax adviser in each founder's country and a lawyer in the new jurisdiction. See `company-formation` and `yc-application` | Cap table, value estimate, grant and investment agreements |
| Any "stop" clause: personal guarantee, IP assignment, full ratchet, share of future fundraising, long exclusivity | Lawyer, before any reply to the programme beyond asking for time | The clause and the programme's explanation |
| The company holds or plans public funding | Grant adviser or the funding body | Grant agreements and the list of public aid received |
| Founders must relocate | Immigration lawyer for the destination | Citizenship, residence and role of each founder |

The cookbook article on accelerator contracts has not yet been reviewed by a lawyer, and nothing in this skill has been either. Say so when you hand over a contract review.

## Related skills

- `grants-and-programmes`: the full catalogue with official links, incubators, public programmes and non-dilutive money.
- `yc-application`: Y Combinator in depth, from the decision to apply through the interview, and US fellowships.
- `fundraising-strategy`: whether to raise at all, and angels and funds as the alternative.
- `cap-table-and-terms`: SAFEs, convertible loans, dilution and a fund's term sheet in full.
- `company-formation`: a parent company abroad and what the move costs.
- `runway-and-unit-economics`: how many months the team has, which decides how much a programme's time costs.
- `customer-interviews`, `idea-validation`: when the real gap is not knowing the customer.
- `cofounder-search`: when the real gap is a co-founder.
- `ip-and-open-source`: who owns the code, before anyone asks for it.
- `contract-review`: any other contract somebody asks you to sign.

When the gap is having nobody to think aloud with, other founders close it without equity. One option is a Circle in [Founders Dojo](https://japonics.io/startups/founders-dojo), Japonics' online peer groups of 8 to 20 founders who do not compete with each other.

## Sources

Built on three articles of the [Japonics Startup Cookbook](https://japonics.io/startups/cookbook), where the same tools run in the browser: [Accelerator, incubator, fellowship: the differences](https://japonics.io/startups/cookbook/accelerator-or-incubator) (with the programme catalogue), [What you really give up](https://japonics.io/startups/cookbook/what-you-give-up) and [Red flags in an accelerator contract](https://japonics.io/startups/cookbook/accelerator-red-flags).

No programme's current terms are kept here: `references/terms-compared.md` links the pages where the agent reads them. Method comes from Y Combinator's deal page, FAQ and SAFE documents, Sam Altman's "Getting into Y Combinator" and Dalton Caldwell's Startup School talk, in our own words and translated to Europe: these are the views of one investor, used here as a yardstick and not as the default. The European side rests on Regulation (EU) 2023/2831 on de minimis aid, Directive 2009/133/EC and the German GmbH act. The full list with what each source gave is in `references/sources.md`.

Japonics publishes the cookbook, builds software for startups and runs Founders Dojo, which is its interest in this subject. The owner should confirm before publication whether Japonics has any tie to a programme named here.
