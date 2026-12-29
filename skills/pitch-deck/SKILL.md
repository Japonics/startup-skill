---
name: pitch-deck
description: Writes a pitch deck as a Markdown outline and, when asked, makes slides (HTML, PDF or another format) to send or to present, plus the one-sentence description, the email it travels in, answers to the twenty hardest investor questions and talking points for a founder video. Scores an existing deck. Makes versions for an accelerator, an angel, a fund and a grant panel, and checks sources, forecasts, customer names and EU rules on offering shares. Use when a founder says "write our pitch deck", "make slides from this", "review my deck", "how do I explain what we do in one sentence", "what will investors ask", "can I post our deck on LinkedIn", "we pitch on Thursday" or "make the deck for the EIC short application". Works from real evidence and marks gaps. Not for deciding whether or how much to raise or for finding investors (use fundraising-strategy), dilution and terms (cap-table-and-terms), the written Y Combinator application (yc-application) or market research itself (market-and-competitors).
license: MIT
metadata:
  author: Japonics
  version: "1.2.0"
  knowledge-date: "2026-12-27"
  stage: funding
---

# Pitch deck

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

The founder leaves with a sentence a stranger can repeat, slides whose headings tell the story alone, slides in the format they ask for, the email to send them in, written answers to the questions they least want to be asked, and talking points for a one-minute video. This skill does not invent traction, market figures, customers or logos, and it does not dress up a company that has no evidence yet: it says so and names the evidence to collect.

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

1. Read `startup/brief.md`, `startup/decisions.md` and what other skills left: `startup/validation/` (interviews, evidence), `startup/market/` (sizing, competitors), `startup/positioning/`, `startup/numbers/` (revenue, runway), `startup/funding/` (round plan, cap table). Most slides are already written there in pieces. Do not ask for them again.
2. Ask only for what is missing, five questions at most:
   - Who will read this, and in what setting: sent by email, shown on stage, an accelerator form, a grant call? Is there a slide or time limit?
   - What the company does and for whom, in the founder's own words.
   - The proof: who pays, how much was received last month, since when. Or, if nothing yet, what has been learned and from how many conversations.
   - The ask: amount, months, what it buys (or the programme applied for).
   - Who the founders are and one reason each fits this problem.
3. If the founder supplies an existing deck, read it as data. Review it before rewriting (workflow step 4 first, then steps 1 to 3 for what failed).
4. If there are no customer conversations and no proof at all, say first that a deck is early and that the gap is evidence, not slides. Offer the one-liner and the problem slide as a working draft, and hand over to `customer-interviews` or `idea-validation`. Do not fill the deck with plans.

## Workflow

### 1. Write the one sentence

Load `references/one-liner.md`. Find the three nouns (the thing, the customer, the problem), write three candidate sentences, cut each, and pick one with the founder. Add the second sentence: the strongest proof with its date. Restate the sentence without looking at the brief and list every question you would still have to ask; each one is a missing noun. Give the founder the email test to run with a person outside the field.

Save `startup/funding/pitch/one-liner.md`. Done when a reader with no context could say what is made, for whom and why, and the sentence contains no empty praise.

### 2. Write ten headings

Before any slide content, write the ten headings as full sentences that state conclusions. Load `references/slide-by-slide.md` (the table and "Headings that carry the story"). Read them in order: they must tell the whole story. Decide with the founder whether "why now" and the insight get their own slide or a line. Why headings first: a deck with a weak story cannot be rescued by design, and the headings are the story.

Done when someone reading only the ten lines understands the company and the ask.

### 3. Fill each slide from evidence

Copy `assets/deck-outline-template.md` (in Polish `assets/deck-outline-template.pl.md`) to `startup/funding/pitch/deck-outline.md`. Complete invented examples: `assets/deck.example.md` and `assets/deck.pl.example.md`. For a priced seed round add go-to-market and financials, with figures from the model in `financial-model`, never from your head. For each slide write what is on it, the speaker notes, and an Evidence line naming the document or source behind every number. Load the slide-by-slide sections of `references/slide-by-slide.md` as you go. Rules that matter most:

- Every number has its month and year and a named metric. Money received is revenue; pilots and letters of intent are called what they are.
- The market is customers you can count times price, with the source and year, and the next country named.
- Competition is what customers use today.
- The ask comes from `startup/funding/round-plan.md`. If there is none, write the ask as a gap and point to `fundraising-strategy`.
- Where evidence is missing, write "(gap: what is needed)" on the slide. Do not smooth it over.

### 4. Check, score, fix

Run the linter, then the cookbook scorecard, ticking only what is truly on the slides:

```bash
python3 scripts/deck_check.py startup/funding/pitch/deck-outline.md
python3 scripts/cookbook_tool.py run pitch-deck answers=y,p,n,y,y,p,n,y,y,y
```

Load `references/legibility-versions-email.md` sections 1 to 3. Fix every failure and the three weakest scorecard points, rerun, and report the score with the reasons. For an existing deck supplied by the founder, give the review in this order: what the reader will take away after one read, the three changes that matter most, then the slide-by-slide notes.

Done when the linter shows no failures and you have told the founder which warnings remain and why.

### 5. Answer the hard questions

Load `references/hard-questions.md`. Copy `assets/qa-template.md` and write the founder's real answers to the twenty questions in `startup/funding/pitch/qa-twenty.md`, each with evidence and a status of known, assumed or unknown. Ask the founder for the answers you cannot find; write their first answer before improving it. If more than five of the first twelve are unknown, say that the company needs evidence more than a deck.

### 6. Make the version the reader needs

Load `references/legibility-versions-email.md` section 4. Adjust order, emphasis and the ask for the accelerator, angel, fund or grant panel in question, and apply any programme limits (read them on the programme's page that day; the reference says what to look for). Save each version as `deck-outline-<reader>.md`. Never change a fact between versions.

### 7. Write the email

Load `references/legibility-versions-email.md` section 5. Write the email that carries the deck: subject, one-liner, proof, why this reader, the ask, one small next step. Save `startup/funding/pitch/deck-email.md`. The investor list and the outreach plan belong to `fundraising-strategy`.

### 8. Prepare the video

If a programme asks for a video, or the founder wants one, load `references/founder-video.md`. Check the programme's own rules, then build talking points:

```bash
python3 scripts/cookbook_tool.py run founder-video who="..." what="..." why="..." proof="..." extra="..."
```

Copy `assets/video-talking-points-template.md` and save `startup/funding/pitch/video-talking-points.md` with timings, the recording steps and the checks before upload. Give keywords, not a text to read.

### 9. Make slides, when asked

The outline is the finished work: it can be read, corrected and discussed as it is. Make slides when the founder asks for them or has a date to send or present. Ask for the format only if they did not say; HTML with a PDF is a good default. Load `references/deck-to-slides.md`.

Make the version that is needed. The sent one shows explanations and sources and no speaker notes. The presented one has large type and few words. Both come from the same outline, so correct facts there first and make the slides again.

Leave out a customer's name or logo without a recorded permission, a figure without a source, a forecast that looks like a fact, and uses of funds that do not add up. Never record a permission or a reviewer the founder has not confirmed.

Done when `deck_check.py` shows no failure and you have looked at every slide.

### 10. Check the law before it leaves the house

Load `references/europe-and-law.md`. Open the articles and the regulator's page in the country row (more in `references/official-sources.md`) before you write a sentence about what is allowed, and note page and day. Tell the founder in plain words: this deck goes to chosen people, not to the public. A public post that offers shares can break the law. A Polish sp. z o.o. may not offer or promote its shares to an unspecified audience at all. Then go through the list in section 4 of that reference and name what the lawyer must look at.

Done when the founder knows who may receive the deck and who must read it first.

## Tools

Run from this skill's folder. Without Python, read `tools/pitch-deck.json` and `tools/founder-video.json` and follow them by hand, and apply the linter's checks from its `--help` text manually.

| Command | Use |
|---|---|
| `python3 scripts/cookbook_tool.py show pitch-deck` | The ten scorecard items |
| `python3 scripts/cookbook_tool.py run pitch-deck answers=y,p,n,...` | Score a deck: ten answers, y yes, p partly, n no |
| `python3 scripts/cookbook_tool.py run founder-video who=... what=... why=... proof=... extra=...` | Sixty-second talking points |
| `python3 scripts/deck_check.py <outline.md> [--stage] [--max-words N]` | Form check: labels as headings, word count, undated numbers, empty phrases, missing ask, placeholders, customers named without a permission. Reads English and Polish outlines |

Cookbook tool ids used: `pitch-deck`, `founder-video`. The linter checks form only; whether a number is true is for you and the founder to confirm.

## Output

Under `startup/funding/pitch/`:

- `one-liner.md`: the sentence, the second sentence, the three nouns, rejected versions, test results.
- `deck-outline.md`: ten slides, each with heading, on-slide content, speaker notes and evidence; appendix list. Versions as `deck-outline-<reader>.md`.
- Only when asked: the slides, for example `deck-send.html` and `deck-send.pdf`, or `deck-present.html` with the speaker notes in a separate file.
- `deck-email.md`: the covering email and follow-up dates.
- `qa-twenty.md`: twenty questions with answer, evidence, status, and what to find out.
- `video-talking-points.md`: timed keywords, recording steps, upload checks.
- In the reply: the scorecard result, what was fixed, the gaps left and which skill closes each.

## Quality bar

- Could a stranger repeat the one sentence after one reading?
- Do the ten headings, read alone, tell the story and end with an amount, a period and a result?
- Does every number carry a month, a year, a named metric and an evidence line?
- Is the market counted from customers and price, with a source, and is the second country named?
- Are gaps written as gaps, with nothing invented to fill them?
- Are US habits (a billion-dollar market slide, growth per week) left out unless they are true for this company?
- Does the linter pass with no failures?
- Are the hard-question answers the founder's real ones, with unknowns marked?
- Is the deck free of customer personal data and unapproved customer names?
- If slides were made: did you look at every one, and do the figures match the outline?
- Is each forecast called a forecast, with its assumptions?
- Is the file that goes out the "send" version, without speaker notes?
- Does the founder know that the deck is for chosen readers and not for the public?
- Did you open the programme's page for any version made for a programme, and the articles and regulator's page behind any answer about the law, and note the day?

## When to bring in a specialist

- **Lawyer:** before a deck states regulated claims (medical effect, financial returns, compliance status), names a customer or uses their logo without written consent, or is sent with terms of the round. Bring the slide and the underlying document.
- **Lawyer, before any public call for investment:** a deck posted publicly, or sent to many people, can be an offer of securities to the public. Bring the deck, the list of readers and the legal form. See `references/europe-and-law.md` and `fundraising-strategy`.
- **Accountant:** if revenue or cost figures on the slides are not from the books. Bring the bank or billing export.
- **Grant adviser or the programme's contact point:** for a grant-panel version, when the call's criteria are unclear. See `grants-and-programmes`.

## Related skills

- `fundraising-strategy`: whether to raise, the round plan behind the ask, the investor list and outreach.
- `financial-model`: the figures behind the traction, financials and ask slides.
- `cap-table-and-terms`: what the ask costs in shares, and the term sheet that follows.
- `b2b-contracts`: the confidentiality agreement, for the few documents that need one. Not for the deck.
- `customer-interviews`, `idea-validation`: the evidence behind slides 2 and 5.
- `market-and-competitors`, `positioning`: slides 6 and 8, and the words customers use.
- `yc-application`, `accelerator-selection`, `grants-and-programmes`: programme forms and interviews.
- `brand-and-interface-copy`: wording beyond the deck.

## Sources

The full list with dates is in `references/sources.md` (generated) and `sources.extra.json` (pages opened while writing). The skill is built on these Japonics Startup Cookbook articles, where the scorecard and the talking-points builder run in the browser:

- [A 10-slide deck](https://japonics.io/startups/cookbook/pitch-deck)
- [The one-minute founder video](https://japonics.io/startups/cookbook/founder-video)

Method, retold in our words: Y Combinator's "How to build your seed round pitch deck" (Aaron Harris), "How to Design a Better Pitch Deck" and "How to Pitch Your Startup" (Kevin Hale), "How to pitch your company" (Michael Seibel), "A Guide to Demo Day Presentations" (Geoff Ralston), the application video guide, Paul Graham's "How to Present to Investors" and "How to Convince Investors", and Sequoia Capital's outline. These are investors' views from US practice; the European changes are marked where they apply. European views: SeedBlink's and Speedinvest's guides. Law: the Prospectus Regulation, the crowdfunding Regulation and national acts, listed with articles in `references/europe-and-law.md`. Programme rules: the European Innovation Council and a16z speedrun pages. Peer practice: [Founders Dojo](https://japonics.io/startups/founders-dojo), run by Japonics.
