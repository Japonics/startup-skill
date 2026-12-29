# Selling a small company

Load this in workflow steps 3 and 4 (the sale route). Examples marked "made up" are invented. A transaction lawyer reads every document in this file before the founder signs it.

## 1. Timing

- The best company to sell is one that does not have to be sold. A buyer senses hurry and lowers the price. (Simon Squibb, as cited in the cookbook: one seller's view.)
- The process itself takes six to nine months by one adviser's estimate cited in the cookbook (Aventis Advisors, a firm that earns on such deals); Mailgun's founders, writing on Y Combinator's blog in 2016, say six to twelve months and warn that it distracts from running the business, so growth has to continue during the deal.
- Start preparing a year or two ahead. Tax in particular can depend on structures set up years before (section 8 and `sale-by-country.md`).
- Paul Graham's warning ("Don't Talk to Corp Dev"): a meeting with a large company's acquisitions team is a sale conversation whether or not you call it one. Take it only if you want to sell now, or if the company is doing so badly there is little to lose, or so well that you can walk away. Their job is to buy cheaply; a low opening offer and a late reduction are ordinary tactics, and long talks drain attention and morale. It is one investor's view of large US acquirers. For a small European company the buyer is more often a customer, a competitor or a manager, but the point about attention holds.

## 2. Who buys companies like this

| Buyer | What they are really buying | How to find them |
|---|---|---|
| A partner or customer who already uses the product | Security of supply, the product inside theirs | Your own customer list |
| A competitor | Customers, the team, or the technology | You know them already |
| A larger company in the field | Time: buying instead of building | Companies whose customers ask for what you do |
| Managers or co-owners | A business they know from the inside | Inside the company |
| A financial buyer or an individual looking for a business to run | Steady profit | Brokers and marketplaces; mostly for profitable companies |

Write twenty names. Beside each, write what exactly they would gain. A name with nothing in that column comes off the list.

A public "company for sale" notice can break rules on offering shares and tells customers and staff before you do. Ask a lawyer how to approach selected buyers.

The Mailgun founders' question is worth asking early: is the company being built to be sold, or to dominate? A company built to be sold chooses its buyer's needs as its roadmap, and accepts that someone else will own the product.

## 3. What a buyer pays for

In rough order for a small company:

1. **Profit or revenue that will continue without the founder.** Recurring contracts, low customer loss, no single customer bringing half the revenue.
2. **Customers the buyer cannot easily win.**
3. **Technology or a team that saves the buyer time.** A team is bought only if it stays: check how your people fit the buyer's career paths (Mailgun's point).
4. **A clean company.** Rights to the code, brand and domain belong to the company; contracts survive a change of owner; taxes and licences are in order.

What lowers the price or stops the deal: the founder is the business; code written by people who never assigned rights; open-source licences nobody tracked (Mailgun's advice: keep a list of every licence from the start); a customer contract that ends on a change of control; unpaid tax; a dispute among owners.

## 4. Valuation without fantasy

There is no table of multiples in this skill, on purpose: multiples differ by sector, size, country and year, and a number without a dated source would be invented. Instead:

- **Earnings-based.** A buyer of a profitable small company thinks in years of profit they are paying for. Use the profit after a market salary for the founder, not before.
- **Revenue-based.** Used for growing software companies with recurring revenue; highly sensitive to growth and customer loss.
- **Asset-based.** What the code, brand, customer list and equipment would fetch separately. Often the floor, and often low.
- **What it would cost the buyer to build.** Useful as an argument, rarely as a price.

How to get a real range: ask two advisers or brokers who close deals of this size in this country for recent comparable sales, with dates; ask founders who sold similar companies; look at what the buyer has paid before, if public. Record each figure with its source and date as assumed until an offer exists. The only true valuation is an offer in writing, and the only way to improve it is a second buyer or the ability to walk away. The Mailgun founders' position was strong because the company was profitable and its revenue nearly doubled during the talks.

Then translate price into what the founder keeps:

```bash
python3 scripts/cookbook_tool.py run selling-a-company rate=25 price=2000000 share=60 later=25 hit=50 basis=10000 fees=40000
```

Cookbook example (made up): price €2 million, 60% share, a quarter of the price as earn-out of which half is really paid. At closing €900,000, later €150,000, total €1.05 million against €1.2 million on paper; after tax at an invented rate of 25% and €40,000 of costs about €750,000. The tool is a simplification for an individual seller and has not been reviewed by a tax adviser.

If investors hold a liquidation preference, they are paid first: model the split with `cap-table-and-terms` before quoting anyone a number.

## 5. Shares or the business

| | Share deal | Asset deal (the business or parts of it) |
|---|---|---|
| What passes | The whole company with its history, contracts and debts | Only what the contract lists: product, brand, customers, equipment |
| Who gets the money | The shareholders | The company; owners are paid when it distributes |
| Customer contracts | Stay in the company (check change-of-control clauses) | Usually need the customer's consent to transfer |
| Debts and old risks | Stay in the company, so the buyer asks for warranties | Stay with the seller as a rule; in some countries the buyer is also liable for certain debts: ask |
| Employees | Employer unchanged | Transfer with the business and keep their rights (section 7) |
| Personal data | Controller unchanged | A new controller: people must be informed (see `people-customers-data.md`) |
| Form | Often a notary, depending on the country | A contract with a list of what is sold; special form for some assets |
| Tax | Usually on the seller's gain | The company's tax first, then the owner's on distribution; VAT rules for a transfer of a going concern differ |

Buyers of small companies often prefer assets (fewer inherited risks); sellers often prefer shares (one tax, a clean exit). The price difference between the two can be worth negotiating.

## 6. Stages and documents

1. **A short description without the name** (a teaser): industry, scale, reason for selling. Goes to selected people.
2. **Confidentiality agreement.** Only then numbers and names.
3. **Letter of intent** (heads of terms). Price and how it is paid, structure, exclusivity during the review, timetable. Usually not binding except exclusivity, confidentiality and costs: the document must say which.
4. **Due diligence.** Legal, financial, tax, technical. See `data-room-for-sale.md`.
5. **Sale agreement.** Price mechanics, warranties, limits of liability, conditions, what the founder does afterwards.
6. **Closing.** Conditions met, shares or assets pass, money arrives. Register entries follow.

What to check in a letter of intent before signing (with a lawyer):

| Point | Question |
|---|---|
| Price | Fixed, or adjusted for cash, debt and working capital at closing? Who calculates? |
| Payment | How much at closing, how much deferred, how much conditional? Is any part in the buyer's shares? |
| Exclusivity | How many weeks, and what ends it early? Never without an end date |
| Conditions | What can the buyer still walk away for? |
| Founder's role | How long, in what job, at what pay, and what happens if dismissed? |
| Team | Who must stay, and what are they offered? |
| Warranties | Who gives them, capped at what amount, for how long? |
| Costs | Each side its own? |

## 7. Employees

EU law, Directive 2001/23/EC (opened on EUR-Lex), applies when a business or part of one passes to a new employer and keeps its identity (Art. 1), which is the asset-deal case:

- Rights and duties under employment contracts pass to the buyer (Art. 3(1)); member states may make seller and buyer jointly liable for earlier obligations.
- The transfer alone is not a ground for dismissal; dismissals for economic, technical or organisational reasons remain possible (Art. 4(1)).
- Employee representatives must be told the date, the reasons, the legal, economic and social implications and any measures planned, in good time; where there are no representatives through no fault of the employees, the employees themselves are told in advance (Art. 7(1), (6)).
- Exceptions exist for insolvency proceedings (Art. 5).

National rules add the detail: in Poland employees are told as a rule 30 days ahead (Labour Code Art. 23(1)); in the Netherlands the seller stays liable for a time for older obligations (KVK, opened); the United Kingdom has its own rules known as TUPE. A share sale does not change the employer, so the directive's transfer rules are not triggered by it; whether information or consultation duties arise anyway (works councils, for example) is a question for the lawyer.

When to tell the team is a legal and a human question. Agree the date and the words with the lawyer; tell people yourself before they hear it elsewhere.

## 8. Earn-outs

An earn-out is the part of the price that depends on future results, usually over one to three years. The trouble: after the sale the new owner decides on budget, prices and people.

Ask for, in this order: more at closing and less conditional; targets the founder can influence (revenue from existing products rather than group profit); a clear formula with an example; the right to see the numbers; protection if the buyer changes the business, merges the product or dismisses the founder; payment in full on a resale. Then value the earn-out at what you expect to receive, not at its face. The calculator's `hit` input is that expectation.

Ask the tax adviser when the earn-out is taxed (at closing or on receipt) and in which country, if the seller or buyer lives elsewhere.

## 9. What founders regret

From the sources and the cookbook, each one person's experience:

- Talking to a buyer before being ready, and letting the talks run the company (Graham).
- Not involving the investors early (Mailgun: it would have saved time and money).
- Exclusivity without an end.
- Unlimited warranties.
- Forgetting the investor's preference until the split was calculated.
- Silence towards the team.
- Underpricing their own two or three years of work for the new owner: that time is part of the price.
- Selling because they were tired. Tiredness has cheaper remedies: see `founder-wellbeing`. Founders who have sold are the best source on what it is like afterwards; Founders Dojo (https://japonics.io/startups/founders-dojo), run by Japonics, is one place to meet them.

## 10. Specialists

A transaction lawyer and a tax adviser before signing a letter of intent. Bring the cap table, the articles, investor agreements and the list of largest customers. For a larger deal an adviser or broker can run the process; ask how they are paid (retainer, success fee, minimum) and for two sellers they represented.
