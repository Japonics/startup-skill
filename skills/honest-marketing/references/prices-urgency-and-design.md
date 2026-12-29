# Price reductions, "free", urgency and design tricks

Load this in step 4. Before you rely on an article, open it (link here or `official-sources.md`) and note page and day. General information, not reviewed by a lawyer.

## Contents

1. Price reductions
2. The price itself
3. "Free" and free trials
4. Timers, scarcity and activity messages
5. Design that steers people
6. Fake doors
7. What to write in the register

## 1. Price reductions

Directive 98/6/EC Art. 6a: whoever announces a price reduction shows the prior price, and the prior price is the lowest one applied in a period of at least 30 days before the reduction. A percentage or a slogan such as "price highlight" has to be worked out from that prior price too, not from the last price (Court of Justice, C-330/23, Aldi Süd). Member states may set other rules for goods that spoil, for products on the market for less than 30 days, and for a reduction that grows step by step.

**Does it reach a SaaS or an app?** The Commission's guidance (2021/C 526/02, section 1.1) says that this Directive concerns goods, that is movable items, and neither services nor digital content. Price claims for those fall under Directive 2005/29/EC (Art. 6(1)(d): the existence of a specific price advantage). But countries may go further. Poland's act applies the 30-day rule to goods **and services** (act on informing about prices, Art. 4(2)). Germany's and Estonia's rules speak of goods. So:

| You sell | Safe habit |
|---|---|
| physical goods to consumers | the lowest price of the last 30 days next to every announced reduction |
| software or services to consumers | the same, everywhere. It costs a line in a table, meets the stricter countries, and proves that the advantage is real |
| only to companies | no 30-day rule from this Directive. The old price must still have been charged for real |

Practical rules:

- Keep a price history: price, plan, country, from, to. The register points to it.
- "Minus 40%" is calculated from the prior price, not from a list price nobody paid.
- A launch price: a new product has no earlier price of its own, so do not cross one out. Say "Introductory price until [date], then [price]", and raise it on that date.
- A crossed-out competitor's price or recommended price is a comparison, not a reduction. Say so right next to it. The guidance warns that people read a crossed-out price as your own earlier price.
- An annual plan "2 months free" or "save 17%" against the monthly plan: state what it is compared with.
- A permanent sale is not a reduction.
- A code published to everyone is an announcement of a reduction. A real personal discount (after an earlier purchase, or on a customer's birthday) and a lasting loyalty scheme fall outside Art. 6a according to the guidance (section 2.3), but still must not mislead.

## 2. The price itself

- Consumers see the total price with taxes and every unavoidable fee from the first time a price appears (Directive 2005/29/EC Art. 7(4)(c)). An extra "service fee" at the last step is a misleading omission. The UK act treats the total price as information that must be in the invitation to purchase (section 230), and the CMA calls adding unavoidable charges later "drip pricing".
- For businesses, "excluding VAT" next to the price.
- "From [price]" needs a real offer at that price that an ordinary customer can get.
- Usage-based prices: an example bill for a typical user, and what happens at the limit.
- Prices shown to one person on the basis of a profile: this has to be disclosed (`terms-of-service`, and Directive 2011/83/EU Art. 6(1)(ea)).

## 3. "Free" and free trials

Calling a product free when people have to pay anything beyond the unavoidable cost of responding or delivery is always unfair (Annex I no. 20).

- **Free plan:** free without an end. Limits next to the word. If it may end, say so in the terms and tell users in time.
- **Free trial that turns into a paid plan:** next to the button, before any card details: how long, the price afterwards, the date of the first payment, how to stop. Omitting that a trial leads into a subscription can be a misleading omission (guidance section 2.9.6). An honest founder also sends a reminder before the first charge.
- **"No credit card required"** must be true.
- **Free, but for data:** the guidance warns about calling something free without saying how the data is used. If data is the price, say it.
- **"Free consultation"** that is a sales call: call it a call about whether the product fits.
- **Money back:** conditions, period and how to claim, one click away.

`payments-europe` builds the checkout, `terms-of-service` the subscription terms.

## 4. Timers, scarcity and activity messages

Falsely saying that something is available only for a very limited time, or on these terms only for a very limited time, to force a quick decision, is always unfair (Annex I no. 7). The guidance names fake timers and false stock limits. Untrue statements about market conditions or availability fall under no. 18.

| Pattern | Honest if | Otherwise |
|---|---|---|
| Countdown | it runs to one fixed date for everyone, and the offer ends then | remove. A timer that restarts per visitor is false by design |
| "Only 5 places left" | a real limit, counted live, with its reason | give the real reason without a number, or nothing |
| "12 people are looking at this" | measured at this moment, on this product | remove |
| "Anna from Lyon just signed up" | a real event a short time ago, and Anna agreed to be shown | remove |
| "Price goes up on Friday" | it does | remove |
| "Last chance" | there is no next one | remove |

Software cannot run out. If the limit is your own time ("we set up five customers a month by hand"), that is a good reason: say it.

## 5. Design that steers people

"Dark pattern" is not a legal term in Directive 2005/29/EC. The guidance (section 4.2.7) applies the ordinary rules: professional diligence (Art. 5), misleading (Art. 6 and 7) and aggressive practices (Art. 8 and 9), without asking for bad intent. For **online platforms** the Digital Services Act adds a ban on designs that deceive or manipulate or impair free decisions (Regulation (EU) 2022/2065, Art. 25). It does not cover what the unfair practices rules or the GDPR already cover (Art. 25(2)), and micro and small enterprises are generally exempt from that section (Art. 19). A marketplace or community is an online platform; an ordinary SaaS tool or shop usually is not. The rules in Directive 2005/29/EC apply to every company that sells to consumers.

Before a redesign look for an EU act on digital fairness in the [Legislative Observatory](https://oeil.europarl.europa.eu/oeil/en). Found and applicable: add its rules to this list. A proposal only: note it, and do not cite it as law.

Walk through these with the live product:

- [ ] "No" is as visible and as easy as "yes", in the same place, once
- [ ] No guilt in the refusal: "No thanks", not "No, I like losing money"
- [ ] No box ticked in advance, nothing added to the basket (Directive 2011/83/EU Art. 22 for extra payments)
- [ ] No double negatives, no buttons that swap meaning
- [ ] A refusal is remembered. No asking again on every visit
- [ ] Cancelling takes about as many steps as signing up, by the same means, without a call
- [ ] One offer to stay is fine. Three screens of pictures are not
- [ ] The price, the renewal and the notice period are visible before the button
- [ ] Advertising inside a list of results is marked, and so is paid ranking (Annex I no. 11a)
- [ ] The consent banner follows the same rules (`cookie-consent`)
- [ ] An in-app message or an AI assistant that recommends an upgrade says that it is an offer from the company

## 6. Fake doors

A button for something that does not exist yet is allowed as a test if nobody is deceived. The very next screen says that it is not available yet, why the person sees this, and what they can do. No card data, no order confirmation, no invented reviews or dates, and an end when the sample is reached. A price with a "Buy" button leaves a legal risk towards consumers even then; "Notify me", "Join early access" or "Coming soon" near the price is the safer version. `idea-validation` has the rules, the two versions and the texts. In the register the door is a row with an end date.

## 7. What to write in the register

For each price reduction: product, country, new price, lowest price of the last 30 days, where that is recorded, start, end. For each time limit: what ends, when, who switches it off. For each trial: length, price afterwards, where this is shown, reminder yes or no.
