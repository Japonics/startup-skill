# Choosing assumptions

A model is a list of assumptions with arithmetic attached. The arithmetic is the easy part. Every number below is a rule of thumb or an example, never a benchmark for the founder's company.

## Contents

- Three marks and a source
- Start from what happened
- The assumptions that carry the model
- Three scenarios that differ
- Sensitivity
- How much to raise
- What an investor does with the file

## Three marks and a source

| Mark | Means | Good source |
|---|---|---|
| known | read from a document today | bank statement, invoice, contract, payslip, provider's price page with the day, the authority's page with the day |
| assumed | reasoned from something | own history over fewer months than needed, a job advert, one quote, a comparable customer |
| unknown | a placeholder so that the model runs | say which experiment gives the number and when |

A source is a thing somebody else can open. "Market research" and "industry average" are not sources. If the only support is a founder's feeling, write "founder's estimate": an investor respects that more than a borrowed statistic.

## Start from what happened

1. Take six months of revenue, new customers, customers who left and costs from the bank and the billing system. The runway sheet of `runway-and-unit-economics` has most of them.
2. Work out compounded growth, not an average of monthly percentages. The script does it from `history.revenue`.
3. Let month 1 of the model look like last month. A model whose first month is 40% better than reality is not believed after that line.
4. Every change from the trend needs a cause with a date and a cost: a hire who starts in month 9, a price raised in month 13. If the plan grows faster than the past and no cost explains why, it is a wish.

Before first revenue there is no trend. Then build from the bottom: conversations a week, share who buy, days until they pay. Mark all of it assumed, and let the model answer a smaller question: how many attempts does this money buy?

## The assumptions that carry the model

- **New customers a month.** Count from the people who do the work: sellers x conversations x share that buys. `new_max` is the ceiling that work sets. Do not start from "1% of the market".
- **Growth of new customers.** A steady percentage for three years is a curve, not a plan. The ceiling makes it flatten. Look at month 36 and ask: who are these customers, and who set them up?
- **Churn.** Counted over all customers and at least three months. Under about 50 customers it swings by itself: use a range, the worse end in the low scenario.
- **Price.** The average that customers really pay, after discounts and net of VAT, not the price list.
- **Time until paid.** Take it from the list of open invoices. Companies pay late and public bodies later. `late_months` moves cash more than most founders expect.
- **Hiring dates.** In much of Europe a good candidate gives one to three months' notice. A hire planned for the month the round closes starts a quarter later.
- **Cost of one use.** When the product calls an AI model, read tokens or seconds from the logs and multiply by the provider's price on the day. Test the heaviest customers, not the average one.
- **What everybody forgets.** Founders' pay at a level they can live on, pay rises, cost of hiring, accountant, audit or certification a customer asks for, insurance, travel, and the legal cost of the round.

## Three scenarios that differ

| Scenario | Question it answers | What changes |
|---|---|---|
| base | what do we expect if the plan works | nothing: it is the plan, not the dream |
| low | do we survive an ordinary bad year | fewer customers, more churn, lower price, later hires, later round, later grant, higher costs |
| no raise | what if nobody invests | no unsigned round or loan, no hires that need it, slower growth because nobody was hired to make it |

A low scenario that is the base minus 10% tests nothing. Move several things at once, because they move together: when selling is slow, churn is usually higher and the round is later too.

In no raise the spending marked `needs_round` disappears by itself. Lower the growth by hand: the growth was the reason for the hires. If the company runs out of money here, name the month and the cuts that would prevent it. That is plan B with a date, and it is also the founder's strength in a negotiation.

There is no "high" scenario. Investors build it themselves and nobody decides anything on it.

## Sensitivity

The report makes each assumption worse by a fifth, or three months later, and sorts by the effect on cash. Read the first five lines with the founder:

- Is it known? If an assumption near the top is unknown, measuring it is this month's work.
- Does the founder control it? Pay and hiring dates yes, a customer's budget year no.
- Is a fifth realistic? Prices rarely fall by a fifth. New customers often do. Rerun with a real range.

## How much to raise

1. Run the base plan with all its spending and none of the unsigned money. The report prints the deepest point.
2. Add the reserve: money for the months a next round takes, or for closing in an orderly way.
3. Check it against the low scenario. If the low scenario ends in month 14 and a round takes six months, the founder starts raising again in month 8.

Paul Graham offers a rule of thumb from the other end: number of people to hire x cost of one person x 18 months ("How to Raise Money"). His cost per person is a US figure: use the founder's own. The two answers should be close. If they are far apart, one of them hides something.

Offer several sizes. A smaller round with a version of the plan that works is worth more than one number.

## What an investor does with the file

They ask what happens with lower growth, higher churn or later hires, and look at the month cash ends. So: inputs in one table with their sources, the low scenario next to the base, the sensitivity table, a balance check that shows zero. Run their question in the script and send the new report. If they want a spreadsheet to change themselves, make one on request. They also compare the first months with your updates half a year later. Keep the file you sent, with its date.
