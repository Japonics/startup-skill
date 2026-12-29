# Clause blueprint

For each clause: what it must settle, what the law makes mandatory, and what is unfair or void. Three variants:

- **B2B**: a SaaS or online service sold to businesses.
- **B2C**: a service or digital content sold to consumers.
- **END**: terms for end users of a platform where a business is the paying customer (the people who book, order, apply or log in through the customer's page). They are usually consumers, pay nothing to the platform, and contract for the real service with the business.

Provisions are explained in `references/eu-consumer-law.md` (CRD, DCD, UCTD, Rome I), `references/platform-duties.md` (DSA, P2B, AI Act, Data Act) and `references/country-layer.md` (national rules). Not reviewed by a lawyer.

## How to use it

1. Fill the product facts sheet first (`assets/product-facts.md`). Terms describe what the product does. A clause about a feature, a plan or a process that does not exist is a defect.
2. Pick the variant or variants. One product often needs two documents: B2B for the customer and END for the customer's users. Then load the case for the product type (table at the end).
3. Walk the clauses in order. Skip a clause only by writing why it does not apply.
4. Every number in a clause (days, percentages, months) comes from the facts sheet or is marked `[GAP: ...]`.

## 0. Header and introduction

| Settle | who the terms are for, which product, how they are accepted, where the other document is (terms for the other audience, privacy policy), the date and version |
|---|---|
| Mandatory | terms must be available before the contract and storable (Directive 2000/31/EC Art. 10(3); in Poland UŚUDE art. 8) |
| Avoid | "by using this site you agree": acceptance needs an act at signup or checkout |

## 1. Definitions

Define only terms used more than once: the provider (full legal identity, register number, address, email, and a phone number where consumers are involved, CRD Art. 6(1)(c)), the service, the customer, the user, the account, the price list, content. In B2B define who may be a customer (for example only registered businesses) and how that is checked. Capitalised definitions help lawyers and tire readers: keep the list short.

## 2. The service and who it is for

| Settle | what the service does in two sentences; that it is for businesses only (B2B) or who may use it (age, country); technical requirements; what is forbidden |
|---|---|
| Mandatory | main characteristics, functionality, compatibility (CRD Art. 6(1)(a), (r), (s)) for consumers; technical requirements and the ban on unlawful content in Poland (UŚUDE art. 8 ust. 3) |
| B2B | state that the customer contracts in connection with its business and declares so. Where the law treats some sole traders like consumers (Poland: KC art. 385(5), consumer act art. 7aa), add a carve-out: clauses that conflict with that mandatory protection do not apply to them. Website prices and descriptions are an invitation to contract, if that is how the sales flow works |
| END | say plainly what the platform is and is not: a tool for booking with the business, not the seller of the business's service, not a comparison site if it is none. Minimum age for an account and what a younger person can do with a parent |
| Unfair | restricting an electronically supplied service to residents of one country without a legal reason (Regulation (EU) 2018/302 Art. 4): have the lawyer confirm any country limit |

## 3. Account, trial and conclusion of the contract

| Settle | the exact moment each contract is concluded (trial at signup, paid contract at first payment, a free user contract at accepting an invitation); what is verified (email, phone, company registry); trial length, whether a card is needed, what is limited in the trial, what happens when it ends and after how many days data is deleted, with a warning first; responsibility for credentials and for invited users; how to delete the account |
|---|---|
| Mandatory | technical steps to conclude the contract, correction of input errors, languages, whether the contract is stored (Directive 2000/31/EC Art. 10(1); may be waived between businesses); order button wording and pre-order summary for consumers (CRD Art. 8(2)); confirmation on a durable medium (Art. 8(7)) |
| B2B with invited users | each invited person accepts the terms and gets their own free contract for the login; the customer sets and withdraws their access; a user who is a consumer keeps consumer rights for that free contract, including withdrawal |
| Unfair | a trial that turns into a paid plan without an active step and clear information; deleting data at trial end with no notice |

## 4. Plans, prices and what is included

| Settle | what a plan is charged for (per company, per seat, per location); what is included without extra charge; quotas and what happens when they run out (blocked, charged, carried over); add-ons; how mid-period changes are priced; discounts: who qualifies, how long, on what, once or repeatedly |
|---|---|
| Mandatory | total price with taxes before the order for consumers, and per billing period for subscriptions (CRD Art. 6(1)(e)); personalised pricing disclosed (Art. 6(1)(ea)); a "reduced from" price must refer to the lowest price in the previous 30 days where the Omnibus rule applies |
| B2B | say whether prices are net or gross and show both where small businesses buy |
| Unfair | a price that can be raised without a right to leave (UCTD Annex (l)); "prices may change at any time without notice" |

## 5. Payment, invoices, renewal and non-payment

| Settle | billing period and that it is paid in advance; the payment provider; authorisation to charge renewals; invoices and their delivery; what happens when a renewal fails: grace period in days, restricted access, and that data is not deleted at once; price changes: reasons, notice period, when they take effect, right to terminate before |
|---|---|
| Mandatory, consumers | auto-renewal and the conditions for ending it stated before the order (CRD Art. 6(1)(o), (p)); country rules on reminders and cancellation (France L215-1, Germany § 309 Nr. 9, Netherlands 6:236 j, UK DMCC Act 2024 Part 4 Chapter 2) |
| Good practice | describe the purchase path step by step, including where the customer can still correct data and that the accepted version of the terms is emailed after payment |
| Unfair | automatic renewal with an unreasonably early deadline to object (UCTD Annex (h)); renewal for a new fixed term where national law allows only indefinite renewal with monthly cancellation |

## 6. Running the service: availability, support, changes, integrations, AI

| Settle | what the provider commits to (updates, backups, support hours and first-response time for outages) and what it does not (no uptime percentage unless one is truly offered); planned maintenance; the remedy for a long outage (for example extending the paid period) and whether it is the only remedy; third-party integrations the customer connects itself; AI features: outputs are suggestions that can be wrong, the user checks before publishing, what is sent to model providers; fair-use and content rules for messages sent through the product |
|---|---|
| Mandatory, consumers | conformity for the whole period of a continuous service, with updates (Directive (EU) 2019/770 Arts 7, 8); changes to the service only under Art. 19: reasons in the contract, no extra cost, notice, right to terminate within 30 days if the change hurts |
| Mandatory, AI | people are told that they interact with AI (AI Act Art. 50(1)) |
| AI agents | which actions need approval, limits, stop, log, and who answers for what: `references/case-ai-agent.md` |
| B2B | the provider may develop the service but will not materially cut a paid scope mid-period without consent |
| Unfair | "the service is provided as is" towards consumers; a sole remedy clause applied to consumers; a right to change the service at will (UCTD Annex (k)) |

## 7. Customer content, acceptable use and moderation

Needed whenever users store or publish anything. See `references/platform-duties.md`.

| Settle | who owns the content (the customer) and what licence the provider needs to run the service; what may not be uploaded or sent; what is checked automatically, and that the rest is not reviewed before publication; what the provider may do about violations (refuse, remove, block, suspend sending, suspend the account) and in what order; how the affected person is told and can ask a human to review |
|---|---|
| Mandatory | restrictions and moderation described in the terms, including automated tools and human review (DSA Art. 14(1)); notice and action with the four elements, confirmation of receipt and a reasoned decision (Art. 16); statement of reasons with redress (Art. 17); contact points for authorities and for users with languages (Arts 11, 12) |
| Platforms with business users | grounds for suspension and termination, 30 days' notice before ending the whole service, ranking parameters (Regulation (EU) 2019/1150 Arts 3 to 5) |
| Reviews | if reviews are shown publicly, say whether and how they are verified (UCPD Art. 7(6)) |
| Unfair | a promise to review all content (creates knowledge and liability); removal "at our sole discretion without notice" |

## 8. Personal data and the processing agreement

| Settle | for which data the provider is controller (pointer to the privacy policy) and for which it is the customer's processor; that accepting the terms concludes the processing agreement, where it is annexed or linked; the customer's own duties (legal basis, informing its people, consents for its marketing, where special category data may and may not be entered) |
|---|---|
| Mandatory | a contract under GDPR Art. 28(3) wherever the provider processes personal data for the customer: subject matter, duration, nature and purpose, types of data, categories of people, documented instructions, confidentiality, security, sub-processors, assistance, deletion or return, audits |
| How | do not draft Art. 28 clauses here. Use the `data-processing-agreement` skill and attach its result as an annex with a scope annex and a sub-processor list. The vendor list must be the same one the privacy policy uses |
| END | two sentences: which data the platform controls, which data the business controls, and whom to ask |

## 9. Liability

The clause founders care about most and the one most often void.

| Settle | the general rule (liable under the law, with the limits below); excluded heads of loss; a cap and its base (fees paid in a stated number of months); events outside the provider's control, listed; the customer's own responsibilities (configuration, credentials, exports, record-keeping duties); indemnity for claims caused by the customer's content or missing consents, with notice and a chance to defend |
|---|---|
| Never excludable, anywhere checked | intentional damage (pl KC art. 473 § 2; de § 276(3) BGB; ee VÕS § 106(2)); death or personal injury from negligence (UCTD Annex (a); UK CRA s.65 and UCTA s.2(1)) |
| Consumers | no cap and no exclusion that limits their legal rights for non-performance (UCTD Annex (b); fr R212-1 6°; pl art. 385(3) pkt 2; de § 309 Nr. 7). Write instead what the provider is not responsible for because someone else performs it (the business's service, a third party's payment gateway), and add that nothing limits mandatory consumer rights |
| B2B | a cap is normal in Polish, English-law and many other B2B terms. In German standard terms it is tightly controlled through § 307 BGB, and in Estonia the consumer list is presumed to apply in B2B (VÕS § 44): lawyer |
| Quasi-consumers | carve out sole traders protected like consumers |
| Unfair | "we are not liable for any damages whatsoever"; a cap that also covers intent; indemnity with no notice or control |

## 10. Term, termination, deletion and data return

| Settle | open-ended or fixed; how the customer terminates (in the account and by email), when it takes effect, whether any refund is due for the unused part; how the provider terminates: notice period, and immediate termination only for listed serious breaches; account deletion as a form of termination: what is deleted when, until when it can be undone, how long data can be exported after the end; what is kept by law and for how long; backup cycle |
|---|---|
| Mandatory, consumers | conditions for terminating stated before the contract (CRD Art. 6(1)(o)); online cancellation functions where national law requires them (de § 312k; fr L215-1-1; nl 6:236 o; uk DMCC Act 2024 s. 260); on termination for lack of conformity, refund pro rata and return of the consumer's content in a common format (Directive (EU) 2019/770 Art. 16) |
| Mandatory, cloud services | switching or erasure on request with at most two months' notice, a transition of at most 30 calendar days, at least 30 calendar days to retrieve data, full erasure, lists of what can and cannot be exported, charges (Data Act Arts 25, 29). `references/case-b2b-saas.md` section 4 |
| Consistency | every period here must equal the one in the privacy policy and the processing agreement |
| Unfair | provider may end an open-ended contract without reasonable notice (UCTD Annex (g)); cancellation only by letter or phone when signup was online; data deleted at once at the end, or export only for a fee; keeping prepaid sums when the provider ends the contract without cause (Annex (d), (f)) |

## 11. Complaints

| Settle | where and how to complain; the reply deadline; who may complain; for B2B a time limit for raising billing objections, with exceptions for hidden defects and intent; complaints against moderation decisions, decided by a person who did not take the first decision |
|---|---|
| Mandatory, consumers | complaint handling policy before the contract (CRD Art. 6(1)(g)); national deadlines (Poland: 14 days, silence means acceptance, consumer act art. 7a); remedies for non-conformity cannot be reduced (Directive (EU) 2019/770 Art. 14) |
| END | what is the platform's to handle (the forms, the account) and what belongs to the business (its service, its prices, deposits) |
| Unfair | "complaints only through the dashboard"; a short cut-off period applied to consumers |

## 12. Withdrawal (consumers and quasi-consumers)

| Settle | the 14 days and when they start; every way to withdraw: the online function, email, the form; acknowledgement; refund in 14 days by the same method; for subscriptions the charge for days used, if the express request was collected; for downloads and one-off services the loss of the right, with the three conditions; that a free contract can be withdrawn from at no cost |
|---|---|
| Mandatory | CRD Arts 6(1)(h), (k), 9 to 16; the online withdrawal function (Art. 11a) through the national act; the model form annexed (Annex I(B)), taken from the national act in the document's language |
| B2B | state that businesses have no right of withdrawal, what they have instead (trial, monthly termination), and the carve-out for protected sole traders |
| Unfair | "no refunds"; loss of the right "on login" for a subscription; withdrawal only through a form |

Checkout statements and the form: `assets/checkout-and-withdrawal.md`. Refund amount: cookbook tool `selling-to-consumers`.

## 13. Changes to the terms

| Settle | the reasons that allow a change (new law, new features, security), listed; notice period and channel; the right to leave before the change takes effect; where each version stays available; which version applies to a one-off transaction already made |
|---|---|
| Mandatory | a valid reason stated in the contract and, for open-ended contracts, reasonable notice with the freedom to leave (UCTD Annex (j) and point 2(b)); DSA Art. 14(2) notice of significant changes; P2B Art. 3(2): at least 15 days on a durable medium for business users of platforms; national rules on deemed consent (de § 308 Nr. 5; pl KC art. 384(1)) |
| Unfair | "we may change these terms at any time; continued use means acceptance" |

Details and the evidence to keep: `references/acceptance-and-changes.md`.

## 14. Governing law, courts and out-of-court routes

| Settle | governing law; court for B2B disputes; for consumers the sentence that the choice of law does not take away the mandatory protection of their country, and courts under the general rules; the out-of-court bodies available |
|---|---|
| Mandatory | Rome I Art. 6(2); Brussels I bis Arts 18 and 19; information on out-of-court redress (CRD Art. 6(1)(t)); national duties to name a mediator (France) or to state willingness to arbitrate (Germany, above ten employees) |
| Remove | any link to the EU ODR platform, which no longer exists |
| Unfair | exclusive jurisdiction at the provider's seat for consumers (UCTD Annex (q); pl art. 385(3) pkt 23); mandatory arbitration for consumers; a choice-of-law clause that hides the consumer's home protection (CJEU C-191/15) |

## 15. Annexes

- Model withdrawal form (consumer variants, and B2B where invited users can be consumers).
- Data processing agreement or its scope annex and sub-processor list (B2B), from `data-processing-agreement`.
- Price list or a link to it with its date.
- Service levels, if any are promised.

## Clauses to leave out unless the product needs them

Entire-agreement, severability, assignment, waiver, force majeure as a separate chapter, notices by registered post, US-style warranty disclaimers in capitals, class action waivers, DMCA procedures. Some are harmless, several are void towards European consumers, and each one adds length that hides the clauses that matter. If a B2B lawyer wants them, they go in at review.

## Cases and complete examples

This file is ordered by clause. The case files are ordered by product type: each has a clause map, the decisions to take, the traps and model wording. Use both.

| Clause here | Look also at |
|---|---|
| 3 trial, 12 withdrawal | `case-consumer-app.md`: trials that convert, renewal |
| 6 running the service | `case-api-platform.md`: limits, versions, service levels. `case-ai-agent.md`: actions, approval, models |
| 7 content and moderation | `case-marketplace.md`: sellers, ranking, reasons |
| 9 liability | `case-b2b-saas.md`; `case-ai-agent.md` for actions of an agent; `case-free-beta.md` for free services |
| 10 end and data return | `case-b2b-saas.md` section 4: Data Act switching |

Complete invented examples: `assets/example-terms-b2b-saas.md`, `assets/example-terms-consumer-app.md`, `assets/example-terms-ai-agent.md`.
