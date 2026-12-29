# People, VAT and tax: how they move cash

Mechanisms, not rates. The script knows no rate and must not be given a guess. For each one open the authority's page, write the figure, the page and the day into `source`, and let the accountant confirm it. Laws change with every budget, so a figure from last year's plan is read again too.

## Contents

- What an employee costs
- VAT is not yours
- Corporate income tax
- By country: pl, de, fr, nl, ee, uk, other
- What the model leaves out

## What an employee costs

Three amounts, often confused: what the person receives, the gross pay in the contract, and what the company pays in total. The model wants gross pay (`pay`) and the employer's cost on top (`employer`), as a percentage of gross pay.

Put into `employer`: employer's social contributions, accident and other funds, compulsory pension, holiday pay or a 13th month where law or a collective agreement gives one, compulsory insurance and medical checks. Contributions often stop at a ceiling or start above an allowance, so the percentage depends on the salary: work it out for each role, from a payslip simulation, not from one national figure.

Not in it: equipment (a cost line), hiring (`hire_cost`), training, and the cost of ending a contract.

**The state's part leaves later.** Withheld tax and contributions are usually due the month after the salary. `payroll_later` is that share of the total cost. Until it is paid it lies in your account and is not your money. When cash is short it is the most dangerous loan there is: in several countries directors answer for it personally.

**Contractors** cost their invoice, plus VAT you may deduct. Someone who works like an employee can be treated as one, with the contributions added backwards: see `first-hire`. Do not make a plan cheaper by calling staff contractors.

**Founders** are people. Enter their pay. If they own a large share, contributions may follow different rules: `startup-taxes-europe`.

## VAT is not yours

Prices in the model are net. VAT comes in with the customer's payment, waits in your account, and leaves after the period ends. EU law lets each state set the period at one, two or three months, or another period up to a year, with the return due at most two months after it ([VAT Directive 2006/112/EC](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32006L0112), Art. 252). When you paid more than you collected, the state either refunds the difference or carries it forward (Art. 183), under its own conditions.

| Input | Ask |
|---|---|
| `vat_sales_share` | Which part of sales carries your VAT? Services to a business in another EU country normally do not: the customer accounts for the tax (Art. 196, reverse charge). Sales to consumers abroad do, at their rate, often through the one-stop shop |
| `vat_buy_share` | Which purchases carry VAT you may deduct? Not salaries, bank fees and most insurance. Foreign cloud and AI services usually come under reverse charge |
| `vat_period`, `vat_pay_lag` | Which period applies to you, and in which month after it is the payment due? A payment due early in the second month after the period is a lag of 2 |
| `vat_refund_lag` | How long does a refund really take the first time? Tax offices often check it |

Traps:

- **VAT is due on the invoice, not on the payment**, unless a cash accounting scheme applies. A customer who pays after 90 days makes you lend the VAT to the state. The model follows the invoice.
- **A large yearly prepayment brings a large VAT bill** in the next period.
- **Exempt sales** (some health, education, financial services): no VAT on sales and none back on costs. Set both shares to 0 and enter costs with VAT.
- **Grants** often do not pay VAT that you can recover, and you still finance it until the refund.

## Corporate income tax

A company that loses money pays none, so for most early models this block matters for one question: what happens to old losses in the first good year. The model takes the result of a tax year, uses old losses up to `tax_loss_limit` percent of that year's profit, and pays after `tax_pay_lag` months. Countries limit losses in other ways as well: a fixed amount that is free, a limit per loss, a number of years, and in many places losses are lost when the owners change. A funding round can be such a change: ask the tax adviser before it, not after.

## By country

For each: where VAT timing, employer cost and loss rules are found, and what differs from the model. Open the linked page before you fill the input. Look on it for a note that a regime ends or starts: if a change falls inside the 36 months, use the rule that covers most of them and write the change into `source`.

| | VAT period and payment | Payroll | Losses and tax payment |
|---|---|---|---|
| pl | Monthly as a rule, quarterly for some small taxpayers, due in the month after ([ustawa o VAT](https://api.sejm.gov.pl/eli/acts/DU/2004/535/text/U/D20040535Lj.pdf), art. 99). Refund or carry forward, with a term set in art. 87: read the current one | Employer's [ZUS](https://www.zus.pl/) contributions and funds, with a yearly ceiling for some; employee capital plan. Due in the following month | A loss may be used in the next five years; the act limits how much of each loss goes into one year, with a one-off alternative up to an amount ([ustawa o CIT](https://api.sejm.gov.pl/eli/acts/DU/1992/86/text/U/D19920086Lj.pdf), art. 7(5)). That is a limit on the loss, not on the profit: with 100 in `tax_loss_limit` the model may use losses too fast. Advance payments during the year (art. 25) |
| de | Quarterly as the rule, monthly above a tax amount and in some cases for new companies; due soon after the period ([UStG § 18](https://www.gesetze-im-internet.de/ustg_1980/__18.html)). New businesses have had a rule of their own for limited years: read in paragraph 2 whether one covers your first months | Employer's half of social insurance, levies and accident insurance. Wage tax is reported and paid shortly after the period ([EStG § 41a](https://www.gesetze-im-internet.de/estg/__41a.html)). Social insurance is due earlier than in most countries: ask the payroll office | Losses carry forward without a time limit, but above an amount only a part of the profit may be covered ([EStG § 10d(2)](https://www.gesetze-im-internet.de/estg/__10d.html), which applies to companies through the corporate tax act). Trade tax has its own rules. Advance payments |
| fr | The period depends on the VAT regime (normal, simplified or exempt), and the regimes are being changed: read on [Service Public](https://entreprendre.service-public.gouv.fr/vosdroits/F23566) which one covers a company of your size in each year of the plan | Employer's contributions with reductions that depend on pay. Use the official [simulator](https://mon-entreprise.urssaf.fr/) | Losses carry forward without a time limit, with a yearly ceiling plus a part of the profit above it; carry-back is possible ([Service Public](https://entreprendre.service-public.gouv.fr/vosdroits/F23628)). Instalments during the year |
| nl | Per month, quarter or year ([Belastingdienst](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/)) | Employer's insurance and health contributions, holiday allowance, pension if a fund is compulsory | First back one year, then forward without a time limit, with a maximum above an amount of profit ([Belastingdienst](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/winst/vennootschapsbelasting/verrekenen_van_verliezen/)) |
| ee | Generally the calendar month, due in the following month ([Tax and Customs Board](https://www.emta.ee/en/business-client/taxes-and-payment/value-added-tax/filing-vat-returns-and-reports): read there which form of return applies) | Social tax and unemployment insurance on top of gross pay | No tax on profit that stays in the company: tax arises when profit is distributed. Set `tax_rate` to 0 and enter tax on a planned dividend as a cost |
| uk | Usually every three months, due one calendar month and 7 days after the period ([GOV.UK](https://www.gov.uk/submit-vat-return)): that is a lag of 2 | Employer's National Insurance above a threshold and workplace pension. PAYE is due in the following month | Losses can go [back or forward](https://www.gov.uk/guidance/corporation-tax-calculating-and-claiming-a-loss), with an allowance and a limit above it. Small and medium profits: tax due 9 months and 1 day after the accounting period |
| other | National tax authority: period, due day, refund practice | Official payroll calculator or an accountant's payslip for one real salary | Years, limits, change of owners, advance payments |

Month numbers matter more than exact days here. When a rule sits between two values, take the one that makes you pay earlier and be paid later.

## What the model leaves out

Advance tax payments, tax credits and research relief paid in cash, differences between accounting and tax, withholding taxes, several VAT rates at once, local taxes, exchange rates, and more than one country. If one of these is large for the company (a research tax credit often is), add it as its own line: a credit paid by the state behaves like a grant with one payment at the end.
