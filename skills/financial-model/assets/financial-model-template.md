Status: draft. Not reviewed by an accountant. Do not send to an investor, a bank or a grant body before review.

# Financial model: (company)

36 months, starting in (YYYY-MM), currency: (EUR, PLN). Prepared on (YYYY-MM-DD).
Text in round brackets is a prompt: replace it. Every number has a status (known, assumed, unknown) and a source somebody else can open. Read tax and contribution rates at the authority, never from memory. An empty Low or No raise cell means: same as Base.

## 1. First, the uncomfortable part

- Without new money the cash ends in: (month).
- In the low scenario: (month). In the base: (month, or "not in 36 months").
- Growth in the model: (%) a month. Growth so far: (%) a month over the last (number) months.
- Money in the plan that nobody has signed: (what, how much). Lowest cash if it does not come: (amount, month).
- The three assumptions that move the result most: (name, status).

## 2. Assumptions

### Opening position (the bank and the books on the day before month 1)

| Assumption | Unit | Base | Low | No raise | Status | Source | How to choose it |
|---|---|---|---|---|---|---|---|
| Cash in the bank | (currency) |  |  |  |  |  | Bank statement |
| Customers owe us, with VAT | (currency) |  |  |  |  |  | Invoices out; assumed paid in month 1 |
| We owe suppliers and other creditors | (currency) |  |  |  |  |  | Assumed paid in month 1 |
| VAT owed (a refund due to us: minus) | (currency) |  |  |  |  |  | Accountant; assumed settled in month 1 |
| Payroll tax and contributions owed | (currency) |  |  |  |  |  | Accountant; assumed paid in month 1 |
| Equipment and capitalised development, book value | (currency) |  |  |  |  |  | Books |
| Paid in advance by customers, not yet earned | (currency) |  |  |  |  |  | Yearly contracts already invoiced: the part still to deliver, net of VAT |

### Subscriptions

| Assumption | Unit | Base | Low | No raise | Status | Source | How to choose it |
|---|---|---|---|---|---|---|---|
| Paying customers on monthly plans today | number |  |  |  |  |  | Billing system, not sign-ups |
| Paying customers on yearly plans today | number |  |  |  |  |  | Assumed to fall due evenly over the first year |
| First month in which new customers can pay | month number |  |  |  |  |  | 1 if already selling |
| New customers in the first month of sales | number |  |  |  |  |  | Average of the last three months |
| Growth of new customers a month | % |  |  |  |  |  | Compare with your own history below |
| Most new customers a month the team can win and set up | number |  |  |  |  |  | People x deals each closes a month. Stops the curve |
| Monthly customers who leave each month | % |  |  |  |  |  | Counted: see unit economics |
| Price a customer a month, net of VAT | (currency) |  |  |  |  |  | Average really paid, after discounts |
| Price increase a year | % |  |  |  |  |  | Only if the contract allows it |
| New customers who pay a year in advance | % |  |  |  |  |  | Counted |
| Discount for paying a year in advance | % |  |  |  |  |  | Your price list |
| Yearly contracts that renew | % |  |  |  |  |  | Unknown before the first renewal round: say so |

### Usage

| Assumption | Unit | Base | Low | No raise | Status | Source | How to choose it |
|---|---|---|---|---|---|---|---|
| Uses per customer a month | number |  |  |  |  |  | Requests, documents, minutes: from the logs |
| Uses charged on top of the subscription | % |  |  |  |  |  | 0 if usage is included |
| Price of one charged use, net of VAT | (currency) |  |  |  |  |  | Price list |

### Cost of serving customers

| Assumption | Unit | Base | Low | No raise | Status | Source | How to choose it |
|---|---|---|---|---|---|---|---|
| AI and hosting cost of one use | (currency) |  |  |  |  |  | Provider's price page x tokens or seconds in the logs |
| Hosting and tools, fixed a month | (currency) |  |  |  |  |  | Invoices |
| Hosting, storage, messages per customer a month | (currency) |  |  |  |  |  | Invoices / customers |
| Payment fees, share of the invoiced amount | % |  |  |  |  |  | Provider's price page |
| Paid marketing per new customer | (currency) |  |  |  |  |  | Ad and event spend / new customers from it |

### People and other costs

| Assumption | Unit | Base | Low | No raise | Status | Source | How to choose it |
|---|---|---|---|---|---|---|---|
| Pay rise a year | % |  |  |  |  |  | Expect one; month 13 is the first |
| Part of the pay cost that is due next month | % |  |  |  |  |  | Withheld tax and contributions: from a payslip or the accountant |
| New hires start later by | months |  |  |  |  |  | Notice periods are long in Europe |
| Other costs higher than planned by | % |  |  |  |  |  | For the low scenario |

### Getting paid and paying

| Assumption | Unit | Base | Low | No raise | Status | Source | How to choose it |
|---|---|---|---|---|---|---|---|
| Invoices paid later than the month they are issued | % |  |  |  |  |  | Receivables list. Card payments: 0 |
| Late invoices are paid after | months |  |  |  |  |  | Real days to payment, not the terms |
| We pay suppliers after | months |  |  |  |  |  | 0 for cards and subscriptions |

### VAT (read the rules at the authority; ask the accountant)

| Assumption | Unit | Base | Low | No raise | Status | Source | How to choose it |
|---|---|---|---|---|---|---|---|
| VAT rate on sales, average | % |  |  |  |  |  | Read it at the authority or ask the accountant. Write the page and the day. |
| Sales on which we charge VAT | % |  |  |  |  |  | Without reverse charge, exports and exempt sales |
| VAT rate on purchases, average | % |  |  |  |  |  | Read it at the authority or ask the accountant. Write the page and the day. |
| Purchases with VAT that we can deduct | % |  |  |  |  |  | Not salaries, not reverse charge. Exempt company: 0, and enter costs with VAT |
| VAT period, months | 1, 2, 3, 6 or 12 |  |  |  |  |  | Read it at the authority or ask the accountant. Write the page and the day. |
| VAT is paid after the period ends by | months |  |  |  |  |  | Read it at the authority or ask the accountant. Write the page and the day. |
| A refund arrives after the period ends by | months |  |  |  |  |  | Read it at the authority or ask the accountant. Write the page and the day. |

### Corporate income tax, simplified

| Assumption | Unit | Base | Low | No raise | Status | Source | How to choose it |
|---|---|---|---|---|---|---|---|
| Tax rate on profit | % |  |  |  |  |  | Read it at the authority or ask the accountant. Write the page and the day. |
| Losses from earlier years that may still be used | (currency) |  |  |  |  |  | Tax return |
| Part of a year's profit that old losses may cover | % |  |  |  |  |  | Read it at the authority or ask the accountant. Write the page and the day. |
| Last calendar month of the tax year | month number |  |  |  |  |  | Articles of association or registration |
| Tax is paid after the year ends by | months |  |  |  |  |  | Read it at the authority or ask the accountant. Write the page and the day. |

### Accounting choices

| Assumption | Unit | Base | Low | No raise | Status | Source | How to choose it |
|---|---|---|---|---|---|---|---|
| Equipment is written off over | months |  |  |  |  |  | Accountant |
| Product team pay booked as an asset | % |  |  |  |  |  | 0 unless the accountant confirms the conditions. Does not change cash |
| Capitalised development is written off over | months |  |  |  |  |  | Accountant |

### Funding switches and reserve

| Assumption | Unit | Base | Low | No raise | Status | Source | How to choose it |
|---|---|---|---|---|---|---|---|
| Unsigned rounds and loans arrive (1 yes, 0 no) | 1 or 0 |  |  |  |  |  | 0 in the no-raise scenario |
| Unsigned rounds and loans arrive later by | months |  |  |  |  |  | Hires marked 'needs the round' move with it |
| Unsigned grants arrive (1 yes, 0 no) | 1 or 0 |  |  |  |  |  | 0 until the agreement is signed is the honest default |
| Grant payments arrive later by | months |  |  |  |  |  | Ask a past winner how long it really took |
| Cash we never want to go below | (currency) |  |  |  |  |  | Three months of costs is a rule of thumb |
| Use of funds: first month | month number |  |  |  |  |  | The month the round arrives |
| Use of funds: number of months | months |  |  |  |  |  | How long the round has to last |

## 3. Plans

### Services and one-off sales

| Name | Amount in first month | Growth a month | First month | Last month | Direct cost, share of sales | Status | Source |
|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |

### People: roles, never names

| Name | Team | People | Gross pay a month each | Employer's cost on top | First month | Last month | One-off cost of hiring | Only if the round comes | Status | Source |
|---|---|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |

Choices: Team: product, sales, service, admin. Only if the round comes: yes, no.

### Other costs and equipment, net of VAT

| Name | Category | Amount a month | Growth a year | First month | Last month | Only if the round comes | Status | Source |
|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |

Choices: Category: marketing, technology, professional, office, other, equipment. Only if the round comes: yes, no.

### Grants that repay costs

| Name | Grant, whole amount | Share of eligible costs it covers | Project starts | Project ends | Paid in advance | Held back until the end | We report every | Money comes after a report by | Last part comes after the end by | Agreement signed | Status | Source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |

Choices: Agreement signed: yes, no.

### Rounds, loans and convertibles

| Name | Kind | Amount | Month it arrives | Legal and other costs of the deal | Interest a year | Loan: months before repayment | Loan: repaid over | Convertible: turns into shares in month | Convertible: falls due in month | Signed | Status | Source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |

Choices: Kind: equity, loan, convertible. Signed: yes, no.

## 4. Results

### Three scenarios

|  | Base | Low | No raise |
|---|---|---|---|
| Cash ends |  |  |  |
| Lowest cash |  |  |  |
| First month below the reserve |  |  |  |
| Cash after month 12 |  |  |  |
| Cash after month 24 |  |  |  |
| Cash after month 36 |  |  |  |

### Profit and loss

|  | Year 1 | Year 2 | Year 3 |
|---|---|---|---|
| Subscriptions |  |  |  |
| Usage |  |  |  |
| Services and one-off sales |  |  |  |
| **Revenue** |  |  |  |
| AI and hosting for use |  |  |  |
| Hosting |  |  |  |
| Payment fees |  |  |  |
| Direct cost of services and one-off sales |  |  |  |
| People: support and delivery |  |  |  |
| **Gross profit** |  |  |  |
| Grant income (as the costs are incurred) |  |  |  |
| People: product, without what is capitalised |  |  |  |
| People: sales and marketing |  |  |  |
| People: management and office |  |  |  |
| Marketing |  |  |  |
| Technology for the team |  |  |  |
| Accountant, lawyer, advisers |  |  |  |
| Office |  |  |  |
| Other, with one-off costs of hiring |  |  |  |
| **Result before depreciation, interest and tax (EBITDA)** |  |  |  |
| Depreciation and amortisation |  |  |  |
| Interest |  |  |  |
| Costs of raising money |  |  |  |
| **Result before tax** |  |  |  |
| Corporate income tax |  |  |  |
| **Net result** |  |  |  |

### Cash flow

|  | Year 1 | Year 2 | Year 3 |
|---|---|---|---|
| From customers, with VAT |  |  |  |
| From grants |  |  |  |
| To suppliers, with VAT |  |  |  |
| To employees and for payroll tax |  |  |  |
| VAT paid (minus) or refunded |  |  |  |
| Corporate income tax |  |  |  |
| **Cash from running the company** |  |  |  |
| Equity |  |  |  |
| Loans and convertibles received |  |  |  |
| Loans repaid |  |  |  |
| Interest and costs of raising money |  |  |  |
| **Cash at the end of the month** |  |  |  |
| Of which owed to the state |  |  |  |

### Balance sheet

|  | Year 1 | Year 2 | Year 3 |
|---|---|---|---|
| Cash |  |  |  |
| Customers owe us |  |  |  |
| Grants owed to us |  |  |  |
| VAT owed to us |  |  |  |
| Equipment and capitalised development |  |  |  |
| **Assets** |  |  |  |
| We owe suppliers |  |  |  |
| We owe payroll tax and contributions |  |  |  |
| We owe VAT |  |  |  |
| We owe corporate tax |  |  |  |
| Paid in advance by customers (deferred revenue) |  |  |  |
| Grants received in advance |  |  |  |
| Loans |  |  |  |
| Convertibles, with interest |  |  |  |
| **Liabilities** |  |  |  |
| **Equity (opening, plus money for shares, plus results)** |  |  |  |
| Check: assets - liabilities - equity (must be 0) |  |  |  |

### Numbers investors ask for

|  | Year 1 | Year 2 | Year 3 |
|---|---|---|---|
| Paying customers |  |  |  |
| Monthly recurring revenue (MRR) |  |  |  |
| Yearly recurring revenue (MRR x 12) |  |  |  |
| Gross margin |  |  |  |
| People |  |  |  |
| Net burn (cash used without new funding) |  |  |  |
| Runway at that burn, without money owed to the state, months (0: not burning) |  |  |  |

### Cash at the end of each month

| Month | Base | Low | No raise |
|---|---|---|---|
| 1 |  |  |  |
| 2 |  |  |  |
| 3 |  |  |  |
| 4 |  |  |  |
| 5 |  |  |  |
| 6 |  |  |  |
| 7 |  |  |  |
| 8 |  |  |  |
| 9 |  |  |  |
| 10 |  |  |  |
| 11 |  |  |  |
| 12 |  |  |  |
| 13 |  |  |  |
| 14 |  |  |  |
| 15 |  |  |  |
| 16 |  |  |  |
| 17 |  |  |  |
| 18 |  |  |  |
| 19 |  |  |  |
| 20 |  |  |  |
| 21 |  |  |  |
| 22 |  |  |  |
| 23 |  |  |  |
| 24 |  |  |  |
| 25 |  |  |  |
| 26 |  |  |  |
| 27 |  |  |  |
| 28 |  |  |  |
| 29 |  |  |  |
| 30 |  |  |  |
| 31 |  |  |  |
| 32 |  |  |  |
| 33 |  |  |  |
| 34 |  |  |  |
| 35 |  |  |  |
| 36 |  |  |  |

### Use of funds

| Purpose | (currency) | Share |
|---|---|---|
|  |  |  |
|  |  |  |
|  |  |  |

## 5. Questions for the accountant

- (opening position, employer's cost, VAT period, losses, grants, development)

## 6. What we do not know yet

- (assumption, how and by when we find out)
