# A US parent company and the flip

How a flip works, what triggers it and which papers each adviser needs. Accelerator terms and Delaware amounts change: read them on the pages named. Nothing here estimates anyone's tax: the point of this file is to get the founder to the right two advisers with the right papers, before signing.

## Contents

- What a flip is
- What Y Combinator actually requires
- Good and weak reasons
- The tax problem at home, by country
- What a Delaware company costs every year
- The order of steps
- The 83(b) election
- What changes in Europe
- Traps

## What a flip is

A new US corporation is formed, usually in Delaware. The shareholders of the European company hand it their shares and receive US stock in return. The European company keeps operating, now as a subsidiary. On paper nothing changed hands for money. For a tax office it can be a sale.

## What Y Combinator actually requires

From YC's deal page (ycombinator.com/deal) and FAQ, in our words. Open both for the current terms before you answer:

- YC invests a standard sum through two SAFEs issued together: one converts into a fixed percentage, the other is uncapped with a most-favoured-nation clause and converts on the best terms given to later SAFE investors before the priced round.
- It invests only in corporations incorporated in the United States, Canada, the Cayman Islands or Singapore.
- A company already incorporated elsewhere must put a parent in one of those four; the original company usually becomes the subsidiary and keeps operating at home. The FAQ calls this a significant effort.
- Nothing needs to exist before applying: not a company, not a US entity. YC helps accepted founders incorporate and introduces lawyers for a flip. The page does not say who pays those lawyers: ask.
- The parent ultimately owns all intellectual property, which may sit in the parent or in the subsidiary, as the founders choose.
- The batch is in person in San Francisco. Founders may leave afterwards.

So: for an applicant the right action is none. For an accepted founder the requirement is real and written, and the work in this file starts.

Other US accelerators and funds have their own terms. Get them in writing: which entity, which jurisdiction, by when, who pays.

## Good and weak reasons

| Good | Weak |
|---|---|
| A named US accelerator or fund makes it a written condition | "All startups do it" |
| Further rounds with US investors are planned and discussed | Hoping to pay less tax while living in Europe |
| The team and most customers are in the US | Hoping "Inc." alone will attract an investor |

Before a requirement exists, a US parent is a yearly cost and a second set of books with no benefit.

## The tax problem at home, by country

EU law protects shareholders from tax when shares are exchanged between companies of Member States (Directive 2009/133/EC, Arts. 1, 3 and 8). A Delaware corporation is outside that circle, so national law decides whether the exchange is taxed at once. The higher the valuation on the day of the swap, the larger the possible bill, with no cash received to pay it.

Each shareholder asks in the country where they live. The outline and the question for each country (open the provision before the meeting):

| | What the law says, in outline | Ask the adviser |
|---|---|---|
| pl | The income-tax neutrality of a share exchange requires, among other things, that the companies involved are taxed on all their income in the EU or EEA (ustawa o PIT, art. 24 ust. 8a and 8b). A Delaware company usually is not. The Polish "Estonian CIT" scheme also ends, because its shareholders must be individuals (ustawa o CIT, art. 28j). | Is the exchange taxed for me, on what value, and can I get a binding ruling first? |
| de | A share swap without showing a gain is available when the acquiring company has its seat and management in the EU or EEA (Umwandlungssteuergesetz s. 1). Delaware usually falls outside. | Does another provision apply, and what would the tax be? |
| fr | Deferral can apply even where the acquiring company is outside the EU, in a state with an administrative-assistance agreement with France. Where the founder controls the new company a separate scheme applies with its own conditions, which budget acts change: read [BOFiP](https://bofip.impots.gouv.fr/). | Confirm for the United States and for my stake. |
| nl | With a stake of 5% or more, ask about the conditions of the share-merger facility (*aandelenfusie*) and whether it covers a US acquirer (share-for-share exchange in the Wet inkomstenbelasting 2001, [Wettenbank](https://wetten.overheid.nl/BWBR0011353/)). | Should we ask the tax office for its view in advance? |
| ee | The Income Tax Act (s. 15) does not tax the gain on acquiring shares in return for a non-cash contribution such as other shares. | Confirm that this covers a US company, and when tax arises later. |
| uk | An exchange of shares for newly issued stock may not count as a disposal for capital gains tax if conditions are met; one is that afterwards the acquirer holds more than a quarter of the shares or most of the votes (HMRC Capital Gains Manual CG52523). | Should we apply for HMRC clearance before the transaction? |
| other | Unknown. | Does my country defer tax when the acquirer is outside the EU, on what valuation, and can it be paid in instalments? |

A made-up example of scale: two founders each own half of a company; their shares cost €1,500 each; the flip happens at a €1 million valuation. Each receives stock worth €500,000. If their country does not defer, the question concerns almost €500,000 of gain per person. At the valuation of the company's first weeks the same conversation is short. This is the argument for doing a required flip early, and for not doing an unrequired one at all.

Separately check: exit tax if a founder also moves (see `foreign-company-and-tax-residence.md`), and whether moving the code to the US parent is a second taxable transaction.

## What a Delaware company costs every year

From the Delaware Division of Corporations, "Annual Report and Tax Instructions" (corp.delaware.gov/paytaxes/) and "How to Calculate Franchise Taxes" (corp.delaware.gov/frtaxcalc/):

| What | Amount | When |
|---|---|---|
| Franchise tax | the lower result of two methods, each with its own minimum, and a common maximum | by 1 March, for the previous year; larger bills in instalments during the year |
| Annual report | a flat fee | by 1 March |
| Late | a fixed penalty plus monthly interest | after the deadline |
| US bookkeeping and federal and state returns | ask for a quote | every year |
| Registered agent in Delaware | ask for a quote | every year |
| The European subsidiary's bookkeeping | unchanged | every month |

Franchise tax is a charge for existing as a Delaware corporation, whatever the profit. There are two methods and the company pays the lower result. With the millions of authorised shares usual in a startup the authorised shares method gives a very large bill, while the assumed par value capital method, based on gross assets and issued shares, can give its minimum for an early company with few assets. A founder who receives a large bill should first check which method produced it: run `python3 scripts/delaware_franchise_tax.py` with the real numbers and the rates read on the calculator page (it has none of its own), and show both.

How the methods work (official calculator page):

- **Authorised shares.** A flat amount up to 5,000 shares, a second one up to 10,000, then a fixed addition for each further 10,000 shares or part.
- **Assumed par value capital.** Divide total gross assets by total issued shares to get the assumed par. Multiply it by the authorised shares whose par value is below it; add authorised shares with a higher par at their par value. That sum is the assumed par value capital. The tax is a fixed amount per million or part of a million, with a minimum.

Stripe's guide for non-residents adds the rest of the yearly list: a registered agent with a physical address in the state, an employer identification number (which takes longer without a US social security number), a bank that will open an account for foreign owners, federal and possibly state returns, minutes and records. It also says tax treaties may change the picture and that it gives no tax advice. Stripe sells incorporation: read it as a description, not a recommendation.

## The order of steps

1. **Get the requirement in writing.** Which company, which jurisdiction, by when, who pays the lawyers.
2. **Work out each shareholder's tax at home.** The adviser needs what the shares cost and the valuation to be used.
3. **Check the contracts.** Grants, loans, large customers and licences may need consent to a change of owner. Public grant agreements often restrict it.
4. **Decide where the code stays.** YC accepts IP in the parent or in the subsidiary. Moving it to the US is a separate transaction with its own tax.
5. **Form the parent and exchange the shares.** Lawyers in both countries work from one list of steps, in an agreed order.
6. **Ask about the 83(b) election before signing**, because its deadline runs from the transfer.
7. **Name who watches the US deadlines** from then on: 1 March every year, plus federal filings.

Run the readiness scorecard: `python3 scripts/cookbook_tool.py run delaware-flip answers=...` (eight statements; count "yes" only for what is in writing or already done). Report the tool's verdict and its weakest points as they are; a middling score means prepare, and do not sign.

## The 83(b) election

A statement to the US tax authority by someone who receives stock subject to vesting, choosing to be taxed on its value now, not as it vests. The deadline is 30 days from the transfer (IRS Form 15620).

Stripe's documentation for non-US founders puts it this way, in our words: a founder who files US tax returns should make it; a founder who might become a US taxpayer later should make it, because otherwise US tax can arise as the stock vests; a founder who is not and will not become a US taxpayer does not need it, since it only affects US tax. A European founder heading to San Francisco for a batch and possibly staying is in the second group. Ask the US lawyer, before signing, and diarise day 30.

## What changes in Europe

US guides assume founders who live where the company is. For a European team:

- The founders stay tax residents at home, so the exchange and every later dividend or sale is taxed there too.
- A US company managed day to day from a flat in Warsaw or Lyon can be treated as resident there and taxed on all its income. A Delaware address does not change where decisions are made.
- Employees stay employed by the European subsidiary under local labour law. Options over US stock for European employees need their own tax analysis per country.
- Public grants and some national programmes require a locally registered company or restrict changes of ownership.
- Two sets of books, in two accounting systems, with contracts between parent and subsidiary priced as between strangers.

## Traps

- **A US company next to the European one, with no ownership link and no contracts between them.** Every investor's lawyer stops at this.
- **Cheap online registration.** Formation is the easy part. Ask what three years cost, and what closing costs.
- **Flipping at a high valuation.** If a flip is coming, the cheapest day is the earliest one after the requirement is real.
- **Forgetting small shareholders.** Everyone must agree, and each has their own tax position.
- **Assuming the accelerator pays.** Ask.
