# Runway: the method

A method, without rates: what is owed in tax and contributions comes from the accountant or the authority's page.

## Contents

- Counting cash
- Two runways
- Three scenarios
- The plan B date
- Stretching both
- When the company may not be able to pay
- Worked example (made up)
- Traps

## Counting cash

Runway is the number of months the money lasts. Kirsty Nathoo, Y Combinator's chief financial officer, teaches founders to take three numbers from the bank and nothing else: the balance, money in, money out (Startup School, recap published 2 October 2019). Her definitions, in our words:

- **Burn** is money out minus money in, which is the fall in the bank balance over a period. For lumpy costs use an average, for example over three months.
- **Runway** is the balance divided by average burn. An optimistic burn figure lengthens the runway only on paper.
- **Growth rate** is this period's revenue minus the last period's, divided by the last period's.

She adds that founders should look at these at least weekly, and daily when runway is short.

Corrections, in order:

1. **Start with the bank balance.** An invoice the customer has not paid is not money yet.
2. **Take out what belongs to others.** VAT collected, tax advances and social contributions due are passing through. In Europe this is the largest single error: a company with €40,000 in the bank and €5,000 of VAT due has €35,000.
3. **Average three months of costs.** Add yearly charges divided by twelve: domains, accounting year-end, insurance, annual software plans.
4. **Count the founders.** Pay actually taken goes into costs with its tax and contributions. If pay is zero, write a second version at what the job would cost: zero pay hides what the company really costs, and Nathoo lists under-counted founder time among the common mistakes.
5. **Count a hire at full cost.** Nathoo's US rule of thumb is 25% to 50% on top of salary. In Europe the employer's contributions, notice periods and holiday pay differ by country: ask the accountant for the total monthly cost of the role and the cost of ending it.
6. **Leave out money that has not arrived.** A grant decision, a signed term sheet and a verbal yes are not cash. Many European grants pay in arrears against costs already spent, so they lengthen runway later than founders expect: ask the programme when the first payment actually arrives.

## Two runways

Guides count the company's. The founder also has rent, loan payments and food. Count both and use the shorter.

- **Company:** (cash minus amounts owed) divided by (costs plus founders' pay minus income received). Costs here include the tax and contributions on that pay; the pay itself is the take-home amount, so that the same figure can be used in the household line.
- **Household:** savings set aside for this project divided by (living costs minus other reliable income minus pay from the company). Remove the emergency fund from savings first: it is not for the startup.
- **Time the founder has:** the shorter of the two.

The two are linked through pay: raising the founder's pay lengthens the household's runway and shortens the company's. The calculator shows both sides of that trade.

Paul Graham's "ramen profitable" (July 2009) is the same idea from the other end: a company whose revenue covers its founders' living costs no longer needs outside money to survive, which changes the founders' position with investors and their morale. In this sheet that moment is when the household shortfall is covered by pay the company can afford from revenue. In much of Europe "living costs" include social contributions that fall due in a month with no revenue: take them from `startup-taxes-europe`.

## Three scenarios

| Scenario | Income | Costs |
|---|---|---|
| Bad | the biggest customer leaves tomorrow | as today |
| Current | three-month average | as today |
| Good | signed contracts only | with the hire that is planned |

Decide on the current one. The bad one is a test of readiness. The good one is deliberately strict: only what is signed.

## The plan B date

A date in a calendar works better than a number in a spreadsheet.

1. Take the shorter runway from the current scenario.
2. Subtract the reserve: the months the founder would need to find a job, or to wind the company down properly. The calculator's default is three. Ask how long the last job search took.
3. Convert to a date and write it on the sheet and in `startup/decisions.md`.
4. Write what plan B is. Graham's advice in "Default Alive or Default Dead?" is to have it in writing together with the point at which it starts, because founders who assume investors will save them usually find out late.
5. Set two or three checkpoints before the date, each with a number that can be read off the sheet.

For a company living on a round: Nathoo's guidance is to assume the money in the bank is the last, to start deciding between raising and reaching profit at about twelve months of runway, and to remember that raising can take about three months, so six months left is already late. Whether rounds in the founder's country take longer than that is a question for founders who closed a round there in the last year: ask two.

## Stretching both

- **Company:** invoice at once, ask for a deposit, sell yearly payment up front, cancel unused subscriptions, cut product scope.
- **Home:** keep a part-time job, agree a fixed if modest payment from the company, postpone large purchases.
- **Both:** every month spent building is a month not spent selling.

On keeping a job: a study by Joseph Raffiee and Jie Feng followed thousands of people starting businesses in the United States and found that those who left their jobs in stages were 33% less likely to fail than those who quit at once (reported in Harvard Business Review, August 2014). It does not show that keeping a job causes survival: more cautious people may simply choose that route.

The common rule "save 6 or 12 months before quitting" has no study behind it that the cookbook's authors could find. A better measure is how long the founder would need to find work again.

## When the company may not be able to pay

EU law requires Member States to ensure that, where insolvency is likely, directors have due regard to the interests of creditors and other stakeholders, to the need to take steps to avoid insolvency, and to avoiding deliberate or grossly negligent conduct that threatens the business (Directive (EU) 2019/1023, Art. 19). National law turns this into deadlines for filing and into personal liability, which differ by country, and the United Kingdom has its own rules.

What the agent does: if any scenario shows debts unpaid on their due date, say so, name the month, and tell the founder to see a lawyer now with the forecast and the list of creditors. Do not state a national filing deadline unless it comes from a source opened that day.

Also: a personal guarantee to a bank or landlord turns a company debt into a household debt. Put guarantees into household costs in the bad scenario.

## Worked example (made up)

A company in Porto has €40,000 in the bank, of which €5,000 is VAT owed. It spends €6,500 a month plus €1,500 of founder's pay and receives €3,000. Net burn is €5,000, so the money lasts 7 months. Without subtracting the VAT it would look like 8.

The household needs €2,800 a month, has €700 of other income and the €1,500 from the company: short by €600, with €7,200 of savings. That is 12 months. The company is shorter. With three months kept in reserve, plan B starts in 4 months.

Reproduce it: `python3 scripts/cookbook_tool.py run runway cash=40000 owed=5000 costs=6500 pay=1500 income=3000 savings=7200 living=2800 other=700 reserve=3`.

## Traps

- **VAT counted as cash.**
- **Invoices counted as income.** Count money received.
- **A grant or round that is not in the bank.**
- **Zero founder pay.**
- **Runway computed once.** It changes every month; Nathoo's second mistake is not looking often enough.
- **Outsourcing the numbers.** A bookkeeper works from statements and can guess wrong. The founder stays responsible and should question anything odd in the monthly report.
- **Hiring to fix slow growth.** Graham calls hiring too fast the biggest killer of funded startups; Nathoo says headcount is not a measure of success and suggests watching revenue per employee.
