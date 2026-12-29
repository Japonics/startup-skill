# Payments: implementation checklist

Owner: <name> · Target date: <date>

## Account

- [ ] Company is registered and has a business bank account
- [ ] Name of the account holder on invoices and payment page is exactly the bank's; test transfer from another bank gave no name warning
- [ ] Account opened in the company's name, on a company email address, for the company's country
- [ ] Two administrators, each with a second factor
- [ ] Verification documents submitted on <date> (start weeks before launch)
- [ ] Business details shown to customers: name, site, support email, phone, address
- [ ] Statement descriptor is the name customers know
- [ ] Prohibited and restricted business list read
- [ ] Website shows price, terms, privacy policy, refund policy, contact

## Setup

- [ ] Products and prices created, tax behaviour set (inclusive or exclusive), currency chosen
- [ ] Methods switched on per country: <list>
- [ ] Hosted payment page or payment link used
- [ ] Texts from `checkout-texts.md` in place, in each market language
- [ ] No surcharge for consumer cards, SEPA transfer or direct debit (Directive (EU) 2015/2366 Art. 62)
- [ ] Button wording checked on the hosted page in each language
- [ ] Confirmation email set up with the required content
- [ ] Tax: <provider's tax tool | One Stop Shop registration | merchant of record | home rules only>
- [ ] Evidence of customer location stored

## Integration

- [ ] Secret or restricted key only on the server, in the hosting secrets
- [ ] Prices decided on the server
- [ ] Webhook endpoint verifies the signature and tolerates repeated events
- [ ] Access granted from the webhook, not from the redirect
- [ ] Test and live keys separated

## Subscriptions (if any)

- [ ] Summary above the button: price per period with tax, period, renewal, minimum term, how to cancel
- [ ] First payment or saved method authenticated at sign-up
- [ ] Failed-payment plan: retries, email with a link to confirm or update, access rule, end date
- [ ] Trial design decided, reminder before it ends
- [ ] Cancellation route: <n> steps, immediate email confirmation with end date
- [ ] Germany: cancellation button and confirmation page without any offer to stay (§ 312k BGB)
- [ ] Online withdrawal function, separate from cancellation (Consumer Rights Directive Art. 11a; `returns-and-refunds`)

## Tests with real money

- [ ] Paid with own card on a phone, smallest amount
- [ ] Paid with the local method
- [ ] Read the page, the email and the bank statement line as a customer
- [ ] Refunded: time taken <...>, what the customer saw <...>
- [ ] Failed payment: customer told what happened and could retry
- [ ] Subscription: signed up, renewed, changed plan, cancelled

## Money and books

- [ ] First payout expected by <date>, cash planned until then
- [ ] Payout currency and conversion fee known
- [ ] Report-to-invoice route agreed with the accountant
- [ ] Refunds, fees and disputes: how each is booked
- [ ] Customer and subscription export scheduled: <how often>

## Disputes

- [ ] Dispute and failed-payment emails go to a shared address
- [ ] Who answers a dispute and within how many days
- [ ] Evidence kept: order summary, consents with time, confirmation email, usage, correspondence

## Exit

- [ ] Asked the provider in writing: can subscriptions and saved methods move, export formats, notice of changes
- [ ] Second option named: <provider>, verified yes or no

## Launch day

- [ ] Live keys in place, test keys removed from production
- [ ] Webhook points at production
- [ ] Somebody watches the first ten payments end to end
