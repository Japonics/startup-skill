# After the verdict: go, change one thing, or stop

Load this in steps 7 and 8. It holds the decision tree, the four things a founder can change, how to tell a pivot from flailing, how to run a last test, and the evidence to have before building. The cookbook article on pivoting has not been reviewed by a lawyer: where money and deadlines are involved, this page sends the founder to one.

## The decision tree

```bash
python3 scripts/cookbook_tool.py run pivot-or-stop answers=1,1,2,1
```

Four questions, in this order. Give one number per answered question. Run with fewer answers to see the next question.

| # | Question | 1 | 2 |
|---|---|---|---|
| cash | Does the company pay its bills on time, with enough money for the next three months? Count taxes, social contributions and salaries | yes: next question | no: **money and deadlines first** |
| problem | Do people spend time or money today to cope with this problem? | yes, with proof: next | no or unknown: **look for another problem** |
| return | Do people who tried the solution come back or keep paying? | yes, though few: **stay and fix sales** | no: next |
| will | Do you want to work on this problem for another year, and can you afford one proper test? | yes: **change one thing** | no: **finish properly** |

The five results:

| Result | What it means | Next |
|---|---|---|
| Money and deadlines first | a change of direction has to wait. Work out what the cash covers and talk to a restructuring or insolvency lawyer this week | `exit-or-shutdown`, `runway-and-unit-economics` |
| Look for another problem | new features will not help. Go back to the same group and ask what really costs them time and money | `startup-ideas`, `customer-interviews` |
| Stay and fix sales | the product helps someone. What is missing is reach. Find ten people like those who come back | `first-customers`, `positioning` |
| Change one thing | keep the problem, change the solution, the group or the price. One at a time, with a threshold and a date | a new test card |
| Finish properly | a legitimate decision. Tell customers and co-founders, settle what is owed, keep notes and contacts | `exit-or-shutdown` |

### Why cash comes first

A company in debt cannot wait for a better idea. Once it can no longer pay what it owes, many countries give the people who run it a short period to file for insolvency, after which they may be personally liable. In Germany the managers of a legal entity must file without culpable delay, at the latest three weeks after the company becomes unable to pay and six weeks after over-indebtedness (InsO § 15a(1)). The cookbook's article on closing a company gives the periods for Poland, France, the Netherlands, Estonia and the United Kingdom. We did not open those sources for this skill, and the rules are being harmonised at EU level, so take the country's deadline from `exit-or-shutdown` and from a lawyer, not from memory.

What the agent does when the answer to the first question is "no" or "not sure": stops discussing pivots, says a lawyer is needed this week, lists what to bring (debts with due dates, assets, six months of bank statements, articles of association, loan and guarantee contracts, latest accounts), and does not estimate whether the company is insolvent. That is a legal assessment.

A founder without a company and without debts skips this: for them the first answer is "yes" as long as their own household can carry the next three months. If it cannot, that is the constraint to solve first, and `runway-and-unit-economics` covers the household side.

## Four things that can fail

| What fails | How you can tell | What to change |
|---|---|---|
| The problem | conversations are pleasant and nobody has a workaround | go back to looking for a problem |
| The group | some pay gladly, others shrug | keep only the first kind and find more of them |
| The solution | people try it and do not return | another way to the same result |
| The price or model | "nice, but not for that much" | another way of charging, or another payer |

Change one. Two at once explains nothing, because a better result could come from either.

## Thesis and solution

Write the thesis in one sentence without the product's name: "Small practices lose money on visits cancelled at the last minute." If the founder still believes it after the tests and has evidence, the solution changes and the thesis stays.

The cookbook's example is NVIDIA, whose first graphics technology was wrong. By Jensen Huang's account the company dropped the approach and kept the belief that some computing is worth accelerating with a separate chip, and told its customer early that it could not deliver. The useful lesson is the last part: bad news given early leaves room to act. The rescue that followed was unusual and is not something to plan on.

## Pivot or flailing

Dalton Caldwell's Y Combinator lecture on pivoting gives the clearest practitioner's account. In our words:

**Good reasons to change direction**

- Weeks or months of trying to get users, with nothing to show.
- The founder dislikes the work or is not the right person for it.
- Success depends on something outside the founder's control arriving, such as a technology or habit becoming mainstream.
- The founder has run out of ideas for making it work.

**Bad reasons**

- Avoiding hard work, selling above all.
- Changing ideas as a habit.
- Chasing whatever was in the news this week.

**Why founders wait too long**

- Money and time already spent feel like a reason to continue. They are gone either way. Ask: would I start this today, knowing what I know?
- A little traction keeps hope alive. Caldwell observes that founders who fail outright change course sooner and with less regret than those with a trickle of users.
- Customers are polite, and politeness is taken for interest.
- Fear of looking weak, and advice to "never give up".

**The cost of the opposite error**

Changing constantly wears a team out and can kill a company more surely than a mediocre idea. Caldwell's condition for a change to count: the previous attempt was actually built, shipped and tested. A change of idea without a test is not a pivot. He also advises against hiring while still changing direction.

Our rule from the cookbook: a third change in six months without new customer conversations is a way to avoid hearing no. Say that to the founder.

Research gives a calmer picture than the stories. A field study of seven early-stage energy and cleantech firms and 93 of their strategic decisions (Kirtley and O'Mahony, Strategic Management Journal, 2023) found that no firm changed direction in one move. Changes built up as new information clashed with what the founders believed. Seven firms in one sector is a small base. The practical consequence is still sound: keep a decision log and reread it monthly.

```text
Date:
Decision:
What we believe today:
What evidence could prove it wrong:
When we will check, and the threshold:
```

Entries go in `startup/decisions.md`.

### Choosing the next direction

Caldwell scores a candidate direction on four criteria, 1 to 10 each, averaged: how large the business could be, how well it fits the founders, how easy it is to get started, and early feedback from the market. His examples are companies whose new idea scored far higher on founder fit than the one they left. Use it to compare two or three directions, with a sentence of evidence per number. `startup-ideas` has the full method.

What changes in Europe: his advice is to prefer directions that can be built and tested quickly and to know whether the business suits venture funding before committing. A European founder who is not raising venture capital can drop the size criterion to "large enough for what I need" and keep the other three.

## The last test

When the founder wants one more attempt:

1. **Count the cash.** Set aside what closing would cost: taxes, accounting, refunds to customers, notice periods. What remains is the test budget.
2. **Pick one change.**
3. **Write the threshold and the date.** For example: five payments by 31 March.
4. **Show the card to an outsider** and arrange to talk the day after the deadline.
5. **Do what it says.** If the threshold was not reached, the founder stops.

The agent's job on the day after: read the card back, state the result, and not help find reasons for a sixth test.

## Stopping

Stopping is a result of the method working. The founder keeps the notes, the contacts and what they learned about a group of customers, and loses the least money available.

Things to say plainly:

- Delay has a price. Research on business failure accepts that a short delay can help a founder come to terms with the loss, and it raises the financial cost (Shepherd and colleagues, cited in the cookbook; we did not open the paper). Give the delay a limit.
- Customers who paid must be told and refunded or served out, as the terms say.
- Co-founders decide together. If they disagree, `cofounder-conflict`.
- A registered company has closing steps and deadlines of its own: `exit-or-shutdown`.
- The founder may feel worse than the numbers justify. `founder-wellbeing`.

On why companies close: the cookbook cites a CB Insights analysis of closed venture-backed startups in which running out of capital and a poor fit with the market were leading causes, the causes overlapped, and lack of money was mostly the final symptom. We could not open the report on the day of writing, and the sample is venture-backed companies. The order of events it suggests is the useful part: first nobody comes back, and much later the money ends.

## Go: the evidence to build

```bash
python3 scripts/cookbook_tool.py run time-to-build-mvp answers=y,y,n,p,y,y,n,p
```

Eight statements, yes only with proof:

| # | Statement | Proof |
|---|---|---|
| 1 | Notes from at least five conversations with people the founder did not know | the notes |
| 2 | Three people told the same story in their own words | the synthesis |
| 3 | Someone has paid, signed an order or regularly gives their time | a transfer, a signature, a calendar |
| 4 | The result has been delivered by hand to at least one person | what was delivered |
| 5 | The first five users can be named | the names, in the private list |
| 6 | The first version has one path, describable in two sentences | the two sentences |
| 7 | There is a list of things the first version will not do | the list |
| 8 | Budget and time remain for at least two rounds of changes after building | the numbers |

| Score | Reading | Next |
|---|---|---|
| under 50% | too early | conversations and a manual service |
| 50% to 79% | get the missing evidence first | each "no" is a task of a week or two. Start with money and first users |
| 80% or more | build | one path, for the five named people. `mvp-scope` |

The cookbook's short form: build when specific people pay or give their time for a manual version and the founder is running out of hours to serve them.

Y Combinator pushes harder towards building early. Michael Seibel's advice is to launch something crude quickly, because a founder only starts learning about a solution once a product is in front of a customer, and to resist both the fear of showing an imperfect product and the belief that the perfect one can be designed in advance. His method: a fixed deadline of weeks, a written list of features, then cutting that list to what a desperate customer needs to start.

The two views fit together. Interviews and manual tests establish that the problem and the willingness to pay are real. Once they are, further interviewing is delay, and a small product for named users is the next test. Where they differ, note the context: Seibel speaks of software founders who can build in two weeks at no cost but time. A non-technical founder who must pay an agency should hold to the scorecard, because for them building is the expensive test.

Things to watch after "go":

- **"I will build first and show it later."** Every week without a user raises the chance of improving the wrong thing.
- **One customer's feature list.** Ask whether two other people would pay for that feature.
- **The whole budget in version one.** Keep a reserve for changes.
- **Payments already taken.** They are commitments with dates.
