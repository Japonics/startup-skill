Status: draft. Not reviewed by a lawyer. Do not publish, sign or file before review.

# Texts for the checkout, the product and the emails

Fill these for each country. The English lines show what the text has to say. Labels and statutory notices come from the national act in its language. Consent design in general is in `consent-and-forms`, the payment page in `payments-europe`.

## 1. Before the order button

| Sold | Text above the button |
|---|---|
| subscription | "[Plan], [price] per [month/year] with tax. Renews every [period] until you cancel in [place]. 14 days to withdraw: [link]." |
| trial | "Free until [date]. Then [price] per [period], first payment on [date], unless you cancel before in [place]. We remind you on [date]. 14 days to withdraw from today: [link]." |
| credits | "[n] credits for [price]. One [action] uses [n]. Valid until [date]. Unused credits can be returned within 14 days: [link]." |
| pre-order | "You pay [amount] now. Delivery planned for [date]. You can cancel until 14 days after delivery." |
| goods | "Return within 14 days. [You / We] pay for the return: [link]." |

Order button: the national phrase that says ordering means paying (`terms-of-service`, consumer law reference).

## 2. Statements the customer makes (box empty by default, stored with version and time)

- **Service that starts now:** "Start now. If I withdraw within 14 days, I pay for the time until then."
- **One-off service done within 14 days:** "Start now. I know that I lose my right of withdrawal when the service has been fully performed."
- **Download:** "Deliver now. I know that I lose my right of withdrawal by this."

One statement per product type. Do not show all three. Do not make the box part of the acceptance of the terms.
What happens without the tick: [service starts after 14 days / the order cannot be delivered now]. Decide and say it.

## 3. The withdrawal function

For the developer: `withdrawal-function.html` holds the accessible page pattern, the labels for six languages and the receipt email in English, Polish and German.

- Entry, visible to everyone: "[Withdraw from contract here]"
- Page: "Which contract? [prefilled or order number]. Your name: [ ]. Where do we send the confirmation? [email]. You do not have to give a reason."
- Button: "[Confirm withdrawal]"
- After it: "We have received your withdrawal on [date, time]. A confirmation is on its way to [email]."

## 4. Emails

**Order confirmation**
Subject: Your order [number]
Body: what was ordered, price, period, renewal, start; the statement the customer made ("You asked us to start at once"); the withdrawal notice and form (attached, not only a link); link to the function; how to end the subscription; contact.

**Withdrawal received** (automatic)
Subject: We received your withdrawal
"Your message of [date, time]: [content]. Contract: [number]. We check it and write to you by [date]. If you are in time, the money goes back to [method] at the latest on [date]."

**Refund decided**
"We refund [amount] of [amount paid]. [You asked us to start at once. You had the service for (n) of (n) days, so you pay (amount).] It goes to [method]; your bank may need some days. The corrected invoice is attached. Export your data until [date]: [link]."

**Withdrawal too late**
"Your withdrawal arrived on [date]. The 14 days ended on [date], so this right no longer applies. What you can do: [end the renewal now: link]. If something does not work, tell us what: you have other rights then, with no 14-day limit. [Goodwill offer, if any.] If you disagree: [dispute body]."

**Fault confirmed**
"You are right: [fault]. We fix it by [date], free of charge. If we do not, you can choose a lower price or end the contract with a refund for [period]."

**Reminder before a payment** (trial end, annual renewal)
"On [date] we charge [amount] for [period]. You need to do nothing to continue. To stop: [link], two clicks."

**Do not write:** "unfortunately our policy does not allow", "as a one-time exception" for a legal right, "are you sure you want to lose your benefits".
