# Reading retention honestly: cohorts

Load this for step 6.

The method is the one David Lieb teaches at Y Combinator, with Tom Blomfield's and Ilya Volodarsky's additions, in our words. The cautions about small numbers are ours.

## Contents

1. Why cohorts
2. Three choices to make first
3. Building the table
4. Reading it
5. Ways to fool yourself
6. Small numbers
7. Revenue cohorts
8. When the lines do not flatten
9. A worked example (made up)

## 1. Why cohorts

A total hides who is in it. "55 active customers" can be 55 loyal ones or 10 loyal ones and 45 who arrived this month and will be gone next month. A cohort table follows each group of customers who started together and shows what share of them is still there later. Lieb calls it the best numerical test he knows of whether a company has made something people want.

## 2. Three choices to make first

Write all three into the metrics sheet before looking at any numbers, and do not change them afterwards.

1. **The cohort.** Customers grouped by when they started: by month for most products, by week for products used daily or weekly with enough new users per week.
2. **The action that counts as active.** Something tied to the value, not a login. Lieb's examples from large products: viewing several posts, completing a ride, opening a photo full screen. His test: sitting beside a customer, what would you look for to judge that they are getting what they came for? For paid products, a payment in the period is the simplest action and the data already exists. Better still is "paid and used".
3. **The period.** Match how often the product is meant to be used: daily or weekly for communication and entertainment, weekly or monthly for work tools, monthly for subscriptions billed monthly, longer for things bought rarely such as travel.

## 3. Building the table

By script, from an export with a customer id and a date for each payment or key action:

```bash
python3 scripts/cohorts.py startup/metrics/activity.csv --period month --until 2026-11
```

By hand, with under fifty customers:

1. One row per starting month. First column: how many customers started that month.
2. Next columns: of those, how many were active one month later, two months later, and so on. A customer counts once per period however often they were active.
3. No cell can exceed the cohort's starting size.
4. A second table divides each row by its starting size. The first column is 100% by definition.
5. Leave out the current, unfinished period. It will always look like a drop.

Reading directions: along a row is one cohort's life. Down a column compares cohorts at the same age, which shows whether newer customers stay better than earlier ones. A diagonal adds up to the customers active in one calendar month.

Keep customer identifiers internal. The export needs an id and a date, nothing else.

## 4. Reading it

Lieb's central point: what matters is whether the lines go flat. The level is secondary.

| Shape | What it means |
|---|---|
| Falls, then settles at a level and stays | a group of customers keeps the product. They accumulate. This is the sign to look for |
| Starts high, keeps falling toward zero | nobody stays. Growth is refilling a leaking bucket and will stop when new customers run out |
| Settles, then rises | customers return or expand. Rare and very good |
| Newer cohorts settle higher than older ones | the product or the choice of customer is improving |
| Newer cohorts settle lower | growth is reaching people the product fits less well |

His example: a product with 75% of users left in week three sounds strong, and is doing badly if the line is still falling in week four. Blomfield says the same of paying customers: he would take retention that flattens at 20% over a higher start that goes to zero.

Levels mentioned in the sources, as observations and not standards: Lieb says the weekly lines of a very large consumer photo product flattened between 20% and 40% depending on country and device. Volodarsky describes good retention as a plateau, often at 20% to 30% or more for the products he saw, and a cohort down to about 6% by week four as a problem. Consumer and business products differ so much that no single level applies.

How long is "flat"? At least three consecutive periods with little change, in cohorts old enough to have them. The script calls a cohort flat when its last three periods are within five points of each other, and that threshold is a convenience, not a rule.

Draw the layer-cake view when there are enough cohorts: stack each cohort's active customers by calendar month. Thick old layers under a growing total is the picture of a company that keeps what it wins.

## 5. Ways to fool yourself

From Lieb, who describes doing several of these himself:

- **Widening the period** until the line looks flat. Weekly to monthly to quarterly.
- **An action that is too easy.** Opens triggered by notifications or emails. Clicks on a badge.
- **"Still paying" as the only test.** Use stops before payment stops, especially on annual plans. A customer on an annual contract who never logs in is a cancellation that has not happened yet. Where possible use "paid and active".
- **Quoting one figure** ("80% retention") without saying of whom, over what period, measured when.
- **Trusting a tool's chart** without knowing its definition. Some show "came back at any time since", which only goes up. Build the table by hand once and reconcile.

Ours:

- **Leaving out the cohorts that look bad**, or starting the table after a clean-up.
- **Mixing free and paying users** in one table.
- **Counting friends, family and investors** as customers. Mark them and read the table with and without.
- **Reading the unfinished month.**
- **Calling a line flat after two periods.**

## 6. Small numbers

Most early companies have cohorts of five to twenty customers. Then:

- Read counts. "6 of the 12 who started in June still pay" is true. "50% retention" suggests a precision that is not there: one customer is eight points.
- Combine months into quarters if that makes cohorts readable, and say that you did. This is the one acceptable reason to widen a cohort, and it is done to the grouping, not to the definition of active.
- Know every customer who left by name, and why. With twelve customers the table is a prompt for twelve conversations.
- Do not split small cohorts by segment and compare percentages. List the customers who stayed and those who left, and look at what each group shares.
- A single large customer leaving can halve revenue retention. Show customer retention and revenue retention side by side.

The script warns for cohorts under twenty. That mark is a reminder, not a statistical threshold.

## 7. Revenue cohorts

For business products where customers pay different amounts, also follow the money: what each cohort pays in each later period, as a share of what it paid in its first full period.

- Blomfield's net revenue retention: a cohort's revenue a year on divided by its starting revenue, with cancellations, reductions and expansions all included. Above 100% the cohort grows without any new sales.
- His benchmarks, for venture-backed business software: early-stage companies well above 100%, with 125% to 150% called great, partly because early prices are too low and products gain features; mature companies at 110% to 120%; below 100% a sign that something is wrong. One investor's rules of thumb for one kind of company.
- With a handful of customers the figure swings on one account. State it with the count: "seven customers started in Q1 at €2,100 a month; in Q4 six remain and pay €2,400".

## 8. When the lines do not flatten

The table says that something is wrong, not what. Lieb: go and talk to customers. His levers, cheapest first:

1. **Find the flat segment.** Look for a group inside the customers (by trade, size, country, how they arrived) whose members stay. With small numbers, do it by listing names. That group is the positioning: tell `positioning`.
2. **Bring in better-fitting customers.** Often the easiest lever: stop acquiring the kind that leaves.
3. **Fix the start.** Help new customers reach the first valuable result sooner. For business products this is setup and onboarding, done by the founder.
4. **Improve the product** for those who stay: the thing they value, faster or more complete.
5. **Add reasons to return** that come from other users, where the product has any.

Blomfield's rule when retention is poor: talk to customers who left before spending on sales and marketing. The cookbook's version: stop spending on acquisition, find the happy minority, call three people who left and ask what they use now, change one thing and give it a month.

## 9. A worked example (made up)

Monthly cohorts, activity defined as "paid in the month", up to November 2026:

| Cohort | Size | M+0 | M+1 | M+2 | M+3 | M+4 | M+5 |
|---|---|---|---|---|---|---|---|
| 2026-06 | 12 | 12 | 8 | 6 | 6 | 6 | 6 |
| 2026-07 | 27 | 27 | 16 | 9 | 10 | 11 | |
| 2026-08 | 20 | 20 | 14 | 6 | 7 | | |
| 2026-09 | 15 | 15 | 10 | 7 | | | |

Reading: June's twelve lost half within two months and the remaining six have paid for four months running. July's 27 fell to nine and has crept up to eleven, because two customers came back. August is too young to call. What can be said: in the two oldest cohorts about four in ten remain after the early loss, and those who remain stay. What cannot be said: that retention "is 40%". Next step: list the 17 who stayed from June and July and the 22 who left, and see what separates them. In this made-up case 14 of the 17 are clinics without a receptionist, and most who left had one.
