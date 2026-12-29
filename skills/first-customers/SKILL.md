---
name: first-customers
description: Plans and prepares the work of winning the first ten customers by hand and lawfully. Produces a definition of who to contact and where to find them, message drafts in the customer's language, a legality note for the chosen country and channel (B2B email and phone rules for Poland, Germany, France, the Netherlands, Estonia and the United Kingdom, plus GDPR), a card for the sales conversation, a spreadsheet pipeline, and a two-week outreach plan with numbers. Use when a founder asks "how do I get my first customers", "can I send cold emails to companies in Germany", "is cold outreach legal", "write me an outreach message", "how do I sell, I hate selling", "nobody replies", "do I need a CRM" or "how many people do I need to contact". Not for interviews before there is anything to sell (use `customer-interviews`), not for the price (use `pricing`), not for choosing a repeatable marketing channel after the first customers (use `marketing-channel`), not for newsletter consent and sign-up forms (use `waitlist`).
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: customers
---

# First customers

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

The founder leaves with a short list of named kinds of people to contact, a lawful way to reach each of them, the words to use, a card for the conversation, a sheet that shows who to contact today, and a two-week plan with numbers they can check on Friday. This skill does not send anything, does not write bulk cold email for countries where that needs consent, does not build lists from scraped or bought contact data, and does not tell a founder that a contact is lawful when the rule is unclear: it says to ask a lawyer and offers another route.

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

Read, if they exist: `startup/brief.md`, `startup/decisions.md`, `startup/positioning/positioning.md` (best-fit group, one sentence, alternatives), `startup/pricing/pricing.md` and `price-conversation.md`, `startup/interviews/`, and `startup/sales/` (an existing pipeline, earlier messages). Do not ask for what is there.

Ask only what is missing, five questions at most:

1. What do you sell, to whom, and what does a customer get? (Skip if positioning exists.)
2. In which countries are the people you want to reach, and are they companies, one-person businesses or private people?
3. Who has paid or used it so far, and how did each of them find you?
4. Who do you already know in or near this group? Roughly how many people, and through what (work, study, trade, community)?
5. How many hours a week can you give to this for the next two weeks, and what makes selling hard for you?

Two checks before any plan:

- **Is there something to sell?** If there is no product, pilot or service a person could start within a month, this is research, not sales. Say so and use `customer-interviews`.
- **Is there a price?** If not, the conversation has no end. Run `pricing` first or agree a starting price now and mark it assumed.

## Workflow

### 1. Define exactly who

Load `references/list-and-sources.md`. Write the list definition into `startup/sales/list-definition.md` from `assets/list-definition.md`: the kind of company or person, the role of the buyer, the situation that makes the problem acute now, three signs you can see from outside, who is excluded, and the country and language.

Apply Gustaf Alströmer's rule from Y Combinator: the first customers should be the easiest ones. Rank the segments by how quickly they can decide, how much they feel the problem, and how reachable they are for this founder, and pick one.

Done when a stranger could look at a company and say in a minute whether it is on the list.

### 2. Choose where they come from

Same reference. Fill in the sources table in this order, with a count for each: people who know the founder, introductions, places customers gather in person, communities where they ask for help, inbound (a page with a form), work done at the customer's, and only then cold contact where the recipient's country allows it. The order follows what Y Combinator partners report (the first few customers nearly always come from the founder's own network) and what is lawful everywhere in Europe.

Ask the founder to write thirty names from their own network with the problem each is known to have. Thirty names is the cookbook's first step. If the founder insists they know nobody, look at second-degree contacts and one event before anything cold.

Done when each source has a number of people and a first action, and the total is enough for step 9.

### 3. Check each channel against the law

Load `references/outreach-law.md`. For every country and channel in the plan, read the country row and note. Then open the act or the regulator's page linked there, read the article as it applies today, and write the page and the day next to the rule. If a page does not open, mark the point "unchecked" and treat the channel as stop until somebody has read it (other places to look: `references/official-sources.md`). Then run the decision tool for one concrete contact per channel:

```bash
python3 scripts/cookbook_tool.py run first-10-customers answers=3,2,2,1,2
```

Run it with fewer answers to see the next question. The tool's verdict is guidance for one contact. Where the reference's country note is more specific, the note and its source decide.

Sort channels into three groups and tell the founder plainly:

- **go**: in person, post to companies, replies to requests, people who know the founder, introductions where the third person agreed, contacts with provable consent;
- **go with conditions**: individual B2B email where the country allows it (fr, ee, uk limited companies), with identity, the reason, the source of the address and an opt-out in every message;
- **stop**: unsolicited commercial email, messages or calls to private people anywhere, and to businesses in pl, de and nl without consent (exceptions are narrow: a reasoned call to a German business or to a Dutch B.V. or N.V., a Dutch address published for offers); any bought or scraped list; any automation of messages on LinkedIn.

Done when every planned channel is in one group with its article, the page and the day it was read.

### 4. Write the legality note

Fill in `assets/legality-note.md` as `startup/sales/legality-note.md`: for each country and channel, the rule and its article, the GDPR basis with a three-line balancing, where the contact details come from, what each message will contain (who you are, why this person, the source of the address, how to object), how objections are recorded and honoured, and what a lawyer has or has not reviewed. State at the top that the note is the founder's own record, not legal advice, and that the cookbook article behind it has not been reviewed by a lawyer.

Done when the note covers every "go with conditions" channel and names the open questions for a lawyer.

### 5. Draft the messages

Load `references/messages-and-follow-up.md`. Write, in the customer's language and form of address:

- the request for an introduction (to someone the founder knows);
- the forwardable text the contact can pass on;
- a first message for each "go" and "go with conditions" channel;
- a reply to an inbound request;
- two follow-ups, where follow-up is lawful;
- the message after a conversation, with the summary and the offer.

Each message: under about 75 words for a first contact, plain text, one reason why this person, one ask, the founder's name and role. For "go with conditions" email add the source of the address and a one-line opt-out. Use the one sentence from positioning. Do not write bulk templates with merge fields for countries in the "stop" group, and say why if asked.

Done when `startup/sales/messages.md` holds each message with the channel and country it is cleared for.

### 6. Prepare the conversation

Load `references/call-and-close.md`. Build the conversation card with the cookbook builder:

```bash
python3 scripts/cookbook_tool.py run selling-when-you-dislike-it who="..." guess="..." result="..." price="..." notfit="..." next="..."
```

Then adapt it: the questions that qualify (problem, cost, who decides, how they buy), the point at which the founder says "this is not for you", the price sentence from `pricing`, the next step with a date, and the question that makes follow-up by email lawful ("May I send a summary and an offer by email? Which address?"). If the founder dislikes selling, read the section for that and shape the card around questions, not a pitch.

Done when the card fits on one page and the founder has said the price sentence out loud.

### 7. Plan the close and the start

Same reference. Write down what "yes" looks like for this product: order or contract, first invoice, start date, what the customer must provide, who sets it up. Add the three most likely stalls with a reply for each. The sale ends when the customer is using the product, not when they agree.

Done when the plan names the document that records the deal and the first thing that happens after "yes".

### 8. Set up the pipeline

Load `references/pipeline-and-numbers.md`. Decide spreadsheet or CRM with the tool:

```bash
python3 scripts/cookbook_tool.py run first-crm answers=1,2,1
```

For nearly every founder at this point the answer is a spreadsheet. Copy `assets/pipeline.csv` to `startup/sales/pipeline.csv`. Explain the stages (each describes something the customer did) and the columns for the basis of contact, consent and objections. Check it at any time with:

```bash
python3 scripts/pipeline_check.py check startup/sales/pipeline.csv
```

The pipeline holds personal data. It stays on the founder's machine or company account, is not pasted into prompts or public files, and old rows without a purpose are deleted.

Done when the sheet exists and the first rows are the thirty names from step 2.

### 9. Work backwards to the two-week plan

Same reference. Take the founder's target (for a first plan, two or three customers in two weeks is ambitious for most B2B products; say what the evidence allows) and work backwards:

```bash
python3 scripts/pipeline_check.py funnel --customers 3 --days 10
```

The default rates in the script are placeholders. Use the founder's own from the pipeline where they exist (`--from-pipeline`), and otherwise mark them assumed. Compare the contacts needed with the people available through lawful routes in step 2. If the plan needs 120 contacts and lawful sources give 40, say that the target is not reachable in two weeks and lower it. Do not fill the gap with cold email.

Write `startup/sales/outreach-plan.md` from `assets/outreach-plan.md`: daily actions for ten working days, numbers per day, time blocks, the Monday review, and the Friday count.

Done when each day has a number of contacts and conversations, and a named source for them.

### 10. Hand over and set the review

Tell the founder, in this order: what is not allowed in their countries and what to do instead; the first five people to contact today; the price sentence; what to write in the sheet after each conversation. Append to `startup/decisions.md`: segment, channels cleared, target, review date in two weeks. At the review, run the checker and the funnel from the pipeline, read the reasons for "not now", and change one thing.

Ten customers from one source is the result to aim for: it means a first channel exists. Hand that to `marketing-channel`.

## Tools

Run from this skill's folder. Tool ids: `first-10-customers`, `selling-when-you-dislike-it`, `first-crm`.

```bash
python3 scripts/cookbook_tool.py show first-10-customers
python3 scripts/cookbook_tool.py run first-10-customers answers=3,2,2,1,3
python3 scripts/cookbook_tool.py run selling-when-you-dislike-it who="Sofia, runs a clinic, 4 people" guess="empty hours after cancelled visits" result="a test clinic won back 5 hours a month" price="EUR 90 a month plus VAT, setup included" notfit="fewer than 3 cancellations a month" next="a two-week trial from Monday"
python3 scripts/cookbook_tool.py run first-crm answers=1,2,1
python3 scripts/pipeline_check.py check startup/sales/pipeline.csv
python3 scripts/pipeline_check.py funnel --customers 3 --from-pipeline startup/sales/pipeline.csv
```

- `first-10-customers` is a decision tree for one contact: channel, whether they asked, whether there is consent, whether the message promotes, and who and where the recipient is. It is marked as not yet reviewed by a lawyer. Read any figure it mentions at the source before using it.
- `selling-when-you-dislike-it` builds a one-page card for one conversation. The values above are the cookbook's made-up example.
- `first-crm` decides between notes, a spreadsheet, a free CRM and a paid one.
- `scripts/pipeline_check.py` is this skill's own script: offline, read-only, standard library. `check` lists overdue steps, open rows without a next step, contacts with no recorded basis, objections not honoured, and stage counts. `funnel` works backwards from a customer target. Run with `--help` for options.

If Python is not available, read `tools/<id>.json` and follow the tree or fill the template by hand.

## Output

All in `startup/sales/`:

| File | Content |
|---|---|
| `list-definition.md` | Who exactly, signs visible from outside, exclusions, country and language, sources with counts |
| `legality-note.md` | Per country and channel: rule and article, GDPR basis and balancing, source of contacts, message contents, objections, lawyer status, open questions |
| `messages.md` | Introduction request, forwardable text, first messages per cleared channel, inbound reply, follow-ups, post-conversation summary, each marked with the country and channel it is cleared for |
| `conversation-card.md` | The card from the builder, adapted |
| `pipeline.csv` | The sheet, with the first names |
| `outreach-plan.md` | Target, funnel numbers and their source, ten working days of actions, review dates |

## Quality bar

- Could a stranger tell from the list definition whether a given company belongs?
- Is every channel in the plan cleared for the recipient's country, with the article, and was that article opened on the day with page and date in the legality note?
- Does the plan avoid unsolicited commercial email and calls to businesses in Poland, Germany and the Netherlands, and to private people everywhere?
- Does every email cleared "with conditions" say who is writing, why this person, where the address came from and how to opt out?
- Are the messages in the customer's language, short, and free of invented customers, results or numbers?
- Does the conversation card contain a "this is not for you" condition and a next step with a date?
- Do the funnel numbers say which rates are the founder's own and which are assumed, and do they fit the people reachable by lawful routes?
- Does the pipeline record the basis for contact, consent and objections?
- Does the legality note say what a lawyer has not yet reviewed?
- Is the first action something the founder can do today?

## When to bring in a specialist

- **Lawyer (data protection and marketing law in the recipient's country):** before sending anything to more than a few people; before any unsolicited email, message or call to a business in a country where the rule depends on conditions (the Dutch published-address exception, calls to Dutch companies, German presumed consent for calls, UK sole traders); before research invitations to strangers by email or phone; before promotional direct messages on LinkedIn; before using contact details from a third party. Bring the message, the list of countries, where the addresses came from, the consent wording, a screenshot of the form and the legality note. Ask directly about research invitations and LinkedIn messages.
- **Lawyer (contracts):** before signing a customer's contract with liability, exclusivity, IP transfer or penalty clauses, and before the first contract with a large company or a public body.
- **Data protection adviser:** if the pipeline will hold many people, special categories of data, or will be shared with a tool outside the EEA. See `privacy-policy` and `data-processing-agreement`.
- **Other founders:** when the block is the selling itself and not the method. Founders who have done their first twenty calls are the best help. Japonics runs Founders Dojo, small online circles of founders across Europe: https://japonics.io/startups/founders-dojo

The cookbook article "Your first 10 customers, legally" is marked for review by a lawyer and has not had it. Treat every legal statement in this skill as a starting point for that review.

## Related skills

- `go-to-market`: places online where users of an app can find it by themselves.
- `customer-interviews`: conversations before there is something to sell.
- `positioning`: who it is for and the one sentence used in every message.
- `pricing`: the price sentence, pilots and discounts.
- `waitlist`, `landing-page`: the page and form that bring inbound requests and consent.
- `honest-marketing`: what may be claimed in a message or an offer, and how to ask a first customer for a quote or a logo.
- `consent-and-forms`: wording and proof of consent in the inbound form.
- `privacy-policy`: the notice the first message links to.
- `metrics-and-pmf`: the weekly numbers, including conversations held.
- `marketing-channel`: after ten customers, one channel for ninety days.
- `first-hire`: not before the founder has sold repeatedly in a similar way.
- `founder-wellbeing`: when rejection is wearing the founder down.
- `onboarding-and-retention`: the weeks after the yes: first value, kickoff, renewal.
- `b2b-contracts`: the pilot, order form or agreement when a customer wants it in writing.
- `security-questionnaire`: when the buyer sends a security form.

## Sources

Built on three Japonics Startup Cookbook articles, where the same tools run in the browser: [Your first 10 customers, legally](https://japonics.io/startups/cookbook/first-10-customers), [Selling when you dislike selling](https://japonics.io/startups/cookbook/selling-when-you-dislike-it) and [Your first CRM](https://japonics.io/startups/cookbook/first-crm). Full list with notes in `references/sources.md`.

- Paul Graham, "Do Things that Don't Scale" (2013): recruit users by hand, one at a time.
- Y Combinator Library: Gustaf Alströmer, "How to get your first customers" (2022); Pete Koomen, "Enterprise sales for founders" (2024); Aaron Epstein, "How to convert customers with cold emails" (2024); Tom Blomfield, "The sales playbook for founders" (2025); "How to get your first 10 customers" (2026).
- ePrivacy Directive 2002/58/EC Art. 13; Polish Prawo komunikacji elektronicznej Art. 398; German UWG § 7; CNIL guidance and CPCE Art. L. 34-5; ACM guidance and Telecommunicatiewet Art. 11.7; Estonian Electronic Communications Act § 103¹; UK PECR reg. 21 and 22; GDPR Art. 6, 14, 21 and Recital 47; LinkedIn User Agreement.

The Y Combinator material describes selling in the United States, where unsolicited business email is lawful. This skill keeps its method and replaces its channels. Talks by founders and investors are one view each. Japonics builds software for startups, so it has an interest in founders winning customers: nothing here depends on its services.
