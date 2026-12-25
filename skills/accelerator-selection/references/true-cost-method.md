# Counting what a programme really costs

The headline (for example "EUR 100,000 for 8%") is the start of the sum. This file is the method for finishing it, so that offers in different currencies, with different second tranches and fees, can be put side by side.

Method from the Startup Cookbook article "What you really give up" and Y Combinator's own explanation of how its two SAFEs convert ([deal page](https://www.ycombinator.com/deal)). Every number below is an invented example. The real ones come from the programme's page or the written offer. YC itself tells founders to subtract any fees when they compare accelerators.

## Contents

1. The seven lines of the sum
2. Equity: fixed part, second part, fees in equity
3. Cash: what stays in the account
4. Time and distance
5. Structure and public aid
6. Two tools and when to use which
7. A worked example
8. Reading the result
9. What no calculator prices

## 1. The seven lines of the sum

| Line | Question | Where the answer is |
|---|---|---|
| Fixed equity | What percentage, for how much, on which instrument? | Offer or terms page |
| Second part | Is there money on an uncapped note or SAFE? What decides its price? | Offer. Then the founder's own estimate of the next round |
| Fees in equity | Any warrant, "tuition" or advisory shares on top? | Participation agreement and rules |
| Fees in cash | Programme fee, services invoiced back, a percentage of money raised later? | Participation agreement, rules, invoices alumni received |
| Own costs | Relocation, travel, lawyers, a second company, salaries during the programme | The founders' own quotes |
| Time | Weeks full time, where, and what stops meanwhile | Programme page and the founders' calendar |
| Rights | Pro rata, vetoes, exclusivity, information rights, IP | The contract. See `contract-red-flags.md` |

The first five can be counted. The last two are judged.

## 2. Equity: fixed part, second part, fees in equity

**Fixed part.** The percentage on the page. Its implied price is cash divided by percentage. In an invented example, EUR 100,000 for 8% prices the whole company at EUR 1.25m. This number is useful for one thing only: comparing with what an angel would pay for the same slice.

**Second part.** Many large programmes put most of their money in an uncapped instrument with a most-favoured-nation clause. It has no price on signing day. It takes the best terms the company gives a later SAFE or note investor before the priced round. So:

```text
second part % = second-part money / lowest valuation cap agreed later x 100
```

The founder has to supply the cap, and it is a guess. Give three: one the team could get today, one it hopes for, one in between. For a European company raising in Europe, do not borrow the cap from the example on a US programme's page unless there is a reason to believe it.

Consequences worth saying aloud:

- The better the next valuation, the cheaper the second part. A weak next round makes the programme expensive after the fact.
- If the team raises on several SAFEs at different caps, the lowest one sets the price for the programme.
- If the team never raises on a SAFE or note and goes straight to a priced round, the second part converts at that round's price. Check the document.
- The team may not need the second part. Ask whether it is optional. Some programmes offer it only to teams that move; at others the two parts come together.

**Fees in equity.** A warrant or equity "tuition" is added to the programme's total. It is equity for services, whatever it is called.

**Total for the programme** is the three added together. The script and the cookbook calculator add percentages, treat the cap as post-money and ignore option pools. That is close enough to compare offers and not close enough for a cap table: use `cap-table-and-terms` for that.

## 3. Cash: what stays in the account

```text
net cash = fixed money + second-part money - fees in cash - own costs of taking part
```

- **Fees in cash.** Count them even when they are invoiced after the investment arrives. The equity is given for the whole sum, and only the remainder can be spent on the company.
- **A fee paid by the founder in person** (an entrance fee, a deposit) is also a cost. Add it.
- **A percentage of future fundraising** ("success fee", "finder's fee") cannot be put in the sum. Flag it. It is a red flag in `contract-red-flags.md`.
- **Money promised in the next round** is not counted as cash now. It may never arrive, and when it does it buys shares at the market price.
- **Stipends** that carry no obligation, such as a payment at the start of a talent programme, are counted as cash in.

Two ratios make offers comparable:

- **Net cash per 1%**: what the company can actually spend for each point given up.
- **Valuation implied by net cash**: net cash divided by total percentage. A programme whose implied valuation is far below what an angel would offer is charging for its help. That can be a fair trade. It should be a conscious one.

When net cash is zero or negative, the offer is equity for services. The test: a percentage for money is an investment. The same percentage for workshops alone makes them very expensive workshops.

## 4. Time and distance

Write these as facts beside the money:

| Item | Ask |
|---|---|
| Weeks full time | How many, and are all founders required? |
| Place | Which city, and must the team live there? |
| What stops | Who answers customers, who ships, who sells during those weeks? |
| Jobs and studies | Notice periods, leave of absence, exam dates |
| Family | Care duties that cannot move |
| Visa | Whether every founder can legally take part. For the United States see `yc-application` |
| Hours per week for part-time programmes | The programme's own figure, and what alumni say it really was |

Convert time into the founder's own unit: months of runway spent, customers not visited, releases delayed. A programme that takes three months of selling time from a company with four months of runway is a different bet from the same programme for a company with eighteen.

## 5. Structure and public aid

**A new parent company.** If the programme only invests in certain jurisdictions, add to own costs: lawyers in two countries, notary or registration fees, tax advice for each founder, yearly accounts and filings for a second company. And add a risk that is not a cost line: tax on the share swap in the founders' home countries. The EU directive that protects share exchanges from tax covers companies from Member States only (Directive 2009/133/EC, Art. 1, 3 and 8), so a move under a US parent is decided by national law. Details in `company-formation` and `yc-application`.

**Public programmes.** A programme funded by a public body may take no equity and still have a price:

- Its services usually count as de minimis aid at their grant equivalent. The regulation caps the total per company, per Member State, over any three years ([Regulation (EU) 2023/2831](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32023R2831), Art. 3(2) and 3(5): read the current ceiling there). Ask for the amount in writing and add it to the company's running total.
- It may require the company to be registered or to stay in a region for a period.
- It may require reports for years after.

**Company type.** Ask which instrument the programme will use for the founder's kind of company. A SAFE is a US document. Entrepreneurs First, for example, states that it uses local instruments in France and the UK. Converting a programme's standard documents to local law costs lawyer hours: ask who pays.

## 6. Two tools and when to use which

**The cookbook calculator** does the basic sum for one offer: a fixed percentage, a second part priced later, and the next round. It has no programme's terms inside and no field for fees:

```bash
python3 scripts/cookbook_tool.py show what-you-give-up
python3 scripts/cookbook_tool.py run what-you-give-up equity=6 cash=100 safe=300 cap=8 sold=20
```

The values are an invented example. `equity` is the percentage given at once, `cash` the money for it in thousands, `safe` the second part in thousands (0 if there is none), `cap` the next valuation cap in millions, `sold` the percentage new investors buy.

**The comparison script** takes any offer, any number of them, with fees, warrants and own costs, across several caps:

```bash
python3 scripts/programme_cost.py --template > offers.json
python3 scripts/programme_cost.py --file offers.json --cap 4,8,15 --sold 20
python3 scripts/programme_cost.py --name "Local accelerator" --currency EUR --fixed-cash 50000 --fixed-pct 6 --fee-cash 15000 --own-costs 4000 --cap 4,8
```

`assets/programmes.example.json` holds five invented offers, one of each common type, to show how to fill the fields. Copy it, delete the examples, enter the terms from the source or the written offer with the link (`source`) and the day (`read_on`), and fill in `own_costs` with the founders' quotes. The script reminds you when a row has no source or was read before today.

Both tools keep each offer in its own currency. To compare a dollar offer with a euro one, convert once at a rate from the European Central Bank's reference rates on a stated day, write the rate and the date next to the table, and say that the comparison moves with the rate.

## 7. A worked example

Made up. Lena and Tomasz run a two-person company in Gdańsk with nine paying customers. They hold two written offers and wonder about a third route.

| | Offer A: accelerator abroad | Offer B: regional accelerator | Route C: none, one angel |
|---|---|---|---|
| Fixed part (example) | USD 100,000 for 6% | EUR 60,000 for 6% | EUR 60,000 for 5% (the angel's offer) |
| Second part (example) | USD 300,000, uncapped, MFN | none | none |
| Fees (example) | none | EUR 20,000 programme fee | none |
| Own costs (example) | USD 45,000 (flights, three months abroad, lawyers and tax advice for a new parent company; their own quotes) | EUR 2,000 travel | EUR 3,000 lawyer |
| Presence | 13 weeks abroad, both founders | 12 weeks, two days a week, same country | none |

Their honest guess for the next cap in this example: EUR 6m, perhaps EUR 10m if the year goes well. In dollars they use the same figures for simplicity and note that as an assumption.

| | A at cap 6m | A at cap 10m | B | C |
|---|---|---|---|---|
| Total equity | 6 + 5 = 11% | 6 + 3 = 9% | 6% | 5% |
| Net cash (example) | USD 355,000 | USD 355,000 | EUR 38,000 | EUR 57,000 |
| Net cash per 1% (example) | about USD 32,300 | about USD 39,400 | about EUR 6,300 | EUR 11,400 |

What the table says: B gives the least money per point and, after the fee, less cash than the angel for more equity. Its value must come entirely from the programme, so the alumni calls decide. A gives far more money and costs about twice the equity, plus a new company structure and a quarter abroad. C is the cheapest money and gives no programme at all.

What the table does not say: which is right. If their gap is "nobody outside Poland knows us and our buyers are in the United States", A may be worth its price. If their gap is "we need six more months to prove retention", C is enough, and "none of the programmes" is the answer.

## 8. Reading the result

A rule of thumb for the programme's total, following the bands of the cookbook calculator:

| Total for the programme | Reading |
|---|---|
| Up to 9% | A light price in equity. Check how much money and how much of people's time comes with it |
| Above 9% to 13% | A substantial share. The question is whether the programme raises the company's value by more than it costs |
| Above 13% | A lot for a first cheque. At a low next valuation the second part becomes expensive. Check whether the team could do without it |

A further rule of thumb for small local programmes: more than 10% for a small first cheque is a point to take to a lawyer.

Y Combinator's own test, from its FAQ, works for any programme: is it likely to improve the company's outcome by more than the share it takes? Put the total percentage into that sentence, not the headline one.

## 9. What no calculator prices

The reason to join is often not the money. It also cannot be put in a cell, so collect evidence instead of adjectives:

- Named customers or investors that alumni met through the programme and that stayed.
- The partner or mentor who would actually work with the team, and how many hours.
- What the alumni network does when asked for help, tested by asking.
- The signal the name sends to the next investor in the founder's own market. A name that opens doors in San Francisco may mean little to a regional fund, and the reverse.

`alumni-questions.md` turns these into calls.
