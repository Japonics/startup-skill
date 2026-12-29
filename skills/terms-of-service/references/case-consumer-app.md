# Reference case: consumer app with a subscription

This case is drawn from several public documents of this type and names none of them on purpose. The model wording is our own. It is not a text to publish: adapt it to the product facts and have a lawyer in each country of sale review it.

Complete worked example: `assets/example-terms-consumer-app.md`. Law in detail: `references/eu-consumer-law.md`.

## 1. What this type is

A private person installs an app or opens a website, often uses a free tier or trial, then pays monthly or yearly. Payment runs through your own checkout, or through an app store. Mandatory law decides most of the content: the terms cannot take rights away, they can only explain them and set fair rules for the rest.

The first question is **who the consumer contracts with**. With your own checkout it is you. In an app store the store may process payment, cancellation and refunds under its own agreement: read the current developer agreement and describe exactly what the user sees. You remain responsible for your app and for what you promise about it.

## 2. Clause map

| Clause | Good documents | Weak documents | Why it matters | Provision |
|---|---|---|---|---|
| Identity | Company name, address, email, register at the top | A brand name and a web form | Mandatory before the contract | CRD Art. 6(1)(b), (c); Directive 2000/31/EC Art. 5 |
| Free tier | Treated as a contract, with its own ending | "Free, so no obligations" | Paying with personal data brings conformity and withdrawal rules | Directive (EU) 2019/770 Art. 3(1); CRD Art. 3(1a) |
| Trial that converts | Price, date of first charge and how to stop it, shown before the trial starts and again before the charge | Details behind a link, a card field and "start free" | Without clear information at the start, the consumer can withdraw again when the paid period begins | CJEU C-565/22 |
| Order button | Words that say paying, summary right above it | "Continue", "Start now" | The consumer is not bound | CRD Art. 8(2) |
| Renewal | Renews for an open period with a short notice, reminder before a yearly charge | Renews for another year unless cancelled by an early date | Void in several countries | de § 309 Nr. 9 BGB; fr L215-1; UCTD Annex (h) |
| Withdrawal | 14 days, online function, acknowledgement, refund within 14 days, pro rata only after an express request to start | "No refunds", loss of the right at login, a longer refund period than the law allows | The wrong text can add up to 12 months to the period | CRD Arts 9 to 14, 11a, 16 |
| Cancellation | In the account, as easy as buying, access until the paid period ends | Email to support, hidden date, survey before the button | National cancellation functions | de § 312k BGB; fr L215-1-1; country layer |
| Quality | Service matches its description, updates for the whole period, repair then price reduction or exit | "As is", "use at your own risk" | Conformity cannot be waived | Directive (EU) 2019/770 Arts 7, 8, 14, 22 |
| Change of the service | Listed reasons, no extra cost, notice, 30 days to leave | "We may change or stop any feature" | A change outside the rule is a breach | Directive (EU) 2019/770 Art. 19 |
| Price change | Notice, effect from a later period, right to leave before | New price applies unless you object | Unfair without a right to cancel | UCTD Annex (l), point 2(b) |
| Discontinuing the app | Notice, export, refund of the unused prepaid period | Ends any time, prepaid money lost | Unfair | UCTD Annex (f), (g) |
| Liability | Says what you answer for; no cap | A cap of a token sum | Does not bind, and signals a copied text | UCTD Annex (a), (b) |
| User content | Narrow licence that ends with deletion, rules, reporting route | Permanent, transferable licence to everything | Unfair and frightening | DSA Arts 14, 16, 17; Directive (EU) 2019/770 Art. 16 |
| Minors | Minimum age that fits the product and the consent age for data | "By using this you confirm you are 18" for a product aimed at teenagers | Capacity to contract is national law | national civil code; GDPR Art. 8; DSA Art. 14(3) |
| Law and courts | Company's law plus the protection of the home country; courts by general rules | Exclusive court at the company's seat, arbitration, class waiver | Does not bind | Rome I Art. 6(2); Brussels I bis Arts 17 to 19 |

## 3. Decisions the founder must make

1. **Own checkout, app store, or both.** Write one path per channel. If both, say which rules on payment and cancellation apply to which purchase.
2. **What happens on withdrawal.** Charge for the days used, which needs an express request to start and correct information, or refund in full, which is simpler and often cheaper than a dispute.
3. **Trial with or without a card.** Without a card there is nothing to warn about.
4. **Renewal after a yearly period.** An open-ended renewal with one month's notice works in more countries than another fixed year.
5. **Goodwill refunds.** A voluntary refund promise sits next to the legal right and never replaces it. See `returns-and-refunds`.
6. **Which countries.** Each country you direct the app at adds its language, its labels and its forms.
7. **What the app may never be used for.** Health, finance and advice claims can move the product into regulated territory. See `regulated-product-check`.

## 4. Traps

- **A subscription is not a download.** The exception for digital content (CRD Art. 16(m)) does not remove the right of withdrawal from a running digital service.
- **One right of withdrawal for a trial that converts, but only if you were clear.** The Court of Justice held in C-565/22 that the consumer has the right once for a free trial that turns into a paid subscription, provided they were told clearly, comprehensibly and explicitly at the start that payment follows. If not, the right arises again when it does.
- **The confirmation must contain the text.** A link to a web page is not a durable medium (CJEU C-49/11). Send the terms in the email body or as an attachment.
- **The button duty covers conditional payment too** (CJEU C-400/22).
- **A deviation from normal quality** ("works offline only on some phones") needs separate, express acceptance at the time of the contract, not a line in the terms (Directive (EU) 2019/770 Art. 8(5)).
- **People who bought a business plan for themselves** do not lose consumer protection because a form says so.
- **Software is a product.** Directive (EU) 2024/2853 makes makers of software, AI systems included, liable for defective products placed on the market after the day named in its Art. 2(1), and no contract can exclude that towards the injured person (Art. 15). Destroyed private data counts as damage (Art. 6(1)(c)).
- **Data Act switching rules can reach consumers.** A "customer" under Regulation (EU) 2023/2854 can be a natural person (Art. 2). If the app is in substance online storage or another cloud service, check `case-b2b-saas.md` section 4 too.
- **Extra paid options** need their own active choice. Pre-ticked extras must be refunded (CRD Art. 22).

## 5. Model wording for the clauses specific to this type

> **Free trial.** The trial lasts [number] days and costs nothing. It starts on the day you confirm it. On [date shown at checkout] it becomes a paid subscription at [price] per [period], unless you cancel before. You see the date and the price before you start the trial, and we remind you by email [number] days before the first charge.

> **Renewal.** After the first [period] the subscription continues for an indefinite time. You can end it at any time with effect from [the end of the current month / one month's notice]. We refund any amount paid for the time after the end.

> **If you change your mind.** You can withdraw from the contract within 14 days of concluding it, without giving a reason. Use the function "[national label]" in [place], write to [email], or use the form in the annex. We confirm receipt by email at once and return your payment within 14 days, by the method you used. If you expressly asked us to start the paid service within those 14 days, we may keep the part of the price that matches the days until you withdrew.

> **How to cancel.** Settings, Subscription, Cancel. You do not have to give a reason or talk to us. You keep access until the end of the period you paid for.

> **What you can expect from the app.** The app does what we describe on the offer page and what you can reasonably expect from an app of this kind, for as long as your subscription runs. We supply the updates, including security updates, that this requires. If something is wrong, tell us: we fix it free of charge within a reasonable time. If we do not, you can ask for a lower price or end the contract, as the law of your country provides.

> **Changes to the app.** We may change the app to [adapt it to a new technical environment, meet a legal duty, close a security gap, or add functions]. A change costs you nothing. If it affects your use to your disadvantage in more than a minor way, we write to you at least [number] days before with what changes and when. You can then end the contract free of charge within 30 days of our message or of the change, whichever is later, and we refund the unused part.

> **If you bought through an app store.** The store charges you and handles [cancellation and refunds] under its own terms. Your legal rights against us as the provider of the app stay the same.

## 6. Provisions to open

C-565/22: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:62022CJ0565 . C-400/22: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:62022CJ0400 . C-49/11: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:62011CJ0049 . Product liability: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024L2853 .
