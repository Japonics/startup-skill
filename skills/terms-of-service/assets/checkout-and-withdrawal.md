Status: draft. Not reviewed by a lawyer. Do not publish, sign or file before review.

# Checkout statements and withdrawal pack (consumers)

Fill for each country you sell to. Take the wording from that country's act in its language: the phrases below are English descriptions of what each element must say, not text to ship. Provisions: `references/eu-consumer-law.md` sections 2 to 4.

## 1. Which case are you

| What you sell | Right of withdrawal | What you must collect at checkout |
|---|---|---|
| subscription to a digital service | 14 days from the contract | express request to start now, so that days used can be charged |
| download or digital content delivered at once | lost once delivery starts, if all three conditions are met | express consent to start now; acknowledgement that the right is lost; confirmation on a durable medium |
| one-off service delivered in full within 14 days | lost once fully performed | express consent to start; acknowledgement that the right ends when the service is fully performed |
| free account (paid with nothing, or with personal data) | 14 days, at no cost | nothing extra; offer the withdrawal function |

## 2. Elements on the checkout page

| Element | Must say | Your wording in [language] | Unticked? | Logged as |
|---|---|---|---|---|
| summary directly above the button | what is bought, total price per period with tax, duration, renewal, how to end | | n/a | |
| order button | that ordering means paying, in the country's established phrase | | n/a | |
| terms acceptance | link to the terms, active step | | yes | |
| start request (subscription or service) | "I ask you to start before the 14 days have passed; if I withdraw I pay for the time used" | | yes | |
| loss acknowledgement (download or fully performed service) | "I agree that delivery starts now and I know I lose my right of withdrawal" | | yes | |
| marketing consent, if asked | separate purpose, optional | | yes | |

## 3. Confirmation email (durable medium)

- [ ] sent at once, before the service starts
- [ ] contains the contract details and the pre-contract information, or the terms as accepted (attached or in the body)
- [ ] repeats the statements the customer made at checkout
- [ ] contains the withdrawal instructions and the model form, or says no right exists and why
- [ ] says where the withdrawal function is

## 4. Withdrawal function (CRD Art. 11a, where applied)

| Requirement | Where in the product | Done? |
|---|---|---|
| labelled with the country's phrase for "withdraw from contract here" | | |
| visible and reachable for the whole withdrawal period | | |
| asks only for name, contract identification and where to send the confirmation | | |
| a second step labelled "confirm withdrawal" | | |
| acknowledgement on a durable medium with content, date and time | | |
| mentioned in the pre-contract information | | |

Country labels confirmed on 2026-12-24: Germany "Vertrag widerrufen" and "Widerruf bestätigen" (§ 356a BGB); Estonia "Taganen lepingust" and "Kinnitan taganemise" (VÕS § 56⁴). The directive's own words, read on 2026-12-25: French "renoncer au contrat ici" and "confirmer la rétractation"; Dutch "hier de overeenkomst herroepen" and "herroeping bevestigen" (the Dutch act prescribes no words); Polish "odstąp od umowy tutaj" and "potwierdź odstąpienie od umowy" (also in the Polish draft act, not yet law). For other countries take the label from the national act. Page pattern: `withdrawal-function.html` in the `returns-and-refunds` skill.

## 5. Model withdrawal form

Take the text from Annex I part B of the national act of the consumer's country. Its fields: addressee (your name, geographical address, email); the statement of withdrawal naming the service; ordered on; consumer's name; consumer's address; signature only if on paper; date. State that using the form is optional.

## 6. Refund

- within 14 days of the withdrawal, same payment method, no fee
- for a subscription with a recorded start request: `python3 scripts/cookbook_tool.py run selling-to-consumers price=<paid> period=<days paid for> used=<days since contract> informed=1 asked=1`
- without the withdrawal information or without the start request: refund in full
