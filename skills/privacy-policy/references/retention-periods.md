# Retention periods and the reason behind each

Laws change: open the provision before you print a period (links in each row and at the end), and record page and day. The numbers below tell you what to look for. Not reviewed by a lawyer or a tax adviser.

GDPR Art. 13(2)(a) asks for the storage period or the criteria that determine it. The Article 29 Working Party's transparency guidelines, endorsed by the EDPB, say that "as long as necessary" is not enough: a person must be able to work out the period for their own data, and different data or purposes get different periods (WP260 rev.01, annex).

## How to set a period

For each row of the inventory ask, in this order:

1. **Does a law fix it?** Invoices, accounting records, payroll. Use the legal period and name the kind of law.
2. **Does the purpose end at a clear event?** Account deleted, consent withdrawn, waitlist closed, enquiry answered. Period = until the event, plus a short and stated time to carry out the deletion.
3. **Could a claim arise from it?** Then some of the data may be kept until claims expire, under legitimate interest (Art. 6(1)(f)). Keep only what would be needed as evidence: the contract, the accepted terms version, the invoice, the correspondence. Not the whole account.
4. **Otherwise** choose the shortest period that lets the purpose work, and write the reason next to it.

Then describe the mechanics honestly:

- **Event plus delay.** "We delete the account without undue delay, at the latest within 7 days of your request" is a real statement. "Immediately" is almost never true.
- **Backups.** Deleted data stays in backups until they rotate. State the longest backup cycle in days. Find it in the database or hosting settings: do not guess.
- **Per role.** In a product with business customers, say separately what happens when the account owner deletes the company account, when an invited user deletes their own login, and when an end user deletes theirs. Data that belongs to the customer as controller stays with the customer: say whom to ask.
- **What survives deletion and why.** Invoices, the record of accepted terms, consent proof, a suppression entry for people who unsubscribed. Each with its period and basis.
- **Unpaid and trial accounts.** If a trial that is not converted gets deleted after a number of days, say the number and that a warning email comes first.

The CNIL describes the same thinking as three phases: data in active use, data moved to restricted "intermediate archiving" because a legal duty or a possible dispute still needs it, and rare permanent archiving. Access in the second phase is limited to the few people who need it. That is a good way to explain to a founder why "kept for six years" does not mean "visible in the admin panel for six years".

## Typical periods for situations with no legal period

These are starting points seen in careful policies, not law. Use the founder's real practice. If the practice does not exist yet, propose one and mark it `[GAP: confirm that the system does this]`.

| Situation | A defensible starting point | Reason to write next to it |
|---|---|---|
| Contact form and enquiries | duration of the conversation, then up to 12 months from the last contact | follow-up questions and proof of what was answered |
| Unconfirmed signup (double opt-in not completed) | a few days, for example 7 | the person never confirmed |
| Waitlist | until launch or a stated latest date, or until the person leaves | the purpose ends with the launch |
| Newsletter | until unsubscribed | consent lasts until withdrawn |
| Proof of consent | a stated number of years after withdrawal, tied to the limitation period for claims in the country | to show that messages were sent lawfully |
| Account data | until the account is deleted | needed to provide the service |
| Server and security logs | weeks to a few months; longer only for an open incident | detecting and investigating abuse |
| Web analytics | the retention setting of the tool: read it in the tool | measuring use of the site |
| Support tickets | life of the account, or a stated period after the ticket closes | history of the problem |
| Job applications | end of the recruitment, or longer only with the candidate's consent. The CNIL's example is at most 2 years for an unsuccessful candidate | defending against discrimination claims; future openings with consent |
| AI prompts and outputs | as short as the feature allows; state the provider's own retention separately | providing the feature; abuse monitoring by the provider |

## Legal periods by country

Limitation periods justify keeping evidence after a contract ends. Record-keeping duties justify keeping invoices. They are different clocks: name both.

### pl

- **Limitation of claims:** 6 years in general; 3 years for periodic payments and for claims connected with running a business. The period ends on the last day of the calendar year unless it is shorter than two years ([Kodeks cywilny](https://api.sejm.gov.pl/eli/acts/DU/2026/795/text.pdf) art. 118).
- **Tax books, records and invoices:** until the tax liability is time-barred ([Ordynacja podatkowa](https://api.sejm.gov.pl/eli/acts/DU/2026/622/text.pdf) art. 86 § 1; [ustawa o VAT](https://api.sejm.gov.pl/eli/acts/DU/2026/1263/text.pdf) art. 112 and 112a). The liability is time-barred 5 years after the end of the calendar year in which the tax payment deadline passed (Ordynacja podatkowa art. 70 § 1). Events such as enforcement can extend it.
- **Accounting books:** at least 5 years ([ustawa o rachunkowości](https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf) art. 74 ust. 2 pkt 1), counted under art. 74 ust. 3 from the start of the year after the financial year concerned: ask the accountant for the exact end date.
- Plain wording that is accurate: "invoices: 5 years from the end of the calendar year in which the tax payment deadline passed".

### de

- **Limitation of claims:** 3 years ([§ 195 BGB](https://www.gesetze-im-internet.de/bgb/__195.html)), starting at the end of the year in which the claim arose and the creditor knew of it or should have ([§ 199(1) BGB](https://www.gesetze-im-internet.de/bgb/__199.html)).
- **Records:** 10 years for books, records and annual accounts; 8 years for accounting vouchers (Buchungsbelege), which includes invoices; 6 years for other documents such as business letters. The period starts at the end of the calendar year ([§ 147](https://www.gesetze-im-internet.de/ao_1977/__147.html)(3) and (4) AO; [§ 257](https://www.gesetze-im-internet.de/hgb/__257.html)(4) and (5) HGB). Many templates give 10 years for invoices: compare with the paragraph.

### fr

- **Limitation of claims:** 5 years in general (Code civil art. 2224) and 2 years for a professional's claim against a consumer (Code de la consommation art. L218-2). Open both articles on [Légifrance](https://www.legifrance.gouv.fr/) in a browser before you print either number.
- **Records:** accounting books and supporting documents, invoices included: 10 years from the close of the financial year (Code de commerce art. L123-22). Tax documents: 6 years (Livre des procédures fiscales art. L102 B). Contracts concluded electronically with a consumer above an amount set by decree: 10 years (Code de la consommation art. L213-1). Overview: [Service-Public Entreprendre](https://entreprendre.service-public.gouv.fr/vosdroits/F10029).
- The CNIL publishes reference tables of recommended periods per sector. Following them creates a presumption of compliance, and departing is allowed if documented.

### nl

- **Limitation of claims:** in general 5 years from the day after the claim became due ([Burgerlijk Wetboek, Book 3](https://wetten.overheid.nl/jci1.3:c:BWBR0005291&boek=3), arts 306 to 325, summary on the [e-Justice portal](https://e-justice.europa.eu/topics/court-procedures/civil-cases/time-limits-procedures/nl_en)). Find the article for the founder's kind of claim.
- **Records:** 7 years for business administration; 10 years for records on immovable property and for the VAT One-Stop-Shop schemes ([Belastingdienst](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/administratie_bijhouden/administratie_bewaren/administratie_bewaren)).
- The regulator [ACM](https://www.acm.nl/nl/onderwerpen/telecommunicatie/internet/spam) says a sender must be able to prove consent for marketing messages for up to 5 years after sending. That is a reason for the consent-proof period.

### ee

- **Limitation of claims:** 3 years for a claim arising from a transaction, 10 years where the duty was breached intentionally (General Part of the Civil Code Act § 146(1) and (4)); it runs from when the claim falls due (§ 147). Read the Estonian text at [Riigi Teataja](https://www.riigiteataja.ee/akt/TsÜS) in a browser: the English translation can lag behind.
- **Records:** accounting source documents: 7 years from the end of the financial year in which the transaction was recorded ([Accounting Act](https://www.riigiteataja.ee/akt/RPS) § 12(1)).

### uk

- **Limitation of claims:** 6 years from the date the cause of action accrued for simple contracts in England and Wales ([Limitation Act 1980 s.5](https://www.legislation.gov.uk/ukpga/1980/58/section/5)); 5 years in Scotland ([Prescription and Limitation (Scotland) Act 1973 s.6](https://www.legislation.gov.uk/ukpga/1973/52/section/6)). Northern Ireland has its own act: look for the Limitation (Northern Ireland) Order on legislation.gov.uk.
- **Records:** a limited company keeps its records for 6 years from the end of the financial year they relate to, longer in some listed cases ([GOV.UK](https://www.gov.uk/running-a-limited-company/company-and-accounting-records)).

### other

Look up three things and write the source next to each: the general limitation period for contract claims (the EU e-Justice portal has a page per country on time limits), the period for keeping accounting records and invoices (the tax authority's site), and any guidance on retention from the data protection authority. If you cannot confirm a period, write the criterion in the policy ("until claims expire under the law of ...") and put the number on the lawyer's list.

## Wording patterns

Good: "Account data: until you delete the account. We then delete it without undue delay, within 7 days at the latest. Copies in backups disappear as backups are overwritten, within 35 days at most."

Good: "Proof of your consent (email address, date, IP address, version of the consent text): 3 years after you unsubscribe, so that we can show that we wrote to you with your consent."

Bad: "We keep your data as long as necessary for the purposes for which it was collected."

Bad: "We delete your data immediately on request", when invoices, backups and logs stay.

Bad: one period for everything ("all data is stored for 5 years").

## Consistency

Every period in the policy must match the terms, the data processing agreement, the cookie list and what the system does. The classic mismatch: terms promise deletion 30 days after the contract ends, the policy says 90, and the backups keep everything for a year. Fix the system or fix the text, and record the decision in `startup/decisions.md`.

## Sources

- WP260 rev.01, transparency guidelines: https://www.edpb.europa.eu/system/files/documents/2023-09/wp260rev01_en.pdf
- CNIL on retention periods: https://www.cnil.fr/fr/passer-laction/les-durees-de-conservation-des-donnees
- Poland: linked in the section above; look on https://isap.sejm.gov.pl for a newer consolidated text of each act
- Germany: https://www.gesetze-im-internet.de/bgb/__195.html , https://www.gesetze-im-internet.de/bgb/__199.html , https://www.gesetze-im-internet.de/ao_1977/__147.html , https://www.gesetze-im-internet.de/hgb/__257.html
- France: https://entreprendre.service-public.gouv.fr/vosdroits/F10029
- Netherlands: https://e-justice.europa.eu/topics/court-procedures/civil-cases/time-limits-procedures/nl_en and the Belastingdienst page on keeping records; ACM on spam: https://www.acm.nl/nl/onderwerpen/telecommunicatie/internet/spam
- Estonia: Riigi Teataja English texts of the General Part of the Civil Code Act and the Accounting Act (links in `references/sources.md`)
- United Kingdom: https://www.legislation.gov.uk/ukpga/1980/58/section/5 , https://www.legislation.gov.uk/ukpga/1973/52/section/6 , https://www.gov.uk/running-a-limited-company/company-and-accounting-records
