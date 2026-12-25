# People, customers and their data

Load this in workflow step 6, for a closure and for a sale. The order of telling people and the handling of data are where a decent ending differs from a bad one. Examples marked "made up" are invented.

## 1. Who hears it, in what order

| Order | Who | What they need to know | Before you tell them |
|---|---|---|---|
| 1 | Co-founders and the board | The numbers, the options, the proposal | The debts check is done |
| 2 | A lawyer (and accountant) | Everything | Papers gathered |
| 3 | Investors and lenders | The decision, the numbers, what they will receive and when, what you ask of them | You know your duties and the route. In a sale, involve them early: consent rights and preferences shape the deal |
| 4 | Employees | The date, their pay, notice, what happens to them, a reference | The lawyer has confirmed the employment-law steps and any duty to consult |
| 5 | Customers | The date the service ends, how to get their data, refunds, an alternative | Dates are fixed and refunds are affordable |
| 6 | Suppliers and partners | The end date of contracts, the last payment | Notice periods checked |
| 7 | Everyone else | A short public note | Everyone above has heard it from you |

People should hear it from the founder, in person or on a call, before they read it. A written note follows the same day.

## 2. Employees

- Employment contracts do not end by themselves when a company is dissolved. Each ends by notice or agreement under national law, with notice periods, unused holiday, and in some countries severance.
- Collective dismissals have their own procedure and thresholds. Ask the lawyer before telling anyone if several people are affected.
- In a transfer of the business, employees move to the buyer with their rights (Directive 2001/23/EC; `selling-playbook.md` section 7).
- If the company is insolvent, wage-guarantee institutions exist in EU countries and the UK. The lawyer or insolvency practitioner tells employees how to claim.
- Practical decency: pay on time to the last day if at all possible; give a written reference and an introduction to other employers; let people keep work they are allowed to show; tell them plainly why.
- Stock options and promised shares: say in writing what happens to them. Usually they lapse on a closure; in a sale it depends on the plan. See `first-hire`.

The cookbook's line holds: people who are let go fairly come back to a later company and recommend it to others.

## 3. Customers

Tell them early enough to move. The cookbook suggests thirty days as a decent notice; contracts or consumer law may require more. A notice contains:

1. The date the service stops, and the date from which no new orders or renewals are taken.
2. How to export their data, in what format, until when.
3. When their data will be deleted.
4. What happens to money already paid: refunds for unused periods, how and by when.
5. An alternative, if you can honestly name one.
6. A contact address that will be read, and until when.

Template: `assets/customer-shutdown-notice.md`.

Rules:

- **Refunds.** Promise them only if the company can pay every creditor. If it cannot, a refund to selected customers is a payment to selected creditors: ask the lawyer first (`insolvency-duties.md`).
- **Stop taking money** for periods you will not serve. Switch off renewals before the notice goes out.
- **Consumers** have statutory rights that a notice cannot remove. See `terms-of-service`.
- **Business customers** may have contractual exit terms: transition help, a notice period, source-code escrow. Read the contracts.
- **Do not hand customers to another company** without their agreement. Recommending an alternative is fine; passing on their details is a data transfer (section 4).

## 4. Personal data

The company stays the controller until it ceases to exist, and the GDPR applies to the last day. Use `privacy-policy` and `data-processing-agreement` for the detail, and ask a lawyer where the data is sensitive.

On a closure:

- **Let people take their data.** An export in a common format before the service stops (the right to portability, Art. 20, is the legal floor; a good export is the decent version).
- **Delete what you no longer need** (storage limitation, Art. 5(1)(e)). Deletion includes backups, logs, analytics, email tools and support inboxes. Write down what was deleted, when and by whom.
- **Keep what the law says to keep**: invoices and accounting records carry their own retention periods, and those records contain personal data. Keep only that, locked, with a named keeper.
- **Close the processors.** Under each processing agreement the processor deletes or returns the data at the end of the service (Art. 28(3)(g)). Cancel each account and ask for confirmation.
- **Answer requests** that arrive during the wind-down (access, erasure), and say in the notice until when you can.
- **Update the privacy notice** with the end date and the contact.

On a sale:

- **Share sale.** The company remains the controller; the privacy notice may need updating if purposes or recipients change.
- **Asset sale.** The buyer becomes a new controller. People must be told who now holds their data and why (the information duties in Art. 13 and 14), and the transfer needs a legal basis. Marketing consents do not automatically cover a new company. A customer list sold without this is a liability for both sides.
- **In due diligence**, show the buyer anonymised or aggregated data. Names of private persons, health data and full customer exports stay out of the data room until the deal requires them, and then under the lawyer's direction.

Never sell or give away a user database as a way to recover something from a failed company without legal advice. It is the commonest way a quiet closure becomes a complaint to a regulator.

## 5. Accounts, domain and code

- **Domain and email.** Keep the domain for at least a year, the cookbook advises: someone who registers a lapsed domain can receive your post and password resets. Forward email to a mailbox someone reads. Before releasing the domain, remove it as a login or recovery address everywhere.
- **Access.** Remove departed people the day they leave. Rotate shared passwords and keys. Cancel API keys and webhooks.
- **Cloud accounts.** Export, then delete resources, then close the account; an open account keeps billing.
- **Payment provider.** Refund windows and chargebacks run after the last sale. Keep the account and a reserve open for that period; ask the provider how long.
- **App stores, social accounts, status page.** Remove or mark as ended.
- **Code.** Decide: archive privately, sell with the assets, or publish as open source. Publishing needs the company to own all the rights and the shareholders (and in insolvency the liquidator) to agree; code is an asset. See `ip-and-open-source`.
- **Records.** Name the keeper, the place and the retention period for the country (`closing-by-country.md`).

## 6. The public note

Short, factual, without blame: what the company did, that it is closing or has been sold, the dates, what customers should do, thanks to the people. No promises about a return. If the company is insolvent, agree the text with the lawyer.

## 7. The founder

Ending a company is a loss even when it is the right decision, and telling the team is usually the hardest day. Plan it, do not do it alone, and take a break afterwards before deciding what is next. `founder-wellbeing` covers this; founders who have closed a company are the people worth an evening's talk, and Founders Dojo (https://japonics.io/startups/founders-dojo), run by Japonics, is one place to find them. Write down what you learned within a month, while it is accurate: `startup/exit/lessons.md`.
