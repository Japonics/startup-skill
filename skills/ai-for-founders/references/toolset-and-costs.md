# A starter toolset and what it costs

Load this at Step 4. It holds no prices: plans, limits and model names change several times a year. It says what to compare and where the price pages are. Read them with the founder on the day and write the date in the tool list.

## Contents

- One tool first
- Three starter sets
- What to read on a price page
- Does the subscription pay off
- Choosing an assistant in an hour
- A subscription versus the API
- Estimating an API bill
- Cost traps
- Quarterly clean-up

## One tool first

There are thousands of AI tools and one is enough at the start. The gap between the large assistants is smaller than the gap between someone who uses one every working day and someone who opens five once a month. Add a second tool only when the founder can name the task it will do and the task appears on the delegation map.

## Three starter sets

| Situation | Set | What decides the cost |
|---|---|---|
| Testing an idea alone, no customer data | One assistant (the free version is enough for a first week), a spreadsheet, a calendar | Nothing to one personal subscription |
| Building a prototype alone | An assistant that writes code, or an app builder, and a code repository the founder owns | One or two subscriptions |
| Two to five people, customer data involved | A business plan with a data processing agreement, one account per person on company email, a password manager | A fee per person a month |

The third row is where founders try to save, by sharing one personal account. That removes the agreement, the administrator and the audit trail in one go. See `references/data-rules.md`.

## What to read on a price page

Open the page, not a comparison article. If you cannot open it, give the founder the link and no number.

| Supplier | Price page |
|---|---|
| Claude, plans | https://claude.com/pricing |
| Claude, API | https://platform.claude.com/docs/en/about-claude/pricing |
| Any other assistant, office suite or app builder | the pricing page on the supplier's own domain, for the founder's country |

Compare these points and write them in the tool list:

- **Personal or business.** Which plans carry business terms and a data processing agreement. This decides more than the price when customer data is involved.
- **The unit.** Per person, per seat type, per credit, or per use on top of a seat. Some business plans mix two of these.
- **The smallest purchase.** Minimum number of seats, and whether the lower price shown is for a year paid in advance.
- **What counts as usage.** How the limit is measured, when it resets, and what happens at the limit: a stop, a slower model, or an extra charge.
- **What is already paid for.** The office suite the company has may include an assistant from a certain tier.
- **Currency and tax.** Whether the figure is before tax and in which currency the card is charged.

At checkout prices often appear in the local currency with VAT added. Write in the tool list which currency the company is billed in and whether the figure includes tax. A company that can reclaim VAT compares net prices; one below its country's VAT registration threshold pays the gross.

## Does the subscription pay off

Use the founder's real hours from last week, not a hope.

The numbers in the command are an invented example. Put in the price read today; the tool's own default price is historical and must not reach the founder as current.

```bash
python3 scripts/cookbook_tool.py run ai-starter-toolset people=3 plan=25 other=0 saved=3 checking=1 rate=40
```

Inputs: people with access; assistant price per person a month; other AI tools in total a month; hours saved per person a week; hours spent checking and fixing per person a week; the value of an hour. Outputs: monthly cost, net time gained, its value, the monthly result, and the net minutes a week per person needed to break even.

How to read it with the founder:

- The break-even is usually a few minutes a week. If the founder cannot reach it, the plan is not the problem; the tool is not being used.
- "Value of an hour" is what that hour would otherwise earn or cost. For a founder with no revenue, use what a freelancer for that task would charge, and say it is an assumption.
- Time saved that is spent correcting is not saved. Enter both.
- A positive result is not a reason to add tools. It is a reason to keep this one.

## Choosing an assistant in an hour

1. Pick three real tasks from last week: one easy, one in the customers' language, one with numbers.
2. Give them to two assistants in the free version, with the same prompt and no customer data.
3. Judge blind: someone removes the names and the founder picks the better result for each.
4. Count the corrections each result needs. The winner is the one that leaves less work.
5. Pay for a month. Yearly billing makes sense after a month of daily use.

The task in the customers' language matters most for a European founder. Assistants differ more in Polish, Estonian or Dutch than in English, and comparison articles are nearly always written about English.

Guides go stale: a comparison from six months ago describes other models and other prices. The hour above is worth more than any ranking.

## A subscription versus the API

Two separate bills:

- **Subscription:** a fixed monthly fee for a person using the app. Usage limits apply.
- **API:** the founder's product sends requests to the model and pays per token, a token being a piece of a word. Whether there is a free allowance, a minimum purchase or a credit included in a subscription is on the supplier's API price page.

A founder who only uses the app does not need the API. A product that answers customers does, and that bill belongs in the cost of serving a customer: see `runway-and-unit-economics`.

## Estimating an API bill

Take three things from the supplier's API price page: the price per million input tokens, the price per million output tokens, and any discount for work that can wait (batch processing) or for repeated context (caching). Suppliers sell small, middle and large models at very different prices, so do the sum for two of them. Newer models may also count the same text as more tokens than older ones: an estimate made for one model does not carry over to another.

Formula:

```text
monthly cost = requests a month × (input tokens × input price + output tokens × output price) ÷ 1,000,000
```

Worked example with invented prices, not those of any supplier: 1,000 answers a month, each with 2,000 tokens in and 500 out.

- Model A at 1 in and 4 out per million: 1,000 × (2,000 × 1 + 500 × 4) ÷ 1,000,000 = 4 a month
- Model B at 5 in and 20 out per million: 1,000 × (2,000 × 5 + 500 × 20) ÷ 1,000,000 = 20 a month

Test the cheaper model on ten real tasks first. If it passes, the dearer one has to earn the difference.

Do the sum in a spreadsheet, not in the chat. Then adjust for what the simple case leaves out:

- **Agents multiply.** An agent that takes ten steps sends the growing conversation ten times. Measure the cost of a finished task, not of one reply.
- **Context grows.** Each turn of a conversation resends what came before.
- **Tools cost extra.** Web search through the API is billed per search on top of tokens.
- **Language matters.** Text in languages other than English tends to use more tokens per word. Measure with the founder's own text.

Set a spending limit in the supplier's console before switching anything on, and an alert at half of it.

## Cost traps

- **A promotion as the basis of a process.** Work it out at the full price.
- **Paying yearly in the first week.** Month first.
- **Two assistants "to compare".** After the hour's test, cancel one.
- **Seats for people who do not use them.** Look at usage in the admin console after a month.
- **A personal plan expensed to the company.** It is still a personal account with personal terms.
- **Tools that bill in credits.** App builders and agent features spend credits per action. Read how fast they run out before relying on a plan's headline price.
- **Currency.** A dollar price moves in euro or zloty terms from month to month. Budget with a margin.
- **Depending on one supplier.** Prices, limits and models change at the supplier's decision. Keep the company's prompts, skills and test cases in files the company owns, so that moving is a week's work and not a rebuild. See `launch-readiness`.

## Quarterly clean-up

Once a quarter, starting from the card statement:

1. List every AI charge.
2. For each, name the task on the delegation map it serves and the person who used it last month.
3. Cancel what has neither.
4. Reopen the price and privacy pages of what remains and update the dates in the tool list.
5. Remove access for people who have left.
