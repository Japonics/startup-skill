# Opening the account, launching, disputes and payouts

Load this for step 8.

Stripe's documentation is the worked case. Fees, response times and payout times belong to each provider and change: read them on its pages and in the account, and note the date.

## Opening the account

A payment provider must verify who it is paying. Start weeks before launch.

What to have ready:

- A registered business. A company that does not exist yet cannot open a business payment account. See `company-formation`.
- The company's registration details exactly as in the register, and its tax numbers.
- A person who represents the company, and the people who own or control it. Expect identity documents to be asked for.
- A business bank account in the company's name. Know the exact name the bank holds: payers' banks check it before a transfer (`references/methods-and-fees-by-country.md`, "Bank transfer").
- A working website or product description that shows what is sold, the price, the terms, the privacy policy, the refund policy and contact details. Providers read it.
- Public details shown to customers: business name and site, a support email, phone and address, and the statement descriptor (Stripe's activation page).

Stripe's activation page does not list documents or a verification time, and says it may ask for more information as more services are used. Once activated, the country of the account cannot be changed: a new account is needed. So open it for the country where the company is registered.

Rules for the account itself:

- In the company's name, on a company email address, with two administrators and a second factor each. `launch-readiness` checks this.
- A restricted key with the fewest permissions for the integration. Secret keys only on the server.
- A spare provider gives nothing unless it is verified too.

Things providers refuse or restrict: each publishes a list of prohibited and restricted businesses. Read it before integrating if the product is near finance, health, adult content, gambling, crypto, or subscriptions with a history of complaints.

## Integration choices

| Choice | Take it when | Note |
|---|---|---|
| Payment link or invoice with a pay button | first sales, low volume | no code |
| Hosted payment page | almost always | the provider maintains it, handles authentication and local methods, and card data never reaches your server |
| Embedded components | the checkout must sit inside the product | more work, same provider logic |
| Your own card form | never, at this stage | brings card-data security obligations |

Granting access after payment: act on the provider's webhook, after verifying its signature, and handle the same event arriving twice. The customer's browser returning to a "success" page is not proof of payment. Work out prices on the server.

## Before launch: pay yourself

1. Pay with your own card and with the local method, on a phone, for the smallest real amount.
2. Read what the customer reads: the page, the button, the email, the line on the bank statement.
3. Refund it. Note how long it takes, what the customer sees, and that the original fee is not returned.
4. Make a payment fail (wrong details, cancelled authentication). The customer should learn what happened and be able to try again.
5. For subscriptions: sign up, let a short test period renew, change the plan, cancel. Check the emails at each step.
6. Download the payout and fee report and walk it through to an invoice and a bookkeeping entry with the accountant.

## Refunds and disputes

A refund is your decision. A dispute (chargeback) is the customer asking their bank to take the money back.

**Card disputes** (Stripe's description):

- Cardholders can dispute for months after the payment. The card network sets the limit, and it differs by reason.
- The disputed amount leaves the balance and a dispute fee is charged. The fee for receiving a dispute is generally not returned. Read the amount in the account.
- The time to respond is short, often counted in days, and depends on the card network. Use the deadline shown on the dispute. Decide who checks it during holidays.
- The issuer's decision takes weeks to months after the evidence is sent. Plan as if the money is gone.
- Before a dispute there may be an early fraud warning. A prompt refund at that point can prevent the dispute.

**SEPA Direct Debit:** reversal for 8 weeks without a reason, up to 13 months if unauthorised, no chance to contest. The provider charges for each reversed payment.

**Pay-later methods:** their own rules and a separate charge for a lost dispute. Read both on the price list.

**With a merchant of record:** the intermediary responds. A dispute fee can still reach you.

What keeps disputes down:

- A statement descriptor the customer recognises: the product's name, not the legal entity's.
- A confirmation email at once, with what was bought and how to get help.
- A reminder before a trial converts or an annual plan renews.
- Easy cancellation and a quick refund when asked. The policy, the calculation and the procedure are in the `returns-and-refunds` skill.
- A reply to support email within a day.

What to keep as evidence: the order summary shown, the consent boxes ticked with time and IP address, the confirmation email, usage logs showing the product was used, and the correspondence. Keep it in line with the privacy policy.

Ask the provider what share of disputed payments it tolerates and what it does above that level.

## Payouts and reserves

- **The first payout is slow.** New accounts wait longer than later ones, depending on industry, country and risk. Read the time in the provider's payout documentation (Stripe: https://docs.stripe.com/payouts) and plan cash for it.
- **Afterwards** money arrives on a rolling schedule. Read the schedule for your country in the dashboard.
- **Negative balances.** Refunds and disputes can exceed the balance. Stripe then debits the bank account.
- **Reserves.** A provider may hold back part of the money when it sees risk, such as a sudden jump in volume, long delivery times or many disputes. Ask the provider under which conditions it applies a reserve and how it is released. Tell the provider before a large launch.
- **Slow methods.** SEPA Direct Debit takes several business days to confirm. The provider's page gives the number.
- **Currency.** Charging in one currency and being paid out in another costs a conversion fee. Open an account in the currency you charge most, or accept the fee knowingly.
- **Merchant of record.** Payouts follow the intermediary's schedule and arrive net of fees and taxes. Ask for a sample payout report before signing.

## Accounting route

Agree before launch, in writing with the accountant:

- Who downloads which report, and when.
- How a payment becomes an invoice or a receipt, and in which system.
- How fees, refunds, disputes and currency differences are booked.
- How payouts are matched to the bank statement.
- With a merchant of record: which document covers the sale to the intermediary.
- Which country's VAT was charged on each sale, and where the evidence of the customer's location is kept.

## The exit question

Before integrating, ask in writing:

1. Can active subscriptions be moved to another provider, and how?
2. Can saved cards and mandates be transferred? Under which conditions?
3. In what form can we export customers, payments and invoices?
4. What notice do you give before changing fees or terms?

Whatever the answer, export the customer and subscription list on a schedule and keep it yourself.

## Launch-day checks

- Live keys in the hosting secrets, test keys gone from production.
- The webhook endpoint points at production and verifies signatures.
- The local methods are switched on for the right countries.
- Support address, statement descriptor and refund policy are live.
- Somebody watches the first ten payments end to end.
