# Employee equity in Europe

Load this in workflow step 6 when equity is on the table. It describes what each scheme rewards and what ends it. Rates, value limits and company-size limits change and are left out: open the page in the table before you say whether the company qualifies. Tax treatment depends on the person's country, contract type and the company's form. **A tax adviser confirms it, and a lawyer writes the plan, before anything is promised.**

## 1. What exactly is being promised

"ESOP" covers several different agreements, each taxed in its own way. Start with the question: do you want to give ownership, or share the money after a sale?

| Model | What the person gets | When tax usually arises |
|---|---|---|
| Options | A right to buy shares later at a price fixed today | On buying the shares or, in a scheme with relief, only on selling them |
| Shares | A place among the shareholders | On receipt if free or cheap, unless a relief applies |
| Virtual shares (phantom, VSOP) | A cash payout tied to the company's value, usually at a sale | On payout, usually like salary |
| Bonus | Money for a result | On payout |

Run the decision tool; it asks what the person should get, what they are to the company, and whether the country has a scheme taxed only on sale whose conditions the company meets:

```bash
python3 scripts/cookbook_tool.py run stock-options answers=1,1,2
```

## 2. The trap: tax without money

Shares in a young company can rarely be sold. If the tax office treats them as income on the day they arrive, the person owes tax on something they cannot spend. Made-up example: Elena receives shares worth €10,000 in a scheme with relief, pays nothing that day, sells for €50,000 four years later and settles tax then. Tomás receives the same shares outside a scheme and, at a 40% rate, owes €4,000 at once with nothing in his account. This is why countries build schemes that move the tax to the day of sale, and why the first question for the adviser is always "when is tax due".

## 3. The American canon and what changes

Sam Altman's essay "Employee Equity" argues, for US startups: employees usually get too little; as a rough start at least 10% in total for the first ten employees; a 90-day window to exercise after leaving is unfair and should be far longer; and every employee should be told their grant as a percentage of the fully diluted total and what it would pay in a specific sale after investor preferences. The last point carries over unchanged. The rest needs translating:

- **Less equity is customary in Europe, and that is a finding, not a recommendation.** Index Ventures' handbook "Rewarding Talent" reports that in its data early US hires received options far more often than European ones, and the total granted to a first team was larger in the US. The page carries no date and its data are old, so use the direction and not the percentages; ask the investor and two founders in your country what is usual today.
- **Leavers.** In the US a leaver typically has 90 days to exercise. Index reports that many European startups let leavers keep vested options but exercise only at an exit, and that European plans often define a "bad leaver" widely (including voluntary departure), which it argues against.
- **Strike price.** In the US and the UK a tax-accepted valuation can set the price well below the last round. In much of Europe it follows the last round, which makes options worth less.
- **Vesting.** Four years with a one-year cliff is common on both sides; European plans vest monthly, quarterly or yearly.
- **Acceleration.** Full acceleration for all employees at a sale is more common in Europe than in the US, Index reports; it recommends at most partial acceleration on two triggers for executives.

Index Ventures is an investor and founded the Not Optional campaign, which lobbies for better option rules; both have an interest in more equity being granted. Not Optional's site ranks national rules and lists reforms by year. Use it to see where a country stands and what changed when, then read the law.

## 4. Schemes by country

What usually counts is the country where the person works and pays tax. A team in three countries means three checks.

| | Scheme | Conditions and treatment, as far as our sources go | Watch out | Current limits and rates at |
|---|---|---|---|---|
| pl | Incentive plan created by a resolution of the general meeting | Tax only on selling the shares, at the capital gains rate. The shares must come from a joint-stock company (SA) or a simple joint-stock company (PSA); the person must be an employee, on a contract of mandate or on the board (PIT Act Art. 24(11) to (12b), Art. 30b) | Shares in a sp. z o.o. are outside the rule: the usual routes are virtual shares or converting to a PSA. Self-employed contractors fall outside; KPMG described a ruling taxing a contractor twice, on receipt and on sale. A foreign parent ("Inc."): ask for a ruling | PIT Act on isap.sejm.gov.pl |
| de | Section 19a of the Income Tax Act | Tax on shares given free or at a discount is deferred, with the employee's consent, until sale, 15 years, or the end of employment; the last two fall away if the employer irrevocably accepts liability for the wage tax (19a(4) and (4a)). The company must be young and within multiples of the EU SME limits (19a(3)). The tax office confirms the untaxed amount on request (19a(5)) | Options alone do not qualify; it is about shares. The cookbook says social contributions are due at once; the statute text we opened does not address them. That is why virtual shares (VSOP) remain popular: cheap to set up, flexible, taxed like salary at payout | gesetze-im-internet.de/estg/__19a.html |
| fr | BSPCE (warrants for employees and directors) | Company limited by shares such as an SAS, under an age limit and with a minimum share held by individuals (CGI art. 163 bis G). The gain is split: the gain on exercise is taxed at a lower rate if the person has worked there at least three years at the sale and at a higher one otherwise, plus social levies; the gain on sale follows the ordinary capital gains rules | The three years count at the date of sale. Ask the adviser about the valuation. The conditions have been changed by several budget acts | bofip.impots.gouv.fr, BOI-RSA-ES-20-40-40 |
| nl | Relief for recognised start-ups and scale-ups, newly introduced | A smaller part of the option benefit counts for tax, due at the latest when the shares are sold. The company first needs an assessment by the agency RVO and must report when it stops meeting the conditions | Confirm with RVO that it is in force and what it requires. Without recognition the ordinary rules apply: tax arises when the shares become tradable, or at exercise if the person chooses so | rvo.nl and belastingdienst.nl |
| ee | General regime | If at least three years pass between granting an option and exercising it, acquiring the shares is not a taxed fringe benefit; tax comes on sale. Exercised earlier, the employer pays fringe benefit tax: income tax and social tax on the value. Exception: the sale of 100% of the company, in proportion to time | Selling the option itself is always a taxed benefit | emta.ee, "Fringe benefits" |
| uk | EMI (Enterprise Management Incentives) | A limit on the value of options per person in a three-year period, on company assets and on the number of employees; the company limits were raised recently, so older guides are wrong. The person works at least 25 hours a week or 75% of their working time for the company. No income tax or National Insurance if the shares are bought for at least their market value at grant; capital gains tax may be due on sale. Excluded trades include banking, farming, property development, legal services and ship building (gov.uk) | The grant has to be reported to HMRC by a deadline: ask the adviser. Outside the EU | gov.uk, "Enterprise Management Incentives" |
| other | Search the tax authority's site for "employee share options" | Find four answers: when tax arises, whether contributions are due, which companies and contracts qualify, what must be reported | If there is no relief, start with virtual shares | the tax authority |

## 5. Deciding how much and on what terms

1. **Choose the people.** Start with those without whom the two-year plan fails.
2. **Check the conditions of the relief**: company age, size and legal form; contract type; minimum working time; reporting.
3. **Size the pool with the investor** and show it in the cap table (`cap-table-and-terms`). Every grant dilutes the founders; Paul Graham's test, as Index retells it, is to give n% only if what remains is worth more than the whole was before.
4. **Decide when the right is earned**: over time, for a result, or at a sale. One condition is enough.
5. **Describe leaving**: what happens to the earned part after resignation, dismissal and in illness. Define a bad leaver narrowly (dishonesty, serious breach), not as "anyone who leaves".
6. **Work out three sale prices** and show the take-home amount for each, including a poor one, after debts and investor preferences. Preferences can make 1% of the shares worth far less than 1% of the price.
7. **Order the documents.** A lawyer writes the plan, a tax adviser checks the effects, and only then is anything promised.

## 6. How to say it

From the cookbook, to adapt: "We are giving you the right to 1% of the proceeds if the company is sold, after debts and what investors are owed. You earn it over four years, the first part after one year. If nobody buys the company, this will be worth nothing. So your salary has to be enough without it. Here is the calculation for three prices, and the agreement. Take a week and show it to someone you trust."

## 7. Common mistakes

- **A promise in a chat.** "You will get a percentage one day" ends in a dispute. Write the terms or do not promise.
- **Shares instead of salary.** An employee must still receive at least the minimum wage in money.
- **A percentage without explanation.**
- **Assuming a contractor qualifies.** Most schemes are for employees and directors.
- **Moving during the plan.** A new country or contract type can change the tax.
- **Copying a US plan.** ISOs, 409A valuations and 83(b) elections are US tax concepts with no meaning here.

## 8. For the adviser

Bring: the articles of association, the cap table, the list of people with country and contract type, the last valuation, the investor's terms on the pool. Ask: when is tax due for each person; are social contributions due and when; does the company qualify for the country's scheme today and what would end that; can the valuation or the treatment be confirmed in advance by the tax office; what must be reported, by whom and by when; what happens if the person moves country or changes contract.
