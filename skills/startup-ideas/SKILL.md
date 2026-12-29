---
name: startup-ideas
description: Produces a problem log, a scored comparison of up to three candidate ideas and a one-page idea brief that names the person, the problem, today's workaround, the founder's edge, the traps checked and what the founder's week looks like if it works. Use when a founder says "I want to start something but have no idea", "help me find a startup idea", "is my idea any good", "which of these ideas should I pick", "is this a tarpit idea", "has this been done before", "what should I build", "do I even want this business" or "what if it works". Covers finding ideas from the founder's own work, choosing between ideas, founder-problem fit, tarpit and solution-first traps, and the life the idea leads to. Europe first, with Y Combinator's method translated. Not for interviewing customers (use `customer-interviews`), not for testing demand or pre-sales (use `idea-validation`), not for sizing the market or researching competitors in depth (use `market-and-competitors`).
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: idea
---

# Startup ideas

The founder leaves with one problem worth five conversations, written as a brief another person can check, and with the two runners-up and the reasons they lost. This skill does not hand out ideas from a list and does not say an idea will succeed. A score here is the founder's own view put in order. Only people who have the problem can confirm it.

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

Read `startup/brief.md`, `startup/decisions.md` and anything in `startup/ideas/`, `startup/interviews/` and `startup/validation/` if they exist. Do not ask for what is already there.

Work out which of three situations you are in, because the workflow starts in a different place for each:

| Situation | The founder says | Start at |
|---|---|---|
| A. No idea yet | "I want to start something" | step 1 |
| B. Several ideas | "which one should I pick" | step 2, with their list |
| C. One idea | "is this any good" | step 2, then be strict in steps 3 and 5 |

Ask only what is missing, five questions at most:

1. Which country do you live in, and where are the customers you can reach most easily?
2. Where have you worked or studied, and what did you do there week to week? (Jobs, internships, a family business, a hobby taken seriously.)
3. Which ideas or irritations do you already have in mind, however rough?
4. How much time and money can you put in over the next six months, and do you keep your job meanwhile?
5. What would "enough" look like in three years: income per month, hours per week, people employed?

If the founder cannot answer question 5 yet, go on and return to it in step 6.

## Workflow

### 1. Collect raw material as situations

Load `references/where-to-look.md`. Interview the founder with its prompts, in the order given: that order runs from the sources that most often produce good ideas to those that most often produce bad ones, as Y Combinator's Jared Friedman ranks them.

Write each answer into `startup/ideas/problem-log.md` (copy `assets/problem-log.md`) as a situation: who, what they were trying to do, what went wrong, what they did instead. No product names and no app ideas at this point. A founder who starts from the product usually never finds the problem it was meant for.

Aim for ten entries. If the founder has fewer than five real situations, say so plainly and set the two-week log as homework from the cookbook article: one entry a day, on the phone, then come back. Do not fill the gap with ideas of your own. You may propose places to look, never problems you have not seen evidence for.

Done when: the log has at least five entries that each name a person and a moment, or the founder has the homework and a date.

### 2. Turn each candidate into a checkable sentence

For every entry that happened twice or to more than one person, and for every idea the founder brought, write one line:

> (Who, narrow enough to phone) loses (time or money, how much) when (the moment), and today copes by (the workaround).

If the founder brought a solution ("an app that..."), work backwards: who would use it on Monday, to do what, instead of what. If no person and no moment appear after two attempts, mark the entry "solution without a problem" and put it aside. Say why: Y Combinator sees this pattern so often it has a name for it, and such ideas rarely find their problem later.

Keep at most three candidates. More than three cannot be compared honestly in one sitting.

Done when: one to three lines, each with a person, a cost and a workaround, or a clear statement that none qualifies yet.

### 3. Check the traps before scoring

Load `references/traps-and-filters.md`. For each candidate:

- **Tarpit check.** An idea many first-time founders arrive at, that friends praise at once, that has been tried many times, and where nothing has changed since. Search the web for earlier attempts: companies that closed, post-mortems, the same pitch from five years ago. Record what you found with links in the brief. An idea is not a tarpit because you dislike it, and an old tarpit can open when technology or law changes: ask the founder what changed.
- **Filters.** Ask whether the founder dropped a better idea because it looked tedious, dull, too ambitious or already had competitors. Those four reasons throw away good ideas. Put any such idea back on the list.
- **Regulated ground.** If the idea touches health, money, children, legal services, transport, food or insurance, note it and point to `regulated-product-check`. That is no reason to drop it: it changes the cost and the timeline.

Do the search yourself and show the links. If you have no web access, say so, list the exact searches to run, and mark the tarpit check "not done".

Done when: each candidate has a traps line: clear, warning with evidence, or not checked.

### 4. Score each candidate three ways

Load `references/evaluating-an-idea.md`. For each candidate:

1. Run the cookbook scorecard with the founder's own answers (see Tools). Answer "yes" only where the founder can name the proof.
2. Fill the four-part idea score (size, founder fit, certainty about the problem, an insight others lack), 1 to 10 each, with one sentence of evidence per number.
3. Mark which properties of a strong problem it has: frequent, costly, urgent, growing, unavoidable, many people.

Put the results side by side in `startup/ideas/candidates.md` (copy `assets/idea-comparison.md`). If the candidates sit in different countries, or the founder asks how large the home market is, load `references/country-notes.md` for first numbers and what to check per country. Read the reference's decision rules before you name a leader. Two rules matter most: a candidate with nobody the founder can name loses to one with three names, whatever the totals say, and a founder who does not want to spend years with these customers should not pick them.

Done when: the comparison table is filled and every number has its evidence or the word "assumed".

### 5. Say what you see

Before the founder chooses, state your reading in three or four sentences, hardest point first. Examples of what must be said when true:

- "None of the three has a person you can name. This is still looking, and that is fine. Here is the homework."
- "The one you like most scored lowest, because nobody works around this problem today."
- "This has been tried at least four times since 2015 and I found nothing that has changed."
- "The idea is sound, and the week it leads to is 60 hours at €9 an hour."

Then let the founder decide. The choice is theirs.

### 6. Run "what if it works"

Load `references/what-if-it-works.md`. For the leading candidate:

1. Run the week calculator with the founder's numbers (see Tools). Say which inputs were defaults.
2. Walk through the ordinary Tuesday three years out.
3. Show the four shapes one idea can take (service, subscription tool, courses, investor-backed company) and what each does to the founder's week.
4. Write down "enough": money, hours, people, and the one thing the founder will not give up.

If the answer is "I do not want this life", that is a result. Change the shape of the business or go back to the next candidate. If there are co-founders, each answers separately and you compare.

Done when: the brief has the week in hours, the money left per month, and the founder's "enough" in numbers.

### 7. Write the brief and hand over

Write `startup/ideas/chosen-idea.md` from `assets/idea-brief.md`. Append the decision to `startup/decisions.md`: date, the choice, the reason, the evidence, who decided, and what would make the founder come back and choose again.

Update `startup/brief.md` with the who, the problem and the country, or offer to create it.

End with the next step, which is almost always five conversations with people who have the problem: `customer-interviews`. Name the first three people from the brief.

## Tools

Run every command from this skill's folder. If Python is unavailable, read `tools/<id>.json` and follow it by hand.

| Command | Use |
|---|---|
| `python3 scripts/cookbook_tool.py show where-ideas-come-from` | the eight statements of the problem scorecard |
| `python3 scripts/cookbook_tool.py run where-ideas-come-from answers=y,p,n,y,y,p,y,y` | score one problem: eight answers, `y` yes, `p` partly, `n` no. Run once per candidate |
| `python3 scripts/cookbook_tool.py run what-if-it-works clients=100 price=40 minutes=20 fresh=8 onboard=3 fixed=18 people=1 costs=1000` | the founder's week and money when the plan works |

The scorecard bands are: under 50% still an observation, 50% to 79% worth asking about, 80% and above a strong candidate. The calculator warns above 40 and above 55 hours a week and when nothing is left after costs. Always pass the founder's own numbers and say which inputs were defaults. The scorecard is the founder's own judgement added up: say so when you report it.

## Output

```text
startup/ideas/
  problem-log.md      situations: who, what they tried, what went wrong, what they did instead
  candidates.md       up to three candidates side by side: sentence, traps, three scores, evidence
  chosen-idea.md      the idea brief
startup/decisions.md  one dated entry
```

Outline of `chosen-idea.md`:

1. The problem in one sentence, without a product name
2. Who has it: three people or organisations by role (names stay in the founder's private notes)
3. What it costs them and how often, each marked known, assumed or unknown
4. What they do today instead
5. Why this founder: what they know that is not visible from outside
6. What change makes it possible or necessary, with its date and source
7. Traps checked: earlier attempts found, with links, and what is different
8. Scores: scorecard percentage, four-part score, problem properties
9. If it works: the week in hours, money left per month, the chosen shape of the business, "enough"
10. The three assumptions most likely to be wrong
11. Next step, with a date
12. Runners-up and why they lost

## Quality bar

- Does the problem sentence name a person you could phone, a moment and a workaround, with no product in it?
- Is every cost and frequency marked known, assumed or unknown?
- Did you search for earlier attempts and link what you found, or say the check was not done?
- Does each score have a sentence of evidence next to it?
- Were the cookbook tools run with the founder's numbers, with defaults named?
- Is the hardest finding in the first lines of your reply, not at the end?
- Does the brief say what the founder's week and income look like if it works?
- Did you avoid proposing a problem that nobody in the conversation has seen?
- Is there a decision entry with what would reverse it?
- Is the next step a conversation with a named kind of person, with a date?

## When to bring in a specialist

- **A lawyer in the field**, before any money is spent, when the idea needs a licence or handles health data, payments, lending, insurance, legal advice, minors or anything safety-related. Bring the problem sentence, the countries and what the product would do with whose data or money. `regulated-product-check` prepares that conversation.
- **An employment lawyer**, when the idea comes from the founder's current job. Employment contracts and national law can give the employer rights in work done in the job's field or with its resources, and non-compete and confidentiality clauses differ by country. Bring the contract and a description of what was built, when and on whose equipment. Do not guess: the rules differ between Poland, Germany, France, the Netherlands, Estonia and the United Kingdom.
- **A doctor or psychologist**, when the conversation about "enough" shows exhaustion or distress and not a business question. `founder-wellbeing` covers the first steps.
- **Other founders.** A second opinion from people who have chosen and dropped ideas themselves is worth more than another scorecard. Japonics runs [Founders Dojo](https://japonics.io/startups/founders-dojo), small online Circles of founders from across Europe without competitors in the same group. Any local founder group does the same job.

## Related skills

- `customer-interviews`: the next step, five conversations about the chosen problem
- `idea-validation`: thresholds and a cheap test once three people have told the same story
- `market-and-competitors`: how many such customers exist and who serves them today
- `regulated-product-check`: when the idea sits in a regulated field
- `cofounder-search`: when the idea needs skills the founder lacks
- `community-and-support`: where to find other founders and free help near you
- `runway-and-unit-economics`: the numbers for one customer after "what if it works"
- `founder-wellbeing`: when the question is the founder, not the idea
- `startup-navigator`: when it is unclear which skill comes next

## Sources

Built on two articles of the [Japonics Startup Cookbook](https://japonics.io/startups/cookbook), where the same tools run in the browser: [Where ideas come from](https://japonics.io/startups/cookbook/where-ideas-come-from) and [What if it works?](https://japonics.io/startups/cookbook/what-if-it-works).

The method follows Paul Graham's essays "How to Get Startup Ideas" and "Schlep Blindness", Jared Friedman's Y Combinator talk on getting ideas, Kevin Hale's Startup School lecture on evaluating them, and Dalton Caldwell and Michael Seibel on tarpit ideas and pivoting, all retold in our own words and adjusted for Europe. Those sources describe companies built for venture capital in the United States. Where that changes the advice, the references say so. The full list with what each source gave is in `references/sources.md`. Japonics builds software for startups, so it earns when founders build. This skill still ends in "do not build yet" whenever the evidence is missing.
