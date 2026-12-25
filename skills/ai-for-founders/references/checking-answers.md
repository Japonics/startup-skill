# Checking an AI answer before acting on it

Load this at Step 6, and whenever a founder asks "can I trust this".

## Contents

- Why tone tells you nothing
- How much to check: four levels
- The six steps
- The checking prompt, and its limit
- When the assistant checking is the one that answered
- Where AI goes wrong most often
- When to stop and ask a person
- Two real cases
- The log

## Why tone tells you nothing

A model writes with the same confidence when it is right and when it has made something up. A fluent paragraph with a link and a date looks checked. It is not. The procedure below does not depend on how clever the answer sounds, and that is its whole value.

## How much to check: four levels

Check as much as a mistake would cost. Fill the company's own examples into the card.

| Level | What it is | Cost of a mistake | Check |
|---|---|---|---|
| 1 | A note for yourself, a brainstorm | Small | Read it once |
| 2 | A post, an email to a customer, a summary a colleague will rely on | Medium | Facts, names, numbers, promises |
| 3 | A proposal, a price list, a contract draft, a figure in a pitch deck | Large | Every step below, and a second person |
| 4 | A letter to an authority, taxes, anything about health, a legal position | Very large | The primary source read in the original, and a specialist |

Level 4 has one more rule: AI may prepare the questions for the specialist. It does not replace the specialist's answer.

## The six steps

1. **Name the cost of a mistake.** One row from the table. It decides how long this takes: one minute or one hour.
2. **Ask for sources with a quotation.** For every claim that matters: a link and the exact sentence that supports it.
3. **Open each one.** Search the page for the sentence. If it is not there, the claim goes, however plausible. A real link with different content is a common failure. Check that the page is the primary source (the act, the authority, the manufacturer, the study) and not a summary of one, and that its date fits the question.
4. **Calculate the numbers outside the chat.** In a spreadsheet, from the input data. Check units, currency, net or gross, monthly or yearly. Copy names, reference numbers and amounts from the source, character by character.
5. **Ask again in a new conversation.** Without hinting at the answer, and worded neutrally. Two different answers are a warning. Two matching answers prove nothing, because a model repeats its own popular mistake.
6. **Record who approved it.** A name and a date. A person is responsible, never the tool.

The checklist tool tracks the ten items behind these steps for one important answer:

```bash
python3 scripts/cookbook_tool.py show checking-ai-answers
python3 scripts/cookbook_tool.py run checking-ai-answers done=1,2,3,4,5,6,7,8,9,10
```

For law and tax add: which country's rule is this, which version, in force from when, and has it changed in the last year. Read the article of the act itself. A summary loses the exceptions, and the exception is usually the founder's case.

## The checking prompt, and its limit

```text
Check your previous answer.

Make a table: claim, source, exact sentence from the source, date of the source, confidence high, medium or low.

If you have no source, write "no source". Do not force a justification.

List separately: what you do not know, what may have changed since your last update, and which assumptions concern a country other than [country].
```

This catches some errors, mostly the ones where the model was guessing and will say so when asked. The table is written by the same model, so it can contain an invented sentence next to a real link. Step 3 stays with a person.

How to ask so that the answer is less likely to be wrong in the first place:

- Ask openly. "When are terms of service required for an online shop in Poland?" and not "I do not need terms of service, right?". A leading question invites agreement.
- Give the country, the date and the kind of company.
- Ask what the answer depends on, and what would change it.
- Ask it to separate what it read in a source you gave it from what it added.

## When the assistant checking is the one that answered

An agent running this skill may be asked to check its own earlier answer. Say plainly what that check is worth.

- A second pass by the same model in the same conversation is the weakest check. It tends to defend what it wrote.
- A fresh session without the first answer is better, and still the same model.
- A different model is better again, and two models can share a mistake that is common on the internet.
- What counts is the source, opened and read. If you can open pages, open them and quote the sentence with its address so the founder can look. If you cannot, say that the check was not done and hand the founder the list of sources to open.

Never write "verified" for something you did not open. Write "not checked" and what to check.

## Where AI goes wrong most often

| Kind | Example | What to do |
|---|---|---|
| Recent changes | A rate, threshold or deadline changed in the last months | Open the authority's page; look for the date of the rule |
| Local detail | The neighbouring country's office, form or procedure | Name the country in the question; confirm on a national government site |
| Exact strings | Case references, article numbers, phone numbers, IBANs, prices | Copy from the source; never retype from the chat |
| Arithmetic | Totals, percentages, compounding, dates | Spreadsheet |
| Quotations | Words put in a real person's mouth | Find the original, or drop the quote |
| Summaries of long documents | The exception on page 14 is missing | Read the passage that decides the founder's case |
| Things that should exist | A study, a provision, a product feature that would fit perfectly | The better it fits, the more it needs opening |
| Agreement | The answer follows the question's assumption | Ask the opposite question and compare |

European founders meet two of these more than others: local detail and language. An answer in fluent Polish or German about Polish or German law can still be built on another country's rules, or on a version that has since changed.

Even tools sold to lawyers got things wrong: in one 2024 study of US legal research products, between 17% and 33% of answers contained an invented or wrong reference. The products have changed since. The label "for professionals" guarantees nothing.

## When to stop and ask a person

Stop checking and go to a specialist when any of these is true:

- It is a level 4 matter: an authority, a court, tax, health, a deadline set by law.
- The source cannot be found, or two primary sources disagree.
- The rule changed recently and the founder cannot tell which version applies to them.
- Being wrong would cost more than an hour of the specialist's time.
- The founder notices they want a particular answer.
- It is the tenth answer of the day. Tiredness beats procedure; leave important texts for the morning.

Bring: the question, the answer, the sources that were opened, and what could not be confirmed. A specialist who gets that works faster and charges less.

## Two real cases

**London, 2025.** The High Court of England and Wales (King's Bench Division, Divisional Court) gave judgment on 6 June 2025 in two joined cases, Ayinde v London Borough of Haringey and Al-Haroun v Qatar National Bank, [2025] EWHC 1383 (Admin). As the cookbook reports it from the judgment and commentary: in the second case a claim of £89.4 million relied on filings citing 45 authorities, 18 of which did not exist; the client had used public AI tools and the solicitor had not checked. The court used the cases to restate that whoever signs a document is responsible for what it cites.

**Poland, 2025.** A road company with the cheapest bid was excluded from a public tender. According to the spokeswoman of the chamber that hears such disputes, it had not checked information generated by AI: its explanation of the price cited tax rulings that do not exist. The company's chief executive disputed that account. Source: Notes from Poland, as cited in the cookbook.

In both, opening the source would have been enough.

## The log

Keep a short table at the bottom of the card. It turns "we check" into something a customer, an investor or an authority can be shown, and it is also a record that supports the company's AI literacy measures.

| Date | What was checked | Level | Sources opened | Numbers recalculated | Result | Approved by |
|---|---|---|---|---|---|---|
| | | | | | used / corrected / dropped / sent to a specialist | |
