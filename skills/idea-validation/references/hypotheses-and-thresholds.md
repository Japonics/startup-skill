# Hypotheses and thresholds

Load this in steps 1 and 2. It covers why the threshold is written first, how to split an idea into testable assumptions, how to rank them, and how the threshold is derived.

## Why write the threshold before the result

Any result can be explained the way the founder likes. Two payments become "our first customers". Zero becomes "bad timing". One page written earlier protects against that: what is being tested, how, and which result changes the decision.

There is research behind it. Arnaldo Camuffo and colleagues ran randomised trials in which some founders were taught to state hypotheses and test them the way scientists do. A replication across four trials with 759 firms found that trained founders were more likely to abandon ideas, and made a few changes of direction where others made none or many. Dropping a weak idea early saves the money a late failure would cost. The published summary we opened gives no effect sizes, so we state none.

The agent's part: hold the founder to the card. When a founder asks whether two payments out of forty is "good", the answer is whatever the card said before the test.

## The idea as a belief

Write one sentence:

> We believe that (who) has (problem), copes today by (workaround), will pay (how much, how often) for (what result), and that we can reach them through (channel).

Kevin Hale of Y Combinator describes an idea as a hypothesis with a problem, a solution and an insight into why it will work. The sentence above adds the two parts that most often fail in practice: price and channel.

## Five assumptions

| Assumption | Question | Evidence that counts | Evidence that does not |
|---|---|---|---|
| Customer | Does this group exist, and can we name members? | names, a register, people already spoken to | "small businesses" |
| Problem | Do they lose time or money on it today? | a workaround they built, money already spent, three matching stories from strangers | agreement that it is annoying |
| Solution | Would this result fix it for them? | they used a manual version and came back | they liked the mock-up |
| Price | Will they pay this much? | a payment, a signed order, a deposit | "I would pay for that" |
| Channel | Can we get in front of enough of them at a cost we can bear? | replies and meetings from a repeatable source | one introduction from a friend |

For each, write the evidence so far and mark it known, assumed or unknown. Be strict: evidence from friends is assumed. Evidence from interviews in which the idea was pitched is assumed.

## Ranking

Score each assumption on two questions, high, medium or low:

1. **If this is false, is the idea dead?** A wrong price can be changed. A missing problem cannot.
2. **How thin is the evidence?**

Test first the assumption that is high on both. Typical orders:

- Nothing known: problem first, by conversation (`customer-interviews`). Do not test price for a problem nobody has confirmed.
- Problem known from interviews: price next, with an offer.
- Problem and price known from a few payments: channel next, by trying to reach the next twenty the same way.
- "Can we build it" belongs at the top only for products where the technology itself is in doubt. For most software it is the least risky assumption and the one founders most enjoy working on.

One assumption per test where possible. A manual service sold at a price tests problem, solution and price together, which is why it is so useful, and why its failure needs conversations to tell which of the three failed.

## Where the threshold comes from

The calculator starts from the founder's goal, not from anyone else's conversion rates.

```bash
python3 scripts/cookbook_tool.py run honest-validation target=2500 price=50 reach=1000 test=40 paid=0
```

| Input | Meaning | How to ask |
|---|---|---|
| `target` | monthly revenue that makes this worthwhile, euro | "At what monthly revenue would you say this was worth it?" Use the "enough" figure from `startup/ideas/chosen-idea.md` if it exists |
| `price` | price per customer per month, euro | for one-off sales, divide by the months a customer stays or between purchases, and say you did |
| `reach` | people in the group the founder can reach in a year | personal contacts, referrals, events. Not the size of the market |
| `test` | how many people will see the offer in this test | counted individuals, not page views |
| `paid` | how many paid | 0 before the test |
| `done` | is the test finished | 0 while planning or running, 1 afterwards. With 1, zero payments are read as a failed test |

Worked through with the defaults: €2,500 a month at €50 means 50 customers. Reaching 1,000 people in a year, one in twenty has to buy: 5%. In a test with 40 people that is 2 payments. And a sound idea, one whose true rate is exactly 5%, would score zero in a test of 40 about one time in eight (13%).

### Reading the calculator

| Output | Meaning | Action |
|---|---|---|
| Share who must buy is above 20% | the plan needs more than one in five people reached to become customers | change the plan first: raise the price, widen the reach, lower the goal. Then recalculate |
| Chance of zero is above 30% | the test is too small to tell a sound idea from a weak one | enlarge the test. `python3 scripts/read_result.py --plan --needed <rate>` shows sizes |
| Neither | the threshold stands | write it on the card with the end date |

The 20% and 30% lines are the cookbook tool's own warning levels. They are judgement calls, not research findings.

### What the calculator assumes

- That the people in the test are typical of the group. Friends are not. People who already said yes in an interview are not.
- That reach is real. If the founder cannot show where 1,000 people will come from, the needed rate is higher than it looks.
- That price and goal are per month. Annual contracts and one-off sales need converting.

### When the numbers are small

In a test of 40 with a threshold of 2, one person decides the outcome. That is the nature of small tests, and the answer is not to pretend otherwise. `read_result.py` shows the range of true rates that fit a result. Use it to plan the size and to read the result, and say the range out loud.

A practical floor: show the offer to enough people that a sound idea would score zero less than 30% of the time. For a needed rate of 5% that is 24 people. For 2% it is 60. For 10% it is 12.

## The three lines

Write them in the founder's words, with numbers and a date:

- **Go on** if at least (threshold) of (test size) (pay / sign / book) by (date).
- **Change one thing** if fewer do, and the people who said no point to another group, price or scope.
- **Stop** if fewer do and those conversations show no other group and no other problem. Or, for a second and larger test: if fewer than (number) of (size) do.

Add the biggest thing that could distort the result ("everyone in the test knows me", "the offer goes out in the holiday week") and the name of one person outside the company who gets the card today.

Rules that keep the card honest:

- The threshold is never changed after the test starts. To use a different one, run a new test with a new card.
- The end date is part of the test. Two weeks is enough for most offers.
- A weaker signal needs its own conversion assumption. "30 sign-ups" is a threshold only if the card also says how many of them must later pay.
- Friends are counted separately from the first day.

## What counts as a "yes"

| Signal | Worth |
|---|---|
| "Great idea, keep me posted" | nothing |
| An email address on a waitlist | little. It takes seconds |
| A booked call, or an hour spent setting something up together | a fair amount, more from a busy person |
| A letter of intent from a company, with a price and a date | a lot, if the person who holds the budget signs it |
| A deposit, a pre-order or a paid service | the most |

Stated willingness to pay runs high. The cookbook cites a meta-analysis by Schmidt and Bijmolt in which people on average named amounts clearly above what they really paid. It covered consumer goods, so for business services treat it as a warning and not as a correction factor. We could not open the paper ourselves on the day of writing.

## Worked example (made up)

Two founders in Vilnius believe housing associations will pay €80 a month to have repair requests collected and tracked.

| Assumption | Evidence | Status | If false | Evidence thin? |
|---|---|---|---|---|
| Customer: associations with 50 to 300 flats in Vilnius | a public list, 4 managers spoken to | known | dead | low |
| Problem: managers lose hours chasing requests | 3 of 4 told the same story | known | dead | low |
| Solution: one phone number and a tracked list fixes it | none | unknown | changeable | high |
| Price: €80 a month | one manager said "that sounds fair" | assumed | dead at any price | high |
| Channel: the managers' association meeting | one invitation to speak | assumed | changeable | medium |

Test first: price, together with solution, through a manual service. Goal €4,000 a month, price €80, reach 150 associations in a year: 50 customers, one in three. The calculator warns that more than one in five must buy. So before any test the founders change the plan: reach the neighbouring cities too (400 associations, 12.5%). Test: offer the manual service to 20 managers within two weeks. Threshold: 3 sign a one-page order and pay the first month. Chance a sound idea scores zero at that size: 7%.
