---
name: positioning
description: Produces a positioning sheet built from evidence (what customers would use otherwise, what the product does that those alternatives do not, what that is worth, who cares most, which market frame makes it obvious), a one-sentence and a one-paragraph description, three message tests the founder can run this week, and a list of changes for the landing page. Use when a founder says "nobody understands what we do", "people compare us with the wrong thing", "how do I describe my startup", "who is this really for", "we sound like everyone else", "what category are we in", "help me with our value proposition" or "write our one-liner". Not for writing the page itself (use `landing-page` and `brand-and-interface-copy`), not for the first interviews (use `customer-interviews`), not for a full competitor study (use `market-and-competitors`), not for the price (use `pricing`).
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: customers
---

# Positioning

The founder leaves with one page that says what the product is judged against, for whom it wins and why, in words customers already use, plus a sentence and a paragraph they can say out loud and three cheap tests to run within a week. This skill does not invent customer evidence, does not write a slogan before the substance is settled, and does not produce a positioning for a product nobody has yet talked to a customer about: in that case it hands back a hypothesis sheet and a conversation plan.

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

Read, if they exist: `startup/brief.md`, `startup/decisions.md`, `startup/interviews/` (notes and quotes from customer conversations), `startup/market/` (competitor notes), `startup/sales/pipeline.csv` (the column with the problem in the customer's words and the reasons for "not now"), `startup/pricing/` and the current landing page text. Do not ask for anything those files answer.

Then ask only what is missing, five questions at most:

1. Who has paid, signed up or used it so far, and how many of them would you call happy? (A number and a short description of each group.)
2. What were those people doing about the problem before you, and what would they go back to if you closed tomorrow?
3. Paste three to ten things customers actually said or wrote about the problem or the product, as close to word for word as you can. Remove names.
4. When someone hears your pitch, what do they compare you with? What question do they ask first?
5. Which country and language are the customers in, and do you sell to businesses, consumers or both?

Decide the evidence level before you go on, because it changes what you are allowed to write:

| Level | What the founder has | What you produce |
|---|---|---|
| A | Ten or more conversations or customers, with quotes | A positioning sheet, marked "tested on N people" |
| B | Three to nine conversations, or a few users | A positioning hypothesis, with the weakest field named |
| C | Fewer than three conversations and no users | A hypothesis sheet with every field marked "assumed", and a conversation plan. No one-liner for the website yet |

At level C say plainly that this is guesswork and that five conversations will teach more than any amount of wording. Offer `customer-interviews`.

## Workflow

### 1. Collect the customers' own words

Load `references/evidence-and-alternatives.md`. Build a small table of evidence: the quote or observed behaviour, who said it (role and company type, never a name), and where it came from. Separate what people did (paid, switched, cancelled, built a spreadsheet) from what they said they would do. Behaviour outranks opinion.

Done when you have at least one line of evidence for each of: the problem, the current way of solving it, and the moment it hurts. If a line is missing, write "unknown" in the sheet. Do not fill the hole with a plausible sentence.

### 2. Name the real alternatives

Ask what the customer would do if the product did not exist. The order comes from April Dunford's positioning method: everything later depends on this answer, because customers judge a product against what they would otherwise use, not against the list of companies in the founder's head. Typical answers at this stage: a spreadsheet, a notebook, an intern, an agency, a general tool used for a purpose it was not made for, a large incumbent, or nothing at all.

Keep only alternatives that at least one customer or prospect has mentioned or used. A competitor no customer has ever named goes into a separate "watching" list and stays out of the sheet. Group what remains into at most three alternatives.

Done when each alternative has a source line from step 1 and a note on what it costs the customer today (money, hours, mistakes, risk).

### 3. List what only you have, then ask "so what?"

For each alternative, write what the product has or does that this alternative does not. Capabilities only, stated so that someone could check them: "sends the reminder by SMS and records the patient's reply", not "easy to use". Then for each capability ask "so what?" until the answer is time, money, risk or peace of mind for a named role. Stop when the customer would nod, not when the sentence sounds good.

Attach proof to each value: a measured change at one customer, a quote, a before and after. If there is none, write "to be tested" and say how it could be measured in two weeks. Load `references/sheet-guide.md` for the test each field has to pass and for examples of weak and strong entries.

Done when every value in the sheet has either proof or a dated plan to get it.

### 4. Find who cares most

From the customers and conversations, pick those for whom the value matters far more than for the rest, and write down what they have in common: industry, size, role, situation, trigger. This is the best-fit group. Geoffrey Moore's argument in "Crossing the Chasm" points the same way: win one narrow segment fully and use it as the base for the next, because a small company cannot be the obvious choice for everyone at once.

Write the group so that a stranger could tell in ten seconds whether they belong: "physiotherapy clinics with two to five therapists and no receptionist", not "small and medium businesses". Write who it is not for as well. In Europe add the market: country and language are part of the segment, because the alternatives, the vocabulary and sometimes the law differ by country. See the Europe notes in `references/category-and-europe.md`.

Done when the segment has at least three checkable attributes and a "not for" line.

### 5. Choose the market frame

Load `references/category-and-europe.md`. The category is the word that makes the value obvious to the best-fit group and tells them what to compare you with and roughly what it should cost. Choose between three frames and write down why:

- an existing category the customer already searches for;
- an existing category narrowed for a group ("booking calendar for clinics without a receptionist");
- a new category, only if no existing word fits and the founder can afford to explain it. Early on that is rare.

Check the word against the evidence: has a customer used it, or something close? Check the local-language term too. A direct translation of an English category name is often not what people type.

Done when the category is a term at least one customer has used, or is marked "assumed" with a test in step 8.

### 6. Fill in the sheet and run the builder

Copy `assets/positioning-sheet.md` to `startup/positioning/positioning.md` and fill it in. Then run the cookbook builder with the same content so the founder gets the short note they can also reproduce on the website:

```bash
python3 scripts/cookbook_tool.py run positioning alternative="..." difference="..." value="..." proof="..." segment="..." category="..." notfor="..."
```

Mark each field known, assumed or unknown. Name the weakest field in one sentence at the top of the sheet: that is what the next conversations must settle.

### 7. Write the sentence and the paragraph

Load `references/one-sentence.md`. Write:

- **One sentence** that says what it is and who it is for, in the plainest words available. Michael Seibel's advice to Y Combinator founders is to say the name and what the company does in the simplest terms, with no build-up, and if that is hard, to walk through what the user does. The goal is that the listener understands enough to ask a real question.
- **One paragraph** (three to five sentences): what it is and for whom, what they do today and what it costs them, what changes with the product, the proof, who it is not for.
- **Two variants** of the sentence that differ in substance (a different alternative, value or category), not only in wording, so there is something to test.

Run the checks in the reference on every sentence: no word a customer would not use, no "platform", "solution", "AI-powered" unless a customer asked for exactly that, no claim without proof behind it, and nothing a competitor could say unchanged. Run the legal check in step 9 on any comparison or superlative.

### 8. Design three message tests for this week

Load `references/message-tests.md`. Choose three tests that fit the founder's evidence level and contacts, and write each one into `startup/positioning/message-tests.md` with: the exact text to show, whom to show it to and how many, what to record, and the pass and fail lines decided before the test. Typical set:

1. the explain-it-back test by email (Seibel's "email test");
2. the ten-conversation check using the three questions the builder prints;
3. a five-second test of the headline, or a count of what prospects compare the product with on the next five calls.

Small numbers do not give percentages. State results as counts ("4 of 6 explained it back correctly") and say what would change your mind.

### 9. Check the claims against the rules on advertising

Positioning turns into public claims. Before anything goes on a page, check each sentence against `references/category-and-europe.md`, section "What you may say":

- a factual claim needs evidence you could show (Directive 2006/114/EC Art. 7 for claims to businesses, Directive 2005/29/EC Art. 12 for claims to consumers);
- a comparison that names or points at a competitor must meet every condition of Directive 2006/114/EC Art. 4;
- "number one", "the only", "best" and "certified" are claims of fact;
- the countries differ in how strictly courts read comparisons and superlatives, and the United Kingdom has its own rules. Send named-competitor comparisons to a lawyer before publishing.

Open the act or authority linked for each country where the claim will be seen, read the article as it applies today, and note page and day beside the claim. If the page does not open, say that the point is unchecked.

For a site or ads that are already live, or more than a handful of claims, hand over to `honest-marketing`, which builds the full claims register.

Rewrite risky claims into checkable ones ("the only" becomes what it does, with the proof) and list what was changed.

### 10. Turn it into page changes and close

Write `startup/positioning/landing-page-changes.md`: for each part of the current page (headline, sub-headline, first screen, proof, who it is for, pricing mention, call to action) say what to keep, change or remove and why, tied to a field of the sheet. Do not rewrite the page here: that is `landing-page` and `brand-and-interface-copy`.

Tell the founder the three things in this order: the weakest field, the one sentence, the first test to run. Append the decision to `startup/decisions.md` with the date, the evidence level and the review date (after ten conversations or six weeks, whichever comes first).

## Tools

Run from this skill's folder.

```bash
python3 scripts/cookbook_tool.py show positioning
python3 scripts/cookbook_tool.py run positioning alternative="keeps bookings in a notebook and phones patients" difference="a reminder the patient answers with one tap" value="fewer empty hours in the diary" proof="to be tested" segment="physiotherapy clinics with 2-5 staff and no receptionist" category="a booking calendar with reminders" notfor="hospitals and chains with their own system"
```

The builder (tool id `positioning`) prints a short note and three questions for the next ten conversations. Fields left out print as "to fill in": leave them that way if the evidence is missing. The values above are the cookbook's made-up example, not the founder's. If Python is not available, read `tools/positioning.json` and fill the template by hand.

## Output

All in `startup/positioning/`:

| File | Content |
|---|---|
| `positioning.md` | The sheet from `assets/positioning-sheet.md`: evidence level, weakest field, evidence table, alternatives, differences, value with proof, best-fit group and "not for", category and why, the one sentence, the paragraph, two variants, claims check, review date |
| `message-tests.md` | Three tests from `assets/message-test-log.md`, each with text, audience, count, pass and fail lines, and a results table to fill in |
| `landing-page-changes.md` | Keep, change, remove for each part of the page, tied to the sheet |

Also update `startup/brief.md` (the one sentence, the segment) and append to `startup/decisions.md`.

## Quality bar

- Does every alternative in the sheet trace to something a customer said or did?
- Could a competitor put their name on the one sentence without changing a word? If yes, it is not done.
- Is every value backed by a number, a quote or a dated plan to get one?
- Can a stranger tell from the segment line whether they are in or out?
- Is the category a word a customer has used, or clearly marked as assumed?
- Does the sheet say who the product is not for?
- Are all three tests runnable this week by this founder, with pass and fail lines written before the result?
- Is every statement marked known, assumed or unknown, and is the evidence level stated at the top?
- Have comparisons, superlatives and "only" claims been checked against the national page, with page and day noted, or removed?
- Is the text free of invented quotes, customers and figures?

## When to bring in a specialist

- **Lawyer (advertising or unfair competition law in the target country):** before publishing a comparison that names a competitor or uses their trade mark, a superlative ("the best", "number one", "the only"), a claim about compliance or certification, or a health, financial or environmental claim. Bring the exact wording, the evidence for each claim and the list of countries.
- **Trade mark attorney:** before building the positioning on a new category name or product name the founder wants to own. Bring the name, the countries and the classes of goods and services. See `ip-and-open-source`.
- **A native speaker from the target market:** before testing in a language the founder does not speak natively. A translated category term can be wrong in ways no tool will flag.
- **Other founders:** when the founder is stuck between two segments and has evidence for both, a conversation with founders who have narrowed their market helps more than another framework. Japonics runs Founders Dojo, small online circles of founders without competitors in the same circle: https://japonics.io/startups/founders-dojo

## Related skills

- `go-to-market`: where to say the sentence first.
- `customer-interviews`: get the conversations this skill depends on.
- `market-and-competitors`: a wider look at the market and the companies in it.
- `honest-marketing`: every public claim with its proof, reviews, comparisons and price reductions.
- `landing-page`, `brand-and-interface-copy`: turn the sheet into the page and the product's words.
- `pricing`: the alternatives and the value from the sheet set the reference points for the price.
- `first-customers`: use the one sentence in outreach and collect the comparisons people make.
- `metrics-and-pmf`: a segment where retention is flat is the strongest positioning evidence there is.
- `pitch-deck`, `yc-application`: both start from the same one sentence.

## Sources

Built on the Japonics Startup Cookbook article [Positioning](https://japonics.io/startups/cookbook/positioning), where the same builder runs in the browser, and on the sources below. The full list with notes is in `references/sources.md`.

- April Dunford, "A quickstart guide to positioning" (2021) and "Obviously Awesome": the five components and their order. Used in our own words.
- Geoffrey Moore, "Crossing the Chasm" (1991, revised 1999 and 2014): one narrow segment first.
- Michael Seibel, Y Combinator, "How to pitch your company": the plain one-sentence description and the email test.
- Gustaf Alströmer, Y Combinator, "How to talk to users": how to find the current way of solving the problem.
- Kevin Hale, Y Combinator, Startup School 2019: the questions a visitor asks of a page.
- Directive 2006/114/EC on misleading and comparative advertising, and Directive 2005/29/EC on unfair commercial practices.

Talks and essays by founders and investors are accounts of what worked for them. They are one view each, not proof. Japonics builds software for startups, so it has an interest in founders building products: nothing in this skill requires its services.
