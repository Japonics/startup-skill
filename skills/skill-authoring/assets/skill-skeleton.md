# Skill skeleton

Copy the block below into a new file named `SKILL.md`, inside a folder whose name is the skill's `name`. Replace every line in square brackets. Delete any section the task does not need. Keep the whole file short: add a rule only when a test case failed without it.

```markdown
---
name: [lowercase-words-with-hyphens, same as the folder name, 64 characters at most]
description: [What comes out, concretely]. Use when [the situations and the words a colleague would type]. Not for [the neighbouring task]: [who or what handles that].
license: Proprietary
metadata:
  version: "0.1"
  owner: [name of the person who tests and updates this skill]
  tested: "[date, model, score, for example 2027-01-12, model X, 8 of 10 against 5 of 10]"
---

# [Title]

[One or two sentences: what the reader of the result gets, and what this skill never does.]

## Input

[What the skill needs: the message, the file, the date.]
If anything is missing, ask one question and stop. Do not fill gaps with guesses, because a guessed [price / date / name] reaches the customer looking like a fact.

## Steps

1. [First step, and how you know it is done.]
2. [Second step.]
3. [Exact work such as sums or format checks: run `scripts/[name].py` or use the formula in `references/facts.md`. Do not calculate in your head.]
4. Compare the draft with the "Done when" list and fix what fails.
5. Return the draft to the user. Do not send, pay, delete or publish anything.

## Limits

- [What must not be promised], because [reason].
- [What must not be changed], because [reason].
- [Which cases go to a person: name the person or the role.]
If you are not sure a limit applies, say so and ask.

## Facts

Read `references/facts.md` for prices, deadlines and names. For a figure set by an authority or a supplier, open the page named there and say when you read it; if you cannot, give the link and no figure.

## Done when

- [A condition with a yes or no answer, for example: 150 words at most.]
- [Every price in the draft appears in references/facts.md.]
- [Every figure set by an authority or a supplier names the page and the day it was read, or is marked "unchecked".]
- [No discount, date or guarantee is promised.]
- [The reply is in the customer's language.]
```

## The facts file

Create `references/facts.md` next to it:

```markdown
# Facts for [skill name]
Company rules, kept by [name]. Read on [date].

| Item | Value | Where to read the current value |
|---|---|---|
| [Hourly rate, standard] | [amount, net or gross] | [price list v7] |
| [Reply deadline for complaints] | [14 days] | [terms of service, point 8] |
| [Who approves discounts] | [name] | [decision log] |
| [Anything set by an authority or a supplier] | [no figure: read it on the day] | [official page] |
```

## Before you call it finished

- The folder name equals `name`.
- No personal data, passwords or keys in any file.
- `python3 scripts/vet_skill.py <folder>` reports the format as valid.
- The test sheet has a baseline score and a score with the skill.
