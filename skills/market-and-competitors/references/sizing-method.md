# Sizing a market from the customer upwards

Load this in step 3. It explains why the estimate starts from counted customers, how to build the funnel, how to fill in the model file, how to read the result, and the mistakes that inflate it.

## Why bottom-up

There are two ways to get a market size. Top-down takes a large published total and claims a share of it. Bottom-up counts the customers who could buy and multiplies by what each pays.

Michael Seibel of Y Combinator states a preference for the second, for a reason that matters more than precision: the top-down route lets a founder avoid narrowing down who the customer is. A founder who says "the European dental market is worth billions and we need one per cent" has not said which practices, in which country, with which problem. A founder who says "there are N dental practices in Estonia according to the statistics office, and we think a third have two or more chairs" has made a claim that can be checked and corrected.

Three further reasons:

- Every line in a bottom-up estimate is a question someone can answer. "One per cent of the market" is not.
- It shows how many customers the plan needs, which is what sales effort depends on.
- It exposes a plan that only works if nearly everyone buys.

Kevin Hale's description of a good problem, also from Y Combinator, supplies the filters: many people have it, the number is growing, it is urgent, it is costly, it is unavoidable, it comes up often. Each of these is a line in the funnel or a reason a line is high or low.

YC speaks to founders seeking venture funding, for whom the market has to support a very large company. A European founder building a company to own does not need that. The method is the same. The goal line differs, and it is the founder's own.

## The funnel

```text
all units that exist                          known, from statistics
  x fits the product                          known or assumed
  x has the problem today                     assumed, from interviews
  x reachable in the period                   assumed
  x buys once reached                         unknown until tested
= paying customers at the end of the period
  x price per customer per year
= yearly revenue at that point
```

One filter per line. Each is a share of the line above, between 0 and 1.

### Fits the product

Hard conditions without which the product cannot be used: size band, language, a system they must already have, a legal form, a region. Take these from statistics wherever possible, for example the size split from `eurostat_enterprises.py`. A condition that statistics do not record ("uses paper files") belongs to the next line.

### Has the problem today

From interviews and tests. "6 of 10 people interviewed described it" supports a wide range around 60%, not the figure 60%. With ten interviews, a low of 30% and a high of 80% is honest. If nobody has been interviewed, the status is unknown and the line says so.

### Reachable in the period

The share the founder can put the offer in front of, through channels they can name: an association's member list, a trade fair, referrals, search. For a first year with one or two founders selling, this is usually the smallest line and the one founders overestimate most. Work it from capacity: conversations per week, times weeks, divided by the units above.

### Buys once reached

Unknown until an offer has been made. If `idea-validation` has a result, use the range from `read_result.py`. Otherwise mark it unknown and keep the range wide. Do not borrow a conversion rate from a blog.

### Price

Per customer per year. From what interviewees pay today for the nearest alternative, from competitors' published prices, or from a test. If the product is charged per seat or per use, convert to an average customer and say how.

## Low, base and high

Every assumed or unknown line gets three values. The script multiplies lows together, bases together and highs together, so the low case is "everything goes badly" and the high case "everything goes well". Both are unlikely, and that is the point: they bound the answer.

Keep the ranges honest:

- A known line (a count from statistics) has one value.
- An assumed line backed by a handful of interviews spans at least a factor of two.
- An unknown line spans at least a factor of three.

If the result ranges across a factor of fifty, that is the true state of knowledge. Narrow it by testing the widest line, not by tightening the numbers.

## The model file

```bash
python3 scripts/market_size.py --template > startup/market/model.json
```

Fields:

| Field | Meaning |
|---|---|
| `unit` | what one customer is |
| `currency`, `years` | currency code and the period the reach covers |
| `price_per_unit_per_year` | `low`, `base`, `high`, `status`, `source` |
| `goal_revenue_per_year` | the founder's goal |
| `segments[]` | one per country or customer type |
| `segments[].units` | `value`, `status`, `year`, `source` |
| `segments[].steps[]` | `name`, `low`, `base`, `high`, `status`, `source` |

`status` is `known`, `assumed` or `unknown`. The script stops if a number has none. Keep the file: it lets anyone rerun the estimate when a line changes.

Use one segment per country. Shares differ by country, and a single European funnel hides that.

## Reading the output

The script prints the funnel per segment, the total, and checks. Report in this order:

1. **Against the goal.** Reached in the base case, only in the high case, or not at all.
2. **Customers needed.** The goal divided by the base price, and what share of all units that is.
3. **The one-in-five flag.** If the goal needs more than a fifth of the reachable customers to buy, the plan fails on paper. Change the price, the reach or the goal.
4. **The widest line.** The assumption whose range moves the result most. Propose the test for it.
5. **The weak lines.** Everything assumed or unknown, with the source given.

Then say what follows:

| Result | Say | Next |
|---|---|---|
| The low case reaches the goal | the market carries the plan even if the guesses are poor | test the buying share |
| The base case reaches it, the low does not | it depends on (the widest line) | test that line before anything else |
| Only the high case reaches it | the plan needs everything to go right | narrow to a better segment, raise the price, or add a country, and recount |
| No case reaches it | this market, as defined, cannot carry the goal | change the unit, the price or the goal. Or stop |
| The ceiling (every unit buying) is below the goal | no amount of selling fixes this | a different market |

A market that is too small for venture funding can be a good company for its owners. Say which of the two the numbers support.

## Total, serviceable and obtainable market

Investors and grant forms ask for these. Map them from the funnel and give the definitions used, because they vary:

| Label | From the funnel |
|---|---|
| Total addressable market | all units that exist, times price |
| Serviceable market | units after "fits the product" and "has the problem", times price |
| Obtainable market | paying customers at the end of the period, times price |

Present the obtainable figure with its period and the number of customers. A slide that shows only the total invites the question the funnel answers.

## Cross-checks

- **Second count.** A chamber's register or a national office against Eurostat. A gap above a quarter needs an explanation.
- **Top-down.** If a credible published figure for the whole category exists, the bottom-up total (all units times price) should be of the same order or smaller. If it is far larger, the unit or the price is wrong.
- **Competitor revenue.** If the largest competitor's filed accounts show a turnover far below the serviceable market, ask why nobody has captured more of it. There may be a reason.
- **Capacity.** Customers in the base case divided by selling weeks. If it needs forty new customers a week from two founders, the reach line is wrong.

## Mistakes that inflate a market

| Mistake | Correction |
|---|---|
| Counting everyone in the category | apply the fit filter, starting with size |
| "One per cent of a huge number" | build the funnel. One per cent is not an argument |
| Using the US figure scaled by population or GDP | count in the country. Structures differ: the share of very small firms, who pays for health care, how regulated a trade is |
| Treating Europe as one market | one segment per country: language, law, payment habits and competitors change at each border |
| Counting users when someone else pays | count the payer |
| Multiplying by the price of the full product | use what the first customers will pay for the first version |
| Mixing years and units | one reference year and one unit per funnel |
| Rounding assumptions up to "be ambitious" | ambition belongs in the goal, not in the count |
| Ignoring churn | if customers leave after a year, the yearly figure overstates what accumulates. Note the assumption |
| Presenting a single number | always three cases and the list of weak lines |

## Growth

A count is a snapshot. If "why now" claims the market is growing, show it from the same table over several years (`--years 5`), not from a forecast. A published forecast may be quoted once with its source and date, marked assumed.

## Worked example (figures made up, method real)

Product: appointment reminders for dental practices. Goal: €120,000 a year. Price: €480 to €960 a year, base €720, assumed from two interviews.

Segment Poland, 20,000 practices (made-up count, written as known for the example):

| Step | Status | Low / base / high | Units left |
|---|---|---|---|
| all units | known | | 20,000 |
| two or more chairs | assumed | 25% / 35% / 45% | 5,000 / 7,000 / 9,000 |
| books by phone or paper | assumed | 40% / 55% / 70% | 2,000 / 3,850 / 6,300 |
| reachable in three years | assumed | 10% / 20% / 30% | 200 / 770 / 1,890 |
| buys once reached | unknown | 3% / 6% / 10% | 6 / 46 / 189 |

Result: 6 to 189 customers, base 46. Revenue €2,880 to €181,440, base €33,264. The goal needs 167 customers, which is 21.6% of the 770 practices reached in the base case: more than one in five would have to buy, and the script warns.

Reading: "On these numbers the goal is reached only if every guess lands high. The widest line is the buying share, which nobody has tested. The second is reach: 770 practices in three years is five a week. Before building, test the offer on 40 practices, and consider whether two-chair practices are the right segment or whether larger ones pay more."

That paragraph is the deliverable. The table supports it.
