# Writing the skill

Load this at Step 4, after the baseline has shown what the model gets wrong without help.

## Contents

- Start from the founder's corrections
- The description
- The body
- Facts go in a dated file
- Facts set by others: name where to read them
- Judgment in the model, arithmetic in code
- How much to prescribe
- Common mistakes
- A worked example (made up)
- Two views from Y Combinator's Startup School, and where they disagree

## Start from the founder's corrections

The raw material for a skill is what the founder changed in the assistant's drafts, not what the founder thinks a good process looks like. Ask for the last few drafts next to what was sent. Each difference is a candidate rule. Sort them:

| The founder changed | It becomes |
|---|---|
| The same thing every time ("always give a date") | A rule, with its reason |
| A fact the model could not know (a price, a deadline, who signs) | A line in a `facts.md` file in `references/` with a date |
| Something exact (a total, a date sum, a format check) | A script or a spreadsheet formula |
| Tone or wording, differently each time | Two or three example outputs, marked as examples |
| Something that happened once | Nothing yet. Add it if it happens again |

The agentskills.io guide for skill creators makes the same point from the other side: a skill generated from general knowledge gives vague procedures, and the valuable content is the project-specific material. Ask of every line: would the agent get this wrong without it? If not, cut it. If unsure, the test decides.

## The description

The agent sees only the name and the description until it opens the skill. Write it first and treat it as the most important sentence in the folder.

A description that works has four parts:

1. **What comes out**, concretely. "Drafts a reply to a request for a quote, with prices from the price list and a validity date."
2. **When to use it**, in the words the user types. "Use when someone pastes an enquiry, asks 'answer this quote request', or forwards a message asking what something costs."
3. **What it is not for**, naming the neighbour. "Not for complaints or discount requests: those go to a person."
4. **Third person throughout.** The description is placed in the system prompt; "I can help you" and "you can use this" confuse the match (Claude Platform, "Skill authoring best practices").

Rules of thumb:

- Lead with the main use. Any tool that shortens the text cuts from the end.
- Name the need as well as the topic. The useful trigger is the request that does not contain the obvious keyword: "what do I tell this customer about the price" has no "quote" in it.
- State the boundary only where a real neighbour exists. A long list of things the skill is not for crowds out what it is for.
- Stay well inside 1,024 characters. Three to five sentences is usual.
- "Helps with sales" will run never or always.

The agentskills.io guide on descriptions recommends telling the agent plainly when to act and leaning towards inclusion, because agents tend to skip skills for requests they think they can handle alone. The Claude documentation insists on third person. Both can be satisfied: third person for what the skill does, then "Use when...".

## The body

Keep the cookbook builder's five blocks. They are enough for most company skills.

```markdown
## Input
What the skill needs. "If anything is missing, ask before you start."

## Steps
Numbered. Each step says what to do and how the agent knows it is done.

## Limits
What must not be changed, promised, sent or guessed, each with its reason.

## Facts
"Read the facts file for our prices, deadlines and names. For anything set by an authority or a supplier, open the page it names and say when you read it."

## Done when
Three or four yes or no conditions. "Check each before you return the result."
```

Writing rules that change results:

- **Give the reason with the rule.** "Never promise a delivery date, because dates are set by the workshop on Mondays" lets the agent handle the case nobody wrote down. A bare "NEVER" does not. Both the Claude documentation and the agentskills.io guide report that explained rules are followed more reliably than shouted ones.
- **Tell the agent what to do when stuck.** "If the price list has no matching item, say so and ask" beats a rule that forbids guessing.
- **Give a default, not a menu.** One way to do the task, and the exception if there is one.
- **Use the same word for the same thing.** If it is an "enquiry" in step one, it is not a "request", a "ticket" and a "lead" later.
- **Let the skill check its own work.** A final step that compares the draft with the "Done when" list catches more than another paragraph of advice. Boris Cherny, who created Claude Code, calls a way for the agent to verify its result the element people most often leave out (Startup School 2026, as summarised in the cookbook's research notes; he is speaking about his own product).
- **Stop at a draft.** The last step hands the result to a person. Sending, paying, deleting, publishing and changing permissions are not steps in a company skill.

## Facts go in a dated file

Prices, rates, thresholds, deadlines, opening hours, names of people and products change, and inside instructions nobody notices when they do. Put them in a `facts.md` file in `references/`:

```markdown
# Facts for quote-reply
Company rules, kept by Marta. Read on 2027-01-12.

| Item | Value | Where to read the current value |
|---|---|---|
| Hourly rate, standard | 85 EUR net (invented) | price list, shared drive |
| Quote validity | 30 days | company rule, decision log |
| Who approves discounts | Jonas | decision log |
```

Two kinds of fact need different care. The company's own (its price list, who approves) are correct until the company changes them: name the owner and the place of the original. Facts set by others (a tax rate, a fee, a supplier's price) are better left out: give the official page and the rule "read the current figure there and say when you read it". A figure copied into a skill looks checked long after it is wrong. The next section shows how to write them. Garry Tan describes the same hygiene for an agent's memory in his Startup School talk: a source for every fact, contradictions flagged and not silently overwritten, and regular removal of stale material.

Never put personal data, passwords or keys in any file of a skill. The file is copied to wherever the skill is installed and shared.

## Facts set by others: name where to read them

Laws, tax rates, official fees, a supplier's prices and a platform's limits change without telling the skill. The model's own memory of them is old too. So the skill carries the part that lasts and points to the page for the rest.

| Kind | In the skill | Read on the day |
|---|---|---|
| A legal rule | The rule in the present tense, its act and article, a direct link to the official text | Whether it applies, since when, any amendment |
| A rate, fee, fine or threshold | What it depends on, who sets it, the page | The figure |
| A rule that starts in stages or is about to change | Which article names the stages, and what to do before and after each | Which stage has started |
| A supplier's price or limit | What to compare | The figure on the supplier's own page |

Write it as an instruction with an ending for every case:

```markdown
Before you state the late-payment rate, open [official page] and read the rate for the period of the invoice.
Write the figure with the page and the day. If the page does not open, give the link, write "unchecked", and leave the figure out.
```

Four habits that keep it honest:

- **Link the text, not an article about it.** The official publication or the supplier's own page, and the address that always shows the current version, not one dated copy.
- **No words that age.** "New", "today", "from next year" are true on the day of writing only. Name the article that holds the date.
- **A script asks for the figure.** A rate or a threshold is a required input, never a built-in default. A default is a stale figure that nobody sees.
- **A test case for it.** Add one case that needs a current figure. It passes when the result names page and day, or says "unchecked". A figure with no page is a serious error.

## Judgment in the model, arithmetic in code

Models are good at reading, judging and writing. They are unreliable at sums, counting and exact comparison across long lists. Split the task:

- The model reads the invoice and decides which line is which.
- A script, or a spreadsheet formula the model writes once and the founder checks, adds the totals and compares them.
- The model explains the mismatch in a sentence.

Tan's talk frames this as two kinds of work and says most agent failures come from mixing them. For a founder without a developer the spreadsheet version is enough: one formula is easier to check than twenty totals.

If the skill includes a script: standard library only where possible, a clear `--help`, an error message that says what to fix, no network access unless the task is impossible without it, and no secrets in the file. State in `SKILL.md` whether the agent should run the script or read it.

## How much to prescribe

Match the tightness of the instruction to how fragile the step is (Claude Platform, "Set appropriate degrees of freedom").

| The step is | Write it as |
|---|---|
| Fragile, same every time (a filing sequence, a legal notice) | The exact command or the exact text, with "do not change it" |
| A known pattern with variation (a proposal) | A template with the fixed parts fixed and the free parts marked |
| Open (a reply to a new kind of question) | The goal, the limits and the check |

For legal and financial procedures err on the tight side. That is where the two Startup School views below disagree least.

## Common mistakes

| Mistake | What happens | Fix |
|---|---|---|
| Writing the skill before doing the task | Rules for problems that never occur, none for those that do | Three real cases first |
| Explaining what the model knows (what an invoice is) | Longer skill, same result | Cut it; the baseline shows what is known |
| Rules added "just in case" | Each one is read every time and can misfire on cases it was not meant for | Add a rule only after the same mistake twice |
| Examples from the test set inside the skill | The test looks perfect and proves nothing | Keep test cases out of the skill |
| Prices inside the instructions | Wrong quote three months later | Dated facts file |
| A description that lists features | Never triggers | What comes out, when, in the user's words |
| One skill for "sales" | Triggers on everything, helps with nothing | One skill per task with one output |
| Paths with backslashes | Fails outside Windows | Forward slashes only |
| A real customer's message as the example | Personal data copied to every install | Change the details |

## A worked example (made up)

A two-person company in Tallinn sells bookkeeping help to craft businesses and answers about thirty requests for a quote a month. The names and figures are invented.

Baseline, ten past requests, no skill: five drafts pass. The failures: two quoted a price that is not in the price list, two gave no validity date, one offered a discount.

The skill they write:

```markdown
---
name: quote-reply
description: Drafts a reply to a request for a quote, with prices taken from the price list and a validity date. Use when someone pastes a customer enquiry about what a service costs or asks to answer a quote request. Not for complaints or discount requests, which go to Jonas.
license: Proprietary
metadata:
  version: "0.3"
  owner: Marta
---

## Input
The customer's message. If the service or the number of documents a month is missing, ask one question and stop.

## Steps
1. Find the service in the facts file. If it is not there, say so and stop: a price that is not in the list has never been agreed.
2. Draft the reply in the customer's language, 150 words at most, first name, no bullet lists.
3. State the price as in the list, net, and write "plus VAT where it applies".
4. State until when the quote is valid, using the validity rule in the facts file.

## Limits
- No discount and no free extras: only Jonas agrees those, case by case.
- No start date: capacity changes weekly.
- Do not send anything. Return the draft.

## Done when
- Every price in the draft appears in the facts file.
- A validity date is stated.
- No discount, start date or guarantee is promised.
- 150 words or fewer.
```

With the skill, eight of ten pass and there is no serious error. They then remove the tone rules in step 2: still eight. They remove the validity step: six. It goes back. The version they keep has the facts file, three limits and four checks.

## Two views from Y Combinator's Startup School, and where they disagree

Both are talks from Startup School 2026, both by people who sell or promote AI tools, and both are opinions.

- **Garry Tan** (head of Y Combinator): write down every piece of repeated work. His test for a skill is whether a capable newcomer could follow the page; in his words, "If a smart intern could follow it, an agent can run it." He expects the first weeks to bring more fixing than saving. His claims of very large productivity gains are self-assessed and should not be repeated as a promise.
- **Boris Cherny** (creator of Claude Code): after a model change his team removed more than 80% of its instructions because the newer model no longer needed them. His method: delete, restore one piece at a time, and keep only what changes the result. He speaks about his own tool the day after a model release.

Where they meet: describe the task, the limits and the finish condition, and add a rule only after a repeated mistake. Where they differ: collect skills or cut them. The position this skill takes is the one in the cookbook's research notes: keep facts and decisions, and test instructions about behaviour regularly. A country's deadlines and the company's price list are not "instructions the newer model no longer needs".

One more caution that neither talk covers. Tan advises keeping skills in a repository the author controls so that they stay the author's. In Europe, who owns work made in the course of a job is set by law and the contract, not by where the file is stored. For computer programs written by an employee as part of the job, EU law gives the employer the economic rights unless the contract says otherwise (Directive 2009/24/EC, Art. 2(3)). Whether a skill that is mostly text counts as a program, and what applies to contractors and co-founders, differs by country and is unsettled. If it matters, ask a lawyer and put the answer in the contract.
