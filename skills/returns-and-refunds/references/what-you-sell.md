# What you sell decides which rules apply

Load this at step 1 and step 2. Find the founder's row, then read the notes under it. "CRD" is Directive 2011/83/EU on consumer rights, "DCD" is Directive (EU) 2019/770 on digital content and services, "SGD" is Directive (EU) 2019/771 on goods. National acts carry them out: use `references/country-layer.md` for the wording that binds.

## Contents

1. Do you need this policy at all
2. Who is the customer
3. The table by product
4. Notes: subscriptions and trials
5. Notes: AI credits and usage-based plans
6. Notes: bundles, pre-orders, deposits, lifetime deals
7. Notes: app stores and marketplaces

## 1. Do you need this policy at all

| Situation | What to write | What to leave out |
|---|---|---|
| Nothing is sold and there are no accounts (a landing page, a waitlist) | nothing | the whole policy. Do not publish an empty one |
| A free account, consumers can sign up | how to close the account and get the data; if people give personal data in exchange for the service beyond what is needed to run it, the withdrawal right and conformity rules apply too (CRD Art. 3(1a), DCD Art. 3(1)) | refunds |
| Only businesses can buy, and sign-up enforces it | the B2B policy: what the contract gives, credits, disputes on invoices | withdrawal, model form, withdrawal function, consumer dispute information |
| Consumers can buy, or you cannot tell | the consumer policy for each thing sold | |
| Both | two policies or two clearly separated parts | one text that hedges |

Test sales, paid pilots and a "founder price" are sales. A reservation fee is a payment under a contract. "We are only in beta" changes nothing.

## 2. Who is the customer

A consumer is a private person who acts outside trade, business, craft or profession. The test is what the purchase is for, not the word on the form.

- A checkbox "I am a business" next to a form that accepts anyone is weak evidence. Ask for the company name and tax or VAT number, check it, and refuse the order if it does not fit.
- Sole traders: in Poland they get part of the consumer protection when the contract is not professional in nature for them. See `pl` in the country layer. In other countries ask the lawyer: the scope of "consumer" can be wider than the EU minimum.
- Mixed use (a freelancer who also uses the tool at home) is decided on the facts. The low-cost answer is to give everyone who is not clearly a company the consumer treatment. It costs a few refunds and saves the argument.

## 3. The table by product

"Distance contract" means bought online, by phone or by message. That is the assumption in the whole table.

| Product | Withdrawal right | Clock starts | What the customer owes after withdrawing | What to collect at checkout | Fault rules |
|---|---|---|---|---|---|
| SaaS or app subscription, monthly or annual | 14 days (CRD Art. 9) | day after the contract | days used, pro rata, only with express request and information (Art. 14(3), 14(4)(a)) | request to start now | DCD, whole supply period |
| Trial that turns into a paid plan | 14 days once, from the trial contract, if the price after the trial was clear; otherwise again when payment starts (C-565/22) | day after sign-up | nothing while it is free | price, date of first charge, request to start | DCD |
| Digital content: download, e-book, template, model file, one-time generated asset | exists until lost: consent, acknowledgement and confirmation are all needed (Art. 16(m)) | day after the contract | nothing if one of the three is missing (Art. 14(4)(b)) | consent and acknowledgement in one unticked box, then the confirmation email | DCD, at least two years |
| One-off service: onboarding, audit, call, manual work | lost when fully performed, with information on the right, express consent and acknowledgement (Art. 16(a), C-97/22) | day after the contract | the part done, pro rata | request to start and acknowledgement | national service law; ask the lawyer |
| Event or session booked for a specific date in leisure, catering, transport or accommodation | none (Art. 16(l)) | | | say before the sale that there is no right | |
| Business webinar or course on a date | do not assume Art. 16(l) covers it. Lawyer | | | request to start | |
| Physical goods | 14 days | day after the customer, or someone they named, receives the goods; the last item if delivered in parts (Art. 9(2)(b)) | value lost by handling beyond a test, only if informed (Art. 14(2)) | who pays to send it back | SGD, at least two years |
| Goods made to the customer's specification | none (Art. 16(c)) | | | say so before the sale. Choosing a colour from a list is not a specification | SGD applies in full |
| Hardware with an app or subscription | see section 6 | | | | SGD for the device and the digital part it needs |
| API or prepaid credits, bought by a consumer | treat as a service, see section 5 | day after the contract | see section 5 | request to start | DCD |
| Any of these, bought by a company | none by law | | the contract decides | | the contract and national sales law |

When it is unclear whether something is digital content or a digital service, the service rules on withdrawal apply (Directive (EU) 2019/2161, recital 30, repeated in the Commission's guidance on the CRD). In practice a thing that needs your servers to keep working is a service, and the "no refund once downloaded" box does not work for it.

## 4. Notes: subscriptions and trials

- **Monthly plan.** One contract, one withdrawal right. A renewal in the EU does not open a new one if the customer was properly told about renewal and price at the start. The subscription regime of the United Kingdom goes another way: see `uk` in the country layer.
- **Annual plan.** The days used are a small part of the price, so a withdrawal on day 10 returns nearly everything. Say that to a founder who expected to keep the first month at the monthly price: the Court measures the part against the total price in the contract, by time (C-641/19). A higher "monthly rate for the days used" is not in that formula.
- **Trial that converts.** Before the customer presses the button, show: free until which day, then what price, how often, and how to stop. If that is unclear, the customer gets a second withdrawal right after the trial. The order button must say that ordering leads to payment even when payment comes later (C-400/22 on a duty to pay that depends on a later condition).
- **Free plan, then upgrade.** Two contracts. The paid one has its own 14 days.
- **Withdrawal and cancellation are different things.** Withdrawal undoes the contract and returns money. Cancellation ends it for the future. A policy that mixes them, or a single "cancel" button that only stops renewal, denies the first one.
- **After day 14.** The law gives no general refund for a change of mind. Decide with the founder: end at the period's end, or refund the unused months. Write whichever it is, and keep faults separate (`references/defects-and-complaints.md`).
- **Annual plan ended because of a fault or your own shutdown.** The prepaid rest comes back. No clause can take that from a consumer.

## 5. Notes: AI credits and usage-based plans

This skill found no special EU rule for AI credits. So reason from the general ones, mark the answer as an assumption and put it on the lawyer's list.

- **Classification.** A credit is a prepaid right to a service. The Court refused to treat a report generated by a dating site's algorithm as "digital content" under Art. 16(m) (C-641/19). Expect the same answer for text, images or analyses that your system generates on request: service rules, no instant loss of the right.
- **Withdrawal with unused credits.** Full refund of the unused part. For the used part, collect the express request at checkout. By units looks fair for credits, but the case law measures by time for subscriptions: have the lawyer confirm the measure and write it in the policy.
- **Credits included in a monthly plan.** The whole plan is one service. Apply the subscription rule. If you want to charge for the credits separately, the contract must say expressly that they are supplied in full at the start, for a separate price.
- **Expiry.** Credits that lapse after a short time, with money already taken, risk being an unfair term (Directive 93/13/EEC). Tell the customer before purchase, choose a long period, warn before it ends, and refund paid credits if you close the product.
- **Usage billed afterwards.** Set a spending cap or an alert by default. Most refund requests here are about surprise, not about law. Decide in advance who carries the cost of a runaway agent or a leaked key: a fault of yours is a conformity matter, theirs is goodwill.
- **Failed runs.** Write what happens to credits when a run fails, times out or returns an error. Return them automatically. "Bad output" is harder: promise only what you can test, for example a rerun, and do not exclude the conformity rights.
- **An agent that acts for the user** (books, buys, sends): refunding your fee does not undo what the agent bought from someone else. Say whose contract it is and who refunds that.

## 6. Notes: bundles, pre-orders, deposits, lifetime deals

- **Device plus subscription.** A contract for goods and services together counts as a sales contract (CRD Art. 2(5)), so the clock starts when the goods arrive. If the two are sold as separate contracts, each has its own clock. A contract that is mainly a service with a small physical part may count as a service: lawyer, if the money is large.
- **Course plus printed book, app plus sensor.** Same test. Pick one treatment, the longer clock is the safe one.
- **Pre-order of goods.** The right exists from the order, and the 14 days end only 14 days after delivery. If no date is agreed, deliver within 30 days (CRD Art. 18(1)). If you miss the date, the customer sets a reasonable extra period, then may end the contract and gets all money back without undue delay (Art. 18(2) and (3)). So money from pre-orders is money you may have to return: tell the founder to keep it apart in the cash plan.
- **Pre-order of software that does not exist yet.** A service or content contract from the day of the order. If you do not deliver, the consumer can end it and is refunded within 14 days (DCD Arts 13 and 18). Do not call the payment a donation to avoid this.
- **Deposit.** A deposit for a consumer order comes back in full on withdrawal. "Non-refundable deposit" is true only where no withdrawal right exists, and even then a large one can be an unfair term.
- **Lifetime deal.** The 14 days work as for any service. Write what "lifetime" means (the life of the product, with a minimum period) and what is returned if you close early. Without that, a closure is a dispute with every buyer at once.
- **Gift card.** Needs its own terms: validity (the Netherlands has a legal minimum), what happens to the rest, refunds to the card.

## 7. Notes: app stores and marketplaces

**Selling through an app store.** First find out who the seller is: read the store's current developer agreement and the receipt the customer gets.

- If the store charges the customer in its own name, refund requests go to the store and often you cannot issue the refund yourself. Your policy then names the store, links its refund page, and says you help with faults. Do not promise a refund you cannot make.
- Apple directs customers to its own request page and says that consumer law rights remain; it notes that some purchases in some countries are not billed through Apple. Google says it may refund, and that the developer can also process refunds. Both change: open the pages in `references/sources.md` and say when you read them.
- If you sell the same plan on the web, you are the seller there, with every duty in this skill. The policy needs both parts, so that the customer finds the right route in one step.
- Store rules, in-app purchase and the seller question in detail: `app-store-launch`.
- The receipt decides when a customer asks. Ask them for it before you argue.
- A merchant of record on the web works the same way: it is the seller, so its refund terms bind first. See `payments-europe`.

**Selling on a marketplace.** You are the seller unless the operator says it is. You give the policy, the refund and the legal guarantee. The marketplace's own guarantee comes on top, not instead.

**Running a marketplace.** Before a consumer is bound, tell them whether the seller is a trader or a private person, that consumer rights do not apply if the seller is private, and who does what (CRD Art. 6a(1)). If your page makes it look as if you are the seller, you risk being treated as one. Decide who refunds your service fee when an order is undone, and write it in both the buyers' and the sellers' terms (`terms-of-service`).
