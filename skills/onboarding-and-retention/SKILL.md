---
name: onboarding-and-retention
description: "Covers what happens between \"yes, I will buy\" and a customer who stays. Produces a definition of first real value and how to see it in the data, a hands-on onboarding plan for the next few customers, a B2B kickoff with handover and mutual plan, a self-serve first run with texts, welcome and activation e-mails sorted into service and marketing, a weekly customer round with at-risk signals, a renewal calendar, a cancellation flow as easy as signing up, exit talks and win-back, plus a script for activation rate and time to value. Use when a founder says \"people sign up and never come back\", \"how do I onboard my first customers\", \"write our welcome emails\", \"customers cancel after a month\", \"kickoff meeting agenda\", \"do we need a cancel button\", \"Kündigungsbutton\", \"how do I reduce churn\". Not for retention cohorts or product-market fit (use `metrics-and-pmf`), waitlist invitations (use `waitlist`), refunds and withdrawal (use `returns-and-refunds`) or answering tickets (use `customer-support`)."
license: MIT
metadata:
  author: Japonics
  version: "1.2.0"
  knowledge-date: "2026-12-25"
  stage: customers
---

# Onboarding and retention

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

The founder leaves with a written definition of first real value, a plan with dates for the next few customers, the texts of the first weeks, a weekly routine that notices who is drifting, and a way out that is as easy as the way in.

This skill does not hide the cancel button, does not dress advertising up as a service message, does not claim that a click caused somebody to stay, and does not "reduce churn" by making it hard to leave.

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

## Why this skill works the way it does

Customers rarely leave in the week they cancel. Most of those who go never reached the result they paid for, and nobody noticed. So the work starts with one definition, then with a person who sits next to the first customers, and only then with flows and e-mails. An e-mail series written before anyone has watched five customers start explains the wrong things.

The way out is part of the same work. A customer who leaves easily tells you why and may return. One who is held back by a maze disputes the payment, and in several countries can leave at any time because the maze is unlawful.

## Before you start

1. Read `startup/brief.md`, `startup/decisions.md`, and under `startup/` the sales notes, positioning, metrics sheet, terms, privacy policy and refund policy, if they exist. Do not ask for what is there.
2. Look at what you can reach: sign up as a new user, note each screen and message, then try to cancel. Write down the clicks in and the clicks out.
3. **Find the stage.** No customer yet: do steps 1 and 3 only and point to `first-customers`. Under about thirty: by hand first, step 5 can wait. More, or self-serve from the start: all steps.
4. **Check that onboarding is the problem.** If people who clearly reached the value also leave, the product or the segment is the question: say so and point to `metrics-and-pmf` and `positioning`.
5. Ask at most five questions in one message: (1) what customers said they wanted when they bought; (2) who buys: consumers, sole traders, companies, and in which countries; (3) how many started in the last three months and how many still use it; (4) what happens today after the yes, step by step; (5) how someone cancels, and the last two reasons given.

If the founder has one burning case (a customer who has gone quiet, a renewal next week, "somebody wants to cancel"), do that first with the matching reference, then offer the rest.

## Workflow

1. **Define first value.** Load `references/first-value.md` sections 1 and 2. Fill `assets/value-definition.md`. Use the customers' words. For B2B write one moment for the user and one for the buyer. Done when two people would count the same customers, and a login does not count.

2. **Look at where people are now.** With under thirty customers: a sheet, one row each, the date of each step, who got stuck where. With an event export: run `scripts/activation.py` and read it with section 3 of the reference. Say the count before the percentage, name the largest loss between two steps, and repeat the note that a gap between the groups is not a cause. Check the tracking against section 4 before adding any event. Done when you can name the one step to work on first.

3. **Plan the next few customers by hand.** Load `references/hands-on-onboarding.md` sections 1, 2 and 4. Fill one `assets/onboarding-plan.md` per customer, with real dates. Done when each open customer has a next step, an owner and a day.

4. **B2B: kickoff, handover, mutual plan.** Load section 3 of the same reference and fill `assets/b2b-kickoff-and-handover.md`. Contract and data processing agreement are signed before real data flows. Promises made in the sale are listed with yes, no or a date. Done when the plan has tasks for the customer too and a day to judge the result. Skip it for consumer products.

5. **Self-serve: the first run.** Load `references/first-run-flow.md` and fill `assets/first-run-texts.md` in the customer's language. Remove fields and screens before you add help. Done when three people from the target group reached first value without help, or the test is planned with a date.

6. **Messages.** Load `references/messages-and-law.md`. Sort every message, existing and new, into service, marketing or grey, then write the small set from `assets/messages.md`. Take offers and rating requests out of service messages. Marketing goes only where `consent-and-forms` allows it for that country. Done when the log table names trigger, stop condition, kind and basis for each one.

7. **Weekly round and signals.** Load `references/keep-and-renew.md` sections 1 and 2. Choose three or four signals that can be seen today and give each a first move. Set up `assets/weekly-customer-round.md` with a day and a time, and fill the first one with the founder. Done when the first round has been held or is in the calendar.

8. **The way out.** Load `references/cancellation-and-win-back.md`. Compare the clicks out with the clicks in. Write the flow from `assets/cancellation-flow.md` for the strictest country sold to, with the national labels. Before you write it, open the act linked for each country (more places in `references/official-sources.md`), read the article as it applies today and note page and day. For the UK look whether the 2024 Act's subscription chapter has started and for which contracts. No offer to stay on the German confirmation page. Keep withdrawal and cancellation apart: each has its own button. Set up `assets/exit-interview.md` and the rules for win-back. Done when a signed-out person on a phone can cancel and gets a confirmation with an end date, or when that is on the build list as number one.

9. **Renewals, failed payments, parting.** Sections 3 to 5 of `references/keep-and-renew.md`. Build the renewal calendar with the last day for notice in its own column. Decide the failed-payment messages with `payments-europe`. If the founder wants to drop a customer, check the reasons and the contract first. Done when no renewal in the next 90 days would be a surprise to either side.

10. **Hand over.** In this order: the one step to fix first and why; who gets a call this week; what must be built, with cancellation before cosmetics; what is unlawful today; what a lawyer has to see. Append decisions to `startup/decisions.md`.

## Tools

Run from this skill's directory.

```bash
# Activation rate with its range, time to value, steps, and later use of both groups
python3 scripts/activation.py events.csv --key report_sent --window 7 --until 2027-03-01
python3 scripts/activation.py events.csv --key report_sent:2 --window 14 --by account --steps data_imported,report_sent
python3 scripts/activation.py events.csv --key report_sent --active report_sent,report_opened --json

# From the cookbook: months to break-even, and what a "would you miss it" survey can say
python3 scripts/cookbook_tool.py run first-metrics cash=30000 costs=6000 revenue=2200 growth=10
python3 scripts/cookbook_tool.py run product-market-fit total=25 very=11 began=12 stayed=8
```

The CSV needs `user`, `event`, `time`; `signup` and `account` are optional, and columns can be renamed with options. Ask for internal ids, never names or e-mail addresses. The script counts only people whose window is over, starts the comparison after the window (inside it, activated people are active by definition), shows a 95% range, warns about small groups, and prints no ids. It does not prove a cause and does not build monthly cohorts: that is `cohorts.py` in `metrics-and-pmf`. All numbers above are examples.

If Python is not available, count by hand: eligible, activated, median days, and the table "still active in week n" for both groups.

## Output

Under `startup/customers/`:

| File | Content |
|---|---|
| `first-value.md` | the definition, the steps, tracking and its basis, results by date |
| `onboarding/<id>.md` | one plan per customer, internal id only |
| `b2b-kickoff.md` | handover, agenda, mutual plan |
| `first-run.<lang>.md` | screens and texts in order, what was removed |
| `messages.<lang>.md` | the messages and the log of kind, basis, trigger and stop |
| `weekly-round.md` | signals with first moves, the running tables, the renewal calendar |
| `cancellation.<lang>.md` | screens, labels per country, build list, draft status line first |
| `exits.md` | reasons in the customers' words, without names |
| `lawyer.md` | open questions, each with the text it concerns |

## Quality bar

- Is first value an outcome the customer would name, with event, number and window, and not a login?
- Do results show counts and a range, and is a gap between groups called a link and not a cause?
- Does each customer in the plan have a next step, an owner and a date?
- Do the B2B plan's lines include tasks for the customer, and is it marked as not changing the contract?
- Is every message sorted, and is there no offer, rating request or banner in a service message?
- Is Poland treated without an existing-customer exception, and are satisfaction surveys by e-mail treated as marketing in Germany?
- Does tracking have a basis, and does the privacy policy say in plain words what is recorded and why?
- Can a customer cancel in no more steps than it took to sign up, signed out, with an immediate confirmation and end date?
- Are withdrawal, cancellation and account deletion three separate things?
- Does every national rule in the flow and the messages name the page and the day it was read, or say "unchecked"?
- Is a proposal or a rule that has not started never presented as a duty today?
- Is the page behind the German cancel button free of offers, pauses and surveys?
- Is the draft status line on the messages and the cancellation flow, and is the lawyer mentioned in the reply?

## When to bring in a specialist

**Lawyer, before the cancellation flow, the renewal terms or the automatic messages go live,** in the country of the main consumers. Bring screenshots of sign-up, billing settings, the way out on a phone, each message with its trigger, the terms on term and renewal, and the list of countries. Ask: which message is advertising, are the labels right, what do we owe before a renewal, what happens to contracts made while the button was missing.

**Lawyer at once:** a warning letter about the cancellation button or an e-mail; a customer to be dropped who has a fixed term or depends on you; a business customer who says that promises from the sale were not kept.

**Data protection adviser:** before session recording, before per-person activity goes to a customer's manager, before an AI system scores customers.

Say this in the reply to the founder, together with what to bring.

Founders who onboarded their first ten customers by hand can tell you what they would skip. A [Founders Dojo](https://japonics.io/startups/founders-dojo) Circle is one place to ask.

## Related skills

- `first-customers`: getting to the yes
- `b2b-contracts`: the pilot, the terms, what a mutual plan must not contradict
- `metrics-and-pmf`: retention cohorts, the survey, what the numbers say about fit
- `customer-support`: answering, triage, help articles
- `waitlist`: inviting people who signed up before launch
- `returns-and-refunds`: withdrawal, refunds, the withdrawal function next to the cancel button
- `payments-europe`: retries, trials, order texts
- `consent-and-forms`: consent for marketing by country, how to record it
- `web-analytics` and `cookie-consent`: counting without consent, asking for consent
- `privacy-policy` and `data-map-and-vendors`: what to write about tracking, who receives it
- `data-processing-agreement`: signed before a business customer's data arrives
- `brand-and-interface-copy`: voice and labels
- `accessibility-check`: the first run and the way out for everybody
- `pricing`: annual plans, price rises, pauses
- `honest-marketing`: before a happy customer's story is used

## Sources

Built on the Startup Cookbook articles [Metrics to begin with](https://japonics.io/startups/cookbook/first-metrics) and [Is this product-market fit](https://japonics.io/startups/cookbook/product-market-fit).

The method of the hands-on start comes from Paul Graham, "Do Things that Don't Scale", and Y Combinator talks by Gustaf Alströmer and others, in our own words. The law comes from the source: Directives 2002/58/EC, 2005/29/EC, 93/13/EEC and (EU) 2019/770, the GDPR, BGB § 312k, UWG § 7, the UK Digital Markets, Competition and Consumers Act 2024 with SI 2026/1275, the Dutch Civil Code, the Spanish consumer act, and the pages of French, Dutch and UK authorities. Every page, with the day it was opened, is in `references/sources.md`. No lawyer has reviewed this skill.
