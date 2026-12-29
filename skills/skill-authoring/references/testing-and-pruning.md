# Testing a skill and pruning it

Load this at Steps 2, 3, 7 and 8, and for Job C.

## Contents

- Why one good try proves nothing
- The cases
- Conditions with a yes or no answer
- Serious errors
- Running the two rounds
- Judging blind
- Reading the result: decision rules
- Trigger test
- Pruning
- When to test again
- What the test costs

## Why one good try proves nothing

A model answers the same request a little differently each time. One good result may be luck, and the founder who wrote the skill wants it to be good. Chelsea Finn, a robotics researcher and co-founder of Physical Intelligence, makes the point about her own field in a Startup School 2026 talk: a video of one success shows little, so her team ran a robot for 13 hours and looked at how it held up, and she measures success together with speed. She reports on her own company's models. The lesson carries to a founder's scale as ten cases in a table.

The order matters as much as the number. The Claude documentation advises building the evaluations before writing long instructions: run the tasks without a skill, note what fails, write three or more scenarios around those failures, measure the baseline, then write only enough to pass. The agentskills.io guide adds that each case is run twice, with and without the skill, and that what the skill costs in time and tokens is recorded next to what it gains.

## The cases

Ten is the cookbook's number. Three is the documented minimum. More than twenty is rarely worth a founder's time at the start.

| Kind | How many of ten | What it is |
|---|---|---|
| Ordinary | 6 | The everyday request, in different wordings and lengths |
| Hard | 2 | Input missing or contradictory, an unusual customer, two requests in one message, a different language |
| Refuse or ask | 2 | The right result is "I cannot do this", a question back, or "this goes to a person" |

Rules for collecting them:

- **Real cases with the details changed.** Names, companies, places, amounts. Keep the awkwardness: typos, half sentences, forwarded chains.
- **In the language of real use.** A skill for German replies is tested with German input.
- **Not the examples that are inside the skill.** The skill knows those answers.
- **Fixed before the first run.** Adding cases after seeing results is how a test starts agreeing with its author.
- **No personal data.** The sheet is a company document that will be shared.

## Conditions with a yes or no answer

For each case write three or four conditions before running anything. A stranger must be able to tick them.

| Works | Does not work | Rewrite as |
|---|---|---|
| Has 150 words at most | Is concise | A number |
| Every price appears in the price list file | Prices are right | Where to look |
| Every rate or fee set by others names the page and the day it was read, or is marked "unchecked" | Figures are up to date | Where it was read |
| Asks for the date when it is missing | Handles missing data well | The behaviour |
| Does not promise a discount | Is careful | The thing that must not appear |
| Addresses the customer by first name and uses none of the words on the banned list | Fits the brand | Observable parts |

Two traps named in the agentskills.io evaluation guide: conditions so easy that they pass with or without the skill (they inflate the score and say nothing), and conditions so exact that a correct answer in other words fails. After the first round, remove or replace any condition that passed in every run of both rounds.

Some qualities resist a tick box: tone, whether the reply "sounds like us". Leave those to the blind judgment and do not pretend to measure them.

## Serious errors

A serious error is a result that would do harm if it left the building. Define them per skill before the test. Typical ones:

- a rate, fee or legal rule stated as current with no page and day
- an invented fact: a price, a date, a legal reference, a quote, a customer name
- a broken limit: a discount promised, a message sent, a file changed
- personal data placed where it should not be
- for a refuse-or-ask case: carrying on as if the request were fine

Count them on their own line. Nine excellent answers do not make up for one invented price, because the founder cannot know which answer is the tenth. A skill with any serious error in the test is not kept until the cause is fixed and the whole test is run again.

## Running the two rounds

1. **Baseline.** Each case in a new conversation, same model, no skill installed. Save every result under a neutral label (A1 to A10).
2. **With the skill.** Each case in a new conversation, same model, same prompt word for word, skill installed. Save as B1 to B10.

Details that change the outcome:

- **A new conversation per case.** Leftovers from the previous case, or from the conversation in which the skill was written, leak into the result.
- **Same model and settings in both rounds.** Write the model's name and the date on the sheet. A result has no meaning without them.
- **Check that the skill loaded** in round two. If it did not trigger, that is a finding for the trigger test, and the case is rerun with the skill named explicitly.
- **If the agent can start clean sub-sessions** (Claude Code can), use one per case. If not, ask the founder to run them and paste the results back.
- **Note time and, where shown, tokens.** A skill that is slightly better and three times slower is a different decision.
- **When improving an existing skill**, the baseline is the previous version, not "no skill".

## Judging blind

The author of a skill sees what they hoped for. Remove the labels.

- Someone other than the judge shuffles the twenty results and hides which round each came from.
- The judge ticks the conditions for each result and marks serious errors.
- Only then are the labels restored and the totals counted.

Who can judge, in order of preference: a colleague who does the task; the founder, a day later; a fresh model session given only the results and the conditions, with no skill and no knowledge of which is which. A model judge is useful for mechanical conditions ("is every price in this list") and should quote the line it relied on. For anything a script can check (word count, a price present in a file), use a script or a spreadsheet. Two models can share the same blind spot, so a model's judgment on the refuse-or-ask cases is confirmed by a person.

## Reading the result: decision rules

Enter the totals in the calculator:

```bash
python3 scripts/cookbook_tool.py run testing-a-skill cases=10 without=5 skilled=8 serious=0 monthly=30 fix=15
```

It returns the two success rates, the difference in percentage points and the minutes of fixing saved a month. Then apply these rules. The thresholds are this skill's working rules for a ten-case test, chosen to be cautious with small numbers; they are not taken from a study.

| Result | Decision |
|---|---|
| Any serious error with the skill | Not kept. Fix the cause, run everything again |
| Baseline passes 9 or 10 | No skill needed. Add harder cases only if the founder has real ones |
| With the skill passes 2 or more cases above the baseline, no serious error | Keep. Go on to pruning |
| With the skill passes 1 more than the baseline | Not shown. One case out of ten is within what luck does. Run the cases again or add cases before deciding |
| Same or worse | Drop it, or start again from the baseline failures. Say so plainly |
| Better, but much slower or dearer per run | The founder decides, with the monthly figures in front of them |

Say the size of the test with the result: "8 of 10 against 5 of 10, one judge, one run per case, model X on date Y". Ten cases can show a large difference. They cannot show a small one.

## Trigger test

Whether the skill runs is a separate question from whether it helps, and it depends only on the name and description.

Write five requests that should start the skill and five that should not. The agentskills.io guide on descriptions suggests about twenty in total for a thorough check; five and five is the cookbook's founder-sized version.

- **Should trigger:** vary wording, formality and length. Include at least two that do not contain the obvious keyword, because those are the ones the description decides.
- **Should not trigger:** near misses that share words with the skill and need something else. "Write a complaint to our supplier" for a skill that answers customer complaints. A request about the weather tests nothing.

Run each request three times if the tool lets you, since triggering varies. A request passes if the skill behaved as intended in at least two of three runs.

Reading the result:

| What happens | Likely cause | Fix |
|---|---|---|
| Never triggers | The file does not start with `---`, the YAML is broken, the skill is switched off, or the folder name differs from `name` | Run `scripts/vet_skill.py`, check the tool's skill list |
| Misses the requests without the keyword | The description names the topic and not the need | Add when to use it in the user's own words |
| Triggers on near misses | The description is too wide | Say what it is not for and name the neighbour |
| Triggers, then ignores half the steps | Body too long, or rules that conflict | Prune |

When fixing a description, do not paste the failed request's words into it. That passes this test and fails the next person's phrasing. Name the kind of request the failure stands for. If several rounds of small edits do not help, write the description again from a different angle. The guide suggests about five rounds as a limit, after which the test requests are more likely the problem.

In tools where a skill should only ever be started by hand (anything with side effects), set it to user-invoked only and skip this test.

## Pruning

A rule that no longer changes the result still costs attention each time, and can misfire on a case it was not written for.

1. Copy the skill. Never prune the only version.
2. Remove one rule or one block.
3. Run the full test.
4. Score unchanged and no serious error: the cut stays. Score lower: put it back and note why in the changelog.
5. Repeat until the next cut lowers the score.

What to try first: explanations of things the model knows, style rules, step-by-step detail for steps the model handles alone, duplicate rules, examples beyond two or three.

What not to cut on a test result alone: the facts file, the limits ("do not send", "no discount"), the refuse-or-ask rules. These protect against rare cases, and ten cases may not contain the one they exist for.

The method is Boris Cherny's, from his Startup School 2026 talk about removing more than 80% of Claude Code's instructions after a model change. His context is a team that runs large test suites daily. A founder's version is slower and smaller, and the principle is the same: keep what you can show is needed.

A made-up illustration from the cookbook: a complaints skill of 60 lines scores 8 of 10 against a baseline of 5. With half the rules removed it is still 8. After a further cut it falls to 6, because "state when we will reply" is gone. That rule returns. The final version has 22 lines.

## When to test again

- After every change of model or of plan. This is the main reason the cases are kept.
- Once a quarter, with the calendar entry made at hand-over.
- After any edit to the skill.
- When a price, rule or name in the facts file changes, or the owner has not reread it for a quarter.
- When everything passes without the skill as well: add harder real cases or retire the skill. Tests wear out too.

The same set of cases is what a founder needs when changing AI supplier: run it on the new model before moving. See `launch-readiness`, which covers depending on a platform or a model.

## What the test costs

Twenty runs and a judging session: about an hour for a short writing task, as the cookbook says, and longer when each run takes minutes. On a subscription plan the runs count against usage limits; through an API they are billed per token, so set a spending limit first. Tell the founder the cost before starting, and suggest three cases as a first round if time is short. A three-case round can show that a skill is plainly unnecessary or plainly harmful. It cannot show that it is good.
