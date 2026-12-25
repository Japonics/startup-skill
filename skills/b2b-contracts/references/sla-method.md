# How to promise availability without lying

Contents: 1. Whether to promise at all. 2. Measure first. 3. What the percentage means. 4. Definitions that decide everything. 5. Support times. 6. Credits. 7. When the promise is broken.

## 1. Whether to promise at all

"We do not have an SLA yet. Here is our status page and our record of the last months" is an acceptable answer for a young product. A false percentage is not. Offer an SLA when a customer asks, when their process stops without you, or when it is part of a higher plan.

Three levels, in the field `promise` of `assets/sla.html`: a **goal** without money attached, a **binding** promise with credits, or support times only.

## 2. Measure first

1. Take an external monitor that performs the action the customer cares about (log in, open, save), not one that fetches the start page.
2. Keep a list of outages with start, end and cause: `assets/outages.example.csv`. Add the ones customers reported and the monitor missed.
3. Run `python3 scripts/sla_calc.py history outages.csv --from 2026-07 --to 2026-12 --promise 99.5`.
4. Promise less than your worst month. With fewer than six months of record, choose a goal (rule of thumb).

**Your suppliers set the ceiling.** If your service stops when hosting, login provider or database stops, the shares multiply. Two parts with 99.9 percent each give about 99.8 together. Read the promises of your suppliers: they often pay a credit that is far smaller than what you owe.

## 3. What the percentage means

`python3 scripts/sla_calc.py allowed 99.5` prints the minutes. In a month of 30 days:

| Promise | Outage allowed | What it takes |
|---|---|---|
| 99 percent | 7 h 12 min | somebody looks in the morning |
| 99.5 percent | 3 h 36 min | alarm on a phone, in the evening too |
| 99.9 percent | 43 min | an on-call plan and a tested way back to the last version |
| 99.95 percent | 22 min | no manual step in the recovery |
| 99.99 percent | 4 min | a second place that takes over by itself. Not for a team of three |

The last column is a judgement, not a measurement. The site reliability book listed in `references/sources.md` explains why each further nine costs much more than the one before and why the user often does not notice it.

A month and a year are different promises: 99.9 percent per year allows one outage of almost nine hours. Customers read "99.9" and think of a month. The template measures per calendar month.

## 4. Definitions that decide everything

| Question | Fair answer in the template | Trick to avoid |
|---|---|---|
| What counts as available? | users can do the named main actions | "the server answers" |
| When does an outage start? | failed checks or the report, whichever is first | only from the report |
| What is excluded? | announced maintenance up to a limit, the customer's own faults, force majeure, beta functions | "problems of third parties", which means your hosting |
| How long may maintenance take? | hours a month and a window | unlimited |
| Who measures? | you, with public figures, and the customer may object | you, in secret |
| Which clock? | a named time zone | none named |

Excluded minutes leave both sides of the fraction: (minutes of the month minus excluded minus outage) divided by (minutes of the month minus excluded).

## 5. Support times

Promise a first answer and regular news, not a repair. Nobody knows how long an unknown fault takes. Levels: 1, nobody can work; 2, an important function is broken; 3, everything else.

Before you write an hour, count people. Answers around the clock need several people who take turns, and labour law limits on-call time: ask an employment lawyer before employees do it. One founder with a phone is not a plan for the third week.

## 6. Credits

A credit is a price reduction for a worse month. It is not a fine and not the end of the customer's rights. German rental law, for example, reduces the price by itself for the time of a defect (§ 536 BGB), so a clause that makes credits the only remedy is weak there.

- Two or three steps, highest at 10 to 30 percent of the monthly fee (rule of thumb).
- Calculate a bad month: `python3 scripts/sla_calc.py credits outages.csv --month 2027-03 --sla sla.json --fee 900`.
- The customer asks for the credit within a period. If you want to be better than the contract, send it without being asked. It costs little and is remembered.
- A right to leave after several bad months is worth more to the customer than a higher credit, and costs you nothing if you keep your promise.

## 7. When the promise is broken

1. Tell the customers during the outage, not after it. Status page first.
2. Within a few days: what happened, how long, what changes. No excuses about suppliers.
3. Calculate with `sla_calc.py credits`, send the result with the list of outages.
4. If data was lost or seen by others, this is an incident: skill `incident-and-breach-response`. Other deadlines run.
5. If the same promise breaks twice in six months, the promise is wrong, not the month. Change it at the next renewal and say why.
