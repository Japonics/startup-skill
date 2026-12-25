# Metrics sheet: [company]

Date: [YYYY-MM-DD] · Next review of this sheet: [date]
Stage: [before launch / launched, no revenue / first revenue / repeat revenue]
Business type: [subscription / usage / one-off / marketplace / e-commerce / other]
Country and currency: [ ] · Paying customers today: [n] · Decision this is for: [ ]

Marks: (K) known, (A) assumed, (U) unknown.

## Primary metric

| | |
|---|---|
| Name | |
| What is counted | |
| What is excluded | VAT; grants, loans, investment; [one-off fees]; [refunds] |
| Period | [week from Monday / calendar month] |
| Source | [bank export / invoicing tool / product database] |
| Counted by, when | |
| Value today | |

We will not change this definition when the number disappoints. Agreed by: [names], [date]

## Supporting numbers

| Number | Definition | Source | Value today | What it should trigger |
|---|---|---|---|---|
| Cash | bank balance minus money set aside for VAT and taxes | | | spending decisions |
| New customers | paid for the first time in the period | | | a view of the channel |
| Customers who stayed | of last period's payers, how many paid again | | [n of n] | work on the product |
| Conversations | with possible customers, by a founder | pipeline | | work on sales |
| [optional: gross margin / payback / activation] | | | | |

## Set aside

Numbers we will look at when diagnosing and will not chase: [sign-ups, visits, followers, ...]

## Default alive?

| Run | Cash | Monthly costs | Revenue last month | Growth per month | Months to break-even | Left at the lowest point | Verdict |
|---|---|---|---|---|---|---|---|
| Growth as achieved (3-month average) | | | | | | | |
| Half that growth | | | | | | | |

From: `python3 scripts/cookbook_tool.py run first-metrics ...` on [date]. The model leaves out taxes, seasonality, late payments and costs that rise with customers.
Reading: [one sentence]

## Goal

Primary metric from [value] on [date] to [value] by [date].
Weekly or monthly step: [absolute amount or count] · Implied rate: [x% per week/month] · Rate achieved over the last three months: [x%]
Top-down and bottom-up agree? [yes / no: ...]

## Retention

Active means: [action] · Period: [month / week] · Unfinished period left out: [yes]

| Cohort | Size | +0 | +1 | +2 | +3 | +4 | +5 |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

Reading, one sentence per cohort old enough to read:
- [ ]

Who stayed and who left (what each group shares): [ ]

## Notes for Europe

VAT removed from revenue and cash: [yes] · Grants kept out of revenue: [yes / none] · Countries read separately: [ ] · Reporting currency and rate: [ ]
