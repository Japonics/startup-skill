# Revenue models in the file

How to describe a business with the lines the model has. Combine them. A line you do not use stays at zero.

## Contents

- Subscriptions
- Usage and AI
- Services and set-up
- One-off sales and hardware
- Marketplaces and payments
- Sales to large companies and public bodies
- Before first revenue

## Subscriptions

Two groups with different cash:

- **Monthly plans.** Invoiced every month, for the average of the customers at the start and at the end of it. Churn applies every month.
- **Yearly plans paid in advance** (`annual_share`). Twelve months arrive at once, and revenue is earned month by month. What is not yet earned is a debt to the customer, shown as deferred revenue. Nobody leaves in the middle, and at the end `annual_renewal` decides who stays.

Yearly prepayment is the cheapest funding a small company can get. It also hides trouble: churn appears a year later, all at once. Never use prepaid cash to call the company profitable.

For contracts paid quarterly, treat them as monthly and set the payment delay to what really happens. For several plans use the average price and say how the mix may shift, or build one file per plan if they behave differently.

## Usage and AI

`uses` is what an average customer does in a month: documents, minutes, requests. Three numbers hang on it:

- `cost_per_use`: what the AI provider and hosting charge for one, from the logs and the price page;
- `billed_share` and `use_price`: the part you charge on top.

If use is included in the price, cost grows with use and revenue does not. Look at gross margin in the low scenario: a heavier user is the usual reason it falls. Do not assume that providers lower their prices: if they do, it is a present.

## Services and set-up

In `other_revenue`, one line for each kind: set-up, training, custom work. It pays the bills and it is not recurring. Investors value it lower, banks do not mind. Two honest entries go with it: `cost_share` for freelancers who do the work, or people in the team `service`. Services without either say that a founder does them for free at night.

## One-off sales and hardware

Also `other_revenue`, with `cost_share` for goods, packaging, delivery and returns. The model has no stock: goods are assumed to be bought when they are sold. If you must pay a factory months ahead, add that as a cost line in the month you pay and say so in the notes: stock is often what breaks a young hardware company. Such a model outgrows this file quickly; ask the accountant for one with stock.

## Marketplaces and payments

Only your commission is revenue. The money of buyers passes through and belongs to sellers. Enter the commission as a subscription or service line. Holding other people's money can need a licence: see `regulated-product-check` and `payments-europe`.

## Sales to large companies and public bodies

A few large contracts do not follow a growth rate. Enter each expected contract as its own line in `other_revenue` with a start month, and mark signed ones known. In the low scenario one of them does not come: because plan lines are the same in all three scenarios, test it by removing the line and running the report again.

Allow for the time between a yes and the first payment: security questions, contract, order number, invoice, payment term. Months, not weeks.

## Before first revenue

Set `launch_month` honestly and add three months in the low scenario. Leave subscriptions small. The file then says how long the money lasts and how many experiments fit in it. An investor at this stage reads the hiring plan and the spending, not year 3.
