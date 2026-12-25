# What if it works

Load this in step 6. Everyone plans for failure. Patrick Collison of Stripe suggests a second question: what if you succeed? After years of customers, staff and fundraising, would you still want the work? Blake Scholl of Boom puts it as: start a company only if you want to keep it. Both run large, heavily funded companies. The question works the same for a yoga studio or a tool for accountants, and it costs an hour to answer now and years to answer later.

## 1. The week calculator

Run from the skill folder:

```bash
python3 scripts/cookbook_tool.py run what-if-it-works clients=100 price=40 minutes=20 fresh=8 onboard=3 fixed=18 people=1 costs=1000
```

| Input | Meaning | Ask the founder |
|---|---|---|
| `clients` | regular customers when the plan has worked | the number you dream of |
| `price` | monthly fee per customer, euro | what you intend to charge |
| `minutes` | minutes of service per customer per month | questions, fixes, invoices, calls. Ask what the manual version takes today |
| `fresh` | new customers per month | to replace those who leave and to grow |
| `onboard` | hours to win and set up one customer | include the calls that led nowhere |
| `fixed` | hours a week on product, accounting and the rest | be honest about admin |
| `people` | how many people share this work | 1 if solo |
| `costs` | company costs per month, euro | tools, accountant, hosting, insurance |

It returns hours of service a week, hours spent on new customers, one person's working week, what is left per month before tax and pay, and the amount per hour worked.

How to read it:

- **Nothing left after costs.** The plan pays nothing even when it works. Change price or costs before looking for customers.
- **Above 55 hours.** Success is a second job on top of the first. Raise the price, shorten the service or plan a second person, and rerun.
- **Above 40 hours.** More than full time, for good. Try a higher price with fewer customers.
- **Fits a working week.** Now ask whether the founder likes what the week consists of.

The calculator counts a month as 4.33 weeks and ignores holidays, illness and busy seasons. "Left per month" is before the founder's own tax, social insurance and pay, which differ by country: `startup-taxes-europe` and `runway-and-unit-economics` take it from there.

Always rerun with one changed input the founder suggests, so they see which number moves the week most.

## 2. An ordinary Tuesday

Success on a slide is a chart. In life it is a calendar. Ask the founder to describe one Tuesday three years from now, hour by hour. Put the questions one at a time and write the answers down:

1. What time do you start, and where are you?
2. Who do you talk to before noon? Do you like these people?
3. Which problem are you solving for the hundredth time?
4. Who calls you when something breaks on a Saturday?
5. How many people depend on you turning up today?
6. When do you finish, and what do you do in the evening?
7. Which part of today do you still want to be doing in five years?

If most answers tire the founder, that is valuable and it was free. Do not argue them out of it.

## 3. One idea, four companies

The same problem can become different businesses. The cookbook's example is help for physiotherapy practices. Fill this table for the founder's own idea:

| Shape | An ordinary week | What limits it | Money needed to start |
|---|---|---|---|
| A service for about ten customers | many conversations, you know everyone by name | your hours | little |
| A subscription tool | product, support, finding new customers | cancellations and the number of support requests | some, for building |
| Courses and materials | content, talks, busy and quiet seasons | your energy and your name | little |
| An investor-backed company | hiring, reporting, fast growth | expectations about growth and an eventual sale of shares | other people's money |

None is better. They are different lives. Two things the founder should hear before choosing the last row:

- An investor usually expects strong growth and a sale of shares after some years. A founder who wants a small, calm company should say so to co-founders before taking money, and should probably not take venture capital. `fundraising-strategy` covers whether funding is needed at all.
- Dalton Caldwell's rough test for whether an idea suits venture capital: can you picture it earning hundreds of millions a year within five to ten years, with technology at its core and high margins? He also says plainly that venture funding is not required for every business. Most ideas fail that test and can still be good companies.

The service row deserves a second look. Starting with a service the founder delivers by hand brings income and customer contact from the first week, and is the cheapest way to learn what a product would have to do. `idea-validation` uses it as a test.

## 4. Define "enough"

Put numbers on it. The founder's measure may differ from anyone else's.

| | The founder's number |
|---|---|
| Money: take-home per month | |
| Hours: per week, evenings included | |
| People: employed. Zero is an answer | |
| The limit: what will not be given up for growth | |

Then compare with the calculator. If "enough" is €4,000 a month and 35 hours, and the plan gives €3,000 and 31 hours for one person at 100 customers, the gap is specific: price, service time or customer count. That is a better conversation than "is the idea good".

With co-founders, each fills the table alone, then they compare. The clash between "calm and profitable" and "fast and big" is cheaper to discover over coffee than over an offer to buy the company. If the answers differ sharply, say so and point to `founders-agreement`.

## 5. What tends to go wrong after success

From the cookbook, with the talks it draws on:

- **The product stops being fun.** One founder describes the work turning into a duty once he stopped using his own tool. Use the product as a customer once a month.
- **Sudden attention.** The same founder describes a flood of messages that nearly made him delete the project. Decide in advance who replies and what can wait.
- **Starting too cheap.** A hundred people on a low fee can mean a full-time job for less than a wage. The calculator shows this at once.
- **Dependence on one person.** If nothing works without the founder, there is no holiday and nothing to sell. Write repeated tasks down from the start.

These are individual accounts from founders of unusual companies. Treat them as warnings to consider, not as statistics.

## What to write in the brief

- The calculator inputs and outputs, with defaults named
- The chosen shape of the business and the reason
- "Enough" in four numbers, per founder
- The gap between the plan and "enough", and which input would close it
- One sentence from the Tuesday: the part the founder wants to keep doing

## When this step changes the decision

| Finding | What to do |
|---|---|
| The founder dislikes the customers or the daily work | change the shape or return to the next candidate. Do not proceed on the score |
| Success pays less than a wage | change price or segment before any interviews about the solution |
| Co-founders want different companies | stop and resolve it first. `founders-agreement`, `cofounder-conflict` |
| The founder is exhausted before starting | `founder-wellbeing`, and no decision this week |
