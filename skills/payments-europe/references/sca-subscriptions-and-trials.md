# Strong customer authentication, subscriptions and trials

Load this for step 6 when the product has a subscription, a free trial, a saved payment method or direct debit.

## Strong customer authentication in one page

Strong customer authentication (SCA) is the extra step in which the payer proves who they are with two factors, for example a banking app approval. It comes from the EU's second Payment Services Directive (PSD2), [Directive (EU) 2015/2366](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32015L2366) Art. 97, and the detailed rules are in [Delegated Regulation (EU) 2018/389](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32018R0389). Look on both pages whether they are still in force or replaced. It is applied by the customer's bank. For cards the step is usually 3-D Secure.

Stripe's summary of when it bites: the business is in the EEA or serves EEA customers and accepts cards. The United Kingdom has its own equivalent rules.

What a founder needs to know:

- **You do not build it.** A hosted payment page or the provider's current payment components trigger authentication when the bank asks for it. Home-made card forms and old integrations fail here.
- **The bank decides.** Exemptions exist, but the customer's bank may still ask for authentication. Design every payment so that it can be authenticated.
- **A payment that needs authentication and does not get it is declined.** That is a lost sale or a failed renewal, so the flow after a decline matters.

Exemptions in the regulation, for orientation. The amounts are part of the legal text: check the consolidated version. The provider requests an exemption, the bank grants it:

| Exemption | Rule | Article |
|---|---|---|
| Low value | a small remote payment. Read the limits per payment, in total and in number since the last authentication in the article | 16 |
| Recurring, same amount, same payee | authentication when the series is set up or changed; later payments in the series are exempt | 14 |
| Low risk | the payment provider's fraud rate is under the reference rate for the amount band. The Annex sets the bands and rates | 18 and Annex |
| Trusted beneficiary | the payer has put the business on a list at their bank | 13 |
| Secure corporate payments | dedicated processes available only to non-consumers | 17 |

Payments started by the business when the customer is not present, under an agreement made earlier, are treated differently: the customer authenticates once when agreeing, and later charges are "merchant-initiated". Stripe's documentation says such charges need a mandate from the customer and gives sample wording. If the bank still declines, the payment needs the customer back.

Liability: a card payment authenticated with 3-D Secure generally shifts fraud liability to the card issuer. That shift does not apply when an exemption was used.

## Subscriptions

**At sign-up.** The customer is present. Authenticate the first payment, or the saved payment method if nothing is charged yet. Show before the button: the price per period including tax, the period, that it renews, the minimum term if any, and how to cancel (see `references/checkout-law-and-texts.md`).

**Renewals.** Fixed amount: covered by the recurring exemption or treated as merchant-initiated. Variable amount (usage, seats, upgrades): the recurring exemption in Art. 14 is for the same amount, so expect more renewals to need the customer. Tell customers what a change of plan will cost and collect it while they are present.

**When a renewal fails.** Decide in advance and write it down:

1. How many retries, over how many days.
2. The email that asks the customer to confirm the payment or update the method, with a link to a page where authentication can happen.
3. What happens to access meanwhile, and when the subscription ends.
4. No silent re-charging after the customer has cancelled.

SEPA Direct Debit avoids expired cards in the euro area, at the price of reversals.

**Changes.** A price rise or a change of period is a change to the contract and to the series: tell customers in advance, in the way the terms and consumer law require, and expect authentication to be asked for again.

**Cancelling.** Make it at least as easy as signing up. Germany requires a cancellation button on the website for consumer subscriptions (§ 312k BGB). EU law requires an online withdrawal function for contracts concluded online, through national law ([Directive 2011/83/EU](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32011L0083) Art. 11a; country check in `returns-and-refunds`). The two are separate buttons. Details in `references/checkout-law-and-texts.md`. Confirm a cancellation at once by email, with the date the contract ends.

## Free trials

Two designs, with different consequences.

| | Trial without a payment method | Trial with a payment method taken up front |
|---|---|---|
| Sign-up | fewer steps, more sign-ups | fewer sign-ups, more of them serious |
| Authentication | at conversion, with the customer present | at the start, on the saved method |
| At the end | the customer chooses to pay | the customer is charged unless they cancel |
| Risk | few convert | complaints, disputes and consumer-law exposure if the charge surprises people |

If a payment method is taken up front:

- State before the button what will be charged, when, and how to cancel before then. For consumers this is the same pre-contract information as any paid order (Consumer Rights Directive Art. 6 and 8(2)).
- Authenticate the method at sign-up, so that the first charge at the end of the trial has the best chance of going through.
- Send a reminder before the trial ends. Look up when the provider's own reminder and its event (`trial_will_end` at Stripe) go out and whether that suits the length of your trial. A merchant of record may send these emails itself. Card networks have their own rules for trials: Stripe's documentation has a page on trial compliance, which this skill did not open. Read it before launch.
- Make cancelling during the trial one obvious step.
- The consumer's 14-day withdrawal period starts when the contract is concluded, which is normally the sign-up, not the first charge. If the price after the trial was not made clear at sign-up, a new right arises when payment starts (Court of Justice, C-565/22). `returns-and-refunds` has the detail.
- A clear statement descriptor, so that the first real charge is recognised.

If the trial ends with no payment method, decide what happens: Stripe lets the subscription cancel, pause or create an invoice.

For an early product the simpler design is usually better: no payment method up front, a person who talks to every trial user, and a payment link at the end.

## SEPA Direct Debit

From Stripe's documentation, https://docs.stripe.com/payments/sepa-debit . Other providers follow the same scheme rules.

- **Mandate.** Collect the customer's name and IBAN, and their acceptance of a mandate that authorises the debit. Use the provider's mandate text and keep the record. Stripe supports the Core scheme, not the business-to-business scheme.
- **Notice.** Tell the customer before each debit. The standard is at least 14 calendar days. A shorter time has to be agreed in the mandate: read what the provider allows.
- **It is slow.** Wait for the provider's confirmation, several business days later, before treating a payment as successful. Do not ship something expensive on day one.
- **Reversals.** The customer can have a debit returned for 8 weeks without giving a reason, and for up to 13 months if it was unauthorised. There is no evidence stage: the bank's decision is final. A dispute can deactivate the mandate.
- **Fees.** Usually a fixed amount per payment, and separate, higher charges for a failed and for a disputed one. Compare all three lines.
- **Limits.** Providers set a maximum per transaction and a lower weekly limit for new accounts. Ask before a launch.
- **Who can pay.** Customers with accounts in the SEPA countries.

Good for subscriptions to customers who know the company. Poor for a first purchase by a stranger.

## Saved cards and one-click purchases

- Ask for consent to save the method and say what it will be used for.
- Later payments with the customer present can be authenticated when the bank asks.
- Later payments without the customer need the agreement described above.
- For cards saved long ago or taken over from another provider, ask whether the agreement still counts or the customer must authenticate again.

## United Kingdom

The UK applies its own strong customer authentication rules and its own consumer law. Cards behave much the same in practice. Do not copy EU legal references into UK texts: check each with a UK source or lawyer. Consumer subscriptions have their own chapter in the [Digital Markets, Competition and Consumers Act 2024, Part 4 Chapter 2](https://www.legislation.gov.uk/ukpga/2024/13/part/4/chapter/2), with [SI 2026/1275](https://www.legislation.gov.uk/uksi/2026/1275/made): reminders before payments, an online exit, and a second cooling-off period after a trial or a long renewal. Check on that page whether it has started and for which contracts. `returns-and-refunds` has the outline.

## What to write into the decision

- Which payments happen with the customer present and which without.
- The mandate or agreement wording, taken from the provider.
- The trial design and the reminder schedule.
- The failed-payment plan.
- How to cancel, in clicks.
- Which of these rest on the provider's defaults and which the founder must build.
