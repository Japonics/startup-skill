# The yearly cycle and corporate records

Deadlines are statutory periods with their article. Compute the dates with `scripts/obligations.py --year-end`. Open the article behind each date you put into the calendar and note page and day.

## Contents

- Accounts and the annual decision, by country
- How the year runs
- Before a dividend
- When losses eat the capital
- The minute book
- How long to keep records
- NIS2 in two minutes

## Accounts and the annual decision, by country

| Country | Prepare | Approve | File | Notes |
|---|---|---|---|---|
| pl | 3 months ([Accounting Act](https://api.sejm.gov.pl/eli/acts/DU/1994/591/text/U/D19940591Lj.pdf) art. 52(1)) | 6 months (art. 53(1), [KSH](https://api.sejm.gov.pl/eli/acts/DU/2000/1037/text/U/D20001037Lj.pdf) art. 231; PSA art. 300⁸²) | 15 days after approval, with the resolutions (art. 69) | electronic signatures; one board member may sign with statements of the others (art. 52(2b)) |
| de | 3 months, small companies up to 6 ([HGB § 264(1)](https://www.gesetze-im-internet.de/hgb/__264.html)) | 8 months, small 11 ([GmbHG § 42a(2)](https://www.gesetze-im-internet.de/gmbhg/__42a.html)) | Unternehmensregister within 12 months ([HGB § 325(1a)](https://www.gesetze-im-internet.de/hgb/__325.html)) | small means that two of three limits in [HGB § 267(1)](https://www.gesetze-im-internet.de/hgb/__267.html) are not exceeded, at two year ends in a row; micro companies may deposit instead of publish (§ 326(2)): ask |
| fr | before approval | SARL and SA 6 months; SAS as the statuts say | 1 month after approval, 2 if online | micro and small companies may ask for confidentiality ([Service Public, F31214](https://entreprendre.service-public.gouv.fr/vosdroits/F31214), with the articles of the Code de commerce) |
| nl | 5 months, extension by the shareholders up to 5 ([BW 2:210(1)](https://wetten.overheid.nl/jci1.3:c:BWBR0003045&boek=2&artikel=210)) | by the shareholders; if all of them are directors, signing can count as adoption unless the articles say no (2:210(5)) | 8 days after adoption, 12 months at the latest ([2:394](https://wetten.overheid.nl/jci1.3:c:BWBR0003045&boek=2&artikel=394)) | late filing weighs on directors in a bankruptcy: ask the lawyer |
| ee | with the report | within 6 months together with the profit proposal ([Commercial Code](https://www.riigiteataja.ee/en/) § 179(4)) | in the e-Business Register | missing reports can lead to deletion from the register |
| uk | with the filing | by the directors | 9 months for a private company ([Companies Act 2006 s. 442](https://www.legislation.gov.uk/ukpga/2006/46/section/442)); first accounts differ | confirmation statement within 14 days after each review period (s. 853A). Directors and people with significant control must have their identity verified: open [GOV.UK](https://www.gov.uk/guidance/verifying-your-identity-for-companies-house) for who, by when, and what the register refuses without it |
| other | ask | ask | 12 months at the latest in the EU (Directive 2013/34/EU Art. 30(1)) | |

A company with no sales has the same duties. "Dormant" helps only where a statute says so.

## How the year runs

1. Month 1: list open invoices, loans, contracts with owners. Ask everyone for missing receipts. Check beneficial owners.
2. Month 2: draft accounts. Read them with the accountant for one hour: what does the result mean for the coming year?
3. Month 3: board signs. Decide the proposal for profit or loss.
4. Month 4 to 6: send the papers to the shareholders in the time the articles require. Prepare `assets/annual-resolution.html`, with one vote per person for the discharge.
5. Within the filing period: accounts and resolutions to the register. Keep the confirmation.
6. The same week: sort the obligations again and update `assets/compliance-file.html`.

**Poland, the electronic mailbox.** A company in the register of entrepreneurs must have an address for electronic delivery (e-Doręczenia, ADE) in the national database ([Electronic Delivery Act](https://api.sejm.gov.pl/eli/acts/DU/2020/2320/text/U/D20202320Lj.pdf) art. 9(1)(8)). A letter from an office or a court that nobody opens counts as delivered after 14 days (art. 42(2)), and the time to answer runs. Name two people who read the mailbox, and check the address at the yearly sorting: [e-Doręczenia](https://www.gov.pl/web/e-doreczenia).

A Polish trap: unless the articles say otherwise, the mandate of a board member ends on the day the accounts for the first full year are approved (KSH art. 202 § 1). Appoint again at the same meeting, or the next contract is signed by nobody.

## Before a dividend

The profit in the accounts is the ceiling only after uncovered losses, reserves required by law and own shares (Poland KSH art. 192). In the Netherlands the board must approve after checking that the company can still pay (BW 2:216), in Germany the capital must stay whole (GmbHG § 30: ask). Then check grants, bank loans and the investment agreement. An advance during the year has its own conditions (Poland art. 195). In a Polish PSA the payment must not take away the ability to pay due debts within six months from the payment (KSH art. 300¹⁵ § 5). Tax is withheld by the company: ask the accountant before the resolution, not after the transfer.

## When losses eat the capital

| Country | Trigger | Duty |
|---|---|---|
| pl | loss above supplementary and reserve capital plus half of the share capital | board calls a meeting at once on whether the company continues (KSH art. 233 § 1) |
| de | half of the share capital lost | call a meeting without delay (GmbHG § 49(3)) |
| ee | net assets below half of the share capital | meeting decides on measures (Commercial Code § 171(2)1)) |
| elsewhere | ask | Directive (EU) 2017/1132 sets a similar rule for public companies only |

A startup with a small capital and a loan reaches this in the first year. The meeting is a formality while the company can pay. If it cannot, the formality is over: insolvency deadlines run in weeks and directors answer with their own money. Send the founder to a lawyer the same day and to `exit-or-shutdown`.

## The minute book

Keep in one folder, by date: articles and each change; every shareholders' and board resolution; proof that meetings were called; attendance lists; the share register; consents and resignations; filings with confirmations; powers of attorney given and withdrawn.

What deserves a resolution: anything with an owner or board member, loans, guarantees, leases, hiring of managers, issue or transfer of shares, transfer of rights to code, opening of accounts, budget. What does not: daily purchases.

If a paper is missing, do not backdate it. Write a new resolution today that confirms the old act, and ask the lawyer whether a confirmation works: in Poland consent can follow only within two months where a statute requires it (KSH art. 17 § 2).

UK: minutes of directors' meetings and records of members' resolutions are kept for at least 10 years (Companies Act 2006 s. 248, 355). A company keeps its own register of members (s. 113). For directors and people with significant control the register at Companies House counts: read on [GOV.UK](https://www.gov.uk/running-a-limited-company/company-and-accounting-records) which registers a company still keeps itself.

## How long to keep records

| Country | Accounting records |
|---|---|
| pl | approved accounts at least 5 years from the start of the year after the one in which they were approved; books and most vouchers 5 years (Accounting Act art. 74) |
| de | books and accounts 10 years, accounting vouchers 8, commercial letters 6 (HGB § 257(4)) |
| nl | 7 years (BW 2:10(3)) |
| ee | 7 years from the end of the financial year (Accounting Act § 12) |
| uk | 6 years from the end of the financial year, longer in some cases (GOV.UK) |
| fr | books, vouchers and annual accounts 10 years from the end of the financial year (Code de commerce art. L123-22; [Service Public, F10029](https://entreprendre.service-public.gouv.fr/vosdroits/F10029)) |
| other | ask the accountant |

Tax and labour law have their own periods. Contracts: until claims from them expire. Corporate records: as long as the company exists. Everything with personal data and no such reason: delete, and write the period into the record of processing.

## NIS2 in two minutes

1. Do we do something listed in Annex I or II of Directive (EU) 2022/2555? For software companies the usual lines are cloud computing, data centres, content delivery, managed services and managed security (Annex I, points 8 and 9), and online marketplaces, search engines and social networks (Annex II, point 6). Software as a service can count as cloud computing.
2. Are we medium-sized or larger? See the threshold table in `sorting-rule.md`. Count partner and linked companies: an investor's holding can matter, ask.
3. Or are we one of those covered at any size (Art. 2(2)): public electronic communications, trust services, domain registries, DNS?

No to 1, or no to both 2 and 3: note it and stop. Expect the topic from customers all the same, because Art. 21 makes them look at suppliers: `security-questionnaire`. Yes: the board approves the measures and is trained (Art. 20), the company registers and reports incidents. The start, the way to register and the time for each duty come from the national act. Poland: read the [Act on the national cybersecurity system](https://api.sejm.gov.pl/eli/acts/DU/2018/1560/text/U/D20181560Lj.pdf) with its transitional provisions, and the [ministry's pages](https://www.gov.pl/web/cyfryzacja): look for the time to register, the time to carry out the measures and the start of fines, and put the three dates into the calendar. Other countries: look for the national act among the transposition measures of the Directive on EUR-Lex. Read the current consolidated version of the Directive too, because the size rules and the list of sectors can change.
