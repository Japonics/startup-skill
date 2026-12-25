Status: draft. Not reviewed by an accountant or a lawyer. Do not sign, file or launch before review.

# Payment setup: <company or product>

Date: <YYYY-MM-DD> · Fees read on: <date> · Read the fees again: <before signing, and on <date>>

## Decision

We take money by **<invoice and bank transfer | payment service provider: name | merchant of record: name>**, because <two or three reasons>.
Methods at launch: <cards + ... per country>.
Expected cost: <€ a month at n payments of €x>, <y>% of the price.
This week: 1. <...> 2. <...> 3. <...>

## Situation

| | | Known, assumed or unknown |
|---|---|---|
| Company country and legal form | | |
| VAT status | | |
| What is sold (automatic digital product, service with human work, goods, mix) | | |
| Who pays (businesses, consumers) and shares | | |
| Customers' countries and shares | | |
| Price, period, payments a month now and in 12 months | | |
| Free trial | | |
| Who does the accounting | | |

## Model

| Model | Open or closed, and why |
|---|---|
| Invoice and bank transfer | |
| Payment service provider | |
| Merchant of record | <eligibility: company country, product type, methods; provider still operating> |

## Methods per country

| Country | Methods switched on | Renews by itself? | Fee and source |
|---|---|---|---|
| | cards, <local method> | | <fee>, <provider page>, <date> |

## Cost comparison

Tool `payments`: inputs <...> (defaults: <...>) → <result>.
Tool `merchant-of-record`: inputs <...> (`admin` from <accountant | estimate>) → <result>.

| | Option A: <...> | Option B: <...> |
|---|---|---|
| Base fee per payment | | |
| Monthly cost at our volume | | |
| Fee as a share of the price | | |
| Subscription module | | |
| Tax calculation or tax work | | |
| Business and non-EEA cards, conversion | | |
| Disputes and failed debits (estimate) | | |
| Payout fees | | |
| **Total a month** | | |

Every figure: provider, page, date read.

## Who owes VAT

- Seller to the customer: <us | the intermediary>
- VAT to customers' countries: <who, how: home rules under the EU threshold (amount read on <date> at <page>), One Stop Shop above it, or the intermediary>
- What stays with us: <revenue at home, invoices to businesses, evidence of customer location>
- Not yet reviewed by a tax adviser. Questions: <...>

## Payment flow

- Integration: <payment link | hosted page | embedded>
- Access is granted from: <verified webhook>
- Subscription: sign-up authentication, renewal, failed payment plan, change of plan, cancellation in <n> steps
- Trial: <design, reminder schedule>
- Refund policy: <...>

## Risks and exit

| Risk | What we do |
|---|---|
| Provider changes terms or closes | <export schedule, second provider verified, exit plan in `startup/launch/`> |
| Method missing for a key country | |
| Disputes | |
| Slow first payout | |

Can subscriptions and saved payment methods be moved? <provider's written answer or "not yet asked">

## For specialists

- Tax adviser: <questions, documents to bring>
- Lawyer: <checkout texts, national rules>
- Accountant: <report-to-invoice route>

General information, not tax or legal advice.
