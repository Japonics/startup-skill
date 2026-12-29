---
name: metrics-and-pmf
description: Sets up the few numbers an early company should watch and gives an honest reading of product-market fit. Produces a metrics sheet (one primary metric and three to five supporting ones, each with a written definition), a weekly review template with a goal, a cohort retention table read for whether it flattens, and a dated fit verdict with the evidence for and against. Use when a founder asks "what should I measure", "which KPIs matter at my stage", "are we growing fast enough", "do we have product-market fit", "how do I read retention", "should I start spending on marketing", "what does my survey result mean" or "are we default alive". Not for runway and unit economics in depth (use `runway-and-unit-economics`), not for installing analytics on a site (use `web-analytics`), not for deciding to pivot or close (use `idea-validation` and `exit-or-shutdown`), not for investor reporting formats (use `fundraising-strategy`).
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: customers
---

# Metrics and product-market fit

The founder leaves with one number to steer by, a handful that keep it honest, a twenty-minute weekly routine, a retention table built from their own customers, and a written verdict on fit that says "yes", "not yet" or "cannot tell" with the evidence. This skill does not declare fit from a survey, a funding round, a waiting list or a good month, does not turn five customers into percentages, and does not build a dashboard of thirty numbers.

## Ground rules

1. **Work in the founder's language.** Reply in the language they write in. Write documents in the language of the market they are for.
2. **Europe first.** Ask which country the company and its customers are in before anything that depends on law, tax or money. Amounts in euro unless the country section says otherwise. Never present US practice as the default.
3. **Known, assumed, unknown.** Mark every important statement as one of the three. An assumption is never written as a fact.
4. **Say the uncomfortable thing.** If the evidence says stop, wait or start over, say so first and plainly, then show the evidence.
5. **Nothing invented.** No made-up numbers, quotes, customers, statistics, legal provisions or links. If you cannot support it, say what to check and where.
6. **Nothing stale.** Laws, rates, fees, deadlines, prices, programme terms and platform rules change, so this skill gives the rule and the place to read it, not today's state. Before you say that a rule applies now, or name a current figure, open the official page and say where and when you read it. If you cannot open it, give the link and say the point is unchecked.
7. **A base, not a finished document.** Everything here is general information and working material, not legal, tax, financial or medical advice, and never ready to use as it is. Whenever an answer has a legal, tax or accounting side, a short answer in chat included, end it with a note in the founder's language: this is a starting point, a lawyer, tax adviser or accountant in the right country must confirm it before they publish, sign, file or pay, and these are the points to ask about.
8. **Protect people's data.** Do not put customers' or employees' personal data, secrets or credentials into prompts, searches or files you publish.
9. **Do the work.** Ask at most five questions, then produce the result. Prefer a finished draft with marked gaps over a list of things the founder could do.

## Before you start

Read, if they exist: `startup/brief.md`, `startup/decisions.md`, `startup/metrics/` (earlier sheets and reviews), `startup/numbers/` (cash, costs, unit economics), `startup/sales/pipeline.csv` (stage counts only), `startup/pricing/pricing.md`, `startup/positioning/positioning.md`.

Ask only what is missing, five questions at most:

1. What stage are you at: before launch, launched without revenue, or with paying customers? How many customers or active users, and since when?
2. How do you make money (subscription, usage, one-off, marketplace, advertising, not yet)? What does a typical customer pay and how often?
3. Cash in the company account without money owed for VAT and taxes, monthly costs including the pay you need, revenue in each of the last three months.
4. What do you track today, and where does it live? Can you export a list of payments or key actions with a customer id and a date?
5. What decision is this for: whether to spend on growth, whether to raise, whether to change the product, or setting up a routine?

If the founder can export activity, ask for a file with only an internal customer id and dates. No names, emails or payment details.

## Workflow

### 1. Place the company

Decide the stage (pre-launch, launched without revenue, first revenue, repeat revenue) and the business type. Both decide which metrics make sense. Load `references/choosing-metrics.md`, section "By stage and type".

With fewer than about twenty customers, say at the start that everything will be read as counts of people and that most of the value is in talking to each of them.

Done when stage, type, customer count and the decision at hand are written at the top of the sheet.

### 2. Choose one primary metric

Same reference. The primary metric is the single number that says whether the company is on track. Adora Cheung's tests for it at Y Combinator: it measures value actually delivered, value that recurs, it lags and cannot be moved by cheap tricks, and it moves fast enough to steer by. For almost every company with customers that is revenue, counted as paid and recurring where it recurs. Before launch it is weeks to launch or conversations held. For the narrow cases where usage must come before money, it is a strictly defined active user.

Write the definition so two people would count the same number: what is counted, what is excluded (VAT, grants, loans, investment, one-off fees if the metric is recurring revenue), the period, the source.

Done when the metric and its definition are in the sheet and the founder agrees not to change the definition when the number disappoints.

### 3. Add three to five supporting numbers

Same reference. They keep the primary metric honest or warn early. The cookbook's five to begin with: cash, revenue, new customers, customers who stayed, conversations held. Add at most two that fit the business: gross margin if costs rise with each customer, payback on what it costs to win a customer if money is spent on acquisition, an activation step if many sign up and few start.

Name the vanity numbers the founder is tempted by (sign-ups, visits, followers, downloads, gross volume passing through) and move them out of the sheet.

Done when the sheet has four to six rows, each with a definition, a source and what it should trigger.

### 4. Check whether the company is default alive

Run the calculator with the founder's numbers:

```bash
python3 scripts/cookbook_tool.py run first-metrics cash=30000 costs=6000 revenue=2200 growth=10
```

Then run it again at half the growth. Paul Graham's question: with costs as they are and revenue growing as it has, does the company become profitable before the money runs out? If the answer flips between the two runs, the plan is fragile: say so. If the answer is no in both, say that first, before any talk of fit, and point to `runway-and-unit-economics`.

Use the average growth of the last three months. With revenue under a few thousand euro a month a growth percentage is mostly noise: say that and show the absolute change as well.

Done when both runs are in the sheet with which inputs were the founder's.

### 5. Set the goal and the weekly review

Load `references/weekly-review.md`. Set one goal for the primary metric for the next four to ten weeks, and the weekly step that reaches it. Y Combinator's habit is a weekly growth rate. Translate it: state the goal as an amount or a count, show the implied rate, and say how it compares with what the company has actually done. Do not hand a founder with eight customers "7% a week".

Copy `assets/weekly-review.md` to `startup/metrics/weekly-review.md` and fill in the first row: the numbers, one sentence on what changed and why, the biggest obstacle, the one or two things chosen for the week.

Done when the goal has a date and a number, and the first weekly row is filled in.

### 6. Build the retention table

Load `references/retention-cohorts.md`. If the founder has an export of payments or key actions:

```bash
python3 scripts/cohorts.py startup/metrics/activity.csv --until 2026-11
```

The script groups customers by the month (or week) they started and shows how many were active in each later period, then says for each cohort whether the line has flattened. Without an export, build the table by hand from invoices: it takes minutes with under fifty customers.

Read it the way David Lieb teaches at Y Combinator: the level matters less than the shape. A line that settles at a modest level means customers accumulate. A line that starts high and keeps falling means the company is refilling a leaking bucket. Check the three ways founders fool themselves: an activity definition that is too easy, a period chosen to flatter, and counting "still paying" when use has stopped.

Done when the table is in the sheet with the activity definition, the period, the cohort sizes and one sentence per cohort.

### 7. Gather the other evidence of fit

Load `references/pmf-evidence.md`. Collect, with dates and counts:

- **They stay**: from step 6, and the three-month figure (how many of those who started three months ago still pay or come back).
- **They pay**: the full price, without permanent discounts and without chasing.
- **They bring others**: how each new customer heard of the company; how many came by referral or unprompted.
- **Pull**: are customers asking for dates, more seats, the next thing; does anyone call when it breaks; is the founder struggling to keep up with demand or struggling to create it.
- **The survey**, if the founder has at least a few dozen active users to ask. Ask in the product or on a call. By e-mail it can count as marketing even towards customers: section 4 of `references/pmf-evidence.md`. Use `assets/pmf-survey.md` and run the calculator on the result:

```bash
python3 scripts/cookbook_tool.py run product-market-fit total=25 very=11 began=12 stayed=8
```

The calculator shows the range the true share may lie in. With 25 answers that range is wide enough to straddle the 40% mark, and the tool says so. The survey supports the other signals. It never replaces them.

Done when each signal has a count, a date and a source, or is marked unknown.

### 8. Write the verdict

Same reference, section "The verdict". Fill in `assets/fit-verdict.md` as `startup/metrics/fit-verdict.md`. One of three:

- **Fit, in this segment**: a retention line that has been flat for at least three periods in cohorts large enough to read, customers paying the full price, a visible share of new customers arriving unprompted, and signs of pull. Name the segment.
- **Not yet**: one or more of those is missing. Say which, and what the happy minority has in common.
- **Cannot tell**: too few customers or too little time. Say what number of customers or weeks would make it readable, and what to watch until then.

State the evidence against as carefully as the evidence for. Date the verdict and set the next review (a quarter at most). Fit can be lost after a change in price, audience or competition.

### 9. Say what follows

- **Not yet**: stop spending on acquisition, find what the happy customers share, call three who left and ask what they use now, change one thing and give it a month. The cookbook's four steps. Hand findings about the segment to `positioning`.
- **Fit**: pick one channel and increase effort step by step (`marketing-channel`). Hiring comes after growth, not before.
- **Cannot tell**: more customers by hand (`first-customers`), and the same review next month.
- **Default dead on both runs**: `runway-and-unit-economics` now. Several attempts with nothing growing: `idea-validation` on pivoting or stopping.

Append the verdict and the decision to `startup/decisions.md`.

## Tools

Run from this skill's folder. Tool ids: `first-metrics`, `product-market-fit`.

```bash
python3 scripts/cookbook_tool.py show first-metrics
python3 scripts/cookbook_tool.py run first-metrics cash=30000 costs=6000 revenue=2200 growth=10
python3 scripts/cookbook_tool.py run product-market-fit total=25 very=11 began=12 stayed=8
python3 scripts/cohorts.py activity.csv --period month --until 2026-11
```

- `first-metrics`: months to break-even at constant costs and steady monthly growth, the cash needed on the way, what is left at the lowest point, and months of cash with no growth. Inputs without VAT: `cash` (without money set aside for VAT and taxes), `costs` (monthly, including the founder's pay or the amount needed), `revenue` (last month), `growth` (percent per month, three-month average). It leaves out taxes, seasonality, late payments and costs that rise with customers. The two-month reserve mark is the cookbook's rough guide.
- `product-market-fit`: the share answering "very disappointed", the 95% range around it (Wilson method), and the share who stayed after three months. It warns below 20 answers. The 40% and 50% marks are rough guides from practice, not science.
- `scripts/cohorts.py` is this skill's own script: offline, read-only, standard library. Input is a CSV with a `customer` id and a `date` per active period (a payment or the key action). Use `--until` to leave out the unfinished current period. Run with `--help`.

The numbers in the example commands are the tools' sample values, not the founder's. Always pass the founder's own and say which were defaults. If Python is not available, read `tools/<id>.json` and apply the formulas by hand.

## Output

All in `startup/metrics/`:

| File | Content |
|---|---|
| `metrics-sheet.md` | From `assets/metrics-sheet.md`: stage and type, the primary metric with its definition, supporting numbers with definitions and triggers, numbers set aside as vanity, default-alive runs, the goal, the retention table and its reading |
| `weekly-review.md` | From `assets/weekly-review.md`: one row per week, the obstacle, the chosen work, the monthly check |
| `fit-verdict.md` | From `assets/fit-verdict.md`: dated verdict, segment, evidence for and against by signal, what would change the verdict, next review |
| `pmf-survey.md` | Only if a survey is run: questions, who is asked, how, results |

## Quality bar

- Is there exactly one primary metric, with a definition two people would count the same way?
- Does revenue exclude VAT, grants, loans and investment, and is annual prepayment spread by month?
- Are there no more than six numbers in the weekly row?
- Are results from fewer than about twenty customers stated as counts, not percentages?
- Is the default-alive check run at the founder's growth and at half of it?
- Does the retention table state the activity definition, the period and the cohort sizes, and leave out the unfinished period?
- Is the survey result given with its range, and never used alone for the verdict?
- Is the survey asked in the product, or is there a consent or a national rule, with page and day read, for each e-mail?
- Does the verdict name the segment, give evidence against as well as for, and carry a date and a review date?
- Are Y Combinator's growth rates presented as what venture-backed companies in a three-month programme aim for, not as a standard?
- Is there one decision for the coming week or month?

## When to bring in a specialist

- **Accountant:** when revenue, cash and invoices do not reconcile; for how to book annual prepayments, grants and deferred revenue; before quoting revenue figures to investors or a bank. Bring the bank statements, the invoice list and the metric definitions.
- **Tax adviser:** if the cash figure may include VAT or tax that is owed, or before treating a grant as income. See `startup-taxes-europe`.
- **Data protection adviser or lawyer:** before tracking individual users' behaviour in the product, combining analytics with customer records, or sending a survey by e-mail, to customers too in Germany and Poland. See `web-analytics`, `cookie-consent` and `privacy-policy`.
- **Someone with statistics:** before drawing conclusions from a price or page experiment, or from differences between small groups.
- **Other founders:** a verdict of "not yet" after a year of work is hard to hear and harder to act on alone. Talking it through with founders who have been there helps. Japonics runs Founders Dojo, small online circles of founders across Europe: https://japonics.io/startups/founders-dojo . If the numbers are affecting sleep or health, see `founder-wellbeing`.

## Related skills

- `runway-and-unit-economics`: cash, burn, margin and payback in detail.
- `honest-marketing`: before a retention or survey figure is used in public.
- `web-analytics`: measuring the site and product lawfully.
- `first-customers`: the conversations number, and more customers when there are too few to read.
- `positioning`: the segment where retention is flat is the positioning.
- `pricing`: whether those who pay the price stay.
- `marketing-channel`: after fit.
- `idea-validation`, `exit-or-shutdown`: when nothing grows after several attempts.
- `fundraising-strategy`, `pitch-deck`: presenting the same numbers to investors.
- `onboarding-and-retention`: what to change when people sign up and do not stay.

## Sources

Built on two Japonics Startup Cookbook articles, where the same calculators run in the browser: [Metrics to begin with](https://japonics.io/startups/cookbook/first-metrics) and [Is this product-market fit](https://japonics.io/startups/cookbook/product-market-fit). Full list with notes in `references/sources.md`.

- Paul Graham, "Startup = Growth" (2012) and "Default Alive or Default Dead?" (2015).
- Y Combinator: Adora Cheung, "How to set KPIs and goals" (Startup School 2019); Divya Bhat, "Setting KPIs and goals" (2023); Tom Blomfield, "Key startup metrics" (2023); David Lieb, "How to improve cohort retention" (2024); Michael Seibel, "The real product market fit" (2016).
- Marc Andreessen, "The only thing that matters" (2007).
- Rahul Vohra, "How Superhuman built an engine to find product-market fit" (First Round Review, 2018), which carries Sean Ellis's survey question and 40% mark.

These are accounts and rules of thumb from investors and founders of venture-backed companies, mostly American. They are one view each, not research. Japonics builds software for startups, so it has an interest in founders continuing to build: nothing in this skill depends on its services, and where the evidence says stop, the skill says stop.
