# The first 30 days of a company

Deadlines written into an act are given with their article: confirm each in the current text before you put it in the founder's calendar, and have the accountant confirm the list. Fees, thresholds and penalties are named without amounts: read them at the source. `scripts/first_month_calendar.py` holds the same rules as data: if you correct a deadline here, correct it there.

## Contents

- Two dates
- Who wants what
- The twelve items
- Country deadlines
- A contract with yourself
- The first talk with an accountant
- Traps
- Hygiene that pays off later

## Two dates

Registration starts several clocks. Some run from the day the articles were signed, others from the entry in the register. Ask for both dates, write them at the top of the calendar, and set a reminder three days before each deadline. A deadline that falls on a weekend or public holiday: treat it as due the working day before unless the accountant confirms the national rule.

## Who wants what

| Who | What they need | Why it is urgent |
|---|---|---|
| Beneficial owner register | who really controls the company, usually anyone above 25% | short deadlines and high penalties |
| Tax office | address, type of business, tax year, bank account | without a tax number there is no correct invoice |
| VAT | a decision on whether to register and from when | mistakes are corrected backwards, with interest |
| Bank | register extract, shareholders' identity documents, a description of the business | without an account customers and suppliers wait; checks can take weeks |
| Social insurance | registration of paid directors and employees | usually before the first pay or just after |
| The company itself | rights to code and brand, accounts, a cap table | the cheapest moment to fix ownership is now |

In some countries the notary or the register passes data on. Ask exactly what was reported, to whom, and get the confirmation in writing.

## The twelve items

The cookbook checklist (`python3 scripts/cookbook_tool.py show first-30-days-of-a-company`) has twelve items in three groups.

**The first week.** (1) Company number and a current register extract saved in one place. (2) Business account opened, with access for a second person. (3) Accountant chosen, contract signed, monthly document day agreed. (4) Beneficial owners reported, or written confirmation that the notary or the register did it.

**Before the first invoice.** (5) Tax number issued and tax office registration filed. (6) VAT decision made with the accountant, including sales abroad: registration can be needed before the national threshold is reached, for cross-border sales and digital services. (7) Invoice template with company details, and the country's e-invoicing rules checked. (8) The director's pay settled together with social contributions.

**By the end of the month.** (9) Rights to code, name and designs transferred to the company in writing. (10) Domain, server, email and app store accounts moved to the company. (11) Shareholder list and cap table opened. (12) Yearly deadlines in the calendar: accounts, tax return, confirming register data.

Items 6 to 8 are worked out in `startup-taxes-europe`, 9 in `ip-and-open-source`, 10 in `launch-readiness`, 11 in `cap-table-and-terms`.

## Country deadlines

Only rules with a source are listed. "Ask" means that the reference has no deadline: do not invent one. Open the act or page in the last column before the date goes into the calendar.

### pl

| What | Deadline | Runs from | Source |
|---|---|---|---|
| Tax number (NIP) and statistical number (REGON) | issued automatically | register entry | ustawa o NIP |
| Address for electronic delivery (e-Doręczenia, ADE) in the national database, mailbox read by two people | with the registration; the register application can create it (art. 11) | | [Electronic Delivery Act (ustawa o doręczeniach elektronicznych)](https://api.sejm.gov.pl/eli/acts/DU/2020/2320/text/U/D20202320Lj.pdf), art. 9(1)(8). A letter nobody opens counts as delivered after 14 days, art. 42(2). Steps: [e-Doręczenia](https://www.gov.pl/web/e-doreczenia) |
| Beneficial owners to CRBR | 14 days, Saturdays and public holidays not counted (art. 60(2)); the script counts calendar days, so its date is early and safe | KRS entry | [AML act](https://api.sejm.gov.pl/eli/acts/DU/2018/723/text/U/D20180723Lj.pdf), art. 60(1); a high fine for missing it or for wrong data, art. 153 |
| Form NIP-8 (bank account, address and other supplementary data) | 21 days | KRS entry | [ustawa o NIP](https://api.sejm.gov.pl/eli/acts/DU/1995/702/text/U/D19950702Lj.pdf), art. 5(2c); later changes within 7 days, art. 9(1) |
| PCC-3 (tax on the articles), sp. z o.o. only | 14 days | the tax obligation, normally the signing of the articles, for a company formed from the online template (S24) | [ustawa o PCC](https://api.sejm.gov.pl/eli/acts/DU/2000/959/text/U/D20000959Lj.pdf), art. 10(1); with a notarial deed the notary collects the tax, art. 10(2). A PSA is not in the list of companies the tax covers (art. 1a(2)): no PCC-3, confirm with the accountant |
| VAT-R | before the first sale with VAT | | ustawa o VAT |
| KSeF (state e-invoicing) access set up | before the first invoice to a business | | see `startup-taxes-europe` |

### de

| What | Deadline | Runs from | Source |
|---|---|---|---|
| Notify the tax office (Finanzamt) and the municipality of the new company | one month | the event to be reported (the formation); confirm the start date with the notary | [Abgabenordnung s. 137](https://www.gesetze-im-internet.de/ao_1977/__137.html) |
| Trade office (Gewerbeamt) | before business starts | | [Germany Trade & Invest](https://www.gtai.de/en/invest/investment-guide/setting-up-a-gmbh-630322) |
| Beneficial owners in the Transparenzregister | without delay | | [Geldwäschegesetz s. 20](https://www.gesetze-im-internet.de/gwg_2017/__20.html) |
| Tax registration questionnaire and VAT number | ask the Steuerberater in what form and when | | |

### fr

| What | Deadline | Runs from | Source |
|---|---|---|---|
| Beneficial owners | declared with the registration filing, for a small fee | | [Service Public, F36703](https://entreprendre.service-public.gouv.fr/vosdroits/F36703) |
| Change of beneficial owners | 30 days | the change | the same page |
| VAT scheme choice | in the registration filing: ask the accountant before filing | | |

### nl

The notary registers the company, its directors and its beneficial owners with KVK. The Tax Administration then writes on its own initiative and sends VAT numbers if the company is liable. No dated deadline to compute at the start. Every later change of registered data, beneficial owners included, is reported within one week ([Handelsregisterwet 2007](https://wetten.overheid.nl/BWBR0021777/) art. 20(2)). Ask the accountant about the customary salary for a director with 5% or more (see `legal-forms-by-country.md`) before the first payroll month.

### ee

Beneficial owners are given when the company is formed in the e-Business Register; a change is reported within 30 days after the company learns of it (Money Laundering and Terrorist Financing Prevention Act § 77(5), [Riigi Teataja](https://www.riigiteataja.ee/en/)). Paid board members and employees go into the employment register. No dated deadline to compute. If the company is run from another country, settle where it pays tax before the first invoice (`foreign-company-and-tax-residence.md`).

### uk

| What | Deadline | Source |
|---|---|---|
| Corporation Tax | usually set up at registration; add the service to the business tax account once the UTR arrives | GOV.UK |
| People with significant control | given at registration; identity of directors and of these people verified: read who, when and what is refused without it | [GOV.UK](https://www.gov.uk/guidance/verifying-your-identity-for-companies-house) |
| VAT | register when taxable turnover of the last 12 months passes the threshold shown on the page, or is expected to in the next 30 days; a business based outside the UK that supplies the UK registers whatever its turnover | [GOV.UK](https://www.gov.uk/register-for-vat) |
| Confirmation statement | at least once a year, with a fee; the due date is shown in the Companies House account | GOV.UK |
| PAYE | before the director is paid a salary: ask the accountant | |

### other

On the websites of the company register and the tax office find the page "duties of a new company". Ask three things: the deadline for reporting beneficial owners, the VAT threshold and how early registration is allowed, and how a director is registered for social insurance.

### us (a Delaware parent)

Annual report and franchise tax are due by 1 March each year for the previous calendar year, filed online. A late filing costs a fixed penalty plus monthly interest (Delaware Division of Corporations, "Annual Report and Tax Instructions"). See `us-parent-and-flip.md`.

## A contract with yourself

The founder wrote code or designed the brand before the company existed and now transfers the rights to it. The same person stands on both sides.

- **Poland.** In a contract between the company and a board member, the company is represented by a supervisory board or by a proxy appointed by a shareholders' resolution (KSH art. 210 s. 1; in a PSA art. 300⁶⁷ for a management board and art. 300⁷⁹ for a board of directors). Appoint the proxy at a meeting and by secret ballot (art. 247 s. 2, matters concerning a person), not by a written vote. Where the sole shareholder is also the sole board member, the legal act needs a notarial deed (art. 210 s. 2; an exception exists for acts made with a template in the state system, s. 3).
- **Elsewhere.** The table "The same person on both sides" in `incorporation-documents.md` gives the rule for each country. Templates: `assets/shareholders-resolution.html` (consent and who signs) and `assets/founder-loan.html`. Ask the notary or lawyer at formation: "who signs for the company when I am the other party, and in what form?"

Keep the signed transfer with the resolution that authorised it. An investor asks for it on the first day of due diligence. The made-up example from the cookbook: two founders in Prague, one wrote the prototype; they ask a lawyer who may sign before the transfer, file the document with the resolution, and two years later hand it to an investor in five minutes.

## The first talk with an accountant

Have it before registration if possible: some tax choices work only from the start of a tax year or must be made in the first weeks.

- Do we need VAT from the start? We sell [what] to [whom] in [countries].
- Which ways of being taxed can we choose from, and by when?
- Must we issue invoices in a state system or a set format?
- How can the company pay me: salary, contract, dividend? What is left after tax and contributions?
- By which day of the month do we send documents, and in what form?
- What does a month with no invoices cost, and a month with twenty?
- Who is responsible if a deadline is missed through the office's fault, and are you insured for it?

Choosing the accountant: ask for experience with companies that sell software or services across borders, a named person who answers, the response time in writing, and whether the office files on the company's behalf or only prepares.

## Traps

- **Payment demands that look official.** After the entry, private "business directories" send invoices. Check the sender on the real register's website before paying anything.
- **Spending on a private card.** Agree how the company repays it and keep every receipt. After three months nobody knows who owes whom.
- **An official inbox nobody reads.** In many countries letters from the authorities arrive electronically and take effect even if unopened. Route notifications to an address two people read.
- **A virtual office.** Check that post is really collected there and that the bank accepts the address.
- **Contracts signed before the entry.** Ask whether the company took them over automatically. Until it does, the signer may be personally liable (the Dutch KVK says so explicitly for a BV in formation).
- **No second person on the bank account.** If the only person with access is ill, the company cannot pay.

## Hygiene that pays off later

Kirsty Nathoo, Y Combinator's chief financial officer, teaches a session called "Startup Mechanics" on the paperwork of a new company; the YC post that carries it points founders to formation, payroll and standard-document services, so that the record is complete from day one. The European translation: there is no single service that does it all, so the founder builds the folder by hand.

One folder, from day one: register extract, articles and every amendment, shareholder resolutions, the cap table with a document behind every line, IP transfers from each person who wrote or designed anything, founder loans, the bank mandate, and the accountant's contract. A company in good order is also the one that is cheap to convert, sell or flip.
