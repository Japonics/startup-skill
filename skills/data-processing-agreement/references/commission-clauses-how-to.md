# How to adopt the Commission's controller-processor clauses

Open the text behind each rule before you rely on it (links here and in `official-sources.md`), check that it applies today, and write the page and the day into the result. Not reviewed by a lawyer.

The European Commission adopted standard contractual clauses for contracts between controllers and processors in [Implementing Decision (EU) 2021/915](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32021D0915). Art. 1 of the Decision states that the clauses fulfil the requirements of GDPR Art. 28(3) and (4). They are free, published in the Official Journal in every EU language, and neither side has to argue about their wording.

Do not confuse them with the clauses for international transfers (Decision 2021/914). Those move data out of the EEA. These govern processing. A contract can need both.

## Contents

1. Why start from them, and when not to
2. Structure of the clauses
3. The choices the parties make
4. The four annexes, with guidance per field
5. What sits outside the clauses: the cover terms
6. How to conclude it
7. The United Kingdom and other non-EU cases
8. Keeping it current

## 1. Why start from them, and when not to

Use them when the startup is a processor selling to many customers on standard terms, or a controller whose vendor has no DPA of its own.

Reasons:

- They are deemed to meet Art. 28 by a Commission decision. A home-made DPA has to be read line by line.
- They are balanced. They were not written by either side's lawyer.
- They exist in all EU languages with equal standing, which matters when customers are in several countries.

Reasons not to, and what to do then:

- **The customer insists on its own DPA.** Then review it (mode B). Large customers usually do.
- **The clauses cannot be changed** (Clause 2), and some founders want different wording inside them. Put the difference in the cover terms if it does not contradict the clauses. If it does contradict, the choice is the clauses as they are or a separate agreement. `assets/dpa.html` is a complete draft of one, for a lawyer to check. It is our own wording and does not carry the Commission's finding that Art. 28 is met.
- **One short document is worth more than the official text**, for example with a small customer or a small supplier, or when AI use, fees for help and liability must be agreed in the same place. Use `assets/dpa.html`, and never mix its wording into the Commission's clauses.
- **The company is outside the EU with no EU customers.** Use the local equivalent.

## 2. Structure of the clauses

| Clause | Title | What it does |
|---|---|---|
| 1 | Purpose and scope | Ensures compliance with Art. 28(3) and (4) GDPR. A second option refers to Art. 29 of Regulation 2018/1725, which is for EU institutions: a company picks the GDPR option |
| 2 | Invariability | The parties undertake not to modify the clauses, except for adding information to the annexes or updating it. They may include the clauses in a broader contract and add other clauses or safeguards, provided these do not directly or indirectly contradict the clauses or reduce people's rights |
| 3 | Interpretation | Terms have their GDPR meaning |
| 4 | Hierarchy | The clauses prevail over conflicting provisions of related agreements |
| 5 | Docking clause (optional) | A further party may accede with all parties' agreement by completing the annexes and signing Annex I |
| 6 | Description of processing | Refers to Annex II |
| 7 | Obligations of the parties | 7.1 instructions; 7.2 purpose limitation; 7.3 duration; 7.4 security; 7.5 sensitive data; 7.6 documentation and compliance, including audits; 7.7 sub-processors; 7.8 international transfers |
| 8 | Assistance to the controller | Data subject requests, impact assessments, prior consultation, accuracy, security |
| 9 | Notification of personal data breach | 9.1 a breach of data processed by the controller: the processor assists. 9.2 a breach of data processed by the processor: the processor notifies the controller |
| 10 | Non-compliance and termination | Suspension, termination, and deletion or return at the end |

Annexes: I list of parties; II description of the processing; III technical and organisational measures; IV list of sub-processors.

## 3. The choices the parties make

| Choice | Options | Usual for a startup processor | Why |
|---|---|---|---|
| Clause 1 | GDPR or Regulation 2018/1725 | GDPR | The other is for EU institutions |
| Clause 5 | Keep or delete the docking clause | Delete unless group companies or resellers will join | Fewer moving parts |
| Clause 7.7 | Option 1: prior specific written authorisation, with a period of advance request. Option 2: general written authorisation from an agreed list, with a period of advance notice and a right to object | Option 2 | With 200 customers, waiting for 200 approvals to change an email provider is not workable. Option 2 gives customers notice and a right to object |
| Clause 7.7 period | A number of days | 14 to 30 days | Long enough for a customer to react, short enough to change a failing supplier. |
| Clause 9 | No option in the clause, but the cover terms can add a number of hours | 48 hours, or 24 where customers are regulated | The customer has 72 hours of its own (Art. 33(1)) |
| Clause 10 (d) | Delete or return at the controller's choice | State the period in the cover terms | The clause gives no number |
| Governing law and courts | Not in the clauses | The main contract's law, which must be that of an EU member state for the DPA to make sense | Keep it the same as the terms |

Under Option 2, Annex IV is formally required only for Option 1, but a list is needed either way: the general authorisation refers to an "agreed list". Keep the list as a page or annex that can be updated under the notice procedure.

## 4. The four annexes, with guidance per field

The annexes are where the startup's DPA is good or bad. The template is `assets/dpa-annexes-template.md`.

**Annex I: parties.** For a click-accepted DPA: the processor's full details (legal name, form, address, register number, contact for data matters, data protection officer if one is appointed), and for the controller "the customer identified in the account or order", with the acceptance date as the date of accession. For a signed DPA: both parties in full.

**Annex II: description of the processing.** This is what Art. 28(3) calls subject matter, duration, nature, purpose, types of data and categories of data subjects. Write it at the precision a stranger needs: the data listed per group of people instead of one sentence for all:

- *Categories of data subjects*, each as its own entry: the customer's clients; the customer's staff and contractors; visitors who fill in the customer's forms; other people the customer enters.
- *Categories of personal data per group*: name the fields the product actually has. "Name, phone, email, date of birth, notes, appointment history, payments and refunds, marketing consents and their history" tells a reader what is held. "Contact and usage data" does not.
- *Sensitive data*: state whether the product is meant to hold any (health, biometric, religion, union membership, criminal records, children's data) and, if customers may enter it in free-text fields, say so and say in which fields. List the extra safeguards: restricted fields, no use in AI features, access logging.
- *Nature of the processing*: the operations, as verbs: storing, organising, displaying, searching, sending messages, generating documents, synchronising with integrations the customer switches on, backing up, deleting.
- *Purpose*: providing the service to the customer. Nothing else. If there is something else, it is a controller purpose and does not belong here.
- *Duration*: the term of the contract, then until deletion or return under Clause 10.

**Annex III: technical and organisational measures.** The annex itself warns that measures must be described concretely and not in a generic manner. Write only what exists. A useful order:

| Area | Examples of a concrete line |
|---|---|
| Encryption | TLS 1.2 or higher in transit; AES-256 at rest for the database and backups, keys managed by the cloud provider |
| Separation | Each customer's data separated by tenant identifier enforced at the database layer / separate schema / separate database |
| Access control | Role-based access; production access limited to named engineers; two-factor authentication on cloud console, code repository and admin panel |
| Logging | Administrative access to customer data logged and kept 12 months |
| Backups | Daily, kept 35 days, stored in [region], restore tested [when] |
| Updates and vulnerabilities | Dependencies checked [how often]; critical patches within [days] |
| People | Confidentiality undertakings; onboarding and offboarding checklist; access removed on the last day |
| Incidents | Written response procedure; named person on call |
| Suppliers | DPA with every sub-processor; register kept |
| Assistance to the controller | Export, correction and deletion functions in the product; requests from data subjects forwarded within [days] |
| Certifications | Only those held, with scope and date. "Our hosting provider is ISO 27001 certified" is the provider's certificate, not the startup's: say it that way |

Leave an area out if nothing is in place, and tell the founder the gap is now visible to customers. That is a reason to close the gap, not to write the line anyway.

**Annex IV: sub-processors.** Per entry: legal name and country; contact; description of the processing, including which data and for what; location of processing; transfer basis if outside the EEA. See `roles-and-art-28.md`, section 4.

## 5. What sits outside the clauses: the cover terms

Because the clauses cannot be edited, the company-specific rules go into the main contract or a short cover section, which must not contradict the clauses (Clause 2, Clause 4).

| Topic | What to state | Limit set by the clauses or the GDPR |
|---|---|---|
| Conclusion | The DPA is concluded when the customer accepts the terms; the customer is the controller named in the account | Art. 28(9): written, including electronic form |
| Instructions | The contract, the account configuration and actions in the product are the documented instructions; further instructions by email to [address] | Clause 7.1 |
| Sub-processor changes | Notice of [14 to 30] days by email to the account owner; objection on reasonable data protection grounds; if not resolved, the customer may terminate before the change and is refunded prepaid fees for the unused period | Clause 7.7 Option 2 requires notice and a real chance to object |
| Breach notice | Without undue delay and no later than [48] hours after becoming aware, to [contact]; content as in Art. 33(3) as far as known, completed later | Clause 9.2; Art. 33(2) |
| Audits | First by written answers and existing reports; an audit by the customer or an independent auditor bound by confidentiality, at most once in 12 months unless there was a breach or an authority requires it, with [14] days' notice, without access to other customers' data; each party bears its costs, or the customer pays for on-site audits | Clause 7.6; Art. 28(3)(h): the right itself cannot be removed, and fees must not be so high that they deter audits (Guidelines 07/2020, paragraph 145) |
| End of contract | Export available for [30] days; deletion from live systems within [30] days after that and from backups within [35] further days, unless law requires storage | Clause 10 (d); Art. 28(3)(g) |
| Customer-connected integrations | Services the customer connects with its own account are not the processor's sub-processors | Consistent with Clause 7.7 if stated clearly |
| Customer's duties | The customer has a legal basis, informs the people concerned, and does not enter sensitive data outside the fields meant for it | These are controller obligations; stating them does not shift the processor's own duties |
| Liability | Follows the main contract's limits | Cannot limit liability towards data subjects (Art. 82) or authorities. A cap between the parties is a commercial term; whether it may reach the clauses' obligations is a point for the lawyer |
| Hierarchy | On data protection, the clauses prevail | Clause 4 |

Every number in square brackets is a promise. Check each against how the systems work before it is published: backup retention, on-call cover at weekends, how long an export takes.

## 6. How to conclude it

- **Click-accept.** Make the DPA a section or annex of the terms that business customers accept on sign-up. Keep a record of the version accepted and when. This satisfies written form "including in electronic form" (Art. 28(9)).
- **On request.** Some customers want a signed copy. Offer a PDF of the same text with Annex I completed, signed by an authorised person. Do not maintain two different DPAs.
- **Customer paper.** If the customer sends its own DPA, it replaces yours for that customer. Record which customers are on which paper in the vendor or customer register.
- **Versioning.** Number the DPA and the sub-processor list. Changes to annexes are allowed (Clause 2); announce them as the cover terms say.

## 7. The United Kingdom and other non-EU cases

- The Commission's clauses are an EU instrument and refer to Regulation (EU) 2016/679. UK GDPR Art. 28 sets the same list of terms, but the Decision has no force in UK law. For a UK customer or a UK-established startup, either use a DPA drafted for UK GDPR, or use the same substance with references adapted by a UK-qualified lawyer. Do not send the EU clauses unchanged to a UK controller and call it done.
- Data moving from the EEA to the UK is covered by the Commission's adequacy decisions for the UK (check that they are in force). Data moving from the UK onward to a third country follows UK transfer rules (the ICO's International Data Transfer Agreement or its Addendum to the EU clauses): see `international-transfers.md`.
- Norway, Iceland and Liechtenstein apply the GDPR: the clauses work as in the EU.
- Switzerland has its own data protection act. Swiss customers often accept EU-style DPAs with a Swiss addendum: ask a lawyer.

## 8. Keeping it current

- New sub-processor: update the list, send the notice, wait out the period, then switch it on. In that order.
- New feature that processes a new kind of data: update Annex II and the customer-facing description.
- New security measure, or one retired: update Annex III.
- Once a year: reread all four annexes against the product, and the adequacy list against the sub-processors' countries.
