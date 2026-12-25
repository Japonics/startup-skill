# The value metric and the three reference points

Load this for steps 2, 3 and 4.

## Contents

1. The idea in one picture
2. The value metric: what you charge for
3. Cost floor
4. Alternatives
5. Value to the customer
6. Placing the price
7. Why founders underprice
8. Price and how you sell
9. Worked examples (made up)

## 1. The idea in one picture

Kevin Hale's Y Combinator talk on pricing describes three numbers stacked on one scale: what it costs you to deliver, the price, and what the customer thinks it is worth. The gap between cost and price is your margin, your reason to sell. The gap between price and value is the customer's reason to buy. A price can be set upward from cost (cost-plus) or downward from value (value-based). He argues for the second, because it allows a higher price and keeps the customer's reason to buy in view, and says startups fail at it because they know neither their costs nor how the customer sees the value.

The cookbook adds the third point founders usually have at hand: what the customer pays today for the alternative.

```text
value to the customer      ceiling   (their numbers)
        |
     the price             between the two; the alternative says where
        |
cost to serve one customer floor     (your numbers, your own time included)
```

## 2. The value metric: what you charge for

The unit matters as much as the amount. Options:

| Unit | Fits when | Watch out |
|---|---|---|
| Flat fee per month | value does not grow much with size; simple product | large customers pay too little |
| Per user or seat | each user gets value by themselves | customers share logins; value may sit with one power user |
| Per location, clinic, site | the customer thinks in sites | chains negotiate |
| Per transaction or usage | value tracks volume (invoices read, bookings made) | bills are unpredictable; revenue can fall sharply in a slow month |
| Usage with a monthly minimum | usage varies but you need predictable income | needs a clear statement of what is included |
| Fixed project price | a defined piece of work | scope creep; write the scope down |
| Share of the result | the result is measurable and both sides trust the measurement | disputes about attribution; get the contract checked |
| One-off licence plus support | buyers with capital budgets and no subscription habit | income is lumpy |

Three tests for the unit:

1. **It grows with the customer's benefit.** A clinic with eight therapists gains more from fewer no-shows than a clinic with two.
2. **The customer can predict the bill.** Tom Blomfield notes buyers are wary of uncapped usage pricing. If you charge on usage, cap it or sell bands.
3. **It matches how they already buy.** Ask the buyer how they pay for comparable tools (flat, per seat, bands, credits) and mirror it. A familiar structure removes one thing to argue about.

Blomfield's further points, as one investor's view: committed recurring revenue protects the company in a bad month in a way pure usage does not; a way to get there is to bill on usage for a month or two, look at the real number, and offer a slightly lower flat monthly fee in exchange for a twelve-month commitment.

Start with one unit and one price. Add plans when real customers fall into visibly different groups, not before.

## 3. Cost floor

Per customer, per month, without VAT.

| Item | Include |
|---|---|
| Direct costs | hosting, AI model usage, SMS and email fees, payment fees, licences per customer, contractors |
| Your hours | onboarding spread over the expected months, support, manual work behind the product, account calls |
| Hourly rate | what you would pay someone else to do those hours, not zero |
| Credits | cloud and AI credits at their list price. Blomfield's warning: treat credits as cash, because they run out and distort the margin |

Leave fixed costs out of the floor. They go into the calculator separately, to show how many customers cover them.

Common errors: counting your own time at zero (the product looks profitable until the first hire); forgetting payment fees and refunds; spreading onboarding over an optimistic customer lifetime; ignoring the cost of acquiring the customer (see `runway-and-unit-economics`).

A manual service sold as a product often has a thin margin at first. That can be a deliberate choice for the first few customers. Write down when it ends.

Pricing at or below cost to win a market is, in Blomfield's words, a very risky move that bets on costs falling. Do not recommend it without a written plan for how and when costs fall, and never where it would mean selling below cost to push out a competitor: that is a competition-law question for a lawyer.

## 4. Alternatives

From `startup/positioning/positioning.md` if it exists. For each real alternative record what it costs the customer per month.

| Alternative | How to price it |
|---|---|
| Doing it by hand | hours per month times the cost of the person who does it |
| An employee or assistant | share of salary plus employer costs for the country |
| An agency or freelancer | their invoice |
| Another product | its public price for a customer of this size, checked on its own site, with the date |
| Nothing | the cost of the damage they accept: lost hours, missed revenue, fines, mistakes |

The alternative is the customer's anchor. If you cost far more than it, the value must be shown in their numbers. If you cost far less, ask why: Dalton Caldwell's observation from Y Combinator is that companies that win mainly by being cheaper learn little about whether the product is good, and that the successful ones often charged more than the substitute. Hale adds that early adopters read a much lower price as a sign that something is wrong.

Do not collect competitors' prices by contacting competitors, and do not discuss prices with them. Use public price pages and what customers tell you.

## 5. Value to the customer

Write a value equation with the buyer. Blomfield's method: sit with the person who wants the product, write down step by step what they expect it to do for them, have them challenge each assumption, and leave them with a calculation they can show whoever approves the spend.

Value comes in three kinds:

- **cost saved**: hours times loaded hourly cost, licences replaced, agency fees ended;
- **revenue gained or recovered**: empty slots filled, orders not lost, faster invoicing;
- **risk reduced**: fines, errors, downtime, a missed deadline. Harder to price; use the cost of the last incident.

Rules:

- Use the customer's numbers. If they said "about ten hours a month", write ten, not twelve.
- Use loaded costs for staff time (salary plus employer charges and overheads), and ask the customer for their figure. Do not import a US salary.
- Show the working, so that the customer can change an input and see the result.
- Discount for doubt. If the product removes "up to" ten hours, base the price on what a pilot shows.
- For consumers, value is rarely a calculation. Use what they pay for the nearest substitute and what they said about the problem, and treat stated willingness to pay with suspicion: research on consumer goods finds that people say they would pay more than they do.

If nobody can state the value, the price is a guess at the low end. Say so, enter 0 in the calculator, and put the value questions into the next conversation (see `money-conversation.md`).

The value equation also gives the pilot its success measures: if the price assumes 20% fewer support tickets, the pilot must show 20% fewer support tickets.

## 6. Placing the price

Two practitioners' rules, both from Y Combinator partners, bracket the answer:

| Rule | Whose | What it says | Price as a share of value |
|---|---|---|---|
| Ten times | Kevin Hale, 2019 | the customer should see roughly ten times the price in value, and see it easily | about 10% |
| A third | Tom Blomfield, 2024 | charge 25% to 50% of the value you can demonstrate; the customer keeps about two thirds | about 25% to 50% |

They differ because of how firm the value is. When value is a number the buyer has checked and signed off, a third is defensible. When value is perceived and unproven, as with a new product and a small buyer, the gap must be wider. The cookbook calculator flags a price above half the value as hard to sell.

A way to choose inside the range:

1. Start from the proven part of the value only.
2. Take 10% to 33% of it, higher the more of it is proven at this customer or a similar one.
3. Check against the floor. Blomfield suggests software should keep 80% to 90% gross margin. A service with manual work will be lower. The calculator warns below 50%.
4. Check against the alternative. Being above it is fine with proof. Being far below it needs a reason other than fear.
5. Check against the buyer's signing limit (see `money-conversation.md`). A price just under what one person can approve can save weeks.
6. Round to a number that sounds deliberate.

If the range from value sits below the floor, the business does not work at this scope for this customer. Blomfield's conclusion in that case: show more value, change what is built, or leave. Say this plainly. Do not lower the floor by forgetting costs.

If you truly cannot build a value equation, his fallback is to pick a number similar to other tools the customer buys and raise it for each new customer until price starts losing deals. See `price-tests.md`.

## 7. Why founders underprice

Named by Hale, Blomfield and Caldwell alike as the most common pricing error they see. Reasons, with the counter to each:

| Reason | Counter |
|---|---|
| The founder anchors on consumer subscriptions they pay for themselves | compare with what the buyer pays for the alternative, including staff time |
| Fear of hearing no | a no on price is information; nobody ever saying no means the price is too low |
| Belief that a low price proves the product is wanted | it proves that cheap things get tried |
| The product feels unfinished | the customer is paying for the problem solved and for the founders' attention, which a large vendor cannot offer |
| "We will raise it later" | possible, and easier for new customers than existing ones; plan it now |
| Costs are underestimated | redo the floor with your own hours |

The other side, which the same sources say less about: a first price is a tool for learning. Blomfield also says the first five or ten customers will be a tiny share of lifetime revenue and that over-optimising early is a mistake. Get paid, record what happens, adjust.

In Europe add two cautions. Budgets and salary levels differ widely between countries, so a value equation built in Munich does not hold in Kraków. And the amounts in the Y Combinator talks are US dollars from venture-backed companies selling to large American buyers: use the ratios, not the figures.

## 8. Price and how you sell

Hale's point: the price decides what kind of selling you can afford. He describes three bands by yearly revenue per customer: low, where only self-serve works and nobody can be paid to sell; middle, with a light sales process that closes within one to three months; high, with a full sales process of six to twelve months. (Historical figure, 2019, not current: he drew the lines at about 2,000, 10,000 and 25,000 US dollars.) A product that needs months of meetings and brings in little per customer cannot pay for its own sales. He names small businesses as the place where this trap is most common: they buy like consumers and need to be sold to like companies. Blomfield gives a matching rule: a salesperson should bring in about five times their total pay in new annual contract value.

Use this as a check, not a table to convert:

- Estimate the founder's hours to win one customer and multiply by the hourly rate.
- Compare with what the customer pays in the first year.
- If winning a customer costs more than a year of their payments, either the price goes up, the selling gets simpler, or the segment changes.

Hand the detailed version to `runway-and-unit-economics`.

## 9. Worked examples (made up)

**A. Booking reminders for clinics (the cookbook's example).** A clinic owner says empty hours cost about €450 a month. Serving a clinic costs €10 in fees plus one hour of the founder at €30: floor €40. The alternative is a paper diary and evening phone calls, about three hours a month of the owner's time. Value range: 10% to 33% of €450 is €45 to €150. Price chosen: €90 a month plus VAT, setup included. Calculator: €50 left per clinic, 56% margin, value five times the price, 30 clinics to cover €1,500 of fixed costs. Next test: quote €110 to the next two clinics.

**B. Invoice reading for restaurants.** The owner pays a bookkeeper €250 a month and gets figures six weeks late. The tool does not replace the bookkeeper. It gives weekly food-cost figures. The owner cannot put a number on that. Value: unknown. Floor: €22 (AI usage €12, 20 minutes of support). The honest result: a starting price of €59 a month plus VAT, marked as a guess, and one question for the next five conversations: "what did the last month where you found out too late cost you?"

**C. A one-off data clean-up for a logistics firm.** Project, not subscription. The firm's own estimate: two people for three weeks, about €9,000 loaded cost. Founder's cost: 40 hours at €50 plus €200 tools, €2,200. A third of the value is €3,000. Price: €3,500 plus VAT, fixed, with the scope written as a list of what is included and what is not. For the calculator, convert to a monthly figure per customer or run it once with the project amounts and say that it is a one-off.
