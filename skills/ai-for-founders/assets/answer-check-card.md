# Checking an AI answer: [company]

Version [1.0], [date]. Owner: [name].

## How much to check

| Level | Our examples | Check |
|---|---|---|
| 1. Small | [notes for myself, brainstorms] | Read it once |
| 2. Medium | [support replies, posts, the newsletter] | Facts, names, numbers, promises |
| 3. Large | [proposals, the price list, contract drafts, figures in the deck] | All six steps and a second person: [name] |
| 4. Very large | [letters to the tax office, anything about VAT, health, a legal position] | The primary source in the original, and a specialist: [accountant, lawyer] |

## The six steps

1. Name the level.
2. Ask for sources with the exact sentence each claim rests on.
3. Open every source. Find the sentence. Not there: the claim goes. Check it is the primary source and its date fits.
4. Recalculate numbers in a spreadsheet. Check units, currency, net or gross.
5. Ask again in a new conversation, neutrally. Different answers are a warning. Matching ones prove nothing.
6. Write who approved it and when.

For law and tax: which country, which version, in force from when.

## The prompt

```text
Check your previous answer.
Make a table: claim, source, exact sentence from the source, date of the source, confidence high, medium or low.
If you have no source, write "no source". Do not force a justification.
List separately: what you do not know, what may have changed since your last update, and which assumptions concern a country other than [our country].
```

The table is written by AI too. Step 3 is ours.

## Stop and ask a person when

- it is level 4
- the source cannot be found, or two sources disagree
- the rule may have changed since the source was written
- being wrong costs more than an hour of the specialist's time
- I notice I want a particular answer
- I am tired

Who we ask: accounting and tax [name, contact]; law [name, contact]; data protection [name, contact].

## Log

| Date | What was checked | Level | Sources opened | Numbers recalculated | Result | Approved by |
|---|---|---|---|---|---|---|
| | | | | | used / corrected / dropped / sent to a specialist | |
