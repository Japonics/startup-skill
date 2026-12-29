# A company abroad and where it pays tax

The residence tests below come from statutes and official manuals: they change rarely, and each is named so it can be confirmed. Rates, fees and value thresholds are left out. Use this file to test the idea "a company in Estonia or the UK will lower my tax" and to prepare the adviser meeting. It does not decide anyone's tax residence: a tax adviser in the country where the founder lives does, before anything is registered.

## Contents

- The short answer
- Four rules that cancel the saving
- What the Estonian authorities say
- Residence tests and exit tax by country
- If the founder is really moving: exit tax
- When a foreign company does make sense
- Six questions to answer in writing
- Running the comparison
- Traps

## The short answer

A company usually pays tax where it is really run, and the founder reports dividends where they live. An Estonian or UK company managed from a home in another country rarely lowers tax and reliably doubles paperwork. It makes sense when customers, employees or an investor are in that country.

## Four rules that cancel the saving

1. **Place of management.** Many countries treat a company as their own tax resident when the most important decisions are made there, wherever it was registered. A laptop in Lisbon and an address in Tallinn usually mean management in Lisbon. When two countries claim the same company, the tax treaty between them settles it, typically by where it is effectively managed.
2. **Permanent establishment.** Even if the company stays foreign, a fixed place where it carries on business in the founder's country makes part of the profit taxable there.
3. **The founder's own residence.** The country where a person lives, usually where they spend more than half the year, taxes their worldwide income, including dividends and salary from a foreign company.
4. **Controlled foreign company (CFC) rules.** Directive (EU) 2016/1164 (the Anti-Tax Avoidance Directive) obliges every Member State to tax certain undistributed income of a low-taxed foreign entity in the hands of the controlling taxpayer. Under Art. 7, control means more than 50% of votes, capital or profit rights, alone or with associated enterprises, and "low-taxed" means the tax actually paid is less than the difference between what would have been charged at home and what was paid. The directive applies to corporate taxpayers (Art. 1). Some countries extend similar rules to individuals in national law: ask. An entity with real staff, premises and equipment carrying on a substantive activity is carved out of one of the two options (Art. 7(2)(a)).

Estonia's system, which taxes profit only when it is distributed, is exactly the profile these rules look at when the owner lives elsewhere and the profit stays in the company.

## What the Estonian authorities say

The Estonian Tax and Customs Board's page for companies of e-residents, in our words:

- An Estonian company is an Estonian tax resident, and that gives no automatic exemption from tax in other countries.
- If the company is managed from outside Estonia, its income may be taxed abroad, and such management will probably create a permanent establishment there. The foreign country's rules and the tax treaty then apply, and the foreign profit is still reported in Estonia.
- Income tax arises when profit is distributed, calculated on the net dividend and due by the 10th of the following month. That Estonian tax generally cannot be credited by the owner in their home country.
- A fee paid to a non-resident board member is taxed in Estonia wherever the work is done: income tax is withheld, and social tax comes on top, unless the person holds a valid A1 certificate from their own country.
- VAT registration is required once taxable supplies in Estonia since the start of the calendar year pass a limit shown on the page.

The e-Residency programme says the same from its side: the card does not affect personal tax residence.

## Residence tests and exit tax by country

Tax rates are a separate question: `startup-taxes-europe` says where to read them. What decides here is the second column.

| | When a foreign company becomes taxable here | Exit tax on shares when a person leaves |
|---|---|---|
| pl | when its day-to-day affairs are run from Poland in an organised and continuous way (ustawa o CIT, art. 3) | yes, on assets above a value threshold in the act, for people resident in Poland for at least 5 of the last 10 years (ustawa o PIT, art. 30da, 30db) |
| de | when its main place of management is in Germany (Abgabenordnung s. 10): taxed on everything | a stake of 1% or more is treated as sold if the person was fully liable to tax for at least 7 of the last 12 years; payable in seven instalments, usually against security (Außensteuergesetz s. 6; the tax can lapse when the person returns within a period in s. 6(3)) |
| fr | a foreign company working through an establishment in France is taxed on that profit | for people resident 6 of the last 10 years whose shares are worth more than a threshold in the tax code or carry half of a company's profits; payment can be deferred |
| nl | facts decide, above all where the company is managed | a protective assessment (*conserverende aanslag*) on a substantial shareholding; within the EU and EEA payment is deferred automatically |
| ee | a company formed in Estonia is resident; a foreign business run from Estonia may have an establishment here | ask |
| uk | UK-incorporated, or central management and control in the UK; a treaty tie-breaker can override (HMRC International Manual INTM120030) | no charge on leaving as such, but a gain on shares sold while abroad may be taxed if the person returns within 5 years |
| other | ask: when does a foreign company become resident here, and when does an establishment arise? | ask: is there an exit tax on shares, and do CFC rules cover individuals? |

## If the founder is really moving: exit tax

Moving changes the answer, at a price. Some countries tax the rise in value of a person's shares when they leave, before any sale. For companies moving assets or residence the EU requires such a tax (Directive (EU) 2016/1164, Art. 5, with payment in instalments over five years for moves within the EU or EEA). For individuals each country decides: the table above shows four that do.

The conversation with a tax adviser has to happen before the move, with the value of the stake, the years of residence and the planned date. After the move the options are gone.

## When a foreign company does make sense

| | United Kingdom | Estonia |
|---|---|---|
| A good reason | customers, a team or an investor in the UK | a team spread over several countries, with real management that is not in one founder's home country; paperwork done remotely |
| Cost to start | Companies House fee (gov.uk, "Companies House fees") | e-Residency card and state fee (e-resident.gov.ee) |
| Yearly | confirmation statement fee; accounts and tax return | annual report; legal address and contact person |
| Add | bookkeeping, an address, a bank account, a local adviser: get quotes | the same |

A national grant or a public customer may require a locally registered company: check the programme's rules before choosing a foreign one.

## Six questions to answer in writing

Before any registration abroad. The founder writes the answers; you check them against the four rules.

1. Who makes the everyday decisions in this company, and where are they when they make them?
2. Where do the directors live, and where do they sign contracts?
3. Which named customer, employee or investor requires a company in that country?
4. What does a year of running it cost there and here, including bookkeeping in both places?
5. Who will file the returns in my home country that the foreign company triggers?
6. What does closing it cost, and how long does it take?

No answer to question 3 usually settles it: a company where the founder lives.

## Running the comparison

```bash
python3 scripts/cookbook_tool.py run uk-estonia-taxes profit=40000 payout=60 extra=2500 home=<rate> ukrate=<rate> eerate=<rate>
```

The tool has no rates: read three on the day and pass them. `home` is the average company tax rate for this profit where the founder lives and works, surcharges and local tax included. `ukrate` is the United Kingdom rate for this profit ([GOV.UK](https://www.gov.uk/corporation-tax-rates)). `eerate` is the Estonian income tax rate on the gross payout ([EMTA](https://www.emta.ee/en)). For the others start at `official-sources.md`. `extra` is the yearly extra cost of the foreign company: take it from quotes, not from the default. The result leaves out personal dividend tax, reliefs and exchange rates.

A made-up example with invented numbers: Lukas lives in Leipzig and makes €40,000 of profit. Say a company at home costs €12,000 in tax, and one abroad €5,500 in tax plus €2,500 of extra costs. On paper €4,000 is saved. But Lukas runs the business from Leipzig, so Germany may tax the whole profit there. The saving goes and two sets of books stay.

Present the result in that order: the paper difference, then which of the four rules applies to this founder, then what is left.

## Traps

- **A director on paper.** A nominee abroad does not move the place of management if the real decisions are made at the founder's home. The risk is several years of back tax with interest.
- **An adviser who sells companies.** Ask whether they will sign an opinion on the founder's tax in the country where the founder lives. A formation agent usually will not.
- **Double costs.** Two sets of books, two sets of deadlines, translations for the bank.
- **Paying social insurance in the wrong country.** It does not release the founder from paying in the right one. Inside the EU a person belongs to one country's system, usually where they work: see `startup-taxes-europe`.
- **A structure copied from a founder who really moved.** Their facts are not this founder's facts.
