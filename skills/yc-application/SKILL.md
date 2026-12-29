---
name: yc-application
description: Produces a Y Combinator application draft in the founder's own words, a reusable answer bank, an interview drill sheet and a parent-company ("flip") decision memo for a lawyer, for a founder in Europe. Use when a founder says "should we apply to YC from Europe", "help with our Y Combinator application", "review my YC answers", "describe my startup in one sentence", "do we need a Delaware company for YC", "what does YC take", "we have a YC interview, drill me", "we got rejected by YC, can we reapply", or asks about the Thiel Fellowship, Emergent Ventures, Z Fellows, a16z Alpha or South Park Commons. Sharpens what the founder wrote; never invents traction and does not ghostwrite. Not for choosing between accelerators or reading their contracts (use `accelerator-selection`), European grants (use `grants-and-programmes`), the investor deck (use `pitch-deck`), or the tax and legal detail of the flip (use `company-formation`).
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: funding
---

# Y Combinator application, from Europe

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

The founder leaves with a decision on whether to apply and what accepting would set in motion, an application draft that a tired reader understands in one pass, an answer bank they can reuse for every other programme, a drill sheet for the interview and a memo of questions for the lawyer and the tax adviser. This skill edits and questions. It does not write the founder's story for them, and it will not put a number, a customer or an achievement on the page that the founder did not supply.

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

Read, if they exist: `startup/brief.md`, `startup/decisions.md`, `startup/funding/answer-bank.md`, anything in `startup/funding/`, and the outputs of `positioning`, `customer-interviews`, `metrics-and-pmf`, `runway-and-unit-economics`, `founders-agreement`, `company-formation` and `cap-table-and-terms`. Take every fact you can from there.

Then work out which of five jobs the founder came for, because each starts at a different step:

| The founder says | Start at |
|---|---|
| "Should we apply?", "what does YC want from a European company?" | Step 1 |
| "Help with the application", "review my answers" | Step 2, after a two-minute pass through step 1 |
| "We have an interview" | Step 7 |
| "We were rejected" | Step 8 |
| "What about fellowships?", founder is a student or very young | Step 9 |

Ask only what is missing, five questions at most:

1. Which country is the company registered in, or is there no company yet? Where does each founder live and pay tax?
2. Who are the founders, who builds the product, and is everyone full time (or from which date)?
3. What exists today, since when, and what are the numbers with their dates?
4. Does the company hold a grant, outside investors, loans or large contracts?
5. Can every founder spend three months in San Francisco in the batch period?

Before any date or amount reaches the founder, open [ycombinator.com/apply](https://www.ycombinator.com/apply) for dates and [ycombinator.com/deal](https://www.ycombinator.com/deal) for terms, and say when you read them. This skill holds none of these figures on purpose: `references/yc-facts.md` explains how the deal and the process work and which page answers what. If you cannot open the pages, say so, give the links and no number.

## Workflow

### 1. Decide whether to apply, and what a yes would cost

Load `references/apply-from-europe.md` and `references/yc-facts.md`.

1. State the deal in the founder's terms: what YC gives, what it takes, and the total equity at the valuation cap the team could realistically get in its next round. Read the terms on the deal page and pass them to `python3 scripts/yc_check.py deal`, or use the formula in `yc-facts.md` section 3. Explain the mechanism: a fixed part for a known percentage, and an uncapped SAFE whose price the next round sets. Say which caps you assumed.
2. Test the two real reasons not to apply (the business does not suit venture capital; the founders are not committed for years) and the three European ones (nobody can go; a grant or investor blocks the change of ownership; the tax on the share swap is beyond the team). If one holds, say so first.
3. Run the decision tool with the founder's answers: `python3 scripts/cookbook_tool.py run y-combinator-from-europe`. Report its result and say that the cookbook article behind it has not been reviewed by a tax adviser.
4. If there is a company, go through the blocker checklist (section 6 of the reference) and start `assets/flip-decision-memo.md`. Fill in what is known and leave the adviser's questions in place. Open the articles named for the founders' countries (links in section 5 of the reference, more pages in `references/official-sources.md`) and write the page and the day beside each. Do not answer the tax questions yourself: give the country note as "what the cookbook found, unreviewed" and the question to ask.
5. List each founder's citizenship for immigration counsel. Do not name a visa type as the answer.
6. If the team will not or cannot go to San Francisco, stop here and hand over to `accelerator-selection`.
7. If the team is already accepted and pressed to sign: nothing is signed before the tax adviser and the lawyers have answered. Tell YC plainly what needs consent (a grant body, an investor, a former co-founder) and how long it takes. Hiding it helps nobody, and YC's FAQ says many companies in a batch go through this change.

Done when the founder has a written recommendation (apply now, apply after seeing an adviser, apply to a later batch, or do not apply) with reasons, and a dated line in `startup/decisions.md`. Applying and accepting are logged as separate decisions.

### 2. Build the answer bank first

Load `references/answer-bank.md`. The bank is the source for the application and for everything after it, so it comes before the draft.

1. Collect raw facts from the workspace and the founder. Run the builder for a first skeleton: `python3 scripts/cookbook_tool.py run application-answer-bank what="..." problem="..." ...`. Treat every field it reports as missing as a finding.
2. Copy `assets/answer-bank.md` to `startup/funding/answer-bank.md` and fill it. Every number gets a unit, a date and a source. Legal facts match the register.
3. Ask the follow-up a partner would ask about each block: how many, since when, how do you know.

Done when there is one value for every fact, the numbers table has no undated row, and gaps are written as "none yet" or "not measured", not filled with guesses.

### 3. Get the one sentence right

Load `references/writing-the-application.md`, section 4.

1. Ask the founder to walk through what a user does, step by step. Build the sentence from those nouns and verbs.
2. Offer two or three candidate sentences made only of the founder's facts, and say what each loses.
3. Run the email test: the founder sends two sentences to someone outside the field and brings back how that person explained the company.
4. Write the very short, one-sentence, 50-word and 150-word versions into the bank.

Done when a person outside the field has explained the company back correctly. If nobody has, say the sentence is untested.

### 4. Draft the application with the founder, part by part

Open the live form with the founder. Copy `assets/application-draft.md` to `startup/funding/yc/application-draft.md`. Work through the parts in the order of `references/writing-the-application.md` section 3, using sections 5 to 9 for how to review each.

For each part:

1. The founder writes or dictates the answer. If they are stuck, ask the questions from the reference and arrange their own words.
2. You mark what is vague, undated, unexplained to a foreign reader or contradicted by the bank.
3. You propose a tighter version that keeps their voice and adds no fact. Show before and after.
4. The founder accepts, changes or rejects it.

Hold these lines whatever the founder asks:

- Paying is not using, recurring is not one-off, a grant is not revenue, a letter of intent is not a sale, a waiting list is not users. Write each as what it is.
- A weak number is written plainly with its reason and the next step.
- Nobody is listed as a co-founder who is not one. The share split matches the documents.
- The legal-structure answer says what exists and what the team knows about the parent-company requirement.
- The other-ideas answer is not left empty.

If the founder asks you to invent or round up, refuse, say why in one sentence (a partner will ask, and a false figure ends the relationship), and offer the strongest true version.

Done when every part has an answer or an explicit "none yet", and the founder has read the whole draft.

### 5. Plan the video

Load `references/writing-the-application.md` section 10 and the requirements in `references/yc-facts.md` section 6. Agree four bullet points from the bank. The founders record. You do not write a script: YC asks for unscripted speech and it shows. Ask what a person outside the field said after watching.

### 6. Last pass and sending

1. Run `python3 scripts/yc_check.py lint <path to the draft>` and go through the findings with the founder. They are patterns, not verdicts.
2. Run the last-pass list in `references/writing-the-application.md` section 12.
3. Convert the deadline: `python3 scripts/yc_check.py deadline "<date and hour from the live page>" --zone <time zone on the page> --home-zone <the founder's time zone>`. Agree a sending time at least one day earlier.
4. Remind the founder that each co-founder completes their own profile and that a confirmation email proves the application was sent.

Done when the draft's checklist is ticked or each open item has an owner and a date.

### 7. Prepare for the interview

Load `references/interview-drill.md`.

1. Copy `assets/interview-drill-sheet.md` to `startup/funding/yc/interview-drill-sheet.md`. Fill the numbers table from the bank and agree who answers what.
2. Track the twelve core questions with `python3 scripts/cookbook_tool.py run interview done=...`.
3. Run a drill timed to the length in the invitation (ten minutes if it gives none): you ask from sections 5 and 6 of the reference in random order, interrupt after two sentences and follow up on anything vague. No coaching until the timer ends.
4. Give notes: quote the answer, say what was missing, and show the two-sentence shape using only the founder's facts. Rewrite the five worst answers together.
5. Insist on one rehearsal with a real person, ideally a founder who has been through such an interview.
6. For anything the founders do not know, write how and by when they will find out. Never drill an invented number.

Done when a second drill has fewer than three long or vague answers and all founders give the same value for every number on the sheet. If the weak spot is knowledge of the customer, say that no rehearsal fixes it and send them to talk to customers before the interview.

### 8. After a rejection

Load `references/rejection-and-reapply.md`.

1. First day: nothing is sent. Run `python3 scripts/cookbook_tool.py run rejected-what-next`.
2. Record the stage reached and the reason given, in YC's words, or run the self-tests in section 3 of the reference when there was no feedback.
3. Start or update `startup/funding/yc/reapplication-log.md` with the state on the day of applying and one goal with a number and a date.
4. Say plainly whether reapplying next batch makes sense: only if the sentence "since the last application, ... has changed" can be finished with something real.
5. If the rejection is a public grant refusal, note the delivery date and appeal deadline today and hand over to `grants-and-programmes`. Tell the founder to call a lawyer or grant adviser on the first day if the error is one of law or procedure.
6. If the same reason has come back three times, or the business does not fit venture capital, say so and point to `metrics-and-pmf` or `fundraising-strategy`.

### 9. Fellowships, when the person is the application

Load `references/us-fellowships.md`. Open each programme's page before quoting it: calls close and terms change within months.

1. Sort each programme into gift or investment.
2. Run `python3 scripts/cookbook_tool.py run us-fellowships`, then check two things on the page: whether a call is open, and whether the founder may work in the United States if the programme is there.
3. Check the European questions in section 2 of the reference: presence, status in the United States, leaving university, tax on the grant at home.
4. Help the founder choose one hard thing they finished and describe it in their own words. For Emergent Ventures, do not draft or rephrase at all.

Done when there is a shortlist of at most two programmes with the date each page was checked, the open questions for the organiser, and a note to see a tax adviser before any payment.

## Tools

Run every command from this skill's folder. If Python is unavailable, read `tools/<id>.json` and follow it by hand.

| Command | Use |
|---|---|
| `python3 scripts/cookbook_tool.py run y-combinator-from-europe answers=2,1,1` | decision tree: what to do before applying, by company situation (run without `answers` to be asked) |
| `python3 scripts/cookbook_tool.py run y-combinator-application company="..." does="..." user="..." proof="..." insight="..." founders="..." risk="..."` | builder: arranges seven raw facts in reading order and lists what is missing |
| `python3 scripts/cookbook_tool.py run application-answer-bank what="..." problem="..." insight="..." progress="..." team="..." rivals="..." money="..." risk="..."` | builder: first skeleton of the answer bank |
| `python3 scripts/cookbook_tool.py run interview done=1,3,5` | checklist: twelve questions the founders can answer in two sentences |
| `python3 scripts/cookbook_tool.py run rejected-what-next answers=1,2` | decision tree: next step after a no from an accelerator, an investor or a grant body |
| `python3 scripts/cookbook_tool.py run us-fellowships answers=1,2` | decision tree: which fellowship fits |
| `python3 scripts/yc_check.py lint startup/funding/yc/application-draft.md` | finds buzzwords, vague claims, numbers without dates, growth without a base, unfilled gaps, long sentences and long answers (`--strict`, `--json`, `--max-words`) |
| `python3 scripts/yc_check.py deadline "YYYY-MM-DD HH:MM" --zone America/Los_Angeles --home-zone Europe/Warsaw` | converts the deadline you read on the programme's page to local time in European cities and says when to send at the latest; `--now "YYYY-MM-DD HH:MM"`, read in `--home-zone`, shows the time left or how long ago it passed. YC states its deadlines in Pacific time |
| `python3 scripts/yc_check.py deal --fixed-cash ... --fixed-pct ... --mfn-cash ... --cap low,mid,high --sold ...` | what a fixed part plus an uncapped MFN SAFE costs in equity at several next-round caps, with the terms you read on the deal page. No terms are built in |

Pass the path to the draft in the founder's project to `lint`. `yc_check.py` uses the standard library only, sends nothing anywhere and writes nothing. Add `--out FILE` to a cookbook tool to save its result. Always pass the founder's own words and numbers, and say which inputs were left empty.

## Output

| File | Outline |
|---|---|
| `startup/funding/yc/decision.md` | Recommendation (apply now, after advice, later batch, do not apply). The deal as read on YC's page, with the link and the day, and the total equity at each assumed cap. Situation of the company. Blockers found. What accepting sets in motion: parent company, visas, three months, budget lines. Known, assumed, unknown |
| `startup/funding/answer-bank.md` | From `assets/answer-bank.md`: description in four lengths, problem, insight, why now, numbers table with dates and sources, team, competition, model, market, use of money, risk, other ideas, legal facts, questions asked, change log |
| `startup/funding/yc/application-draft.md` | From `assets/application-draft.md`: dates checked at the source, one section per part of the application in the founder's words, video bullet points, sending checklist |
| `startup/funding/yc/interview-drill-sheet.md` | From `assets/interview-drill-sheet.md`: who answers what, numbers sheet, opening answer, drill log, five rewritten answers, unknowns, the day, questions asked afterwards |
| `startup/funding/yc/flip-decision-memo.md` | From `assets/flip-decision-memo.md`: the requirement in writing, the company today, consents and blockers, questions for the tax adviser and the lawyers, cost and time, options, decision. Only when a company exists |
| `startup/funding/yc/reapplication-log.md` | One block per application: batch, date, stage reached, reason, state on that day, one goal, next date. Only after a rejection |
| `startup/funding/fellowships.md` | Shortlist with page-check dates, eligibility for this founder, open questions, tax note. Only for step 9 |
| `startup/decisions.md` | Appended: date, decision, reason, evidence, who decided |

Update `startup/brief.md` if the stage, the team or the numbers changed.

## Quality bar

Check your own result before handing it over. Each is a yes or no.

- Were the YC dates and the deal read on YC's pages today, and does the output say so with the link and the day? If not opened, is there a link and no number?
- Does every number in the draft carry a unit, a date and a source in the bank, and is the same value used everywhere?
- Is every fact in the draft one the founder gave? Could they defend each sentence aloud?
- Could a stranger rebuild a rough version of the product from the description, and has a person outside the field actually explained it back?
- Are paying and non-paying users, recurring and one-off revenue, grants and letters of intent each called what they are?
- Is it plain who builds the product?
- Are local terms explained and the country named?
- Does the draft avoid reproducing the form's questions, and is nothing quoted from YC beyond one short sentence per page?
- Was every tax or company-law article named in the memo opened in this session, with the page and the day beside it?
- If there is a company: does the memo exist, with the tax questions left for the adviser and no tax conclusion presented as fact?
- Does the decision say what accepting would cost in equity at a stated cap, and in weeks away from customers?
- Did `yc_check.py lint` run, and were its findings dealt with or consciously kept?
- Is "do not apply" or "not yet" stated first when the evidence points there?

## When to bring in a specialist

| Trigger | Who | What to bring |
|---|---|---|
| A company already exists and the team will accept an offer, or is invited to interview | Tax adviser in each founder's country of residence | `flip-decision-memo.md`, articles, shareholder list, cap table, latest accounts, estimate of value, grant and investment agreements |
| Acceptance, before signing anything | US corporate lawyer (YC introduces them), plus a home-country lawyer for the share transfer | The same, plus YC's documents |
| Any founder will travel to the United States for the batch or a fellowship | Immigration lawyer | Each founder's citizenship, residence, travel history, role and how they will be paid |
| A public grant, running or in its durability period | Grant adviser or the funding body itself, in writing | The grant agreement and the planned change of ownership |
| A fellowship payment to a person, or leaving university | Tax adviser; the university office | Award letter, payment schedule, the university's rules on leave |
| A grant refusal with an appeal period | Lawyer or grant adviser, on the first day | Application, assessment sheet, rules of the call, proof of the delivery date |
| Founders disagree about the share split while filling in the form | See `founders-agreement`, then a lawyer | Current articles and what each has contributed |

The cookbook articles on Y Combinator from Europe and the Delaware flip are not yet reviewed by a tax adviser, and those on rejection and accelerator contracts not yet by a lawyer. Say so whenever you rely on them.

## Related skills

- `accelerator-selection`: whether an accelerator at all, YC against European programmes on equal terms, and reading the contract.
- `grants-and-programmes`: the full catalogue, non-dilutive money and grant appeals.
- `company-formation`: the US parent and the flip in detail, with Delaware costs.
- `fundraising-strategy`, `cap-table-and-terms`: whether to raise at all, and what SAFEs and dilution do to the founders.
- `pitch-deck`: the deck and the founder video for investors.
- `positioning`, `customer-interviews`, `metrics-and-pmf`: where the description, the insight and the numbers come from.
- `founders-agreement`, `ip-and-open-source`: share split, vesting and who owns the code, which the form asks about.
- `founder-wellbeing`: when rejection or the pace is wearing the founder down.

A founder who has been through a YC interview is a better rehearsal partner than any agent. Peer groups exist for that: one is [Founders Dojo](https://japonics.io/startups/founders-dojo), Japonics' online Circles of 8 to 20 founders who do not compete with each other.

## Sources

Built on six articles of the [Japonics Startup Cookbook](https://japonics.io/startups/cookbook), where the same tools run in the browser: [How to write a Y Combinator application](https://japonics.io/startups/cookbook/y-combinator-application), [Y Combinator for a founder from Europe](https://japonics.io/startups/cookbook/y-combinator-from-europe), [An answer bank for applications](https://japonics.io/startups/cookbook/application-answer-bank), [The interview](https://japonics.io/startups/cookbook/interview), [Rejected: what next](https://japonics.io/startups/cookbook/rejected-what-next) and [Fellowships for young founders](https://japonics.io/startups/cookbook/us-fellowships).

Method comes from Y Combinator's own pages (apply, deal, FAQ, video, documents), Paul Graham's "How to Apply to Y Combinator" and "How to Convince Investors", Dalton Caldwell's Startup School talk on applying, Michael Seibel's "How to pitch your company", Jessica Livingston's interview tips, Sam Altman's "Getting into Y Combinator" and Max Junestrand's Startup School talk, in our own words and translated to Europe. These are an investor's views on what persuades that investor. Terms and dates of YC and the fellowships are not kept here: the agent reads them on each programme's page. The European side rests on Directive 2009/133/EC, Regulation (EU) 2023/2831 and the national provisions cited in the references. The full list with what each source gave is in `references/sources.md`.

Japonics publishes the cookbook, builds software for startups and runs Founders Dojo, which is its interest in this subject. The owner should confirm before publication whether Japonics has any tie to a programme named here.
