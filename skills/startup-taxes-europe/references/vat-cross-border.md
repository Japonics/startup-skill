# VAT: registration, cross-border sales and OSS

How VAT works for a company that sells services and digital products; goods, property, events and transport have their own rules. Article numbers refer to the [VAT Directive 2006/112/EC](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32006L0112): open its current consolidated version on EUR-Lex. No limit, threshold or rate is given in this file. Each has its article or its page here: read the amount there, and write it on the sheet with the page and the day. An accountant confirms the registration decision and the treatment of each kind of sale before the first invoice.

## Contents

- VAT in three sentences
- Whether to register
- National thresholds
- The EU small-business scheme across borders
- Which invoice for which customer
- The consumer threshold and OSS
- Evidence of where the customer is
- Buying from abroad
- Selling from or to the United Kingdom
- Traps
- Worked example (made up)

## VAT in three sentences

The seller adds VAT to the price and passes it to the tax office. Across a border, first establish whether the customer is a business, then where they are established or live. OSS, the One Stop Shop, is a single return in the seller's own country for VAT owed to other EU countries on sales to consumers.

## Whether to register

Small businesses may sell without VAT up to a national yearly limit. EU law sets the highest limit a country may choose (Art. 284(1)); countries may set a lower one, and different ones per sector. An exempt business charges no VAT, shows none on invoices and cannot deduct the VAT on its purchases. It may opt into the normal rules voluntarily.

| The exemption helps when | Registering helps when |
|---|---|
| customers are private people, who cannot deduct VAT | customers are businesses, which deduct it |
| few costs carry VAT | the company buys equipment, advertising or subcontracted work |
| less paperwork matters at the start | the limit will be passed soon anyway |

Three checks before recommending the exemption: national exclusions (some activities cannot use it), cross-border sales (they can require a VAT number whatever the turnover), and purchases from abroad (below).

## National thresholds

Every row gives how the limit is measured, which matters more than its size, and where today's amount is. Read it there, write it on the sheet with the day, and then compare with the founder's sales.

| | How the limit works | Current amount at |
|---|---|---|
| pl | one yearly sales limit, reduced in proportion in the year of starting. Not available for some activities, among them consulting and legal services (art. 113). An IT consultant checks this before starting | [ustawa o VAT](https://api.sejm.gov.pl/eli/acts/DU/2004/535/text/U/D20040535Lj.pdf), art. 113; podatki.gov.pl, VAT section |
| de | *Kleinunternehmer* (§ 19 UStG): two limits, one for the previous year and a higher one for the current year. Passing the current-year limit ends the exemption at once. Opting out binds for at least five calendar years | [§ 19 UStG](https://www.gesetze-im-internet.de/ustg_1980/__19.html) |
| fr | *franchise en base*: separate limits for goods and for services, each with a base limit (previous year) and a tolerance limit (current year). Budget acts change these limits: compare the page's verification day with the latest *loi de finances* | [Franchise en base de TVA](https://entreprendre.service-public.gouv.fr/vosdroits/F21746) |
| nl | KOR: a limit per calendar year, optional. Apply at least four weeks before the return period in which it should start; over the limit, notify the Tax Administration at once | [Small businesses scheme (KOR)](https://business.gov.nl/subsidies-and-schemes/small-businesses-scheme/) |
| ee | registration becomes compulsory when taxable supplies since 1 January pass the limit | [EMTA, value added tax](https://www.emta.ee/en/business-client/taxes-and-payment/value-added-tax) |
| uk | registration is compulsory when taxable turnover of the last 12 months (rolling, not a calendar year) passes the limit, or is expected to in the next 30 days alone. Register within 30 days of the end of the month in which it was passed. A business based outside the UK that supplies the UK registers whatever its turnover | [GOV.UK, register for VAT](https://www.gov.uk/register-for-vat) |
| other | the Commission's portal has a page per Member State | [National VAT rules](https://sme-vat-rules.ec.europa.eu/national-vat-rules_en) |

What happens after the limit is passed also differs: the exemption can end on the spot, at the end of the year, or after a small overshoot (Art. 288a). Ask which rule applies before planning a sales push near the limit.

## The EU small-business scheme across borders

A small business established in one EU country can also be exempt in others. Conditions:

- Its total turnover in the EU stays within the limit in Art. 284(2)(a), in the current calendar year **and in the one before** (Art. 288a(2)). What counts as turnover is in Art. 288: exports of goods count too.
- Its turnover in each country concerned stays below that country's own limit (Art. 284(2)(b)).
- It notifies its home country first and has the number with the suffix EX before it uses the exemption abroad (Art. 284(3) and (5)).
- It reports its turnover per country to its home tax office within one month of the end of each quarter (Art. 284b(1) and (2)).
- If it passes the EU limit, it tells the home tax office within 15 working days (Art. 284b(3)), and the exemption abroad ends at that moment (Art. 288a(2)).

The scheme and OSS can be combined, but not for the same country: the exemption in some Member States, OSS for the rest. Sales exempt in a country stay out of the OSS return (Commission, [explanatory notes on the scheme](https://sme-vat-rules.ec.europa.eu/system/files/2024-10/sme-explanatory-notes_en.pdf), section 7.1). `scripts/oss_threshold.py` adds up both years for this limit.

It is one scheme with two faces: exemption abroad, and no deduction of input VAT. It suits a tiny seller to consumers. It does not remove the duties on purchases from abroad.

## Which invoice for which customer

The cookbook tool `vat-and-oss` walks this tree. The rules behind each branch, for a seller established in one EU country:

| Customer | Rule | What the seller does |
|---|---|---|
| Business in the seller's country | domestic | invoice with domestic VAT, unless exempt; then state the legal basis of the exemption on the invoice |
| Business in another EU country | services to businesses are taxed where the customer is established (Art. 44); the customer accounts for the VAT (Art. 196) | invoice without VAT, marked reverse charge; hold a VAT number valid for EU trade before the sale; check the customer's number in VIES and keep the result; file the EU sales list |
| Business outside the EU | usually outside EU VAT | no VAT; keep proof that the customer is a business and where it is; check whether tax or registration is needed in the customer's country |
| Consumer in the seller's country | domestic | price shown including VAT, unless exempt; ask whether a cash register or certified software is required |
| Consumer in another EU country, human service (live consulting, coaching) | generally taxed where the supplier is (Art. 45) | domestic VAT; exceptions for property, events and transport: confirm the type of service with an adviser |
| Consumer in another EU country, digital product | telecommunications, broadcasting and electronic services to consumers are taxed where the consumer lives (Art. 58), with a small-seller exception (Art. 59c) | under the threshold: domestic VAT, with a running total; over it: the customer's country's VAT, through OSS |
| Consumer outside the EU, digital product | usually no EU VAT | tax may be due where the customer lives; with many countries a merchant of record is simpler (`payments-europe`) |

A "digital product" in this sense works with almost no human involvement: an app, a subscription, a file, a course delivered automatically. A live session with a person is a human service. A mixed offer needs classifying by an adviser.

## The consumer threshold and OSS

- **The threshold.** A seller established in only one Member State may charge its own country's VAT on cross-border digital services and distance sales of goods to EU consumers while their total, net of VAT, stays within the amount in Art. 59c(1)(c) in the current calendar year and did not exceed it in the previous one. The sale that takes the total over the limit is already taxed in the customer's country. Countries outside the euro write it into their law as an amount in their own currency: use that one. The seller may choose taxation in the customer's country below the threshold, and the choice binds for two calendar years (Art. 59c(3)).
- **Count it.** `python3 scripts/oss_threshold.py sales.csv --home XX --year YYYY --threshold <amount in Art. 59c(1)(c)> --scheme-limit <amount in Art. 284(2)(a)>` adds the two years, shows the crossing date and lists, per country and quarter, only the sales taxed abroad.
- **OSS Union scheme.** Registration through the portal of the Member State of establishment. One return a quarter listing sales per country at each country's rate; one payment; the home tax office passes the money on. Records are kept for ten years from the end of the year of the sale (Art. 369k). A seller may also opt into OSS below the threshold.
- **Non-Union scheme.** For a business with no establishment in the EU that supplies services to EU consumers: registration in any one Member State, quarterly return.
- **Import scheme (IOSS).** For low-value goods imported from outside the EU, monthly return. Rarely relevant to software.
- **What OSS does not do.** It does not cover sales to businesses, domestic sales, or the seller's input VAT in other countries.
- **Rates.** The seller must apply each customer country's rate, which changes with national budgets: take it from Your Europe "VAT rules and rates" or the country's authority on the day, or from a tool that keeps it up to date. An invoicing or checkout tool that does this, or a merchant of record that becomes the seller, is the practical route once several countries are involved.
- **Rules that start in stages.** The VAT in the Digital Age package ([Directive (EU) 2025/516](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32025L0516)) changes OSS, widens the reverse charge (single VAT registration) and adds digital reporting of cross-border sales between businesses, each at its own time. Before you rely on a rule in this section, open the timeline on the Commission's page [VAT in the Digital Age](https://taxation-customs.ec.europa.eu/taxation/vat/vat-digital-age-vida_en) and the article in the current consolidated directive, and put each later stage that touches the founder into the dates.

## Evidence of where the customer is

For each digital sale to a consumer, record the customer's country and what shows it. [Implementing Regulation (EU) No 282/2011](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32011R0282) says how much is needed (Art. 24b) and what counts (Art. 24f):

- **The rule:** two items that do not contradict each other, such as the billing address, the IP address, the bank's country or the country of the SIM card.
- **A small seller:** one item is enough, if it comes from someone involved in the sale other than the seller or the customer, such as the payment provider. This holds while the seller's cross-border digital sales to consumers stay within the amount in Art. 24b in the current and the previous year. Read the amount there.

Storing two items from the start is simpler than switching when the limit passes. Without evidence the rate applied is hard to defend later. For each sale to a business, record the VAT number and the VIES check with its date. Ask the invoicing or payment tool which fields it stores and whether they can be exported per quarter. Store this evidence as business records, not in prompts or public files.

## Buying from abroad

A company that buys a service from a supplier in another country (advertising, hosting, software subscriptions, freelancers) is usually the one that accounts for the VAT, under the reverse charge. A fully registered company declares it and normally deducts it in the same return. A VAT-exempt small business cannot deduct, so the VAT is a real cost, and it has to be identified for VAT for this purpose first (Art. 196 and Art. 214(1)(d)). Ask the accountant before the first purchase: which registration is needed, in which return the purchase is declared, and what happens to invoices already received.

## Selling from or to the United Kingdom

The United Kingdom is outside the EU VAT system.

- A UK company selling digital services to EU consumers owes VAT in the customer's country from the first sale, because the threshold in Art. 59c is for sellers established in the EU, and can use the non-Union OSS in one Member State.
- An EU company selling to UK consumers should ask about UK registration: a business based outside the UK that supplies the UK must register whatever its turnover (GOV.UK).
- Sales between UK and EU businesses follow each side's own rules. The EU reverse charge mechanics above do not apply as such: ask an adviser.

## Traps

- **VAT in the account is not the company's money.** Move it to a separate account the day it arrives. Otherwise runway looks longer than it is.
- **Registering afterwards.** Get the number for EU trade before the first sale to a business in another country, and before the first purchase from one.
- **An unchecked customer number.** If VIES shows the number as invalid, clear it up before invoicing without VAT.
- **The wrong type of service.** Property, events, transport and some education have special place-of-supply rules.
- **A consumer treated as a business.** Without a valid VAT number for the customer, the invoice without VAT has no basis. Ask the accountant how to treat a business customer that has no number.
- **Prices to consumers without VAT.** Consumer prices are shown tax-included; a later VAT registration then cuts the margin unless prices rise.
- **A marketplace or merchant of record in the chain.** Who is the seller for VAT changes. Establish it from the contract.

## Worked example (made up)

An app company in Tallinn, registered for VAT, sells a plan at €50 net. The VAT rate of 20% here is invented to keep the sum simple.

- A company in Tartu gets an invoice for €60: €50 plus Estonian VAT.
- A company in Berlin gets an invoice for €50, marked reverse charge, after its VAT number is checked in VIES. It accounts for German VAT itself.
- A private customer in Berlin pays Estonian VAT while the company's cross-border consumer sales of digital products stay within the threshold in Art. 59c. From the sale that passes it, German VAT, reported through OSS.

One price, three invoices. The checkout has to know who the customer is before it shows the total.
