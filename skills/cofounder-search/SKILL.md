---
name: cofounder-search
description: Decides whether a founder should go solo or look for a co-founder, writes the profile of the person needed, plans where to look in Europe, sets up a 30-day trial project with written terms on money and ownership of the work, runs the hard questions and scores the trial before any equity is promised. Use when a founder says "do I need a co-founder", "should I start alone", "how do I find a technical co-founder", "where do I meet a co-founder", "I am not technical, who builds this", "my friend wants to join, how do I test it", "someone offered to build it for equity" or "is this person the right co-founder". Not for splitting equity, vesting or the founders' agreement once the person is chosen (use founders-agreement), not for a dispute with an existing co-founder (use cofounder-conflict), not for hiring an employee (use first-hire) and not for choosing between no-code, an agency and in-house building (use mvp-scope).
license: MIT
metadata:
  author: Japonics
  version: "1.2.0"
  knowledge-date: "2026-12-25"
  stage: founders
---

# Co-founder search

<!-- review:start -->
> **Review required.** This skill makes a base to work from, not a document ready to use, and it does not replace a lawyer. Never call a result final, safe, compliant or ready to sign. Keep the draft status line at the top of each document until the founder names who reviewed it and when.
>
> **End every reply that has a legal, tax or accounting side with this note**, in the founder's language, also when you only answer a question and write no file. Fill in the brackets:
>
> - English: "This is a starting point, not legal or tax advice and not a document ready to use. Confirm it with a lawyer in [country] before you publish, sign, file or pay. Ask first about: [the points that matter most here]."
> - Polish: "To baza do dalszej pracy, a nie porada prawna ani podatkowa i nie dokument gotowy do użycia. Potwierdź to z prawnikiem ([kraj]), zanim coś opublikujesz, podpiszesz, złożysz lub zapłacisz. Zapytaj najpierw o: [najważniejsze punkty]."
>
> **Check the law on the day.** This skill gives rules, article numbers and places, not the state of the law today. Before you rely on a rule, open its text through `references/official-sources.md`, see whether it applies and since when, and write the page and the day into the result.
<!-- review:end -->

The founder leaves with a written decision (solo, buy the skill, or search), a one-page profile of the person they need, a search plan with a time limit, terms for a 30-day trial that a lawyer can check quickly, and a scored review of that trial. This skill does not promise or split equity, does not write the founders' agreement and does not tell anyone that a person they have met once is the right partner.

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

1. Read `startup/brief.md`, `startup/decisions.md` and anything under `startup/founders/` and `startup/validation/` if they exist. Customer evidence already collected is the founder's strongest argument when approaching a candidate, so find it before asking about it.
2. Work out which of four situations this is, because the workflow starts at a different step for each:
   - **A. Undecided:** "do I need a co-founder at all". Start at step 1.
   - **B. Searching:** the decision is made, there is no candidate. Start at step 2.
   - **C. Candidate in view:** a named person, no joint work yet. Start at step 4.
   - **D. Trial done or running:** start at step 6.
3. Ask only what is missing, five questions at most, in one message:
   - What can you not do yourself that stands between you and a first paying customer?
   - Which country are you in, and where would the company be registered?
   - What exists today: customer conversations, a waiting list, a prototype, revenue? Numbers if there are any.
   - Is there a specific person in mind? If yes: how do you know them, and have you worked together on something hard?
   - How many hours a week do you give this, and how long can you go without pay?
4. Keep the candidate's personal data out of searches and published files. In `startup/` use a first name or initials unless the founder says otherwise.

## Workflow

### 1. Decide: solo, buy the skill, or search

Run the decision tool with the founder's answers (see Tools). It asks about the next six months and returns one of six results: buy the skill, get support first, start alone, do a trial, write the rules down, or search while you move.

Then load `references/solo-or-team.md` and test the result against it. The reference holds the evidence on both sides (Y Combinator's view and the Kickstarter study), the reasons that are not good enough to take a co-founder, and what changes in Europe.

Say the result plainly, including when it is unwelcome:

- If the gap is a skill that can be bought for a few weeks, the answer is to buy it and keep the equity.
- If the reason is loneliness, the answer is support, not a shareholder. A peer group of founders fits here. [Founders Dojo](https://japonics.io/startups/founders-dojo) is one (Japonics runs it, so this skill has an interest in naming it); a local founder meetup or one experienced founder on a monthly call does the same job.
- If the reason is "investors want a team", say that this alone is a weak reason and show the evidence in the reference.

Done when: the founder has confirmed one of the three decisions and it is written to `startup/founders/cofounder-decision.md` with the reason and the evidence, and appended to `startup/decisions.md`.

### 2. Write the profile of the person needed

Copy `assets/cofounder-profile.md` and fill it in with the founder. The profile has two halves that people confuse:

- **Skills that differ.** The one gap named in step 1, described as work to be done in the next six months, not as a title.
- **Principles that match.** Time, money, ambition, honesty, where to live. These cannot be read from a CV. They are tested by the questions in step 5.

For a non-technical founder who needs a builder, load `references/technical-cofounder.md` first. It covers when a technical co-founder is the right answer and when a hand-made service, a no-code tool or a contractor is, and what a non-technical founder has to bring to be worth joining.

Write the "what I bring" section with evidence only: customer conversations held, people who asked to pay, a waiting list, domain knowledge, money. If that section is empty, say so: the next step is customer work (use `customer-interviews`), and the search can run alongside it.

Done when: `startup/founders/cofounder-profile.md` exists and a stranger could tell from it who fits and who does not.

### 3. Plan the search and set a time limit

Load `references/where-to-look-europe.md`. It orders the channels from most to least reliable (people already worked with, second-degree contacts, communities of practice, matching platforms, programmes that form teams) and gives notes for pl, de, fr, nl, ee, uk and other countries.

Produce in `startup/founders/search-plan.md`:

- Ten named people to contact first (former colleagues, classmates, collaborators), each with why and how.
- Two or three channels beyond the founder's own network, with the first action in each.
- The first message, drafted from the builder in the reference. It leads with customer evidence and proposes a trial before any talk of equity.
- A time limit in weeks and what happens when it runs out (go on alone, buy the skill, or narrow the product).

The founder keeps moving while searching. A search that stops all customer work makes the founder less attractive to the people they want.

Done when: the plan names people and dates, and the first three messages are ready to send.

### 4. Agree the trial in writing

Never skip this step, even between friends. Load `references/trial-project.md`. It explains two risks most founders have not heard of:

- **Who owns what gets made.** Under EU law the author of a program is the person who wrote it (Directive 2009/24/EC, Art. 2(1)); the rule that rights go to an employer covers employees only (Art. 2(3)). A co-founder on a trial is not an employee, so without a written transfer the code is theirs, or jointly owned if written together (Art. 2(2)).
- **An accidental partnership.** In many countries two people working together for profit can be treated as partners with personal liability for each other's business debts, with no contract signed. The reference has the rule and the link for each country, and what to ask elsewhere.

Before you fill in the terms, open the articles on form, transfer of rights and partnership for the country (links in the reference, more in `references/official-sources.md`). Note the page and the day under the terms for the lawyer. If a text differs from the reference, follow the text.

Fill in `assets/trial-agreement.html` with the commands under Tools: one goal, dates, hours, who pays what, who owns the result, accounts with two administrators, the decision date, and what happens to the work if either walks away. Mark it clearly as a document for both people to read and for a lawyer to check where money changes hands or code that matters gets written. State which signature form the founder's country needs for a transfer of rights: the reference explains why a typed name under an email may not be enough and when a qualified electronic signature is (eIDAS, Art. 25(2)).

Done when: `check` finds no gap in `startup/founders/trial-terms.json`, both people have read it, and nothing is bought, sold or built before a lawyer has read it and it is signed.

### 5. Run the hard questions

Load `references/hard-questions.md`. It holds the question script by theme (money and runway, time, ambition and exit, control, values, life outside work, references) and how to run it: both people answer every question separately in writing, then compare. The differences are the material.

Prepare the founder for their own answers first. A founder who has not decided how long they can go unpaid cannot judge someone else's answer.

Record answers side by side in `startup/founders/hard-questions.md`. Mark each theme as aligned, different but workable, or a stop sign. The reference lists the stop signs.

Done when: every theme has both answers and a mark, and the founder has seen the stop signs stated plainly.

### 6. Review the trial and decide

At the end of the trial each person writes separately what worked, what did not and whether they want to go on, then they swap.

- For a technical candidate judged by a non-technical founder, run the scorecard (see Tools). It rates nine behaviours that can be seen without reading code. Insist on the ninth point: two paid hours of an independent developer.
- For any candidate, use the review grid in `references/trial-project.md`: delivery, behaviour at the hard moments, honesty about delays, customer contact, and whether disagreement ended in a decision.

A trial with no missed deadline, no refused sale and no disagreement proves little. Say so and recommend extending it with a harder goal.

Write `startup/founders/trial-review.md` with one of three outcomes: go on to the founders' agreement, extend the trial by a month with two named points to fix, or part ways. If they part, make sure the trial terms on ownership and accounts are carried out the same week.

Done when: the outcome is written, both people have seen it, and `startup/decisions.md` has the entry.

### 7. Hand over

- Going on together: hand over to `founders-agreement` with the trial terms, the hard-question answers and the review. Equity is discussed there, not here.
- Going solo or buying the skill: hand over to `mvp-scope` or `first-hire`, and book the next check on the decision (a date, in the decision file).

## Tools

Run from this skill's folder. If Python is unavailable, read `tools/<id>.json` and follow it by hand.

| Command | Use |
|---|---|
| `python3 scripts/cookbook_tool.py show solo-or-co-founder` | the questions of the decision tree |
| `python3 scripts/cookbook_tool.py run solo-or-co-founder answers=1,2,2` | the result for the founder's answers (one number per step; run with fewer to see the next question) |
| `python3 scripts/cookbook_tool.py show technical-co-founder` | the nine scorecard statements |
| `python3 scripts/cookbook_tool.py run technical-co-founder answers=y,p,n,y,y,y,p,y,n` | the trial score (y yes, p partly, n no) and the weakest points |

The trial terms:

```bash
python3 scripts/document.py start assets/trial-agreement.html startup/founders/trial-terms.json     # empty data file with every field
python3 scripts/document.py check assets/trial-agreement.html startup/founders/trial-terms.json     # what is missing
python3 scripts/document.py render assets/trial-agreement.html startup/founders/trial-terms.json --out startup/founders/trial-terms --md
```

Markdown is enough to read, correct and discuss. When the founder asks for a file to sign or send, use `--pdf` in place of `--md`; `--docx` makes a Word file if the other side wants one.

Set `law` to the country of the person who writes the code: the ownership clause changes with it. In Poland and France the rights are confirmed by a list of works that both sign on the decision date: put that signature into the plan. The filled example next to the template shows every field; its companies are invented. Take values from the founder, leave unknown ones null, and never fill in `_status.reviewed_by` yourself. `--notes` prints an internal copy with the explanations: it does not go to the other side.

Tool ids used: `solo-or-co-founder`, `technical-co-founder`. Pass the founder's own answers. Never fill in an answer the founder did not give.

## Output

All files go in `startup/founders/`.

| File | Outline |
|---|---|
| `cofounder-decision.md` | the decision (solo, buy, search), the tool's result, the reason in one paragraph, evidence for and against, date of the next check |
| `cofounder-profile.md` | the gap as work to be done, skills needed, principles that must match, what the founder brings (evidence only), what is on offer and what is not yet |
| `search-plan.md` | ten named contacts, channels, first message, time limit and fallback |
| `trial-terms.json`, `.md` | goal, dates, hours, money, ownership of the work, accounts, confidentiality, decision date, exit; signature lines |
| `hard-questions.md` | both people's answers by theme, each marked aligned, workable or stop |
| `trial-review.md` | both written reviews, scorecard result, outcome and next step |

Append every decision to `startup/decisions.md` with the date, the reason and who decided.

## Quality bar

- Does the decision file name the specific gap, and say whether it could be bought?
- Is every figure from a study or from Y Combinator given with its year and its limits (who was studied, where)?
- Does the profile separate skills from principles, and is "what I bring" free of claims without evidence?
- Do the trial terms say in writing who owns the code and designs, in the form the country requires, and who administers each account?
- Is the partnership risk named, with the rule for the country and its article?
- Does each legal point carry the official page and the day it was read, or the word "unchecked" with a link?
- Was equity kept out of every draft message and out of the trial terms?
- Does the review name at least one hard moment and how each person behaved in it?
- If the evidence says "not this person" or "not yet", is that the first sentence?

## When to bring in a specialist

- **Lawyer, before the trial:** money will change hands, a customer will be invoiced, or code that the product will depend on gets written. Bring the filled-in trial terms and ask three things: does our joint work count as a partnership here, what form must the transfer of rights take, and can we sign it remotely.
- **Lawyer, before any promise of shares:** always. Go through `founders-agreement` first so the lawyer gets decisions, not questions.
- **The candidate's employment contract:** if the candidate has a job, their contract may give the employer rights in what they build or forbid side work. They should read it, and ask a lawyer if it is unclear, before writing a line.
- **Independent developer:** two paid hours at the end of a technical trial. Three questions: could someone else take this over, what is unsafe, what is overbuilt.
- **Immigration adviser:** if the candidate would move countries to join.

## Related skills

- `founders-agreement`: equity split, vesting, leaver terms and the term sheet for the lawyer, once the trial has gone well.
- `cofounder-conflict`: a dispute with a co-founder who is already in.
- `customer-interviews` and `idea-validation`: the evidence that makes a founder worth joining.
- `mvp-scope`: no-code, contractor, agency or in-house.
- `first-hire`: when the answer is an employee or a contractor, not a partner.
- `ip-and-open-source`: transfer of rights to code and designs in detail.
- `community-and-support`: founder communities where candidates and peers are found.
- `founder-wellbeing`: when the real problem is carrying it alone.

## Sources

Method and sources are in `references/sources.md` (cookbook sources) and `sources.extra.json` (pages opened while writing this skill). The skill is built on two articles of the [Japonics Startup Cookbook](https://japonics.io/startups/cookbook), where the same tools run in the browser:

- [Solo or with a co-founder](https://japonics.io/startups/cookbook/solo-or-co-founder)
- [The technical co-founder](https://japonics.io/startups/cookbook/technical-co-founder)

Y Combinator's material is used as method and as one opinion, in our own words: the Co-Founder Matching pages and their published data, Dalton Caldwell on technical co-founders, Michael Seibel on dividing responsibilities, Paul Graham's essays, and Harj Taggar's Startup School talk "How to find the right co-founder" (a video; nothing here rests on its details). It describes companies that raise venture money in the United States. The references say what changes for a founder in Europe. Peer support for founders across Europe: [Founders Dojo](https://japonics.io/startups/founders-dojo).
