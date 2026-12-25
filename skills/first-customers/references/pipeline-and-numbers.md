# The pipeline, the numbers and the two-week plan

Load this for steps 8, 9 and 10.

## Contents

1. What the first CRM is for
2. Columns
3. Stages
4. Spreadsheet or software
5. Personal data in the sheet
6. Working backwards from a target
7. What rates to expect
8. The two-week plan
9. The weekly review
10. Reading the pipeline
11. Contact that lasts

## 1. What the first CRM is for

A place to record who the founder is talking to and what should happen next. It has to answer three questions: who to contact today, how many conversations sit at each stage, and why deals are lost. If it does, it is good enough. A single tab in a spreadsheet does.

## 2. Columns

The cookbook's eight columns, split so a script can read them (`assets/pipeline.csv`):

| Column | What goes in | Why |
|---|---|---|
| `person` | name and role | who |
| `company` | company and town | which |
| `country` | pl, de, fr, nl, ee, uk or other | decides the contact rules |
| `contact` | the address or number they gave, and the channel | how |
| `how_we_met` | who introduced them, which event, the form, their message | the source: GDPR Art. 14 asks for it |
| `problem_in_their_words` | one sentence, quoted | the raw material for positioning |
| `stage` | one of the stages below | where it stands |
| `next_step` | the one next action | the column that matters most |
| `next_step_date` | YYYY-MM-DD | without a date it is not a step |
| `contact_basis` | consent, their request, introduction, existing customer, or the country rule relied on | why contact is lawful |
| `consent_record` | channel, date, wording or how given | the burden of proof is the sender's |
| `objected_on` | date they asked not to be contacted | never contact again by that channel |
| `not_now_reason` | one sentence | the most useful column after three months |
| `last_touch` | date of the last contact | to see what has gone cold |

Optional: `reached_stage` for rows in "not now", to record how far they got. The script uses it for conversion rates.

## 3. Stages

A stage describes what the customer did, not what the founder did. "Offer sent" is about the founder. "Customer gave a decision date" is about them.

| Stage | What must have happened |
|---|---|
| `list` | on the list, not yet contacted |
| `contacted` | a lawful first contact was made; no conversation yet |
| `conversation` | they described the problem and how they cope today |
| `need` | they said what it costs them and who decides |
| `offer` | they asked for the price and know it |
| `decision` | they gave a date for their answer |
| `customer` | they paid the first invoice |
| `not_now` | they gave a reason, noted in one sentence; or objected; or never replied |

The first two are this skill's additions to the cookbook's six, so that outreach can be counted. "Not now" is a proper stage. Its reasons will tell more after three months than the list of wins.

## 4. Spreadsheet or software

Run `python3 scripts/cookbook_tool.py run first-crm answers=...`. Its logic:

- fewer than five conversations so far: notes are enough. After each conversation note who, what problem, what next;
- one person selling and up to about thirty open conversations: a spreadsheet;
- one person and more open conversations, or two people with simple needs: a free CRM;
- several people who need automated tasks, reports or more than two accounts: a paid CRM, after trying two on ten real conversations and checking that all data can be exported.

The thirty-conversation mark is the cookbook's rough guide. Signs the sheet is no longer enough: two people contacted the same customer in one week; call notes live in three places; someone was remembered a month too late.

Gustaf Alströmer recommends a simple sales CRM from the start because it tracks conversion between steps automatically. A spreadsheet with the script in this skill does the same for the first weeks. The tools he and other Y Combinator partners name for finding contacts and sequencing messages are built for US-style cold outreach: read `outreach-law.md` before using any of them for European recipients.

Costs: compare three things on the vendor's own price page and note the day you read them: the limits of the free plan (users and contacts), the price per user after any introductory offer ends, and tax. Multiply by the whole team and twelve months. The cookbook's example is [HubSpot](https://www.hubspot.com/pricing/crm); it is an example, not a recommendation.

Before choosing software: where is the data stored, is there a data processing agreement, can everything be exported, and is the account opened with a company address so it stays with the company.

## 5. Personal data in the sheet

The pipeline is a set of personal data and the founder is its controller.

- Record where each contact came from.
- Give access only to people who need it.
- Write notes you could show the person: anyone on the list can ask for a copy of their data.
- Delete what is out of date. Importing five hundred old business cards hides ten live conversations and creates five hundred records to justify.
- Keep objections. A person who objected stays as a minimal entry so they are never contacted again.
- Do not paste the sheet into chat tools, prompts or shared documents. When asking an agent for help, share stage counts and anonymised reasons, or let the script read the file locally.
- Mention the pipeline in the company's privacy notice and records (`privacy-policy`).

## 6. Working backwards from a target

Alströmer calls this the thing most founders get wrong: they do not work backwards from the number of customers they want, so they do too little outreach and then conclude that selling does not work. Each step loses people. His illustration for US cold email: 500 messages, half opened, 5% replying, half of those agreeing to a demo, two customers from ten demos. Aaron Epstein's illustration is 800 emails for one customer. With 100 messages and the same rates, the expected number of customers rounds to zero, and the founder has learned nothing about whether selling works.

The arithmetic transfers to Europe. The channel does not. Here the top of the funnel is people reached by lawful routes, where reply rates are much higher and the pool is much smaller.

```bash
python3 scripts/pipeline_check.py funnel --customers 3 --days 10
python3 scripts/pipeline_check.py funnel --customers 3 --from-pipeline startup/sales/pipeline.csv
```

Steps the script uses: people contacted, positive replies, conversations, offers, customers. It prints how many are needed at each step and per working day.

Then the check that matters: **does the number of people needed exceed the number reachable by lawful routes?** If so, lower the target or lengthen the time. Never close the gap with unlawful contact.

## 7. What rates to expect

There are no reliable public benchmarks for warm, founder-led outreach in European markets, and this skill does not invent any. The script's defaults (25% positive replies, 70% of replies becoming conversations, half of conversations reaching an offer, 30% of offers won) are placeholders so that the arithmetic runs. Mark them assumed in the plan.

Rules for honest numbers:

- Use the founder's own rates as soon as there are about ten contacts in a step, and say that below about twenty per step a rate is a rough guide.
- Expect warm routes to convert far better at the top than cold ones. Epstein says a warm introduction converts two to three times better than a cold message; the 2026 Y Combinator talk reports one founder with about half of connection requests accepted and a fifth of those becoming calls. Individual accounts, US context.
- State results as counts: "9 conversations from 22 contacts", not "41%".
- Track each step so the weakest one is visible. Alströmer's point: without the numbers nobody can tell whether the founder is poor at getting replies or poor at closing.

## 8. The two-week plan

Fill in `assets/outreach-plan.md`. A plan that fits one founder with about ten hours a week:

| Day | Action |
|---|---|
| 1 | Finish the list definition and the thirty names. Send five personal messages to people you know. Send three requests for introductions |
| 2 | Five more personal messages. Book the event or the visits. Publish the page with the form |
| 3 to 5 | First conversations. Two requests for introductions after each good one. Sheet updated the same day |
| 5 | Friday count: contacts, replies, conversations, offers, customers |
| 6 | Monday review (section 9). Follow up everything due |
| 6 to 9 | Conversations, offers, the event. Individual emails where cleared |
| 10 | Friday count. Run the funnel from the pipeline. Decide what changes |

Adjust to the founder's hours. Rules:

- A fixed block for outreach every working day, before building.
- A number for each day: contacts made and conversations held.
- Every conversation ends with a next step and a request for one introduction.
- Nothing is sent to a country or channel outside the legality note.

Targets: say what is realistic, and that there is no benchmark to lean on. For a product one owner can decide on, a first paying customer or two inside two weeks is a fair thing to aim at; treat it as an aim, not a forecast. For a product bought by committees, the two-week target is conversations and second meetings, not customers.

## 9. The weekly review

Twenty minutes on Monday, from the cookbook:

1. **Sort by the date of the next step.** Deal with everything overdue at once.
2. **Find the empty dates.** A conversation without a next step is not open. Add one or close it.
3. **Count the stages.** Note how many sit at each. After a month it shows where they stall.
4. **Read the reasons for no.** The same reason three times in a row is a task for the product, the price or the list.

`python3 scripts/pipeline_check.py check startup/sales/pipeline.csv` does steps 1 to 3 and flags contacts without a recorded basis and objections not honoured. Copy the stage counts and the number of conversations into the weekly metrics row (`metrics-and-pmf`).

## 10. Reading the pipeline

| Pattern | Likely meaning | Try |
|---|---|---|
| Many at `contacted`, few conversations | wrong people, or a message that does not say why them | tighten the list definition; rewrite the first line |
| Many conversations, few at `need` | the problem is not painful, or the founder pitches too early | more questions about cost; a different segment |
| Many at `offer`, few at `decision` | the conversation ends without a date | end every price conversation with "by when can we settle this?" |
| Many at `decision`, few customers | someone else decides, or the buying steps were not known | ask how they buy; meet the decider |
| "Not now" for the same reason three times | a finding about product, price or segment | change that one thing |
| Customers all from one source | the first channel | do more of it; tell `marketing-channel` |
| Nothing moves | too few contacts | Alströmer's diagnosis: check the volume before the method |

The cookbook's example: a one-person company with 22 conversations, twelve at "offer" and one at "decision". Software will not fix that. A closing question will.

## 11. Contact that lasts

The cookbook cites Simon Squibb's account of keeping a list of fifty companies, sending them something useful regularly, and winning some only after nine years. One person's story. The usable part: a short list, content chosen for the people on it, and consent.

At the end of a conversation with someone who is not buying now, ask: "May I write to you once a quarter with something useful?" Note the answer, channel and date. With that consent the founder does not need to check each country's rule for those people. Without it, they stay in "not now" and are not written to.
