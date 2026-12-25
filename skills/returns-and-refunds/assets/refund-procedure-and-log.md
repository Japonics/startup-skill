# Refund and complaint procedure (internal)

Owner: [name]. Stand-in: [name]. Mailboxes and places where a request can arrive: [support address, chat, store reviews, social media, post, withdrawal function, payment provider's dispute inbox].

This file is for the team. Keep it out of the public site. A lawyer checks it together with the policy, an accountant checks step 7.

## Steps

| # | Step | Who | Time |
|---|---|---|---|
| 1 | Confirm receipt, with date, time and content | automatic, or [name] | same day |
| 2 | Open a log row. Order number, never card data | support | same day |
| 3 | Sort with `refund-decision-tree.md` | support | 1 working day |
| 4 | Calculate: `python3 scripts/refund_calc.py ...`; save the output with the case | support | 1 working day |
| 5 | Decide. Up to [amount]: support. Above, or any refusal: [founder] | see left | before the deadline in the log |
| 6 | Answer with the text from `checkout-and-email-texts.md`, and pay by the same method | [who has access to the provider] | 14 days from the notice at the latest |
| 7 | Credit note or corrected invoice; tell the accountant the period | [name] | with the payment |
| 8 | Export, close the account, stop the renewal, stop related add-ons | support | after the export date |
| 9 | Set the cause in the log | support | same day |

Holidays: who reads the inbox between [dates]? In Poland silence for 14 days accepts a complaint.

Second person: whoever approves a refund above [amount] is not the one who pays it.

## Rules everyone knows

- A message that means "I want out" in the first 14 days is a withdrawal, whatever it is called.
- A fault is never answered with "the 14 days are over".
- Nobody promises a refund for a store purchase.
- Goodwill: [who, up to what, how often]. Same case, same answer.
- A chargeback stops our own refund until its status is known.

## Log

| Case | Received (date, time, channel) | Country | Product | Order date / delivery date | Type: withdrawal, fault, mistake, goodwill, chargeback | Informed and request on file? | Deadline to answer | Deadline to pay | Decision, by whom | Paid / refunded | Paid on | Credit note | Cause |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| example-001 | 2027-03-10, 09:12, function | de | annual plan | 2027-03-01 | withdrawal | yes, yes | 2027-03-24 | 2027-03-24 | pro rata, support | 120.00 / 117.05 | 2027-03-12 | CN-17 | price |

The row is an invented example. Keep names out of the log if the case number finds them elsewhere. How long the log is kept goes into the privacy policy.

## Once a month, 20 minutes

1. How many cases by cause? The biggest one gets a fix in the product, the page or the price.
2. Any payment after its deadline? Why?
3. Any refusal that turned into a chargeback? Was the refusal right?
4. Do the policy, the checkout and the terms still say the same?
