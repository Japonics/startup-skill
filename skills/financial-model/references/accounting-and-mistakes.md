# The model and the books, and common mistakes

## Contents

- Three statements in one paragraph
- Where the model differs from the books
- Deferred revenue
- Capitalised development
- Grants
- Convertibles
- Common mistakes
- When the check row is not zero

## Three statements in one paragraph

Profit and loss says whether the business earns more than it uses up. Cash flow says whether the bill can be paid on Friday. The balance sheet says what the company has and owes on one day, and ties the two together. A company can be profitable and run out of cash (customers pay late, it grows, tax falls due), or lose money and have plenty (prepayments, a round). A young company dies of the second statement, so read cash first.

## Where the model differs from the books

The accountant follows national law or IFRS. The model follows simple rules so that a founder can check it. Say so when you send it. The opening position must come from the books, and once a year the closing position is compared with them.

## Deferred revenue

A year paid in advance is cash today and a debt to deliver twelve months of service. Under IFRS 15 a service delivered over time is earned over time; national rules for small companies normally lead to the same place. In the model: *Paid in advance by customers*. If it grows while new customers slow down, cash looks better than the business.

## Capitalised development

Some of the product team's pay can be booked as an asset instead of a cost, and written off over years. The loss gets smaller, equity looks better, **cash does not change by a cent**.

- IFRS: research is a cost; development becomes an asset when the criteria of IAS 38 are met.
- EU accounting law leaves it to the states whether development costs may be shown as an asset. Where they may, and are not yet written off, profits can be paid out only if reserves cover them (Directive 2013/34/EU, Art. 12(11)). Germany gives a choice for own intangible assets and excludes brands and customer lists (HGB § 248(2)).
- The tax treatment can differ from the books.

Keep `dev_share` at 0 unless the accountant confirms conditions, time records and life. Investors add it back anyway and ask why it is there.

## Grants

IAS 20 puts a grant into income over the periods in which the costs it covers are booked, once there is reasonable assurance that the conditions are met. The model spreads it evenly over the project. If costs are uneven, the books will differ. Money that may have to be repaid is not income: ask the accountant.

## Convertibles

A convertible loan is a debt until it turns into shares, and in the model interest is added to it every month, so interest earns interest. The cap table script in `cap-table-and-terms` counts simple interest, which is what most agreements say. The two figures differ a little: a little over one point of the loan at 8% over two years. The number of shares comes from the cap table and the agreement, never from here. Shares appear in month `converts`, and only if the round comes. In no raise the debt stays and falls due in month `matures`: the report warns, the model does not repay it. That month needs a conversation with the lender long before.

## Common mistakes

| Mistake | What to do |
|---|---|
| Growth without a cause | Tie it to a hire, a price or a channel with a cost and a delay |
| Revenue with VAT in it | Net everywhere; VAT has its own lines |
| Gross pay taken for the whole cost | Fill `employer` for each role |
| Founders work for nothing for three years | Enter pay, or show the missing amount |
| A grant as cash in the month of the award | Enter advance, reports, delays |
| An unsigned round in the plan without saying so | `signed: no`, and show no raise first |
| AI cost as a flat monthly amount | Cost per use x uses x customers |
| Churn of zero, or churn of the best month | Count over a longer time, state a range |
| Costs that stay flat while customers grow tenfold | Support, hosting and set-up follow customers |
| No reserve | Raising and closing both take months |
| Results typed by hand into the report | Change the input file and run the report again |
| Precision to the cent in year 3 | Speak in thousands; the point is the month cash ends |
| One file edited for two years | Save a dated copy, compare with what happened, correct the assumptions |

## When the check row is not zero

The script compares assets with liabilities and equity every month, and `check` and the report say so if they differ. In a spreadsheet somebody else built, find the first month in which they differ, look at what was typed there, undo it. Do not force the balance with a manual number: a hidden mistake of 100 can be two mistakes of 50,000.
