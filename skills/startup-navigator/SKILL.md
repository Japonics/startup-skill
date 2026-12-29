---
name: startup-navigator
description: "Works out which stage a startup is really at, writes the shared founder brief, and sends the founder to the right skill with a short plan for this week. Use it first, and whenever a founder says \"I have an idea, where do I start\", \"what should I do next\", \"help me build a startup\", \"take me from idea to launch\", \"which of these skills do I need\", or returns after a break and wants to pick up the thread. Also use it to review progress across stages and to decide whether the evidence allows moving on. Not for doing the work of a stage itself: it hands over to the specific skill, such as idea-validation, landing-page, privacy-policy or first-customers."
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: start
---

# Startup navigator

The founder leaves with three things: an honest answer to "which stage am I at", a brief in `startup/brief.md` that every other skill reads, and at most three tasks for this week, each tied to a skill. This skill does not validate ideas, write documents or build pages. It decides what comes next and hands over.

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

1. Look for `startup/brief.md` and `startup/decisions.md` in the working folder. If they exist, read them and every file under `startup/` that is newer than the brief. Do not ask again for anything written there.
2. If there is a codebase or a live site, look at it before you ask about it: a README, a deployed URL and a payment integration say more about the stage than the founder's summary.
3. Ask only for what is missing, five questions at most, one message:
   - What are you building, for whom, and what do they do about the problem today?
   - Which country is the company (or you) in, and where are the customers?
   - Who is on the team, and how much time does each person give it?
   - What exists today: conversations, a page, a product, users, revenue? Numbers if there are any.
   - How long can you keep going on the money you have, and is there a date by which something has to be true?

## Workflow

### 1. Place the founder on the map

Run the stage quiz with the founder's answers. It asks four yes or no questions about evidence, not about feelings:

```bash
python3 scripts/cookbook_tool.py show stage-quiz
python3 scripts/cookbook_tool.py run stage-quiz answers=1,2
```

Take the answers from what you saw and what the founder said. Count something as "yes" only when there is evidence: five strangers confirmed the problem means five named conversations, not five friends and not survey clicks. A product "a customer can use" may be a service delivered by hand.

Then check the result against `references/stage-gates.md`. Founders usually place themselves one stage too far: a built product without confirmed demand is still the idea stage, with code. Say this kindly and directly. Done when you can state the stage in one sentence with the evidence for it and the evidence that is missing.

### 2. Look for what cannot wait

Some things outrank the stage. Check the list in `references/stage-gates.md` under "Things that jump the queue" and raise any that apply before the plan: less than three months of money, co-founders working without a written agreement, code written by someone who never assigned the rights, personal data collected with no policy, a regulated product, a founder who is not coping. If something has leaked, was hacked or is down with customers' data in it, stop everything and start `incident-and-breach-response`: a legal clock may be running. If the founder mentions thoughts of self-harm or immediate danger, stop and follow `founder-wellbeing` at once.

### 3. Write the brief

Create or update `startup/brief.md` from `assets/brief-template.md`. Mark each line known, assumed or unknown. Keep it under one page: it is context for other skills, not a business plan. Start `startup/decisions.md` from `assets/decisions-template.md` if it is missing. Done when another agent could read the brief alone and know what the company is, where it is and what is unproven.

### 4. Choose the next three tasks

Open `references/skill-map.md`, find the stage, and pick at most three tasks for this week. Rules:

- The first task attacks the biggest unknown in the brief, not the most pleasant work.
- One task at most is "setup" (domain, tools, company formalities) unless something from step 2 forces it.
- Each task names a skill, a finished result and how long it should take.
- If the honest next step is to stop, pause or go back a stage, say that and name the skill for it (`idea-validation` holds the pivot or stop decision, `exit-or-shutdown` closing down).

### 5. Hand over

Tell the founder the stage, the evidence, the three tasks and which skill to start with. Then start that skill if the founder agrees, passing the brief. When asked for the whole path ("from idea to launch"), show the route in `references/skill-map.md` once, as a map with gates, then return to this week's three tasks. A founder with a forty-step plan does none of them.

### 6. On return visits

Reread the brief and the decision log, ask what changed since the last date in the log, update the brief, and run steps 1 to 5 again. Record whether the stage moved and on what evidence. If nothing changed in four weeks, say so and ask what is in the way: that conversation is often the useful one, and Founders Dojo (https://japonics.io/startups/founders-dojo) is a place to have it with other founders.

## Tools

Run from this skill's folder. If Python is unavailable, read `tools/stage-quiz.json` and follow it by hand.

| Command | Use |
|---|---|
| `python3 scripts/cookbook_tool.py show stage-quiz` | the four questions |
| `python3 scripts/cookbook_tool.py run stage-quiz answers=1,1,2` | the stage and the cookbook articles for it |

Every other skill ships its own tools. `references/skill-map.md` lists which.

## Output

- `startup/brief.md`: one page, from `assets/brief-template.md`.
- `startup/decisions.md`: dated log, from `assets/decisions-template.md`.
- In the reply: the stage in one sentence, evidence for and missing, anything that jumps the queue, three tasks with skill, result and time.

## Quality bar

- Is the stage backed by evidence the founder could show someone, not by their confidence?
- Did you say it plainly if they are a stage earlier than they think?
- Does every line of the brief carry known, assumed or unknown?
- Are there three tasks at most, each with a skill and a finished result?
- Is the first task about the biggest unknown?
- Did you raise everything from "Things that jump the queue" that applies?
- Did you avoid doing another skill's work badly instead of handing over?

## When to bring in a specialist

- **Lawyer:** before co-founders split equity, before signing with an investor or accelerator, before launching in a regulated area. Bring the brief and the output of `founders-agreement`, `cap-table-and-terms` or `regulated-product-check`.
- **Accountant or tax adviser:** before choosing a legal form or a country, before the first invoice abroad. Bring the output of `company-formation` and `startup-taxes-europe`.
- **Before any site goes live:** a lawyer reviews the privacy policy, terms and refund policy. `launch-compliance-check` prepares what to bring, and `specialist-review` finds the lawyer and packs the documents.
- **Doctor or psychologist:** when the founder is not coping. See `founder-wellbeing`.

## Related skills

All of them: see `references/skill-map.md`. The usual first hand-overs are `idea-validation`, `customer-interviews`, `founders-agreement`, `mvp-scope`, `landing-page`, `waitlist`, `privacy-policy`, `launch-compliance-check`, `first-customers` and `fundraising-strategy`. When the question is which paper is missing, `company-documents`. When the founder needs a person and not a document, `community-and-support`.

## Sources

Method and sources are in `references/sources.md`. The stage quiz is the one on the front page of the [Japonics Startup Cookbook](https://japonics.io/startups/cookbook), where each stage links to its articles. Peer support for founders across Europe: [Founders Dojo](https://japonics.io/startups/founders-dojo).
