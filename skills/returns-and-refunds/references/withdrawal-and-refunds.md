# Withdrawal and refunds: how the mechanics work

Load this at steps 3 and 4. Articles are from Directive 2011/83/EU (CRD) unless another act is named. The country layer says where national law differs. The clauses of the terms and the full list of pre-contract information are in the `terms-of-service` skill; this file is about running it.

## Contents

1. The 14 days, counted
2. What the customer has to do
3. The online withdrawal function
4. The refund: how much
5. The refund: when and how
6. Goods coming back
7. The account and the customer's content
8. Partial refunds, credits and vouchers
9. Chargebacks and direct debit
10. Invoice, VAT and bookkeeping
11. What the policy must not say

## 1. The 14 days, counted

- The day of the event (contract, delivery) is not counted. The next day is day 1 (Regulation 1182/71 Art. 3(1)). Weekends and holidays inside the period count.
- If day 14 is a Saturday, a Sunday or a public holiday, the period ends with the next working day (Reg. 1182/71 Art. 3(4), which the Commission's CRD guidance applies). Which holidays count is a national list. The policy need not explain this. Your support team has to know it.
- If the customer was not told about the right, 12 months are added (Art. 10(1)). If you tell them later within those 12 months, 14 days run from that day (Art. 10(2)). So the first repair of a missing notice is to send it now to everyone who bought in the last year. Ask the lawyer before the mailing.
- Run `scripts/refund_calc.py deadline` instead of counting by hand.

## 2. What the customer has to do

Any clear statement works: an email, a chat message, the model form, the online function (Art. 11(1)). No reason is needed. You may not demand your form, a phone call or a ticket. Sent before the end of the period means in time, even if you read it later (Art. 11(2)). The customer has to be able to show that they sent it, so confirm receipt every time.

"I want my money back" on day 6 is a withdrawal, even if the word is missing. Train whoever reads the inbox.

## 3. The online withdrawal function

Article 11a CRD (inserted by [Directive (EU) 2023/2673](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023L2673)): whoever lets consumers conclude a distance contract through an online interface must also let them withdraw through it.

**Is it yours?** Ask in this order:

1. Was the contract concluded through a website or an app, with a consumer? If not (B2B, phone, a paper form), no duty.
2. Does a right of withdrawal exist for this product? If an exception of Art. 16 applies from the start, no function for it. If the right is only lost later (a download, a service fully performed), keep the function and decide on each statement.
3. Which country's law protects the customer? The directive works through national acts. Open the article in `country-layer.md` and check that it applies to contracts made on that day. For a country not listed, look for the national act among the [transposition measures on EUR-Lex](https://eur-lex.europa.eu/legal-content/EN/NIM/?uri=CELEX:32023L2673).
4. No national act found? The section on Poland in `country-layer.md` says what a late country means. Build the function in any case.

It covers all such contracts, subscriptions, downloads and goods alike, not only financial services, although the directive that added it is about them (recital 37). Free contracts paid for with personal data count too where the withdrawal right does (Art. 3(1a)). The seller is responsible, not the platform it sells through: ask a marketplace or a shop system how it provides the function. The United Kingdom is outside the EU and has no such duty.

What to build (a finished pattern without scripts, with the texts in English, Polish and German, is in `assets/withdrawal-function.html`):

| Step | Requirement | Practical choice |
|---|---|---|
| 1. The entry (Art. 11a(1)) | labelled "withdraw from contract here" or words just as clear, easily legible, prominently displayed, easily accessible, continuously available during the whole withdrawal period | a link in the footer and in account, billing; a link in the order confirmation |
| 2. The statement (11a(2)) | the customer gives or confirms name, the contract, and where to send the confirmation | logged-in users: prefill all three. Guests: name, order number, email. Nothing more |
| 3. The confirmation (11a(3)) | a second button labelled only "confirm withdrawal" or words just as clear | no survey, no offer to stay before it |
| 4. The receipt (11a(4)) | sent without undue delay on a durable medium, with the content, date and time of the statement | an automatic email |

Details that decide whether it passes:

- The page is reachable without the app if the contract was made on the web, and without logging in if the buyer may have no account.
- It works on the last day at 23:50: a statement submitted before the period ends is in time (Art. 11a(5)). It also works after the customer has cancelled the renewal.
- It may offer withdrawal from part of an order, if you allow that.
- It exists next to the other routes, it does not replace them. An email, a letter or the model form stays valid (Art. 11(1)).
- The information before the contract says that the function exists and where (Art. 6(1)(h)).
- It is a different thing from the national cancellation button for subscriptions. A German consumer SaaS needs both.
- If you cannot tell whether an order is still in time, accept the statement, send the receipt, then check. A page that says "too late" by mistake is worse than one refused later with a reason.

**Three functions that founders mix up:**

| Function | What it does | Where the rule is |
|---|---|---|
| withdrawal function | undoes the contract within the withdrawal period, money comes back | CRD Art. 11a, national act |
| online form for withdrawal | an offer of the trader, the model form on the site, with a receipt | CRD Art. 11(3), voluntary |
| cancellation button | ends a running subscription for the future | national law only, for example § 312k BGB in Germany and L. 215-1-1 in France |

If the function is missing, the right itself remains: the customer withdraws by any clear statement. What the seller risks (a fine, a warning letter, a longer period because the information of Art. 6(1)(h) was incomplete) is national law: read the penalty rules and ask the lawyer.

National articles and labels: `references/country-layer.md`.

## 4. The refund: how much

| Case | Refund | Article |
|---|---|---|
| Subscription, express request and information recorded | price minus price x days used / days paid for | 14(3) |
| Subscription, request or information missing | everything | 14(4)(a) |
| Part delivered in full at the start, for its own price expressly in the contract | that price is kept, the rest pro rata | C-641/19 |
| Digital content, one of the three conditions missing | everything | 14(4)(b) |
| Digital content, all three met | nothing under the withdrawal right | 16(m) |
| Service fully performed, customer informed of the right, express request and acknowledgement recorded | nothing | 16(a) |
| Service fully performed, but no record that the customer was informed of the right | everything | 14(4)(a)(i), 14(5); [C-97/22](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62022CJ0097) |
| Goods | price plus outbound delivery at the cheapest standard rate, minus lost value if you can show it and had informed the customer | 13(1), 13(2), 14(2) |

The request and the information are only worth something if you can show them later: text version, time, order. Without the record, calculate as if they were missing.

If the agreed price is excessive, the part is measured by market value (Art. 14(3)). The Court looks at what other customers paid you and at comparable services.

No handling fee, no processing fee, no deduction for the payment provider's cost. If your provider keeps its fee on a refund, you carry it. Put the loss into the price, not into the refund.

## 5. The refund: when and how

- Within 14 days of the day you were told of the withdrawal (Art. 13(1)). The bank's own time comes after that, so pay early.
- By the same payment method. Another method only with the customer's express agreement and at no cost to them.
- Card replaced or account closed: ask the customer for another method in writing, and record the request.
- Never as credit or a voucher by default. Only if the customer paid with one or expressly accepts it.
- Goods: you may hold the refund until the goods are back or the customer shows proof of sending, whichever is first, unless you offered to collect them (Art. 13(3)). Once they are back and the 14 days are over, pay the same day, or on the next working day if banks are closed.
- Related contracts end too, for example a paid add-on or insurance tied to the order (Art. 15).

## 6. Goods coming back

- The customer sends them within 14 days of telling you (Art. 14(1)).
- The customer pays the return only if you said so before the contract. If the goods cannot go by normal post, the notice has to give the cost. If you said nothing, you pay.
- They may unpack and try the goods as in a shop. Lost value beyond that can be deducted. Missing original packaging is not on its own a reason to refuse.
- Inspect on arrival, photograph, decide within the refund period. Do not send a deduction without the evidence.
- Hygiene seal broken, sealed software or recordings opened: no withdrawal right, if you said so and the seal was real (Art. 16(e), (i)).
- Devices with an account: tell the customer how to remove their data and unlink the device before sending it. Wipe it yourself anyway.

## 7. The account and the customer's content

After a withdrawal you may close the account (Art. 13(8)) and the customer stops using the service (Art. 14(2a)). Before that:

- on request, give back content they made or uploaded, other than personal data, free of charge, in a common machine-readable format and within a reasonable time (Art. 13(6), 13(7));
- stop using that content yourself, with four narrow exceptions (Art. 13(5)). For an AI product this includes training and examples: check that the pipeline can leave it out;
- personal data follows the GDPR and your privacy policy, not this policy. Invoices stay as long as tax law says.

A practical order: confirm, offer the export with a date, refund, close.

## 8. Partial refunds, credits and vouchers

- A price reduction for a fault is a right with its own measure: the value of what was delivered against what was promised, for the time it was wrong (`references/defects-and-complaints.md`).
- Goodwill is your choice. Write who may give it and up to what level, so that two customers with the same case get the same answer.
- Say in the message which one it is. "As a goodwill gesture" for something the law requires is misleading, and presenting a legal right as a special offer is on the EU blacklist (Directive 2005/29/EC, Annex I, point 10).
- A discount to stay is allowed if it comes after the withdrawal is confirmed and does not delay it.
- Items bought with a bundle price: write before the sale how a partial return is priced.

## 9. Chargebacks and direct debit

- A chargeback comes from card scheme rules and the customer's bank. It runs next to consumer law. Losing one does not prove you were wrong, and winning one does not end the customer's legal claim.
- When one arrives: do not refund as well before you know the status, or you may pay twice. Read your provider's page on disputes for the response time and the fee and note when you read it.
- Evidence worth keeping: order page version, the statements at checkout, confirmation email, log of use, the refund answer.
- SEPA direct debit: for authorised collections the payer can ask the bank for a refund without a reason for eight weeks (Directive (EU) 2015/2366 Arts 76 and 77). Do not treat a monthly direct debit as final before that.
- The cheapest defence is a visible refund route and a clear name on the bank statement. Provider set-up belongs to `payments-europe`.

## 10. Invoice, VAT and bookkeeping

The mechanism, for the accountant to confirm in the founder's country:

- When a sale is undone or its price is reduced afterwards, the taxable amount goes down under national conditions (Directive 2006/112/EC Art. 90). In practice: a credit note or a corrected invoice that names the original one.
- A refund in the payment panel does not correct the books. Someone has to issue the document, and it must fall in the right period.
- Sales declared through the One Stop Shop: corrections of an earlier period go into a later return, with the period and the country. The Commission describes this on its OSS page (see sources).
- If a merchant of record is the seller, it corrects the VAT towards the customer; you correct what you invoice to it.
- Annual plans: the money is not all income on the day it arrives, and some of it can go back. Keep a line for expected refunds in the cash plan (`runway-and-unit-economics`).
- Cash register duties, invoice formats and e-invoicing differ by country and change: ask, do not guess.

Ask the accountant three things: which document for a full and for a partial refund, in which period, and what to keep as proof.

## 11. What the policy must not say

- "All sales are final" or "no refunds" to consumers, unless every product falls under an exception, and even then faults stay.
- "Refunds are at our discretion" for anything the law gives.
- "Contact us first" as a condition of withdrawing.
- "Refund in credits only".
- "Open boxes are not accepted".
- "Withdrawal right waived" by a line in the terms. The loss of the right needs its own act at checkout.
- A link to the EU's ODR platform. It no longer exists (Regulation (EU) 2024/3228).
- "14-day money-back guarantee" as a selling point when it only repeats the law. Offer 30 days and it is a real promise, then keep it.
