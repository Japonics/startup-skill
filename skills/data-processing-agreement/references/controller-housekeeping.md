# The working documents: records, vendors, breaches, requests

Open the text behind each rule before you rely on it (links here and in `official-sources.md`), check that it applies today, and write the page and the day into the result. Not reviewed by a lawyer. A DPA is a set of promises. These four documents are how a small company keeps them.

## Contents

1. Records of processing (Art. 30)
2. Vendor and sub-processor register
3. Breach response (Art. 33, 34)
4. Data subject requests (Art. 12 to 22)
5. Authorities by country
6. Mistakes seen most often

## 1. Records of processing (Art. 30)

**Who must keep them.** Art. 30(5) exempts organisations below a headcount: read the number and the conditions there. The exemption does not hold for processing that is not occasional, that is likely to pose a risk to people, or that includes special categories of data or criminal records. [CNIL's guidance](https://www.cnil.fr/fr/RGPD-le-registre-des-activites-de-traitement) calls the exemption narrow and gives payroll and customer management as examples of non-occasional processing. A startup with customer accounts keeps records.

**Two records, if the company has both roles.** CNIL recommends keeping them separate.

| As controller, Art. 30(1): one entry per purpose | As processor, Art. 30(2): one entry per category of processing per customer or group of customers |
|---|---|
| Name and contact of the controller, any joint controller, representative and data protection officer | Name and contact of the processor, of each controller it acts for, and of any representative or officer |
| Purposes | Categories of processing carried out for each controller |
| Categories of data subjects and of personal data | (not required here, but useful: point to Annex II) |
| Categories of recipients, including processors | Sub-processors (CNIL lists them in the processor's record) |
| Transfers outside the EEA and the safeguard | Transfers outside the EEA and the safeguard |
| Retention periods per category, where possible | (not required) |
| General description of security measures, where possible | General description of security measures, where possible |

**How to build it** (CNIL's advice, in our words):

- List processing by purpose, not by software. One tool can serve three purposes, and one purpose can use three tools.
- Start from the data map of `privacy-policy` if it exists: each row of the map is an entry.
- Add what the map usually misses: recruitment, payroll and staff files, access logs, support tickets, call recordings, newsletter, product analytics.
- For a processor with standard terms, "all customers on the standard terms" can be one entry, with the customer list kept in the billing system. Customers on their own paper or with unusual data get their own entry.
- Useful extra columns that the law does not require: legal basis (it feeds the privacy policy), where the data is stored, the DPA and its date, the last review.
- Written form, electronic is fine. A spreadsheet is enough. The authority can ask for it at any time (Art. 30(4)).
- Update it when a field, a recipient or a retention period changes. Name one person who does.

Templates: `assets/ropa-controller.csv`, `assets/ropa-processor.csv`. CNIL offers a simplified spreadsheet model, and several other authorities publish their own: search the national authority's site for "record of processing activities".

## 2. Vendor and sub-processor register

One row per supplier that touches personal data. It answers four questions quickly: who has which data, under which contract, where, and what did we promise our own customers about them.

Columns (in `assets/vendor-register.csv`): vendor's legal entity and country; service; our role for the data it receives (controller, or processor passing on customers' data); data categories; processing location and where access comes from; DPA (link, version, date accepted); transfer basis and evidence; breach notice the vendor promises; deletion at end; listed as sub-processor to customers (yes, no, date notified); owner; next review.

Rules that keep it honest:

- A supplier is added before it receives data, not after. For sub-processors the customer notice period runs first.
- The public sub-processor list is generated from this register, so the two cannot drift.
- Each vendor's promise is at least as good as the company's promise to its own customers (see `review-checklist.md`, row 13 of the vendor table).
- EDPB Opinion 22/2024 expects the controller to have the identity of all processors and sub-processors available at all times. When a customer asks "who are your sub-processors' sub-processors", the answer is a link to each vendor's own list, kept in this register.
- Offboarding a vendor has a row too: date access was removed, date deletion was confirmed.

## 3. Breach response (Art. 33, 34)

**What a breach is.** A security incident leading to accidental or unlawful destruction, loss, alteration, unauthorised disclosure of, or access to, personal data (Art. 4(12)). Three kinds: confidentiality (someone saw it), integrity (it was changed), availability (it is gone or unreachable). The EDPB's guide gives ordinary examples: an email to the wrong recipient, a lost device, deleted data with no backup, ransomware.

**The clocks.**

| Who | Duty | Time | Source |
|---|---|---|---|
| Controller | Notify the data protection authority, unless the breach is unlikely to result in a risk to people | Without undue delay and, where feasible, within 72 hours of becoming aware. Later needs reasons | Art. 33(1) |
| Controller | Tell the people affected, in plain language | Without undue delay, when the risk to them is likely to be high | Art. 34 |
| Processor | Notify the controller | Without undue delay after becoming aware, and within the hours the DPA promises | Art. 33(2) |
| Controller | Document every breach, reported or not: facts, effects, action taken | Always | Art. 33(5) |

"Aware" means reasonably certain that an incident has compromised personal data (EDPB guide). Record when and how that point was reached: the 72 hours are counted from it. If not everything is known in time, notify in phases (Art. 33(4)).

**Content of the notification** (Art. 33(3)): the nature of the breach, with categories and approximate numbers of people and records where possible; the contact point; the likely consequences; the measures taken or proposed. Most authorities have an online form: find it today, not during an incident.

**When individuals need not be told** (Art. 34(3)): the data was encrypted and the keys were not compromised; later measures mean the high risk is no longer likely; or individual notice would take disproportionate effort, in which case a public communication replaces it.

**As a processor.** Do not assess the customer's risk for it and do not notify the authority in its place unless the DPA says so. Tell the customer what happened, what data and which of its people are affected as far as known, what was done, and whom to contact. Then keep sending updates.

**The sheet** (`assets/breach-response-sheet.md`) fixes in advance: who decides whether to notify (one named person and a deputy); who may speak to customers; the authority's form; the customer notice template; the log.

**Cross-border.** Where processing is cross-border, notify the lead authority; if unsure which, the EDPB guide says to notify the local authority where the breach occurred.

## 4. Data subject requests (Art. 12 to 22)

| Right | Article | Note for a startup |
|---|---|---|
| Information | 13, 14 | The privacy policy |
| Access | 15 | A copy of the data and the Art. 15(1) information |
| Rectification | 16 | |
| Erasure | 17 | Not absolute: data needed for legal obligations (invoices) or claims stays |
| Restriction | 18 | |
| Portability | 20 | Only for data the person provided, processed by automated means on consent or contract |
| Objection | 21 | Absolute for direct marketing |
| Not to be subject to solely automated decisions with legal or similar effect | 22 | Lawyer if the product does this |

**Time.** One month from receipt; extendable by two further months for complex or numerous requests, with the person told within the first month and given reasons (Art. 12(3)). Free of charge, unless manifestly unfounded or excessive (Art. 12(5)).

**Identity.** Ask for more information only where there are reasonable doubts (Art. 12(6)). Sending the answer to the email address already on the account is usually the proportionate check. Do not collect identity documents by default.

**As a processor.** A request about data a customer controls is the customer's to answer. Forward it promptly ("without delay" is what most terms say; write a number of working days in the procedure), tell the person that it has been passed to the company they dealt with, and help the customer with export or deletion tools. Do not answer on the merits.

**Procedure** (`assets/dsr-procedure.md`): one mailbox; a log with date received, deadline, role (ours or a customer's), action, date closed; a search list of every system that may hold the person's data, taken from the records of processing and the vendor register.

## 5. Authorities by country

| Code | Authority | Notes |
|---|---|---|
| pl | President of the Personal Data Protection Office (UODO) | Online breach form on its site |
| de | The authority of the federal state where the company is established | Find it before an incident: there are eighteen including the federal ones |
| fr | CNIL | Publishes record templates and sample clauses |
| nl | Autoriteit Persoonsgegevens (AP) | |
| ee | Andmekaitse Inspektsioon (AKI) | |
| uk | Information Commission (still called ICO, ico.org.uk) | UK GDPR has the same 72-hour rule. Most controllers pay the ICO a yearly data protection fee: check the amount on its site |
| other | The EDPB's list of members links every national authority | Norway, Iceland and Liechtenstein apply the GDPR |

## 6. Mistakes seen most often

- Records that list tools ("Stripe, HubSpot") and no purposes.
- A sub-processor switched on in production before customers were told.
- The 72 hours counted from when the fix was finished, not from awareness.
- No log of small breaches because "nothing happened". Art. 33(5) wants them all.
- A processor answering a data subject on the customer's behalf, wrongly.
- Deleting a requester's data from the database and forgetting the support desk, the mailing tool and the analytics export.
- A departing employee's access left open. Good B2B terms name removing access as the customer's own duty.
