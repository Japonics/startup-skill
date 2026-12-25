# Selling shares: form and tax by country

Load this in workflow step 4 with `selling-playbook.md`. Country codes: `pl de fr nl ee uk other`.

Scope: a private person who holds shares directly and sells them. A holding company, a move abroad, an option plan or a relief for reinvestment changes the picture, sometimes only if set up years before the sale. Tax rates and thresholds change with every budget and are not given here: open the page in the last column for the year of the sale. **A transaction lawyer checks the form and the agreement, and a tax adviser in the seller's country of tax residence the tax, before anything is signed.**

| | Form of a share sale | How a private person's gain is taxed | Other costs and rules | Current rates at |
|---|---|---|---|---|
| pl | sp. z o.o.: written contract with signatures certified by a notary (KSH Art. 180; online with the template for companies set up that way) | A flat rate on capital gains (PIT Act Art. 30b), plus a solidarity levy on yearly income above a threshold (Art. 30h) | The buyer usually pays PCC, a tax on civil-law transactions, on the market value. On a business transfer employees must be told in advance | podatki.gov.pl; the PIT Act on isap.sejm.gov.pl |
| de | GmbH: the transfer and the agreement to transfer both need notarial form (GmbHG § 15(3), (4)). The articles may require the company's consent (§ 15(5)) | A seller who held at least 1% at any time in the last five years has business income (EStG § 17(1)): part of the gain is exempt (§ 3 no. 40) and the rest taxed at the personal rate. A small allowance shrinks as the gain grows (§ 17(3)) | Notary fees scale with value | gesetze-im-internet.de/estg |
| fr | Depends on the form (SAS shares or SARL parts); ask the lawyer | A flat levy made of income tax and social levies, or by option the progressive scale plus the social levies; a further contribution on high incomes | The buyer pays a registration duty that is far lower for SAS shares than for SARL parts. The difference comes up in price talks | service-public.gouv.fr, sheet F21618 |
| nl | BV: the transfer goes through a notary (KVK) | A stake of at least 5% is a substantial interest, taxed in box 2 with a lower and a higher band. If a holding company sells, the participation exemption may apply | After a sale of the business the seller can stay liable for a time for older obligations to employees. Business records at least 7 years (KVK) | belastingdienst.nl, "box 2" |
| ee | OÜ: before a notary, unless the articles waive this and the share capital meets the condition in the Commercial Code. The other shareholders may have a right to buy first | Income tax on a private person's gain, at the general rate | | emta.ee, "Tax rates" |
| uk | Ltd: a stock transfer form; no notary | Capital Gains Tax with two rates depending on income. Business Asset Disposal Relief gives a lower rate up to a lifetime limit; its advantage has been cut in steps. For at least 2 years before the sale: employee or office holder, a trading company, at least 5% of shares and votes with matching rights to profits or proceeds; different rules for EMI option shares | The buyer pays Stamp Duty. Business transfers are covered by TUPE | gov.uk/capital-gains-tax/rates; gov.uk/business-asset-disposal-relief; gov.uk/tax-buy-shares |
| other | Ask a notary or lawyer about the form | Ask a tax adviser: the rate on a private person's gain, reliefs for founders, the minimum holding period | Bring the date the shares were acquired and what was paid. Do it a year before the sale | the tax authority |

## Using the calculator

Its built-in country rates are from December 2026: **historical figures, not current**. Read today's rate at the page above, or take the adviser's, and enter it as your own:

```bash
python3 scripts/cookbook_tool.py show selling-a-company
python3 scripts/cookbook_tool.py run selling-a-company country=7 own=<rate> price=2000000 share=60 later=25 hit=50 basis=10000 fees=40000
```

`country`: 1 Poland, 2 Germany, 3 France, 4 Netherlands, 5 Estonia, 6 United Kingdom, 7 your own rate in `own`. Where part of the gain is exempt or two bands apply, `own` is the effective rate on the whole gain. Use 1 to 6 only to compare orders of magnitude, and say that the rates are historical. Read the tool's note with every result: it assumes one individual seller, one tax year, no other income, no holding company, no investor preference, UK without Business Asset Disposal Relief, and adviser costs that do not reduce the tax. State these to the founder and mark the result as an estimate.

## Questions for the tax adviser

1. In which country am I tax resident for this sale, and does the buyer's or the company's country also tax it?
2. What is my acquisition cost, and can I prove it?
3. Which reliefs could apply (holding period, founder relief, reinvestment, a holding company), and which had to be in place before today?
4. When is deferred or conditional price (an earn-out) taxed, and what if it is never paid?
5. If part of the price is the buyer's shares, when is that taxed?
6. What do I owe on money I earn working for the buyer afterwards, and could part of the price be reclassified as pay?
7. For an asset deal: what tax does the company pay, and what do I pay when it distributes?

## Things founders set up too late

- A personal holding company (common in Germany and the Netherlands): the benefit usually needs the structure to exist before a sale is in sight. Ask early; do not restructure during talks without advice.
- The UK relief's two-year conditions.
- Proof of what the shares cost.
- Options for employees: how they are taxed at a sale differs widely; see `first-hire`.
