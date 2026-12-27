# The yearly cycle and corporate records

Deadlines are statutory periods with their article. Compute the dates with `scripts/obligations.py --year-end`. Texts read on 2026-12-27.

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
| pl | 3 months (Accounting Act art. 52(1)) | 6 months (art. 53(1), KSH art. 231; PSA art. 300⁸²) | 15 days after approval, with the resolutions (art. 69) | electronic signatures; one board member may sign with statements of the others (art. 52(2b)) |
| de | 3 months, small companies up to 6 (HGB § 264(1)) | 8 months, small 11 (GmbHG § 42a(2)) | Unternehmensregister within 12 months (HGB § 325(1a)) | micro companies may deposit instead of publish: ask |
| fr | before approval | SARL and SA 6 months; SAS as the statuts say | 1 month after approval, 2 if online | micro and small companies may ask for confidentiality. From the official page; the code was not opened |
| nl | 5 months, extension by the shareholders up to 5 (BW 2:210(1)) | by the shareholders; if all of them are directors, signing can count as adoption unless the articles say no (2:210(5)) | 8 days after adoption, 12 months at the latest (2:394) | late filing weighs on directors in a bankruptcy: ask the lawyer |
| ee | with the report | within 6 months together with the profit proposal (Commercial Code § 179(4)) | in the e-Business Register | missing reports can lead to deletion from the register |
| uk | with the filing | by the directors | 9 months for a private company (Companies Act 2006 s. 442); first accounts differ | confirmation statement within 14 days after each review period (s. 853A) |
| other | ask | ask | 12 months at the latest in the EU (Directive 2013/34/EU Art. 30(1)) | |

A company with no sales has the same duties. "Dormant" helps only where a statute says so.

## How the year runs

1. Month 1: list open invoices, loans, contracts with owners. Ask everyone for missing receipts. Check beneficial owners.
2. Month 2: draft accounts. Read them with the accountant for one hour: what does the result mean for the coming year?
3. Month 3: board signs. Decide the proposal for profit or loss.
4. Month 4 to 6: send the papers to the shareholders in the time the articles require. Prepare `assets/annual-resolution.html`, with one vote per person for the discharge.
5. Within the filing period: accounts and resolutions to the register. Keep the confirmation.
6. The same week: sort the obligations again and update `assets/compliance-file.html`.

A Polish trap: unless the articles say otherwise, the mandate of a board member ends on the day the accounts for the first full year are approved (KSH art. 202 § 1). Appoint again at the same meeting, or the next contract is signed by nobody.

## Before a dividend

The profit in the accounts is the ceiling only after uncovered losses, reserves required by law and own shares (Poland KSH art. 192). In the Netherlands the board must approve after checking that the company can still pay (BW 2:216), in Germany the capital must stay whole (GmbHG § 30: ask). Then check grants, bank loans and the investment agreement. An advance during the year has its own conditions (Poland art. 195). Tax is withheld by the company: ask the accountant before the resolution, not after the transfer.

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

UK: minutes of directors' meetings and records of members' resolutions are kept for at least 10 years (Companies Act 2006 s. 248, 355). A company no longer keeps its own registers of directors and of people with significant control since 18 November 2025; the register of members stays (s. 113).

## How long to keep records

| Country | Accounting records |
|---|---|
| pl | approved accounts at least 5 years from the start of the year after the one in which they were approved; books and most vouchers 5 years (Accounting Act art. 74) |
| de | books and accounts 10 years, accounting vouchers 8, commercial letters 6 (HGB § 257(4)) |
| nl | 7 years (BW 2:10(3)) |
| ee | 7 years from the end of the financial year (Accounting Act § 12) |
| uk | 6 years from the end of the financial year, longer in some cases (GOV.UK) |
| fr, other | ask the accountant; not confirmed here |

Tax and labour law have their own periods. Contracts: until claims from them expire. Corporate records: as long as the company exists. Everything with personal data and no such reason: delete, and write the period into the record of processing.

## NIS2 in two minutes

1. Do we do something listed in Annex I or II of Directive (EU) 2022/2555? For software companies the usual lines are cloud computing, data centres, content delivery, managed services and managed security (Annex I, points 8 and 9), and online marketplaces, search engines and social networks (Annex II, point 6). Software as a service can count as cloud computing.
2. Are we medium-sized or larger? See the threshold table in `sorting-rule.md`. Count partner and linked companies: an investor's holding can matter, ask.
3. Or are we one of those covered at any size (Art. 2(2)): public electronic communications, trust services, domain registries, DNS?

No to 1, or no to both 2 and 3: note it and stop. Expect the topic from customers all the same, because Art. 21 makes them look at suppliers: `security-questionnaire`. Yes: the board approves the measures and is trained (Art. 20), the company registers and reports incidents. Poland: the changed act on the national cybersecurity system is in force since 3 April 2026; companies that met the criteria on that day had to register by 3 October 2026 and carry out the duties by 3 April 2027 (Ministry of Digital Affairs). A proposal to change NIS2, COM(2026) 13, was not adopted when this was written: check.
