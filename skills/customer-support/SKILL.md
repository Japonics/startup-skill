---
name: customer-support
description: "Sets up customer support that a team of one to five can keep. Produces one channel with honest hours, a triage table by severity, reply templates in a human voice (bug, outage, refund, angry customer, feature request, wrong expectation, data request, legal threat, abuse, security report, person in crisis), the first ten help articles from real questions, a loop into the product, rules for a support chatbot, a list of legal deadlines by country, and a script for ticket numbers and overdue complaints. Use when a founder says \"how do I answer this customer\", \"we drown in support emails\", \"which help desk tool\", \"write a reply to this angry email\", \"can a chatbot do our support\", \"what goes in the help centre\", \"jak odpowiedzieć na reklamację\", \"do we need a phone number\". Not for working out a refund (use `returns-and-refunds`), a GDPR request in detail (use `data-processing-agreement`), a data leak (use `incident-and-breach-response`) or advice for founders themselves (use `community-and-support`)."
license: MIT
metadata:
  author: Japonics
  version: "1.2.0"
  knowledge-date: "2026-12-25"
  stage: customers
---

# Customer support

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

The founder leaves with a support setup that survives a holiday: one place for all messages, hours that are true, a table that says what comes first, texts for the hard cases, ten help articles, and a Friday check that finds the complaint nobody answered. Or with one good reply to the message on the table.

This skill does not write replies that deny a right, does not let a bot pretend to be a person, and does not decide a legal dispute or act as a crisis counsellor.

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

Small teams rarely fail at friendliness. They fail because messages lie in five places, because a complaint looks like an ordinary message, and because the same question is answered for the eightieth time. In Poland a complaint that is not answered within 14 days counts as accepted. A data request has one month and does not say that it is one. So the order is: one place, then recognise, then write well, then make the question disappear.

Founders should answer themselves for as long as they can. No report tells them as much as thirty messages a week.

## Before you start

1. Read `startup/brief.md`, `startup/decisions.md`, and under `startup/` the terms, refund policy, privacy policy, vendor register, brand voice and sales notes, if they exist. Do not ask for what is there.
2. Look at what you can reach: contact page, footer, legal notice, help pages, app settings, automatic receipts. Send a test message if the founder agrees. Search site and templates for the closed EU dispute platform.
3. **Is a message waiting?** Then use "Workflow: one message" first. A danger to a person, a possible data leak or a letter from a lawyer comes before everything else.
4. Ask at most five questions in one message: (1) where messages arrive today and who answers; (2) hours per week that are really there, and who stands in; (3) customers: consumers, sole traders, companies, which countries and languages; (4) roughly how many messages a week and what most of them are about; (5) whether users store or publish content, and whether a bot or AI helper is used or planned.
5. Ask for examples without names, addresses or account data. If the founder pastes personal data, do not repeat it in files, and say how to remove it next time.

## Workflow

1. **One channel, true hours.** Load `references/channel-and-hours.md` sections 1, 2 and 4. Decide the channel, hours, first-answer promise, stand-in and limits. Fill `assets/support-setup.md`. Say no to the live chat nobody can staff. Done when a customer could read hours and promise on the contact page and the team can keep them in a bad week.

2. **The tool.** Section 3 of the same reference. Below about twenty messages a week a shared mailbox with labels is usually enough. Otherwise compare three tools on the listed points with the vendor pages opened today, and give no prices from memory. No agreement on data processing means no customer data. Done when tool, reason and next review are in `startup/decisions.md`.

3. **Triage.** Load `references/triage.md` and fill `assets/triage-table.md` with sentences from the founder's own messages. Name who receives data leaks, security reports, legal letters and people in danger, with a stand-in. Done when a new person could sort ten real messages the same way as the founder. Try it.

4. **The legal frame.** Load `references/law-contact-and-complaints.md` for the company's country and each customer country. Check contact data on the site, phone rates, contact points of hosting services, complaint deadlines, dispute body. Recommend one house deadline of 14 days for all complaints. Remove links to the EU dispute platform. Open the source linked beside each national rule you use (more places in `references/official-sources.md`), read it as it applies today, and note page and day in `legal-check.md`. If a page does not open, write "unchecked". Done when each duty is met, or on the list with an owner.

5. **Data, bot, recordings.** Load `references/data-ai-and-recordings.md`. Settle retention of tickets, tools that see them, and who gets data requests. If a bot is used or wanted: fill `assets/chatbot-rules.md` and do not let it go live before the tests are done and a person can be reached from its first message. If calls are recorded or an AI note taker listens in: stop until the country's rule is clear. Done when each tool that sees a message has an agreement and a line in the privacy policy.

6. **Templates.** Load `references/replies-that-work.md` and adapt `assets/reply-templates.md` to product, voice and language. Test each on a real case with the names removed. Look up the crisis lines for the customers' countries and note the date. Done when the twelve cases have a text, an owner and a review date, and the ones with legal effect are marked for the lawyer.

7. **Ten articles.** Load `references/help-centre-and-loop.md` section 1 and fill `assets/help-centre-plan.md` from real questions. Write the first three in full, the rest as title and first sentence. Before each one ask whether a change on the screen makes it unnecessary. For an error message use the tool below. Done when three are ready to publish and seven have an owner.

8. **Loop and numbers.** Sections 2 to 4 of the same reference. Set the topic list, the weekly 20 minutes and the Friday check. If there is an export, run `scripts/support_stats.py` and read the result with the founder: overdue first, then the oldest open ones, then the top topic. Done when the first change to the product that came out of support has an owner and a date.

9. **Hand over.** In this order: what is overdue today and what to send; what is unlawful or missing; what the founder must build or decide; what comes later; what a lawyer has to see. Append decisions to `startup/decisions.md`.

## Workflow: one message

1. Read it for type and level with `references/triage.md` section 3. Say which clock runs and the last day.
2. Danger to a person, possible leak, legal letter: follow sections 4 and 5 there and stop drafting anything else.
3. Say what is known, assumed and unknown about the case. If a refund or a fault is involved, take the answer from `returns-and-refunds` before you write.
4. Draft the reply in the customer's language: what I understood, what is the case, what happens next and when. No more than needed.
5. If the answer is no: reason, evidence, dispute body for consumers, and the founder reads it before it goes.
6. Tell the founder in one line what would make this message unnecessary next time.

## Tools

Run from this skill's directory.

```bash
# Answer times, open tickets by age, topics, repeated contacts, legal deadlines
python3 scripts/support_stats.py tickets.csv --since 2027-01-01 --now 2027-02-01 --target-hours 24
python3 scripts/support_stats.py export.csv --created-col "Created at" --reply-col "First reply" --closed-col "Solved at" --topic-col Tag --country pl
python3 scripts/support_stats.py tickets.csv --json

# From the cookbook: a clear error message, and where to keep customer records
python3 scripts/cookbook_tool.py run interface-copy action="send the invoice" reason="The bank did not answer in time." data="The invoice is saved." next="Try again in a few minutes." button="Send again" help="help@example.com"
python3 scripts/cookbook_tool.py run first-crm answers=1,2,1
```

The CSV needs `created`, `first_reply`, `closed` and `topic`. With `type` and `country` it warns about deadlines: complaint, data_request, data_complaint and withdrawal have a clock, and the other types of `assets/support-setup.md` are known and have none. It adds a note when there are content notices or legal letters, whose deadlines it cannot know. Tickets are named by line number, customers are never printed, and topics that look like free text are hidden. It knows the complaint deadlines of Poland, Estonia and Spain and uses the founder's own rule elsewhere. A receipt does not count as an answer to a complaint. It does not move deadlines past weekends, on purpose. Dates and hours above are examples.

If Python is not available: sort the export by date, list everything open, and write the last day next to each complaint, data request and withdrawal by hand.

## Output

Under `startup/support/`:

| File | Content |
|---|---|
| `setup.md` | channel, hours, promise, limits, clocks, who gets what |
| `triage.md` | the table with sentences from real messages, without personal data |
| `replies.<lang>.md` | the templates, draft status line first |
| `help-centre.md` | ten questions with counts, three finished articles |
| `chatbot-rules.md` | only if there is a bot |
| `legal-check.md` | contact data, deadlines, dispute body by country, source and day opened |
| `numbers.md` | results of the script by period, one decision each |

For one message: the reply in the chat, and `startup/support/case-<number>.md` without personal data if it needs a record.

## Quality bar

- Is there one place for all messages, a stand-in, and hours the team can keep?
- Can a tired person find type, level and last day of a message in a minute?
- Does each complaint have its last day, and is an automatic receipt never counted as an answer?
- Are data requests recognised without the word GDPR, with one month from receipt?
- Does the site show the contact data the law asks for, with a phone line at no more than the basic rate for consumers?
- Does each legal deadline, contact duty and dispute body name the page and the day it was read, or say "unchecked"?
- Is every link to the EU dispute platform gone, and does a final no name the competent body?
- Does the bot say that it is one, offer a person from the first message, and promise nothing?
- Has every tool that sees a message a data processing agreement?
- Do replies about money, injury or data state facts and not guesses?
- Does the text for a person in danger come from a person, with the emergency number and a crisis line looked up for that country?
- Do the help articles come from real questions and agree with the terms?
- Are national rules that were not found marked as such and put on the lawyer's list?
- Is the draft status line on the templates, and is the lawyer mentioned in the reply?

## When to bring in a specialist

**Lawyer, before the templates for refusals, data requests and legal letters, the bot or any recording are used.** Bring the templates, the contact page and legal notice, the countries, the bot rules with test results, and what is recorded. Ask: which deadlines and dispute bodies apply to us, which contact data is missing, may we record, what do our bot's statements bind us to.

**Lawyer at once:** a letter from a lawyer, a consumer association, a court or an authority; injury or damage; a bot or colleague promised something large or to many people; a complaint deadline in Poland missed for a large amount.

**Data protection adviser:** health or children's data in tickets, analysis of tickets by AI, a request you want to refuse.

**A professional in crisis support:** before launch, if the product touches health, debt, relationships or young people.

Say this in the reply to the founder, together with what to bring.

Founders who answer their own support can compare hours, tools and hard cases in a [Founders Dojo](https://japonics.io/startups/founders-dojo) Circle.

## Related skills

- `returns-and-refunds`: withdrawal, faults, amounts, the complaint procedure
- `data-processing-agreement`: the procedure for data requests, agreements with tools and customers
- `incident-and-breach-response`: leaks, outages, security reports
- `onboarding-and-retention`: the first weeks, at-risk customers, the weekly round
- `brand-and-interface-copy`: voice, error messages, labels
- `honest-marketing`: fix the promise that creates the wrong expectation
- `terms-of-service` and `legal-docs-audit`: contact data, platform duties, contradictions with help articles
- `b2b-contracts`: response times you owe by contract
- `ai-act-check` and `ai-for-founders`: the notice for the bot, AI tools in daily work
- `accessibility-check`: form, widget and help pages for everybody
- `data-map-and-vendors` and `privacy-policy`: the help desk as a recipient, retention
- `company-operating-system`: where the setup lives
- `first-hire`: the first person for support
- `founder-wellbeing`: after a bad week in the inbox
- `ai-agent-liability`: who answers for what an AI agent does or says.

## Sources

Built on the Startup Cookbook articles [Your first CRM](https://japonics.io/startups/cookbook/first-crm) and [Interface copy](https://japonics.io/startups/cookbook/interface-copy).

The law comes from the source: Directives 2000/31/EC, 2002/58/EC, 2011/83/EU, 2013/11/EU, (EU) 2019/882 and (EU) 2025/2647, Regulations (EU) 2016/679, 2022/2065, 2024/1689 and 2024/3228, two judgments of the Court of Justice, national acts and official pages, a press release of the Higher Regional Court of Hamm and the guidance of the UK competition authority. The Canadian chatbot case was read in a secondary source. Every page, with the day it was opened, is in `references/sources.md`. No lawyer has reviewed this skill.
