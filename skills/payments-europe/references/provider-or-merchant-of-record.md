# Provider or merchant of record

The models, who is liable for what in each, who offers them today, and the rules for choosing. Load this for steps 1, 2 and 5.

Providers change fees, countries, methods and conditions, and some close. This file says what to look for. Read the provider's own pages on the day and write the date down. The tax parts are general information and the cookbook article behind them has not been reviewed by a tax adviser.

## Start by hand

Y Combinator's advice is to get the first customers by any means, including manual work that could not serve a hundred of them, and to watch unit economics from the first sale (YC's essential startup advice, 2020). Paul Graham's "Do Things that Don't Scale" describes the first Stripe accounts being set up by hand behind the scenes. Translated to payments in Europe: the first business customers get an invoice and pay by SEPA bank transfer. It costs nothing, needs no integration and no provider review, and European companies are used to it. Build a checkout when sending invoices by hand starts to hurt.

What changes compared with the US examples: bank transfers are normal here and cheap, consumers in several countries prefer a local method to a card, VAT is charged where the consumer lives for digital services, and consumers have a 14-day withdrawal right for online purchases.

## Three models

| Question | Invoice and bank transfer | Payment service provider (Stripe, Mollie, Adyen, a local provider) | Merchant of record (Paddle, Stripe Managed Payments, Polar) |
|---|---|---|---|
| Who is the seller to the customer | you | you | the intermediary |
| Who the customer's contract of sale is with | you | you | the intermediary, for the purchase |
| Who charges and remits VAT to the customer's country | you | you | the intermediary, in the countries it covers |
| Name on the customer's statement | yours | yours | the intermediary's, with a mention of you |
| Who issues the invoice or receipt to the customer | you | you (the provider's receipt is not an invoice) | the intermediary |
| Who decides on a refund | you | you | the intermediary as well |
| Who answers a card dispute | nobody, there is none | you, with the provider's tools | the intermediary |
| Fee | bank fees only | lower | higher |
| Integration | none | hosted page or code | hosted checkout |
| Fits | few business customers | most products | digital products sold to consumers in many countries |

A payment service provider moves money for you. A merchant of record buys from you and resells to the customer, which is why it can take over the tax.

## Who owes the VAT

**You are the seller (invoice or provider model).**

- Sales to businesses and to consumers in your own country follow your home rules.
- Digital services to consumers in other EU countries: under a yearly EU-wide threshold for cross-border sales of telecommunications, broadcasting and electronic services and distance sales of goods (one total for all countries, counted across the current and the previous calendar year, excluding VAT), the sales stay taxable under the rules of your own country. Read the amount on the Commission's One Stop Shop page, https://vat-one-stop-shop.ec.europa.eu/one-stop-shop_en . Above it, VAT is due where the consumer lives. The Union One Stop Shop lets an EU business declare that VAT in one quarterly return in its own country, due by the end of the month after each quarter (30 April, 31 July, 31 October, 31 January), with a nil return when there were no sales (European Commission, One Stop Shop pages). The threshold is not available to a business with fixed establishments in other member states.
- "Electronically supplied" means delivered over the internet, essentially automated, with minimal human intervention (Implementing Regulation (EU) No 282/2011 Art. 7(1)). A live webinar or a course with tutor support is not that.
- You need evidence of where each consumer lives: two items that do not contradict each other, such as billing address, IP address and bank details. For smaller sellers one item from a third party is enough: the article gives the yearly limit (Art. 24b).
- Consumers outside the EU: each country has its own rules. For the United Kingdom, a non-UK business supplying digital services to UK consumers must register for UK VAT if those supplies are liable to UK VAT, and HMRC's guidance should be read for the current conditions: https://www.gov.uk/guidance/the-vat-rules-if-you-supply-digital-services-to-private-consumers . A UK business selling to EU consumers uses the non-Union scheme or registers in each country.

`startup-taxes-europe` covers registration, thresholds for small businesses and returns.

**The intermediary is the seller (merchant of record).**

- EU law presumes that a business that takes part in supplying electronic services through an interface or portal acts in its own name on behalf of the provider, unless the provider is explicitly named as the supplier in the contracts and on the bills. Someone who authorises the charge, the delivery or sets the general terms cannot name another as the supplier. A business that only processes payments is outside this rule (Implementing Regulation (EU) No 282/2011 Art. 9a). That is the legal line between a merchant of record and a payment provider.
- The intermediary charges and remits VAT or sales tax to the customer's country in the countries it covers. Ask for the list. In the rest, responsibility stays with you.
- You still have revenue at home: your sale is to the intermediary. How to document that sale, when revenue arises and whether a foreign intermediary's fee creates obligations in your country are questions for a tax adviser.
- A business customer may want an invoice from you. For large business contracts, sell directly.

## Choosing a merchant of record

Examples of companies that present themselves as merchants of record: Paddle (https://www.paddle.com/pricing), Stripe Managed Payments (https://stripe.com/ie/managed-payments) and Polar (https://polar.sh/resources/pricing). Others exist. Being named here is not a recommendation. A provider that older guides praise, Lemon Squeezy, has announced its closure: do not start there, and if the founder is on it, open its notice (https://www.lemonsqueezy.com/blog/saying-goodbye-to-lemon-squeezy) for the dates and plan the move now.

Open the pages and answer each question for the founder's own case. One "no" in the first four ends it.

| Question | Where to look | Why it decides |
|---|---|---|
| Is it operating and taking new businesses? | its news or status page | a closing service costs a second migration |
| Does it accept companies from our country? | eligibility page | no account otherwise |
| Is our product eligible? | list of eligible and excluded products, tax codes | physical goods, work done by people, live events and marketplaces are often excluded |
| Does it offer the method our customers use? | list of payment methods, with "preview" marks | a missing iDEAL or BLIK loses sales |
| Does the fee come alone or on top of another? | pricing page | some charge one combined fee, some add theirs to the normal processing fee, the subscription module and local methods |
| What is extra? | footnotes | foreign cards, disputes, payouts, low-priced products |
| In which countries does it handle the tax? | tax coverage list | elsewhere the duty stays with you |
| Who decides on refunds, and how fast must we answer? | refund policy, seller terms | it may refund without you |
| What will the customer see? | checkout demo, sample receipt | another name on the page, the invoice and the statement |
| Can subscriptions and customer data leave with us? | terms, written answer from support | the price of a wrong choice |

### Stripe Managed Payments as a worked case

What its documentation describes, without the parts that change. Open the linked pages before relying on a line:

- **Model.** A Stripe company, Link, is the seller. The fee is charged on top of the normal Stripe fees.
- **Eligible.** Digital products delivered automatically, each with an eligible tax code. Business countries are on a list: https://docs.stripe.com/payments/managed-payments/eligibility .
- **Not eligible.** Physical goods. Professional services such as consulting, design, development or technical support. Live events. Anything with human intervention, such as one-to-one coaching. Sales through a platform or marketplace.
- **What the customer sees.** Link as the seller, on the page, the receipt and the statement line. Refund and trial emails come from Link, and customers manage subscriptions there.
- **Refunds and disputes.** Stripe can refund in certain cases without the founder, and answers disputes itself. Time limits are in https://docs.stripe.com/payments/managed-payments/how-it-works .
- **Methods.** A shorter list than normal Stripe, with some in preview. Open the page before promising a local method.

### Mixed products

A subscription that includes a monthly consultation has human work in it and does not qualify where human intervention is excluded, as at Stripe Managed Payments. Split it: the software through the merchant of record, the consultation on your own invoice.

## What you hand over with the taxes

- **Refund decisions.** The intermediary can refund without you.
- **Contact about payments.** The customer sees another name on the statement and in emails. Say so on the purchase page, or people will report an unknown charge.
- **Payment methods.** Only those the intermediary supports.
- **The checkout.** Its look, its address, sometimes its language.
- **Freedom to move.** Ask before starting whether active subscriptions and saved payment methods can be transferred to another company, and how.
- **Dependence.** One company now holds your revenue, your customers' payment details and your tax position. Merchants of record have closed with a few months' notice. `launch-readiness` has the exit plan.

## Decision rules

Apply in order.

1. **Fewer than a handful of business customers a month:** invoice and bank transfer, with the account holder's exact name on the invoice (`references/methods-and-fees-by-country.md`, "Bank transfer"). Stop.
2. **Product has human work in the delivery, is physical, or is a marketplace:** a merchant of record is closed. Provider model.
3. **Customers mostly in one country:** provider model. A merchant of record only raises the cost.
4. **Mostly business customers with VAT numbers:** provider model, or invoices. The cross-border VAT burden that a merchant of record removes is mainly a consumer-sales burden.
5. **Customers pay with a method the merchant of record lacks** (often iDEAL in the Netherlands or BLIK in Poland: check): provider model, or accept the loss knowingly.
6. **Digital product, consumers in many countries, tax work is taking real time or money:** run the calculator. If the saving is positive and the product is eligible, a merchant of record is reasonable.
7. **Low price (rule of thumb: under about €10):** the fixed part dominates everywhere, and some merchants of record price such products individually. Look at charging yearly or selling bundles before choosing a provider.
8. **Unsure:** start with a provider and a hosted payment page. Moving to a merchant of record later is easier than moving away from one.

## The calculation

```bash
python3 scripts/cookbook_tool.py run merchant-of-record sales=300 price=29 admin=200 ownpct=3 ownfix=0.3 apct=6 afix=0.3 bpct=7 bfix=0.4
```

The tool compares three monthly costs: your own provider with taxes on your side (`ownpct` and `ownfix`: card fee plus the provider's tax tool, plus `admin`) and two merchants of record (`apct`, `afix` and `bpct`, `bfix`). It knows no real fees. Read them on each price list, convert fixed parts to euro and note the day you read them. `admin` is the accountant's extra charge for foreign VAT plus the value of your own hours. Ask the accountant: everything turns on that figure.

Worked examples (all fees invented, those in the command above):

- 300 sales a month at €29, tax work valued at €200: own handling €551, merchant of record A €612, B €729. The cheaper merchant of record costs €61 a month more.
- 200 sales at €20 to consumers in eight countries, tax work €150: own handling €330, merchant of record A €300. The merchant of record is €30 cheaper and gives an afternoon back. If 190 of those customers lived in one country, the tax work would shrink and the result would flip.

The tool leaves out subscription modules, non-EEA and business cards, currency conversion, payouts and disputes. Look for each on the price list and add it by hand where it applies.

## Questions for the tax adviser

Bring the intermediary's terms, a sample payout report, the list of customers' countries and the expected volumes.

1. How do we document our sale to the intermediary, and which document do we book?
2. When does revenue arise: at the customer's payment or at the payout?
3. Does the fee of a foreign intermediary create a reverse-charge or withholding obligation here?
4. If we sell directly instead: do we pass the EU threshold for cross-border sales, should we register for the One Stop Shop, and from which date?
5. What evidence of the customer's country must we keep, and for how long?
6. Do national e-invoicing rules apply to our invoices to businesses?
