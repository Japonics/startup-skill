# Comparing deals: types, method and where to read the terms

This file compares kinds of deals, not programmes' current numbers. Amounts, percentages, fees and deadlines change by cohort and by city, so none is kept here. The agent reads them on the programme's own page or in the written offer on the day, and puts the link and the day next to every figure. The contract in the founder's hands beats any page.

All numbers in the examples are invented.

## Contents

1. Eight types of deal
2. The words behind the columns
3. The method: ten cells per programme
4. Where to read the terms
5. What the headline leaves out, by type
6. Where the company and the team must be
7. When the page is silent
8. Keeping the comparison honest

## 1. Eight types of deal

One programme can combine several. Name the types first, then collect the figures.

| Type | How the money and the equity work | What decides the real price | Watch for |
|---|---|---|---|
| A. Fixed sum for a fixed percentage | One cheque, one stated share, on a SAFE, a convertible or shares | The sum after fees, divided by the percentage | What the percentage is counted on: before or after other convertibles, with or without the pool |
| B. Fixed part plus an uncapped second part with MFN | A smaller sum for a stated share, a larger one that takes the best terms given to a later investor | The lowest cap the company agrees before its priced round | The headline names only the fixed share. One cheap SAFE reprices the second part |
| C. Capped convertible or SAFE | A sum converting at a valuation cap, no percentage stated | Sum divided by cap, if the cap is post-money | Pre-money or post-money cap. Interest and maturity if it is a loan |
| D. Fixed part plus money promised in the next round | A first cheque for equity now, a second one on the next investors' terms | The first part alone. The second buys shares at the market price | Conditions: minimum size of the round, a time limit, who counts as an outside investor |
| E. Negotiated equity | "Up to" a sum, for a share agreed case by case | The written offer, nothing else | Tranches, preferred shares, a fee taken back from the investment |
| F. Equity or warrant as a fee | A share for the programme itself, on top of any investment or without one | What the help is worth to this company | It is equity for services, whatever it is called: tuition, warrant, advisory shares |
| G. Paid programme without investment | The founder or the company pays a fee | The fee, the hours and any warrant | Refund rules, and what graduates did next |
| H. No equity, public or corporate | Training, services, pilots, sometimes a grant | Time, reports, public aid used up, rights of a sponsor | Aid amount in writing. Duty to stay in a region. Exclusivity for the sponsor |

A seed fund or an angel is not a programme. Put one in the table as the alternative price of the same money: see `fundraising-strategy`.

## 2. The words behind the columns

- **Post-money SAFE.** An agreement that becomes shares at the next priced round. A percentage "post-money" is counted after all SAFEs convert and before the new round's money.
- **Uncapped with MFN.** No price yet. It takes the best terms the company later gives another SAFE or note investor before the priced round. A lower cap later means more equity for the programme.
- **Pro rata.** The right to buy enough in later rounds to keep the same percentage. Normal, and it leaves less room for new investors.
- **Next-round money.** A promise to invest again at the next round's price. Its value is certainty and a signal, not a low price.
- **Common or preferred.** Common stock ranks with the founders at a sale. Preferred shares are usually paid first. A programme that takes common for part of its stake stands closer to the founders on that part.
- **Side letter.** A separate document with extra rights: pro rata, information, sometimes drag-along. Ask for it by name.

## 3. The method: ten cells per programme

Fill each cell from the page or the offer. Allowed entries: a figure with link and day, "not published, asked on [date]", or "does not apply".

| # | Cell | Question |
|---|---|---|
| 1 | Type | Which letters from section 1? |
| 2 | Fixed part | How much money, for what percentage or at what cap, on which instrument? |
| 3 | Second part | How much, what prices it, and is it optional? |
| 4 | Conditional money | How much later, on which conditions, until when? |
| 5 | Fees in cash | Every fee, when due, who pays, refundable or not |
| 6 | Fees in equity | Warrant, tuition, advisory shares, and when they bite |
| 7 | Rights | Pro rata, board or observer, vetoes, information, exclusivity |
| 8 | Company | In which countries and legal forms can it invest? Is a new parent needed? |
| 9 | Presence | Weeks, city, full time or not, which founders |
| 10 | Public money | Does any part count as public aid, and how much? |

Then turn the cells into comparable numbers with `true-cost-method.md` and `scripts/programme_cost.py`:

1. Enter every programme in its own currency with the terms as read.
2. Use the same three next-round caps for all, chosen by the founders.
3. Compare total equity, net cash, and net cash per 1%. Compare weeks separately.
4. Put the "no programme" and "angel" columns beside them.
5. Read the result against the gap. The cheapest deal that does not close the gap is the most expensive one.

## 4. Where to read the terms

Each line points to the programme's own page. The type column says what kind of deal to expect. Confirm it: a programme can change its type as well as its numbers.

| Programme | Types to expect | Official terms or FAQ |
|---|---|---|
| Y Combinator | B | [ycombinator.com/deal](https://www.ycombinator.com/deal) |
| Techstars | B, with a side letter | [investment terms](https://www.techstars.com/newsroom/investment-terms) |
| a16z speedrun | A and D | [FAQ](https://speedrun.a16z.com/faq) |
| Entrepreneurs First | A, with an optional second part of type B, and a payment at the start without equity | [London FAQ](https://www.joinef.com/faqs/london/); other locations have their own |
| Antler | A or C, B and D, by region | [eu.antler.co](https://eu.antler.co/) for Continental Europe |
| EWOR | C and B; one of its tracks adds F | [FAQ](https://www.ewor.com/faq) |
| ReaktorX | A | [reaktorx.com](https://reaktorx.com/) |
| Norrsken Evolve | Equity investment by a fund with a programme | [norrskenevolve.vc](https://www.norrskenevolve.vc/) |
| Startup Wise Guys | E, with a cash fee invoiced after the investment | [investment deal](https://www.startupwiseguys.com/investment-deal/) |
| Founder Institute | G and F: a fee and a warrant | [FAQ](https://fi.co/faq) |
| Any other | Find the terms page or ask in writing | `grants-and-programmes` holds the catalogue with official links |

Programmes that are not listed are not worse. These are the ones the Startup Cookbook compares and a few European options that publish their terms.

## 5. What the headline leaves out, by type

- **B.** The stated percentage is the minimum. In an invented example, 6% fixed plus 300,000 uncapped becomes 9% at a later cap of 10 million and 12% at 5 million. A European team often raises at a lower cap than the example on a US page, so the second part costs it more.
- **D.** Only the first cheque is in the bank. Report the headline and the first cheque as two numbers.
- **E.** The equity is given for the whole sum. If a fee comes back out of it, compute the price on what stays.
- **F.** The fee in equity comes on top of the investment stake. Add the two before comparing.
- **G.** A paid programme with published fees, refund rules and terms is not a scam. It is a purchase. Judge it as one: what is taught, by whom, what graduates did next, and what the same hours and money would buy elsewhere.
- **A new parent company.** If the programme requires one, lawyers, tax advice, a second set of accounts and possibly tax on the share swap belong to the cost of that programme and of no other in the table.

## 6. Where the company and the team must be

This is the question most often left open and the one that costs a European company most. Four answers exist:

| Answer | What it means for a European company | Example of a programme that has worked this way |
|---|---|---|
| Only companies from a short list of countries outside the EU | A new parent company, with lawyers and tax advice in each founder's country | Y Combinator |
| Home country or "approved" equivalents, otherwise reorganise first | Ask in writing whether a company of this country and form is approved as it is | Techstars |
| Local instruments for some countries | Ask which instrument is used for this legal form and who pays for adapting it | Entrepreneurs First |
| European companies accepted as they are | Local formalities only | EWOR, Startup Wise Guys |

For the team: the weeks in person, the city, whether all founders must be there, and whether the programme helps with visas. Read it on the page for the current cohort.

## 7. When the page is silent

Do not fill gaps from memory, blogs or an old cohort's offer. Put the question to the programme in writing. The ones that are most often unpublished:

- the countries and legal forms it can invest in;
- whether there is a programme fee;
- the size and conditions of the pro rata right;
- what counts as the "next round" that triggers later money;
- the usual equity range, where equity is negotiated;
- what happens to the equity if a founder or the whole team leaves early.

`alumni-questions.md` section 5 has wording for the email.

## 8. Keeping the comparison honest

1. Open the source. If the page moved, search the programme's own site, not a news article.
2. Write the link and the day into `startup/funding/accelerators/comparison.md` and into the offers file (`read_on`).
3. Read the pages again on the day the founders decide. Terms can change between shortlist and signature.
4. Hold a written offer? Use it and drop the page.
5. If a figure cannot be found on the programme's own pages, write "not published" and ask.
