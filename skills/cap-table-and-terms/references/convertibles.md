# SAFEs, convertible loans and their European forms

Load this in workflow steps 4 and 5. Country codes: `pl de fr nl ee uk other`.

Tax rates, fees and template versions change: this file names where to read them and gives none. Before you use a row of section 6, open the article or page it links and note page and day; a row you could not check goes to the lawyer as a question. Amounts in the examples are invented. Nothing here says a document is valid or safe to sign: that is the lawyer's call.

## 1. Why defer the price

Early on nobody can say what the company is worth. A convertible instrument takes money now and fixes the number of shares at the next priced round.

| | SAFE | Convertible loan |
|---|---|---|
| What it is | A right to future shares in return for money now | A loan the company may settle in shares instead of cash |
| Repayment date | None | Yes |
| Interest | None | Usually |
| If no round happens | The agreement continues | Repay, extend or convert on stated terms |
| In a European company | Only in a version written for local law | Known in most countries; form varies |

## 2. Three terms

- **Valuation cap.** The highest valuation at which the money converts. Lower cap, more shares for the investor.
- **Discount.** A reduction from the next round's price, for example 20%.
- **Most-favoured-nation (MFN).** If a later investor gets better terms, this one may take them.

The investor gets whichever of cap and discount gives more shares.

## 3. How the Y Combinator SAFE counts

Y Combinator's own page names the post-money SAFE as its standard and publishes three forms: valuation cap only, discount only, and uncapped with MFN, plus an optional pro rata side letter. Its description of the cap: it is "post" all SAFE money and the existing options and pool, and not post the new money or new pool of the priced round.

So with a post-money cap:

- Share before the round = amount / cap. €200,000 at a €2 million post-money cap is 10%, however many other SAFEs there are.
- All SAFEs together dilute the founders, not each other. Two SAFEs of 10% and 5% take 15% from the existing holders.
- Then the priced round dilutes everyone, SAFE holders included.

Cookbook example: founders hold 900,000 shares. A €200,000 SAFE at a €2 million post-money cap converts into 100,000 shares (10%). The round is €1 million at €4 million pre-money: price €4, 250,000 new shares. After the round: founders 72%, SAFE 8%, fund 20%. The SAFE holder paid €2 a share, half the round price.

Y Combinator's standard deal shows both variants at work: a smaller sum on a post-money SAFE for a fixed percentage, and a larger one on an uncapped SAFE with an MFN right, which takes the terms of the lowest cap given to anyone before the priced round. Read the current terms on the [deal page](https://www.ycombinator.com/deal). The uncapped part turns into shares too; founders who forget it are surprised at the round.

Older pre-money SAFEs and most convertible loans count differently: the cap is a pre-money figure and each new instrument dilutes the earlier ones as well. Always ask "is this cap pre-money or post-money, and what is counted in the capitalisation".

**Scope of YC's documents.** The forms are for companies in the United States, and versions exist for Canada, the Cayman Islands and Singapore. For anywhere else the page says to work with a local lawyer. YC calls the SAFE open-source and free to use but names no licence. This skill links to it and does not reproduce it.

## 4. Convertible loan arithmetic

- Amount converted = principal + interest. Simple interest: principal x rate x months / 12.
- Price by the cap (pre-money cap) = cap / shares before conversion.
- Price by the discount = round price x (1 - discount).
- Shares = amount converted / the lower price.

Tool run (made-up numbers): €150,000 at 6% for 18 months, cap €3 million pre-money, 20% discount, round at €4 million pre-money with €800,000 new:

```bash
python3 scripts/cookbook_tool.py run safe-and-convertible-loan kind=2 sum=150000 cap=3000000 disc=20 rate=6 wait=18 pre=4000000 fresh=800000
```

Result: €163,500 converts; 5.17% before the round by the cap, 5.11% by the discount, so the cap applies; 4.31% after the round.

For more than one instrument, or a pool at the same time, use `scripts/cap_table.py`: it solves all conversions and the round price together.

## 5. Why a US SAFE does not drop into a European company

The agreement promises shares, and shares are created under the law of the country where the company is registered. Three questions decide whether the promise holds:

1. **Form.** Is a signature enough, or must a notary be involved, and when: at signing or at conversion?
2. **Consent.** Who must vote for the new shares, and can one owner block them? Do existing shareholders have a statutory right to subscribe first?
3. **Tax and accounting.** Is money with no repayment date a loan, capital or income for the company? Is there a transfer or stamp tax on a loan?

A mistake in form often surfaces only at the next round, when the new investor's lawyer reads the papers.

The Polish case shows all three. A [note by the law firm Schoenherr](https://schoenherr.eu/content/safe-agreements-in-poland-neither-simple-nor-particularly-safe) lists the risks of a SAFE under Polish law: with no repayment date the money may be classified in a way that creates a tax cost for the company; the law does not secure the conversion, so the investor is left with a damages claim; conversion needs a notarial deed and the investor signs only at the trigger, which leaves room to withdraw; and the usual protections for breached warranties are not provided by law and must be written in.

## 6. By country

| | Usual instrument | Form and consent | Tax and other points | Public template |
|---|---|---|---|---|
| pl | Convertible loan (the law does not know the SAFE) | sp. z o.o.: a new shareholder takes up shares in a notarial deed ([KSH](https://api.sejm.gov.pl/eli/acts/DU/2000/1037/text/U/D20001037Lj.pdf) art. 258 and 259), except S24 companies using the online template. PSA: the subscription needs documentary form (art. 300¹⁰⁵ § 3), but the issue changes the articles, so notarial minutes and an entry (art. 300¹⁰⁰, 300¹⁰²) unless the articles already allow it (art. 300¹⁰³). If the investor or a founder on the board is the other side, art. 210 or 300⁶⁷ and 300⁷⁹ say who signs for the company | Tax on civil-law transactions ([PCC act](https://api.sejm.gov.pl/eli/acts/DU/2000/959/text/U/D20000959Lj.pdf)), three cases. (1) The lender's loan is a VAT-taxed or VAT-exempt financial service: outside PCC, art. 2(4). (2) The lender already is a shareholder: exempt, art. 9(10)(i); for a PSA ask, because the act's list of capital companies (art. 1a(2)) does not name it. (3) A private angel who is not a shareholder: the company pays and files PCC-3 within 14 days, art. 10(1), rate in art. 7. On conversion an sp. z o.o. pays PCC on the higher share capital only, not on the premium; a PSA is outside. The accountant confirms the case. Subscription warrants in a PSA are a possible basis for a local equivalent, for a lawyer to assess | Startup Poland publishes a term sheet template; ask the association for a convertible under Polish law |
| de | Wandeldarlehen | GmbH: taking new shares needs a notarised or certified declaration. A court in Zweibrücken held that a loan with a binding duty to convert needed notarial form, and the Federal Court of Justice left the question open: look for a later decision before you rely on either. The law firm [Rödl & Partner](https://www.roedl.com/insights/wandeldarlehen-rechtssicher-gestalten-formfragen-praxisempfehlungen/) advises notarising the loan by default, or granting only a right to convert, or creating authorised capital first. A form defect can void the agreement and make repayment due at once | The INVEST grant for angels accepts a convertible loan and pays after conversion: read the conditions and the end date of the guideline at [BAFA](https://www.bafa.de/DE/Wirtschaft/Beratung_Finanzierung/Invest/invest_node.html). Apply before signing | GESSI: convertible loan set with usage notes, shareholder resolution, loan agreement and conversion undertaking, in German and English |
| fr | BSA AIR: warrants paid for now, turning into shares at the next round | The shareholders approve the issue in an extraordinary decision, recorded in minutes ([Code de commerce](https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000005634379) art. L228-91 and L228-92 on securities that give access to capital; L228-11 and following if preference shares come out). Terms: amount, discount, cap, and a floor (lowest valuation). The contract must say what happens if no round comes | Which company forms may issue it and which investor relief survives: two questions for the lawyer, with the articles in the previous column | Ask the lawyer for the firm's model and France Invest or France Angels for theirs |
| nl | Convertible loan; a SAFE written for Dutch law | Conversion creates new shares in the BV, and issuing shares goes through a notary ([BW 2:196](https://wetten.overheid.nl/jci1.3:c:BWBR0003045&boek=2&artikel=196)) | Plan the notary's cost and date; agree that every owner will sign | Capital Waters: convertible loan agreement and SAFE under Dutch law in three variants with a user guide, free after a short form; users are asked to show where they deviate from the standard |
| ee | SAFE adapted to Estonian law, or convertible loan | A capital increase needs two thirds of the votes unless the articles ask for more, and an entry in the commercial register. The loan can be set off against the share price | | Startup Estonia: post-money SAFE (cap, and discount only), convertible loan agreements for one or several investors, a convertible loan term sheet and an agreement to secure shareholder approval |
| uk | Advance subscription agreement (ASA), sold by SeedLegals as SeedFAST | No notary | For SEIS and EIS relief HMRC expects (manual [VCM33025](https://www.gov.uk/hmrc-internal-manuals/venture-capital-schemes-manual/vcm33025) for SEIS, [VCM12025](https://www.gov.uk/hmrc-internal-manuals/venture-capital-schemes-manual/vcm12025) for EIS; read both that day): no refund in any circumstances; no variation, cancellation or assignment; no interest; a longstop date for issuing the shares, as a general rule no more than 6 months from signing. A convertible loan can be repaid, so it does not meet these. Relief runs from the share issue. A company that wants both reliefs issues SEIS shares first: ask the tax adviser about the order and the gap | Ask the lawyer or platform; BVCA-type model documents are for later rounds |
| other | Ask the national startup or venture capital association for a template under local law | Ask a lawyer the three questions in section 5 | | Finland: Series Seed documents. Switzerland: SECA convertible loan documents (both per the cookbook) |

## 7. Terms to settle in any convertible

| Term | Question | Founder-side default to ask for |
|---|---|---|
| Amount and tranches | Paid at once or on milestones | At once |
| Cap | Pre-money or post-money; what is counted | Stated in words and with a worked example attached |
| Discount | Per cent; cap and discount together or the better of the two | The better of the two, not both stacked |
| Interest (loan) | Rate; simple or compound; converts or is paid | Simple; converts |
| Maturity (loan) | Date; what happens then | A date after a realistic round, with conversion at an agreed valuation as one option and no automatic repayment demand |
| Trigger | What counts as a qualifying round (minimum size) | A minimum that a real round will meet |
| Sale before conversion | Money back, a multiple, or conversion at the cap | Conversion at the cap or money back, not a multiple |
| No round ever | Long stop | Conversion at a floor valuation or an agreed fallback |
| MFN | Which later terms it catches | Only later convertibles, not the priced round |
| Pro rata | Right to invest in the next round | Limited to keeping their percentage |
| Information rights | What and how often | The same update all investors get |
| Shareholder undertakings | Existing owners promise to vote for the conversion | Yes: this is what makes the promise real in many countries |
| Subordination and insolvency | Where the loan ranks; whether it counts as debt in an over-indebtedness test | Ask the lawyer; it affects directors' duties |

## 8. Mistakes

- **Several agreements with different caps.** Enter every one before signing the next.
- **A loan due before a realistic round.** A repayment demand at the wrong moment can make the company insolvent. Leave a margin and agree what happens on the due date.
- **No cap and no discount.** The investor will ask what they get for the risk.
- **A copied US template.** The very thing that matters, the conversion, may fail under local law.
- **Calling a local instrument a "SAFE" in emails.** Investors and lawyers will assume US mechanics. Name the instrument used.
- **Stacking cap and discount.** Check that the investor gets the better of the two, not both.
- **Forgetting interest.** 18 months at 8% adds 12% to the amount that converts.
