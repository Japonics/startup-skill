# What to delegate and what to keep

Load this at Step 2.

## Contents

- Three questions, four results
- What the research says, with its limits
- The keep list, and why each item is on it
- By area of work
- How to hand a task over
- Counting the saving honestly
- Views from Y Combinator, and what changes in Europe
- Worked example (made up)

## Three questions, four results

A list of "tasks for AI" does not travel between companies, because the same task is cheap to get wrong in one and expensive in another. The cookbook tool asks three questions about one specific task:

1. What happens if the result is wrong? I fix it and nobody notices; a customer sees it; money, health, the law or someone's job is affected.
2. Can you check the result faster than doing the task yourself?
3. How often do you do it?

| Result | Meaning | What to write on the map |
|---|---|---|
| Hand it over and write down the method | Repeats weekly, checkable, a mistake is recoverable | Candidate for a skill. Name the checker |
| Ask for a draft, finish it yourself | Occasional and checkable | A saved prompt is enough |
| First learn to judge the result | The founder cannot tell good from bad | Do it by hand a few times, or ask someone who can judge. Do not delegate yet |
| A person decides | A mistake touches money, health, the law or a job | AI may prepare material. The decision and the signature are a person's |

Run the tool once per task with the founder's answers:

```bash
python3 scripts/cookbook_tool.py run what-to-delegate-to-ai answers=1,1,1
```

The third result is the one founders resist and the one the evidence supports most strongly: AI advice helped those who could already judge it and hurt those who could not.

## What the research says, with its limits

These studies are cited in the cookbook article and its research notes. Give each with its limit. None of them studied European startups.

| Finding | Source | Limit to state |
|---|---|---|
| Customer support agents with an AI assistant resolved about 15% more issues an hour; the least experienced gained most, and quality slipped slightly among the best | Brynjolfsson, Li, Raymond, "Generative AI at Work", 5,172 agents | One large company with an established support operation |
| AI business advice had about zero average effect on 640 entrepreneurs in Kenya; stronger ones gained about 15%, weaker ones lost about 8% | Otis and co-authors, 2024 working paper | A 2023 model; one country; the final published version was not checked |
| Replacing survey respondents with AI answers was off by about 12 percentage points on average | Pew Research Center, 2026 | US public opinion questions |
| Stories written with AI ideas were rated higher and were more alike | Doshi and Hauser | Short fiction, not business ideas |
| Legal research tools sold to lawyers gave wrong or invented answers in 17% to 33% of queries | Magesh and co-authors, 2024 | US tools, older versions |

Read together: AI helps with a task someone has described well and can judge. As an adviser on hard decisions it serves worst the people who most need advice. As a stand-in for customers it produces polite, agreeable buyers who do not exist.

Figures to refuse when the founder quotes them: "95% of AI projects fail" (a report based on a small, non-random sample that defines failure as no measurable return) and any productivity multiple from a talk or a vendor.

## The keep list, and why each item is on it

Put this on the map as written, then add the company's own.

| Stays with a person | Why |
|---|---|
| Conversations with customers, and hearing what they leave out | The point is what the founder learns. A summary loses the hesitation and the thing not said |
| The judgment that a customer "definitely wants this" | An invented customer agrees; a real one postpones the meeting |
| Prices and discounts | A price is a decision about the business, and a quoted price binds |
| Hiring, firing, choosing a co-founder | Decisions about people's work; AI used here is also in the AI Act's high-risk area. See `ai-act-check` |
| Final wording of contracts, terms, statements to authorities | The person who signs answers for it. Two cases in the checking reference show what happens otherwise |
| Promises to customers: dates, refunds, guarantees | A promise made by a bot is still the company's promise |
| A reply to someone angry or let down | It needs a decision and a person's name |
| Anything with legal effect: accepting an offer, giving notice, filing | Draft with AI if useful; read every word; a person sends |
| Decisions about one's own health | See `founder-wellbeing` |

AI is useful next to every one of these: an interview script, three versions of a price page, questions for the lawyer, arguments against the founder's plan. The line is between preparing and deciding.

## By area of work

| Area | Good use | Poor use | Note |
|---|---|---|---|
| Ideas | Variants, counter-arguments, a list of assumptions | Choosing the idea | Ideas from the same model resemble each other |
| Customer research | Interview script, transcription with consent, grouping quotes | Synthetic respondents as evidence | See `customer-interviews` |
| Writing | First drafts, headline options, translation for review | Publishing unread | A native speaker reads anything in a language the founder does not write |
| Support | Draft replies from past answers and product notes | Complaints, refunds, discounts | Customers must be able to tell they are dealing with AI: `ai-act-check` |
| Sales and marketing | Call preparation, variants of copy | Automated cold outreach | Unsolicited marketing by email is restricted across Europe and the rules differ by country: `first-customers` |
| Numbers | Writing the formula, explaining a result | Doing the arithmetic in prose | The spreadsheet computes; one formula is easier to check than twenty totals |
| Finance and tax | Categorising for review, scenarios, questions for the accountant | Filing, or bookkeeping without review | Errors compound month to month |
| Law | A list of questions, a summary to orient, a first outline | The final text, or citing a provision unread | Open the act itself; check its date |
| Code | Prototypes, tests, known patterns | Logins, payments, personal data without review | A working demo says nothing about security: `launch-readiness` |
| People | Structuring notes the founder wrote | Screening candidates, rating staff | High-risk area. Lawyer first |

## How to hand a task over

The brief that works is the one a capable newcomer could follow. Use the cookbook's six lines:

```text
Goal: why I am doing this and who will read it.
Data: the text or figures to use. Do not use other sources without marking them.
Result: length, format, language, an example of a good answer.
Limits: what must not be changed, promised or guessed.
If something is missing: list your questions instead of inventing an answer.
Done when: the condition that tells me the result is good.
```

Three additions from practice:

- Give the model a way to check its own result: a list to compare against, a file of prices, a word limit.
- Leave numbers to a spreadsheet or a script. Ask the model for the formula.
- A task that failed is worth one more try when a new model arrives. Write the date next to "failed" on the map.

When the same brief has been used three weeks running, it is ready to become a skill. Use `skill-authoring`.

## Counting the saving honestly

- **Net of checking.** A text produced in a minute and corrected for an hour saved nothing. The calculator asks for both.
- **Net of learning.** The first weeks bring more correcting than saving. Plan for it and judge after a month.
- **A skill you stop practising fades.** If AI writes every proposal, the founder stops knowing why customers buy. Paul Graham argued in a 2024 essay that writing is thinking and that people who stop writing lose some of the thinking with it. It is one essayist's view, and worth a rule: the founder writes the first version of anything that sets direction.
- **Autonomy follows the cost of a mistake.** An assistant that drafts is checked once. An agent that takes ten steps can go wrong at any of them, and each step is billed.

## Views from Y Combinator, and what changes in Europe

These are talks from Startup School 2026, summarised in the cookbook's research notes and, for Garry Tan and Chelsea Finn, read in the published transcripts. Each speaker builds, sells or invests in AI. They are opinions from people for whom it worked.

| Speaker | View | Use it as |
|---|---|---|
| Garry Tan | If a capable newcomer could do the task from your instructions, AI can; start with the weekly task you dislike; keep judgment in the model and exact work in code | A test for the brief |
| Chelsea Finn | AI that advises a person can err more often than expected; one success proves little; measure success together with speed | A reason to check and to count |
| Boris Cherny | Describe the task, the limits and the finish condition, and give the agent a way to verify its result | The shape of a brief |
| Jeff Dean | A good specification matters more than before, because an agent fills gaps with guesses | The "if something is missing" line |

What changes here:

- **Personal data.** US advice to connect the whole mailbox to an agent ignores that a mailbox holds other people's data. Under the GDPR the company needs a lawful basis, a contract with the supplier and transparency towards those people before it does that. See `references/data-rules.md`.
- **Language and local detail.** Models are weakest on the things a European founder most needs right: this country's forms, offices, deadlines and wording. Check those at the source every time.
- **Outreach.** Advice to let agents send cold messages at volume runs into national rules on unsolicited electronic marketing.
- **Staff.** AI in hiring and in monitoring or rating employees is regulated under the AI Act, and in several countries employee representatives have a say in new workplace tools. Lawyer first.
- **Speed and reliability.** Tan urges building at once; another speaker at the same event, from a company running driverless cars, counts failures before releasing anything. The cost of a mistake decides which applies to a given task.

## Worked example (made up)

A three-person company in Rotterdam sells scheduling software to dental practices. The founder lists seven weekly tasks. The names and figures are invented.

| Task | A mistake | Checkable | How often | Result | Checker, minutes |
|---|---|---|---|---|---|
| Replies to "how do I..." questions | A customer sees it | yes | daily | Hand over, write the method | Founder, 2 each |
| Summary of sales calls | I fix it | yes | weekly | Hand over, write the method | Founder, 5 |
| Monthly newsletter | A customer sees it | yes | monthly | Draft, finish yourself | Co-founder, 20 |
| Request for a discount | Money | n/a | weekly | A person decides | n/a |
| Complaint about a missed appointment | Money, and an upset practice | n/a | monthly | A person decides | n/a |
| VAT question about a Belgian customer | The law | no | rare | A person decides; AI drafts questions for the accountant | n/a |
| Forecast in the spreadsheet | Money | not yet | monthly | Learn to judge first | n/a |

This week's task: the "how do I" replies, from thirty past answers with names removed, on the company's business plan, with the founder reading each draft before it goes.
