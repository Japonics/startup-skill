---
name: payments-europe
description: Decides how a European startup should take money and sets it up correctly. Produces a payment setup decision (invoice and bank transfer, a payment service provider such as Stripe or Mollie, or a merchant of record such as Paddle) with a cost comparison on the founder's own numbers, the methods to switch on per country (BLIK, iDEAL and Wero, Bancontact, SEPA Direct Debit, cards), an implementation checklist and the checkout texts. Covers strong customer authentication, trials, who owes VAT in each model, chargebacks, payouts and account verification. Use when a founder asks "Stripe or Paddle", "how do I accept payments in Europe", "do I need a merchant of record", "which payment methods for Poland", "what do payment fees really cost", "our payment provider is closing, what now". Not for setting the price (use pricing), VAT registration and returns (use startup-taxes-europe), the refund policy or one refund request (use returns-and-refunds) or full terms of sale (use terms-of-service).
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: build
---

# Payments in Europe

<!-- review:start -->
> **Review required.** The result is a working draft, not legal, tax or accounting advice. Before the founder publishes, signs, files or pays anything based on it, a lawyer and an accountant or tax adviser qualified in the right country must check it. Say this in your reply every time, and keep the draft status line at the top of each document until the founder names who reviewed it and when.
<!-- review:end -->

The founder leaves with a written decision on how to take money, what it costs at their own volume and price, a checklist to launch it, and the wording customers see when they pay. This skill refuses to quote a provider's fee without its date and source, and it does not settle tax questions: it says who is liable in each model and what to take to a tax adviser.

## Ground rules

1. **Work in the founder's language.** Reply in the language they write in. Write documents in the language of the market they are for.
2. **Europe first.** Ask which country the company and its customers are in before anything that depends on law, tax or money. Amounts in euro unless the country section says otherwise. Never present US practice as the default.
3. **Known, assumed, unknown.** Mark every important statement as one of the three. An assumption is never written as a fact.
4. **Say the uncomfortable thing.** If the evidence says stop, wait or start over, say so first and plainly, then show the evidence.
5. **Nothing invented.** No made-up numbers, quotes, customers, statistics, legal provisions or links. If you cannot support it, say what to check and where.
6. **No stale figures.** Programme amounts, deadlines, prices, tax rates and fees change, so this skill leaves them out or marks them as historical. Before you state a current figure, open the official page and say where and when you read it. If you cannot open it, give the link and no number.
7. **A specialist must check it.** This is general information, not legal, tax, financial or medical advice. When the result has legal, tax or accounting effect, tell the founder plainly that a lawyer, tax adviser or accountant in the right country must review it before they publish, sign, file or pay, and say what to bring.
8. **Protect people's data.** Do not put customers' or employees' personal data, secrets or credentials into prompts, searches or files you publish.
9. **Do the work.** Ask at most five questions, then produce the result. Prefer a finished draft with marked gaps over a list of things the founder could do.

## Before you start

1. Read `startup/brief.md`, `startup/decisions.md`, and anything under `startup/pricing/`, `startup/legal/`, `startup/taxes/` and `startup/payments/`. The price, the customer type and the VAT status may already be written down.
2. If there is a repository or a live checkout, look at it: which provider is integrated, whether the hosted payment page is used, what the customer sees before paying.
3. Ask only for what is missing, five questions at most, in one message:
   - Where is the company registered, and does it exist yet? A payment account needs a registered business and a bank account.
   - Who pays: businesses or consumers, and in which countries? Roughly what share in each?
   - What is sold: software delivered automatically, a file or course, a service with human work, physical goods, a mix?
   - How do they pay: once or by subscription, at what price, how many payments a month now and in a year? Is there a free trial?
   - Is the company registered for VAT, and who does the accounting?

Why these: country and customer type decide the methods and the consumer rules, the product decides whether a merchant of record is even allowed, price and volume decide the cost, and VAT status decides how much work stays with the founder.

## Workflow

### 1. Start with the simplest thing that works

Load `references/provider-or-merchant-of-record.md` and place the founder in one of four situations:

| Situation | Usual answer |
|---|---|
| A few business customers a month | An invoice and a SEPA bank transfer. No integration, no provider fee. |
| Consumers, mostly one country | A payment service provider with cards plus the local method people there expect. |
| Subscriptions | A provider with cards, and SEPA Direct Debit in the euro area. |
| A digital product for consumers in many countries | Work out whether a merchant of record pays for itself. |

Say it plainly when the founder is over-building: ten business customers do not need a checkout. Done when the model is named with the reason.

### 2. Check that the model is allowed

If a merchant of record is on the table, check eligibility before cost: the company's country, the product type and the customers' countries, in the reference. A product with human work in the delivery (consulting, live classes, bespoke development), physical goods and marketplaces do not qualify at Stripe Managed Payments. Mixed products need splitting. Check the status of any provider named in older guides: some have closed or announced it (the reference names one).

### 3. Choose the methods per country

Load `references/methods-and-fees-by-country.md`. For each country that matters, pick cards plus one local method, and say which of them can renew a subscription without the customer. A missing familiar method costs more customers than a fee difference saves. Do not switch on ten methods: each adds refund, dispute and reconciliation behaviour to learn.

### 4. Work out the real cost on the founder's numbers

Run the calculators (see Tools) with the founder's volume and price and with fees taken from the providers' pages today. Compare at least two options. Add what the calculators leave out, named one by one: the subscription module, tax calculation, business and non-EEA cards, currency conversion, disputes, failed direct debits, payouts, and the accountant's time. Show the fee as a share of the price: for low prices (rule of thumb: under about €10) the fixed part dominates, and the answer may be to charge less often or sell bundles.

Done when the comparison table has a date and a source on every fee and the difference is stated per month in euro.

### 5. Say who owes the VAT

In the provider model the founder is the seller and owes the VAT, including in customers' countries for digital services to consumers once cross-border sales pass the EU threshold. In the merchant-of-record model the intermediary sells to the customer and the founder sells to the intermediary. Write which applies, what the founder still has to do, and the questions for the tax adviser from the reference. The merchant-of-record article behind this skill has not been reviewed by a tax adviser yet: say so in the decision.

### 6. Design the payment flow

Load `references/sca-subscriptions-and-trials.md` when there is a subscription, a trial, a saved card or direct debit. Decide: hosted payment page (the default, so card data never touches the product's server), what happens at the end of a trial, what happens when a renewal fails, how a customer cancels, and how paid access is granted (from a verified webhook, never from the redirect to a "thank you" page).

### 7. Write the checkout texts

Load `references/checkout-law-and-texts.md`. Draft from `assets/checkout-texts.md`, in the language of each market: the summary before the button, the button label, the digital-content consent where consumers get immediate access, the subscription terms, the withdrawal information and the online withdrawal function, the merchant-of-record notice, the confirmation email. Mark each text with the provision it serves. The refund policy itself and the procedure behind it belong to `returns-and-refunds`. These are drafts for the founder's lawyer, not final legal wording.

### 8. Plan operations

Load `references/operations.md`. Fill `assets/implementation-checklist.md`: account in the company's name with two administrators, verification started early, statement descriptor, a real payment and a real refund with the founder's own card and the local method, a failed payment, dispute handling, payout timing, the route from payment reports to invoices and accounting, and the exit question (can subscriptions and saved payment methods be moved).

### 9. Write the decision

Write the files below, append the decision to `startup/decisions.md` with the day the fees were read, and tell the founder in a few lines: the model, the provider, the methods, the monthly cost at their volume, and the three things to do this week.

## Tools

Run from this skill's folder. The tools know no real fees: their defaults, and the figures below, are invented examples. Open each provider's price list, pass the fees you read there, and say when you read them.

```bash
# Compare two sets of fees: two providers, or two methods at one provider.
# sales = payments a month, price = average amount incl. tax, apct/afix and bpct/bfix = percentage and fixed part.
python3 scripts/cookbook_tool.py show payments
python3 scripts/cookbook_tool.py run payments sales=300 price=29 apct=2 afix=0.3 bpct=0 bfix=0.5

# Does a merchant of record pay for itself?
# admin = monthly cost of handling foreign taxes yourself (accountant's extra fee plus your own time).
# ownpct/ownfix = own provider's card fee plus its tax tool; apct/afix and bpct/bfix = two merchants of record. Convert fixed parts to euro.
python3 scripts/cookbook_tool.py show merchant-of-record
python3 scripts/cookbook_tool.py run merchant-of-record sales=300 price=29 admin=200 ownpct=3 ownfix=0.3 apct=6 afix=0.3 bpct=7 bfix=0.4
```

The merchant-of-record calculator compares the founder's own provider, with taxes on their side, with two merchants of record at the fees you enter, and leaves out subscriptions, non-EEA cards, currency conversion and disputes. Everything depends on `admin`: ask the accountant for that number and say so if it was a guess. Always state which inputs were defaults. If Python is not available, read the JSON files under `tools/` and do the arithmetic by hand.

## Output

All files go to `startup/payments/`.

- `payment-setup.md` from `assets/payment-setup-decision-template.md`: the situation, the model and provider with reasons, methods per country, the cost comparison with dated sources, who owes VAT and what remains to do, risks, the exit question, what a specialist must see.
- `implementation-checklist.md` from `assets/implementation-checklist.md`: account, integration, tests with real money, refunds, disputes, accounting route, launch-day checks.
- `checkout-texts.md` from `assets/checkout-texts.md`: every text the customer sees around payment, per market language, each tied to its provision and marked draft.
- An entry in `startup/decisions.md`.

## Quality bar

Each answer must be yes.

- Does every fee carry its provider, the date it was read and the page it came from?
- Was the cost worked out with the calculators on the founder's own volume and price, with defaults named?
- Is the fee shown as a share of the price, and is the fixed-fee problem raised for cheap products?
- Is there one local method for each country that matters, with a note on whether it can renew a subscription?
- If a merchant of record is proposed, was eligibility checked for the company's country and the product, and is the provider still operating?
- Does the decision say who is the seller, who owes VAT where, and that the founder still accounts for revenue at home?
- For consumers: are the pre-payment summary, the button wording, the withdrawal right or its lawful loss, and the confirmation covered?
- For subscriptions: are authentication at sign-up, trial end, failed renewals and cancellation covered?
- Is the United Kingdom treated separately from the EU wherever it appears?
- Are the tax and legal points marked as general information, with what to bring to the adviser?

## When to bring in a specialist

- **A tax adviser, before the first sale through a merchant of record or to consumers in other countries.** Questions: how to document sales to the intermediary, when revenue arises, whether a foreign company's fee creates obligations at home, whether to register for the One Stop Shop and from when. Bring the intermediary's terms, a sample payout report, the list of customers' countries and expected volumes. The cookbook article on merchants of record is not yet reviewed by a tax adviser.
- **A lawyer for consumer sales.** The withdrawal texts, the consent for digital content, subscription renewal and cancellation wording, and national additions such as Germany's cancellation button. Bring `checkout-texts.md`. Use `terms-of-service` and `legal-docs-audit` first.
- **The accountant, before launch.** How payment reports become invoices and bookkeeping entries, in the company's country, including national e-invoicing rules.
- **A regulatory lawyer** if the product holds customers' money, pays third parties on their behalf or runs a marketplace. That may be a regulated payment service. Use `regulated-product-check`.
- **The provider's support**, in writing, for anything this skill marks unknown about one account: methods available to the company's country, payout schedule, reserves, moving subscriptions.

## Related skills

- `pricing`: the price and how it is shown. This skill takes the price as given.
- `startup-taxes-europe`: VAT registration, thresholds, the One Stop Shop and invoices.
- `returns-and-refunds`: the refund policy, withdrawal deadlines and amounts, the complaint procedure, country rules on cancellation.
- `terms-of-service` and `legal-docs-audit`: terms of sale and consumer information in full.
- `privacy-policy` and `data-processing-agreement`: the payment provider as a recipient of personal data.
- `launch-readiness`: keys, webhooks and access control around the payment flow.
- `runway-and-unit-economics`: fees inside the margin per customer.
- `regulated-product-check`: when the product itself moves money.
- `company-formation`: a payment account needs a registered company and a bank account.
- `mvp-scope`: taking money by hand before any integration.
- `onboarding-and-retention`: failed payments and an honest cancellation flow.
- `app-store-launch`: digital goods sold inside a mobile app.
- `ai-agent-liability`: who answers for what an AI agent does or says.

## Sources

Provider facts come from the providers' own pricing and documentation pages. Fees are left out on purpose: read them on the day. Legal statements cite the Consumer Rights Directive 2011/83/EU, Directive (EU) 2023/2673, the regulatory technical standards on strong customer authentication (Delegated Regulation (EU) 2018/389), Implementing Regulation (EU) No 282/2011 and the Commission's One Stop Shop pages. Method on charging early is Y Combinator's, noted where used. All are listed in `references/sources.md` and `sources.extra.json`.

Built on these Japonics Startup Cookbook articles, where the same calculators run in the browser:

- [Online payments: cards and local methods](https://japonics.io/startups/cookbook/online-payments)
- [Merchant of record: who settles the VAT for you](https://japonics.io/startups/cookbook/merchant-of-record) (not yet reviewed by a tax adviser)
