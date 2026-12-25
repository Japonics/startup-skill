# Testing the price and raising it

Load this for step 9.

## Contents

1. What counts as a test
2. The log
3. Rules for raising the price with small numbers
4. Reading the results
5. Raising prices for existing customers
6. Testing on a page
7. What not to do

## 1. What counts as a test

Only one thing confirms a price: someone paying it. In order of strength:

| Evidence | Strength |
|---|---|
| Paid the invoice, and paid again the next period | strongest |
| Paid once, or prepaid | strong |
| Signed an order or contract | good |
| Gave a start date and asked for the invoice details | fair |
| Said "that sounds reasonable" | weak |
| Answered a survey about what they would pay | do not use |

A test is a qualified buyer hearing one specific price and doing something. "Qualified" means they have the problem, could pay, and can decide or get a decision. Reactions from people who are not qualified tell you about your targeting, not your price.

## 2. The log

Use `assets/price-test-log.md`. One row per qualified buyer who heard a price. Columns: date, who (role, company type, country, no names), price quoted and unit, what was included, their first reaction in their words, outcome (paid, signed, pending with date, declined), reason for a decline (price, timing, fit, authority, competitor, unknown), days from quote to decision.

Keep the first reaction word for word. Keep "declined on price" separate from other declines: Tom Blomfield's rule is about deals lost solely on price, and most early losses have other causes.

## 3. Rules for raising the price with small numbers

The two Y Combinator rules:

- Kevin Hale: raise the price in steps of about 5% and keep going until about 20% of deals are lost. He adds that a confident founder can take bigger steps.
- Tom Blomfield: if you have no better basis, start near what similar tools cost and raise the quote by about 50% for each new customer, until more than about 25% of potential deals are lost purely on price. If every deal closes at once, the price is almost certainly too low.

Both are stated in percentages that need dozens of deals to measure. A founder with eight conversations cannot observe "20%". Translate them into counts:

| Situation in the log | Action |
|---|---|
| The last 3 qualified buyers accepted without any price resistance | raise the quote for the next new buyer. Step: 10% to 25% for prices already tested on several customers; up to 50% if the price was a guess and nobody has hesitated |
| Some hesitation, most still buy | hold for the next 5 buyers |
| About 1 in 4 or 5 qualified buyers declines on price alone, the rest buy | the price is about right for now. Hold |
| 2 of the last 5 or more decline on price alone | check the value equation and the segment first. If both hold, step back to the last price that sold |
| Everyone declines, for mixed reasons | not a price problem. Look at the offer, the segment and who is being talked to |

Why bigger steps than Hale's 5%: with a handful of customers a 5% change is invisible and teaches nothing. With hundreds of self-serve customers, 5% steps make sense.

Change one thing at a time. If the price and the package change together, the result cannot be read.

Fairness: quote the same price to similar buyers in the same period. Raising the quote from one customer to the next over weeks is normal. Quoting two neighbours different prices on the same day for the same thing is not, and for consumers personalised pricing by automated means must be disclosed (Directive 2011/83/EU Art. 6(1)(ea)).

## 4. Reading the results

- **Nobody ever says no on price.** Too low. The cookbook's version: if price never costs you a deal, it is probably too low.
- **Buyers say yes fast and then use it little.** The price may be so low that the purchase needed no thought. Check usage and renewal (see `metrics-and-pmf`).
- **"Too expensive" from people who cannot state the cost of the problem.** The value is not established. Fix the conversation, not the price.
- **"Too expensive" compared with a named product.** A positioning finding: they see you in that product's category. See `positioning`.
- **Decisions take months for a small monthly fee.** The selling effort does not fit the price. Raise the price, simplify the sale or change the segment (see `reference-points.md`, section 8).
- **Large customers say yes at once, small ones decline.** The unit is wrong. Charge per site, per user or per volume.
- **Wins cluster in one type of customer.** That is the segment. Tell `positioning`.
- **One very large customer wants a custom price.** Decide deliberately. It may be a good contract and not a market.

State findings as counts: "5 of 7 paid €90; 2 declined, 1 on price". Do not write "71% conversion".

Review after ten quoted buyers or six weeks, whichever comes first. Record the decision in `startup/decisions.md`.

## 5. Raising prices for existing customers

Easier to avoid than to do: raise for new customers first, and let the gap show what the market accepts.

When existing customers' prices do change:

1. **Check the contract and the law first.** A fixed-term contract fixes the price for the term unless it says otherwise. Open-ended contracts need the notice the contract and national law require. For consumers, a unilateral price increase without a contractual basis and a right to leave is likely to be an unfair term under national law. Ask a lawyer before the first increase affecting consumers, and see `terms-of-service` for the price-change clause.
2. **Give notice in writing**, well ahead, with the new price, the date, and what the customer can do.
3. **Give a reason that is true**: what has been added since they joined, or what costs changed.
4. **Reward early customers visibly**: keep their old price for a stated period, and say so. "As a founding customer you keep €90 until 31 December 2027."
5. **Expect some to leave.** Decide beforehand how many departures would make the increase a mistake.

Blomfield's observation is that prices rise naturally as the product gains modules that can be sold separately, and as new customers come in at higher prices. Increases through added value are easier than increases on the same thing.

## 6. Testing on a page

Showing different prices to different visitors of the same page at the same time is a poor fit for an early company:

- the numbers are too small to read;
- buyers compare notes;
- for consumers it raises fairness and disclosure questions, and personalised prices set by automated decision-making must be disclosed.

Better: test over time. One price for all new visitors for a few weeks, then the next. Record dates, visitors and paid sign-ups. Hale's plain method is a table with four columns: price, conversion rate, number of sales, revenue. The winning row is the one with the most revenue that still clears the floor. With a few dozen sales per row the differences are suggestive at best. Say so.

If prices were announced as reduced during a test, the rules on reduction announcements apply (see `eu-price-display.md`).

## 7. What not to do

- **Do not survey strangers on what they would pay.**
- **Do not lower the price after the first no.** One no is one person.
- **Do not hide the price to avoid the conversation.** For a self-serve product a hidden price is a reason to leave the page. For large, customised contracts "contact us" is normal, as Blomfield explains: the value differs so much per buyer that one public number is wrong for most of them. He describes the usual structure as one or two public plans for small buyers and a quoted plan for large ones.
- **Do not copy a competitor's price list.** Their costs, customers and mistakes are not yours.
- **Do not discuss prices with competitors.** Competition law, in every country.
- **Do not present a price test as research when it is an offer.** If a person accepts, sell it to them at that price.
