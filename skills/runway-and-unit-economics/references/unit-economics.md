# Unit economics

Benchmarks quoted here are rules of thumb from named sources, not standards.

## Contents

- One question about one customer
- The measures and their formulas
- Where numbers come from when there are none
- Honest churn
- By business model
- Products that call an AI model
- Reading the result
- What to fix first
- Burn multiple
- Worked example (made up)
- Traps

## One question about one customer

What does it cost to win one customer, what do they pay, and what does it cost to serve them? If one customer loses money, a thousand customers lose a thousand times as much. Paul Buchheit's point, reported in Graham's "Default Alive or Default Dead?", is the same warning: scaling a business with weak unit economics too early kills it.

## The measures and their formulas

All amounts without VAT. These are the formulas of the cookbook tool `unit-economics`.

| Measure | Formula | Note |
|---|---|---|
| Margin per customer a month (contribution margin) | price minus serving cost minus payment fee | serving cost: hosting share, AI API, text messages, support time. Must be positive |
| Gross margin | margin divided by price | |
| CAC, cost of winning a customer | (sales and marketing spend plus the founder's selling hours times an hourly rate) divided by new paying customers | rises once the founder runs out of people they know |
| Payback time | CAC divided by monthly margin | the shorter it is, the less cash growth needs |
| Customer lifetime | 1 divided by monthly churn, capped at 36 months | the cap exists because a young company has no evidence of longer relationships |
| LTV, lifetime value | monthly margin times lifetime | an approximation in the first year |
| Break-even customers | (fixed costs plus sales spend) divided by monthly margin, rounded up | compare with how many the company wins a month |

Payback uses margin, not revenue. Using revenue makes every channel look twice as good.

## Where numbers come from when there are none

1. **Serving cost.** Take one real customer. For a week, log support time and read the bill for the API, messages and storage they caused.
2. **CAC.** Add spending and hours for the last three months. Divide by the people who paid, not by sign-ups.
3. **Churn.** Count customers at the start of the month and how many of those are still paying at the end. New customers are left out.
4. **Repeat monthly.** Three rough measurements say more than one precise one.

Each of these is an experiment the founder can run this month. On the sheet an unmeasured input is U with the experiment next to it.

## Honest churn

- Count customers who stopped using the product as leaving, even if a yearly plan is still paid: they will not renew.
- With twenty customers one departure moves churn by five points. Below about fifty customers or three months of data, state churn as a range and LTV as assumed.
- A "not sure" default of 5% to 10% a month is a placeholder to be replaced, never a result.
- Discounted first months and trials: measure churn from the first full-price payment.
- Yearly prepayment shortens payback and hides churn for a year. Track usage in the meantime.

## By business model

Anu Hariharan of Y Combinator told Startup School (2019) to pick metrics by how the company charges, not by its industry. In our words:

| Model | Watch | Common self-deception |
|---|---|---|
| Sold to large companies by contract | bookings, customers, revenue recognised on delivery | counting letters of intent or verbal agreements as bookings |
| Software subscription for businesses | monthly recurring revenue, revenue churn per period, paid CAC | calling one-off or consulting income recurring |
| Consumer subscription | growth month on month, churn in customer numbers, paid CAC | blending paid and organic customers, which hides a high paid CAC |
| Payments or transactions | volume, and the company's own cut as revenue | reporting volume as revenue |
| Marketplace | value of goods sold, the platform's share, retention on both sides | reporting the value of goods sold as revenue |
| Online shop or hardware | revenue, growth, gross margin, paid CAC | leaving shipping and payment fees out of margin |
| Advertising | daily and monthly active users | never defining "active" |

Across all of them she warns against averaging monthly growth rates in place of compounded growth, and against charts that are cumulative or have no scale. In Europe add one to each row: revenue must be net of VAT.

## Products that call an AI model

A fixed price with unlimited use lets a few customers consume the margin of everyone else.

- Work out serving cost for an average active customer, then for the heaviest one, from real usage logs.
- If the heaviest customer's cost exceeds their price, put a limit in the plan or charge for extra use.
- Do not assume scale will lower the API bill: usage usually grows faster than the price falls.
- Method for costing a request and current prices: `technology-costs.md`.

## Reading the result

| Signal | What it means | Next |
|---|---|---|
| Margin at or below zero | every sale loses money | stop spending on acquisition; `pricing` or cut serving cost |
| Payback longer than lifetime | customers leave before paying back | keep the ones the company has before buying more |
| Payback over 12 months | each customer ties up cash for a year | check runway; ask for yearly payment |
| Break-even needs many times the customers won per month | the problem is bigger than margin | price, segment or fixed costs |
| One customer pays off | proceed | check whether enough of them can be won |

"LTV should be three times CAC" is a rule of thumb. With few customers the ratio swings by half on one departure. Lead with payback.

## What to fix first

| Usually works quickly | Usually disappoints |
|---|---|
| a higher price for new customers | more ads while margin is negative |
| yearly payment up front | a discount that attracts people for one month |
| dropping the most expensive sales channel | cutting support in the first year |
| talking to customers who left | hoping scale will lower the API bill |

## Burn multiple

For subscription companies with investors: net burn divided by net new annual recurring revenue over the same period. ChartMogul gives the usual reading: under 1 exceptional, 1 to 1.5 great, 1.5 to 2 good, 2 to 3 suspect, above 3 a warning sign. It also says early companies naturally run higher because fixed costs are large against a small revenue base, and that the figure should be measured over a year or several quarters and compared with companies at the same stage. Use it when an investor asks; it is not a target for a company with twenty customers.

## Worked example (made up)

An app for physiotherapy practices in Lyon costs €39 a month. Serving a customer costs €6 and the payment fee is 3%: margin €31.83, or 82%.

The founder spends €800 on ads and 20 hours selling, valued at €30 an hour, and wins 8 customers. CAC is €175 and payback is 5.5 months. Without her time CAC would look like €100.

At 5% monthly churn lifetime is 20 months and LTV €637. With fixed costs of €2,500, 104 customers cover costs and sales. At 8 new customers a month and 5% churn that is more than a year away: the margin is fine and the pace is the problem.

Reproduce it: `python3 scripts/cookbook_tool.py run unit-economics price=39 cost=6 fee=3 spend=800 hours=20 rate=30 fresh=8 churn=5 fixed=2500`.

## Traps

- **Revenue with VAT in it.**
- **One average for two groups.**
- **Referrals hiding CAC.**
- **Sign-ups counted as customers.**
- **A profitable customer in an unprofitable company.** Look at break-even customers.
- **Things that do not scale, priced at zero.** Nathoo notes that doing things by hand makes acquisition look cheaper than it will be, and that paid acquisition gets dearer once early adopters are used up.
