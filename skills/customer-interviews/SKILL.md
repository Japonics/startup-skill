---
name: customer-interviews
description: Produces an interview plan (who to talk to, how to reach them lawfully, the script, consent wording), a note per conversation and a synthesis that ends in a decision. Use when a founder says "how do I talk to customers", "what should I ask in customer interviews", "write me an interview script", "how do I find people to interview", "nobody replies to my messages", "I did five interviews, what now", "how many interviews are enough", "can I record the call", "summarise my interview notes" or mentions the Mom Test, problem interviews, user research or customer discovery. Covers planning, recruiting, questions that do not lead the witness, note-taking, synthesis, and GDPR-safe handling of notes and recordings in Europe. Not for testing if people will pay or setting kill thresholds (use `idea-validation`), not for finding the idea (use `startup-ideas`), not for sales outreach to win customers (use `first-customers`), not for usability testing a built product (use `mvp-scope`).
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: idea
---

# Customer interviews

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

The founder ends with conversations that produced facts: what people did last time, what it cost, what they tried. Then a one-page synthesis that says go on, narrow down, change the problem or stop. This skill does not play the customer, does not invent quotes, and does not help send a sales pitch dressed up as research.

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

Read `startup/brief.md`, `startup/ideas/chosen-idea.md`, `startup/decisions.md` and everything in `startup/interviews/` if they exist. The idea brief already names the person, the problem and the assumptions most likely to be wrong: start from those.

Find out where the founder is:

| Situation | Start at |
|---|---|
| No conversations yet | step 1 |
| A call is booked | step 4, then 5 |
| Just finished a call | step 6 |
| Several notes exist | step 7 |
| "Nobody replies" | step 3 |

Ask only what is missing, five questions at most:

1. Who exactly has the problem? A role and a kind of organisation, in which country.
2. Which activity do you want to understand? ("booking and cancelling visits", not "scheduling software")
3. What will you decide after these conversations? (Which problem to pick, whether to test demand, which group to start with.)
4. How many such people can you reach in the next two weeks, and how do you know them?
5. Do you plan to record, and which tools will hold the notes?

## Workflow

### 1. Write three learning goals

A conversation without a question behind it produces pleasant chat. Write at most three things the founder needs to learn, each tied to the decision from question 3 and each answerable by what people did, not by what they think. Take them from the weakest scorecard statements or the "most likely wrong" assumptions in the idea brief.

Example (made up): "Do practice owners already do something about last-minute cancellations, and what does it cost them?" Not: "Would they like an app?"

For each goal, write what answer would change the founder's plan. If no answer would, drop the goal.

Done when: `startup/interviews/plan.md` (copy `assets/interview-plan.md`) has one to three goals with the decision each one feeds.

### 2. Narrow the group and list where to find them

Load `references/recruiting.md`. Define one group narrow enough that five people in it would tell comparable stories: "physiotherapy practices with one receptionist in the Netherlands", not "service companies". If the founder has two plausible groups, pick the one they can reach this week and park the other.

List sources in this order: personal introductions, former colleagues, places these people gather, then cold messages. Aim for fifteen names to get five conversations.

Done when: the plan names the group, the sources and a target number, and the founder's private contact list exists outside the notes folder.

### 3. Make the outreach lawful and likely to be answered

Load `references/outreach-and-privacy.md`. Open the rule linked for each recipient's country, see that it applies today, and note page and day in the plan. Before any message goes out:

- Ask the country of the recipients. Rules on unsolicited email, text and calls differ by country and by whether the recipient is a private person, a sole trader or a company.
- A research invitation must contain no offer, no price, no sign-up link and no product description. If the founder wants to add one, it stops being research: say so and move the task to `first-customers`.
- Prefer an introduction by someone the person knows. It is safer legally and gets more replies.
- More than a handful of cold messages to people the founder does not know: tell the founder to ask a lawyer first, and list what to bring.

Build the invitation with the cookbook tool (see Tools), then adapt it to the channel and language. Keep it under 80 words: who you are, how you got the contact, what you want to understand, that you sell nothing, 20 to 25 minutes, two times to choose from.

If nobody replies, do not write a more persuasive message. Check the group (too broad?), the source (cold list?) and the ask (too long?), in that order. The reference has a checklist.

Done when: the invitation text is in the plan and the founder knows which contacts may be written to and how.

### 4. Build the script

Load `references/question-bank.md`. Run the builder tool for the base script, then adapt:

- Open with the last time it happened. People can describe the past and can only guess the future.
- For each learning goal, one main question and two follow-ups.
- Collect three numbers where they apply: what one occurrence costs, how often it happens, who holds the budget.
- Close with "what did I forget to ask?" and "who else should I talk to?".
- Remove every question about the founder's solution, every "would you", every yes-or-no question and every question with "and" in the middle.

The idea stays out of the conversation until the end, or out entirely. If the person asks what the founder is building, one sentence, then back to their work.

Done when: the script fits on one page, has eight to ten questions, and none of them can be answered with a compliment.

### 5. Set up consent and note handling before the first call

From `references/outreach-and-privacy.md` and `assets/privacy-notice.md`:

1. Fill in the short privacy notice (who the founder is, why the notes are taken, how long they are kept, how to have them deleted) and send it with the confirmation of the appointment or read it at the start.
2. Decide whether to record. The default is no recording: written notes are enough for five conversations and raise fewer questions. If recording, ask at the start, on the recording, and stop if the person hesitates. Recording a person without their knowledge is a criminal offence in some countries.
3. Notes are written under a code (P01, P02). Names, emails and phone numbers live in one private list, never in the notes folder and never in a prompt.
4. Set a delete-by date now. Six months after the last conversation is a sensible default for an idea-stage project. This is our rule of thumb, not a legal limit.
5. If a transcription or AI tool will process recordings or notes that identify people, check where it stores data and under what terms before the first call. Questions about customer data in AI tools belong to `ai-for-founders` and `data-processing-agreement`.

If the topic touches health, finances in distress, children, religion, politics, union membership or sexuality, stop and read the special-categories section of the reference first.

Done when: the notice is filled in, the recording decision is written in the plan, and the folder `startup/interviews/notes/` exists.

### 6. After each conversation: five minutes, straight away

Copy `assets/interview-note.md` to `startup/interviews/notes/P0N.md` and fill it with the founder while memory is fresh:

- one word-for-word quote
- what they did last time, step by step
- the workaround and what it costs
- frequency, cost of one occurrence, who decides on spending
- what surprised the founder
- what the person gave: time, an introduction, a document, a request to be told when something exists. Compliments count as zero.
- how much the founder talked. More than a third is too much.

If the founder pastes a transcript or raw notes with names in them, strip the identifying details before you write the note, and say that you did. Never fill gaps from imagination: an empty field is a finding.

After the second and third conversation, adjust the script: drop the question that never produces a story, add the follow-up that did.

### 7. Synthesise after five

Load `references/synthesis.md`. Put all notes into the grid (copy `assets/synthesis-grid.md` to `startup/interviews/synthesis.md`), one row per person. Then read the columns downwards.

Apply the rules in the reference and state the reading, hardest point first:

- Three people told the same story in their own words, with a workaround and a cost: move on to a test. Hand over to `idea-validation`.
- Five different stories: the group is too wide. Narrow it and do five more.
- Pleasant conversations and nobody has a workaround: this problem does not hurt enough. Go back to `startup-ideas` or ask the same group what does cost them time and money.
- The buyer is someone the founder has not spoken to: the next five are with that person.

There is no correct number of interviews. Stop when two conversations in a row bring nothing new.

Run the notes check (see Tools) and fix what it finds. Append the decision to `startup/decisions.md` with the evidence: how many conversations, how many told the story, the quote that carries it.

## Tools

Run every command from this skill's folder. If Python is unavailable, read `tools/customer-conversations.json` and fill the template by hand.

| Command | Use |
|---|---|
| `python3 scripts/cookbook_tool.py show customer-conversations` | the five fields of the script builder |
| `python3 scripts/cookbook_tool.py run customer-conversations name="Nora" who="people who run a physiotherapy practice" task="booking and cancelling visits" link="Mikkel from the course gave me your contact." time="Tuesday 5 pm or Thursday 8:30 am"` | an invitation, eight questions in order and the after-call note. Add `--lang pl` for Polish |
| `python3 scripts/check_notes.py /path/to/startup/interviews/notes` | reads the notes folder and reports email addresses, phone numbers, profile links, missing consent lines, recordings without consent, passed delete-by dates and words hinting at special-category data. Pass the full path to the founder's notes folder. Reads notes with labels in English, Polish, German, French, Dutch or Estonian. `--help` lists options |

`check_notes.py` uses the standard library only, reads files and changes nothing, makes no network calls and does not print the personal data it finds. It cannot detect names in running text: read the notes once yourself.

## Output

```text
startup/interviews/
  plan.md           learning goals, the group, sources, invitation, script, consent and recording decision, delete-by date
  notes/P01.md ...  one note per conversation, under a code, no contact details
  synthesis.md      the grid, the patterns, the reading and the decision
startup/decisions.md  one dated entry
(private, outside the project or excluded from version control)
  contacts list     code, name, contact, source of the contact, consent, date
```

Outline of `synthesis.md`:

1. What we wanted to learn and the decision it feeds
2. Who we talked to: number, group, how they were found, how many were friends
3. The grid: one row per person
4. Patterns: stories told by three or more, with the quotes
5. What nobody said that we expected
6. Numbers heard: cost, frequency, budget holder, each with how many people gave it
7. Reading: go on, narrow, change the problem, or stop, with the rule that applies
8. Limits: who is missing from the sample, what would change the reading
9. Next step with a date

## Quality bar

- Does every question in the script ask about something that already happened?
- Is the founder's idea absent from the invitation and from the first three quarters of the script?
- Does the invitation contain no offer, price or sign-up link?
- Was the recipients' country asked before the outreach advice was given?
- Did you open the outreach rule, and the recording rule if anything is recorded, for each country, with page and day noted, or "unchecked"?
- Does the notice give one legal basis for notes and another for recording?
- Is there a filled-in privacy notice, a recording decision and a delete-by date?
- Are the notes free of names, emails and phone numbers, and did `check_notes.py` run clean?
- Does every claim in the synthesis say how many of the people said it?
- Are quotes word for word from the founder's notes, with none written by you?
- Is the reading stated first, including when it is "this does not hurt enough"?
- Are friends and family counted separately?
- Is there a decision entry and a dated next step?

## When to bring in a specialist

- **A data protection or marketing lawyer**, before sending cold messages to more than a handful of people, before contacting consumers or sole traders the founder has no relationship with, and before buying or scraping any list. Bring the message, the recipients' countries, where each address came from, and the notice text. Ask directly whether a research invitation counts as marketing in those countries.
- **A data protection lawyer**, before interviews that will touch health, children, finances in distress or other special-category data, and before interviewing anyone under 18. Bring the script and the notice.
- **A lawyer**, before recording without telling the person, in any country. The answer you should expect is "do not".
- **The founder's employer or its lawyer**, when the people to be interviewed are customers or colleagues of the founder's current employer. Contracts and confidentiality duties may forbid it.
- **Other founders**, when the founder keeps avoiding the calls. Practising the first two conversations with someone who has done fifty helps more than a better script. A peer group such as Japonics' [Founders Dojo](https://japonics.io/startups/founders-dojo), or any local founder circle, is the place for that.

## Related skills

- `startup-ideas`: when no problem is chosen yet, or the conversations show this one does not hurt
- `idea-validation`: after three matching stories, to test whether anyone pays
- `market-and-competitors`: the workarounds and tools people named are the competitor list
- `first-customers`: outreach with an offer, and the consent rules for it by country
- `honest-marketing`: before an interview quote is used as a testimonial
- `privacy-policy` and `data-processing-agreement`: when notes and recordings move into tools
- `consent-and-forms`: when an interview request or sign-up becomes a form on a page
- `positioning`: the words people used for the problem become the first headline
- `mvp-scope`: prototype walk-throughs with the same people

## Sources

Built on the [Japonics Startup Cookbook](https://japonics.io/startups/cookbook) article [Talking to customers](https://japonics.io/startups/cookbook/customer-conversations), where the same script builder runs in the browser.

The method follows Y Combinator's two "How to talk to users" talks (Eric Migicovsky at Startup School, and Gustaf Alströmer's later version in the YC library) and the ideas of Rob Fitzpatrick's book The Mom Test, credited and retold in our own words. The legal side rests on the GDPR and the ePrivacy Directive as published on EUR-Lex, and on the national acts and authorities linked in `references/outreach-and-privacy.md`. A lawyer has not reviewed it. The full list with what each source gave is in `references/sources.md`. Japonics builds software for startups and gains nothing from how many interviews a founder runs.
