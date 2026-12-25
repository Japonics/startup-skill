# What questionnaires ask, and what counts as evidence

The same twelve topics return under different names. For each: what they want to know, the evidence a company of 1 to 10 people can show, and what is not evidence.

## Contents

1. The topics
2. What makes evidence good
3. Penetration tests
4. Business continuity: RTO and RPO in plain words
5. Common frameworks behind the questions

## 1. The topics

| Topic | What they really ask | Evidence you can have | Not evidence |
|---|---|---|---|
| Governance | Does somebody own this? | Approved two-page policy with name and date; dated list of risks | A policy downloaded yesterday with another company's name in it |
| Certificates | Has an outsider checked? | Own certificate with scope and dates; the provider's certificate, labelled as such | The provider's logo on your page |
| People | Can a new or angry person cause harm? | Confidentiality clause in the template contract; training date; joiner and leaver checklist | "Everybody knows" |
| Access | Who can see our data? | Enforcement setting of the second factor per system; list of people with production access; last review | "MFA available" |
| Encryption | Is a stolen copy readable? | TLS test of the domain; provider page or setting for storage and backups | "SSL secured" badge |
| Data location and deletion | Where is it, and will it go away? | Hosting region; sub-processor list; retention settings; an export tried once | Memory |
| Separation of customers | Can another customer see us? | Description of the access rule; result of a test with two accounts | "Each customer has a login" |
| Development | Will your code let someone in? | Review rule in the repository; automated checks; dependency alerts; secret scan | A list of frameworks |
| Vulnerabilities | How fast do you fix? | Patch periods and the last closed alert; security contact | "We always update" |
| Logging | Would you notice? | Log settings with retention; a sample alert | "We use cloud monitoring" |
| Backup and continuity | Do you come back? | Restore log with date, duration, result; one-page plan | A picture of the backup setting without a restore |
| Incidents | Will you tell us? | Incident page; exercise note; notice period in the data processing agreement; incident log | "Never had one" |
| Suppliers | Who stands behind you? | Register with role, data, country, contract, last review | A list of logos |
| AI | What happens to our text? | Provider, function, contract clause, screenshot of the setting | "We respect privacy" |
| Privacy | GDPR in practice | Data processing agreement, records of processing, procedure for requests | "GDPR certified" |
| Insurance | Who pays? | Insurer's confirmation | An offer |

Where the work comes from: technical state from `launch-readiness`, suppliers from `data-map-and-vendors`, contracts from `data-processing-agreement`, the bad day from `incident-and-breach-response`.

## 2. What makes evidence good

- **Dated** and recent. A screenshot shows the date and the name of the system.
- **From the system**, not from a description of it.
- **Covers the claim.** "All" needs a list of all.
- **Clean.** No passwords, keys, customer data, names of staff where they are not needed, or open weaknesses.
- **Findable.** Listed in `assets/evidence-register.csv` with owner, date and next check. The files stay in a folder with limited access.

Rule of thumb: renew quarterly for access, twice a year for technical settings, yearly for documents, and after every larger change. The script holds back answers older than 180 days by default. This is a habit, not a legal period.

## 3. Penetration tests

A penetration test is an attempt by experts to break in, within a scope and a time agreed with you. The UK's NCSC describes it as a check on your own process of finding and fixing weaknesses, not as the main way to find them, and compares it to a financial audit.

- **When.** After access rules and dependencies are in order, before the first customer with sensitive data, and after large changes. Testing a product nobody has checked wastes money on findings `launch-readiness` gives you for nothing.
- **What to buy.** A scope in writing: the application with at least two accounts of different customers, the API, the sign-in, the admin panel. A person who tests by hand, a report with severity, a retest of the fixed points, and a letter with a summary that you may show customers.
- **Permission.** Check the rules of the hosting provider first. Test a copy without real data where possible. Written permission with dates and addresses.
- **An automatic scan is not a penetration test.** Do not call it one. Say "automated vulnerability scan".
- **What to share.** The letter, or a summary: tester, dates, scope, number of findings by severity, state of the fixes. Under a confidentiality agreement.
- **The customer wants to test.** Agree on date, scope, a separate instance, no access to other customers, no load tests, results to you first.

Ask what the customer needs before you order. Some accept a self-assessment for small contracts.

## 4. Business continuity: RTO and RPO in plain words

- **RTO**, recovery time objective: how long you may be down. **RPO**, recovery point objective: how much of the latest data you may lose.
- With a backup each night, up to a day of data can be lost. Do not write "RPO 1 hour".
- The honest RTO is the time of your last full restore, doubled (rule of thumb), at the hours when somebody is awake.
- An objective is not a guarantee. If the contract needs one, it belongs in the service level with a ceiling on credits.
- Answer the question behind it: what if the provider fails, what if the founder is ill, what if the company closes? Two administrators, an export the customer can run alone, notice before the end.

`launch-readiness` has the restore drill and the exit plan.

## 5. Common frameworks behind the questions

If you recognise the source, you can map answers once.

| Source | Where you meet it |
|---|---|
| ISO/IEC 27001 and 27002 | Large European companies. The words "Annex A", "statement of applicability", "ISMS" |
| SOC 2 trust services criteria | US customers and their subsidiaries. "Type 2", "trust services" |
| CAIQ, with the Cloud Controls Matrix, by the Cloud Security Alliance | Cloud products. Published for reuse, and a self-assessment can be listed in the STAR registry |
| NIS2 Art. 21 and Implementing Regulation (EU) 2024/2690 | Companies in energy, health, transport, digital services and others. See `why-customers-ask.md` |
| DORA | Banks, insurers, payment and investment firms |
| BSI C5, IT-Grundschutz | German public sector and cloud buyers |
| VDA ISA | Car industry, leads to TISAX |
| CyberFundamentals (Belgium), Cyber Essentials (UK), E-ITS (Estonia) | National buyers |

Do not copy the text of a standard into your documents. Most are protected and sold. Describe what you do.
