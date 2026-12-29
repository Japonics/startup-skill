# International transfers

Not yet reviewed by a lawyer. This file names no countries and no participants, because both lists change: open the source named, before you write either into a contract, note page and day, and tell the founder you did.

## Contents

1. Is it a transfer at all
2. The order of tools
3. Adequacy decisions
4. US vendors and the Data Privacy Framework
5. Standard contractual clauses for transfers (Decision 2021/914)
6. The transfer impact assessment
7. Derogations: why they are not the plan
8. The United Kingdom
9. What to write in the DPA and the register

## 1. Is it a transfer at all

The EDPB's guide for small businesses gives three conditions, all needed:

1. a controller or processor is subject to the GDPR for the processing;
2. it discloses the personal data to another organisation, by sending it or by making it available (remote access from outside the EEA counts);
3. that organisation is in a country outside the EEA, or is an international organisation.

Consequences founders miss:

- A European subsidiary of a US group (for example an Irish or Luxembourg entity) as the contracting party is not by that fact a transfer. Support or engineering access from the US parent is. Ask the vendor where access comes from, not only where servers are.
- "EU data residency" answers where data is stored. It does not answer who can reach it.
- The startup's own contractor logging in from outside the EEA is a transfer.

The transfer rules sit on top of the ordinary ones. A legal basis, a DPA where the recipient is a processor, security and minimisation are still needed.

## 2. The order of tools

| Step | Tool | GDPR | Use when |
|---|---|---|---|
| 1 | Adequacy decision | Art. 45 | The country, or the recipient's framework, is on the Commission's list. Nothing more is needed for the transfer |
| 2 | Appropriate safeguards: standard contractual clauses, binding corporate rules, approved codes or certification | Art. 46, 47 | No adequacy. For a startup this means the Commission's transfer clauses, plus a transfer impact assessment |
| 3 | Derogations for specific situations | Art. 49 | Last resort, occasional transfers only |

## 3. Adequacy decisions

1. Open the Commission's page [Adequacy decisions](https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/adequacy-decisions_en) and look for the country. Not on it: go to section 5. An announcement of talks or a draft is not a decision.
2. Read the scope. Some decisions cover only part of a country: for Canada commercial organisations, for the United States only organisations in the Data Privacy Framework (section 4).
3. Open the decision itself from that page and look for an end date, a repeal or a judgment. A decision can expire, be withdrawn or be annulled. The EDPB's guide reminds controllers to check that it is still in force.
4. Write into the register: country, decision, scope, page, day.

Do not guess from size or reputation: check countries where startups often buy, such as India, Ukraine, Serbia or Australia, the same way.

## 4. US vendors and the Data Privacy Framework

The US adequacy decision covers only organisations that have self-certified to the EU-US Data Privacy Framework (DPF). So "the vendor is American" tells you nothing by itself.

How to check one vendor:

1. Search the participant list on dataprivacyframework.gov for the exact legal entity that is the contracting party or sub-processor.
2. Confirm the status is active, and that the certification covers the kind of data in question. Certifications distinguish human resources data from other data.
3. Save a dated screenshot or PDF in the vendor's folder.
4. If the entity is not listed, or lapsed, the transfer needs standard contractual clauses and an assessment instead.

The list needs a browser: if your tools get no text from it, ask the founder to look the vendor up and send you a screenshot. Until then write "not checked".

Many vendors name both tools in their DPA: the DPF where it applies and the clauses as a fallback. That is sensible drafting, because the DPF's predecessors were struck down by the Court of Justice (the Schrems cases). Record both.

## 5. Standard contractual clauses for transfers (Decision 2021/914)

[Decision 2021/914](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32021D0914) gives clauses for transfers from an exporter subject to the GDPR to an importer outside the EEA that is not subject to it. Four modules:

| Module | Exporter to importer | Typical startup case |
|---|---|---|
| 1 | Controller to controller | Sharing customer contacts with a non-EU partner that uses them for its own purposes |
| 2 | Controller to processor | The startup, as controller of its own users' data, uses a non-EU hosting or email vendor |
| 3 | Processor to processor | The startup, as processor for its customers, uses a non-EU sub-processor. The most common one in a SaaS DPA |
| 4 | Processor to controller | An EU processor sends data back to a non-EU customer |

Points to know:

- The transfer clauses include the Art. 28 terms for modules 2 and 3, so where they are used between a controller or processor and a non-EEA processor, a separate set of 2021/915 clauses for that same relationship is not needed. Confirm with the lawyer how the vendor's DPA combines them.
- They cannot be changed, only completed (parties, description of transfer, measures, competent authority) and embedded in a wider contract.
- They require the parties to assess the destination country's law (see section 6) and set rules for requests from public authorities.
- The importer outside the EU is itself directly subject to the GDPR: the clauses were not written for that case (recital 7 of the Decision). Look on the [Commission's page](https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/standard-contractual-clauses-scc_en) for a separate set. There is one: use it. There is none: practice varies, lawyer.
- The Commission's questions and answers on both sets of clauses are the first place to look for practical questions.

In practice the startup does not negotiate these with a large vendor. It checks that the vendor's DPA incorporates them, which module, and which annexes describe the startup's data.

## 6. The transfer impact assessment

After the Court of Justice's judgment in case C-311/18 (Schrems II), an exporter relying on the clauses must check, case by case, whether the law or practice of the destination country undermines them, and add supplementary measures where it does. The EDPB guide describes the content: the circumstances of the transfer, the destination's laws, and any additional protections.

A workable version for a startup, one page per vendor:

1. What data, how sensitive, how much, how often.
2. Which entity receives it, in which country, and who can access it from where.
3. The transfer tool.
4. What the vendor says about government access requests: its published assessment or transparency report. Large vendors publish one. Link it and date it.
5. Supplementary measures in place: encryption with keys the vendor does not hold (rare for SaaS), pseudonymisation before sending, minimising the fields sent, EU-only processing options switched on.
6. Conclusion and review date.

For a vendor certified under the DPF and relied on under adequacy, this assessment is not required for that transfer. Keep the DPF check instead.

If the assessment cannot be completed because the vendor will not answer, that is the finding. Choose another vendor for that data.

## 7. Derogations: why they are not the plan

Art. 49 lists exceptions: explicit consent to the transfer after being told of the risks; necessity for a contract with the person; legal claims; vital interests; and a few more. The EDPB guide stresses that they are for specific situations, each with a necessity test, and cannot become the routine basis for a regular flow of data to a supplier. Do not let a founder "solve" hosting in a non-adequate country with a consent checkbox.

## 8. The United Kingdom

- **EEA to UK:** covered by an adequacy decision: confirm on the Commission's page that it is in force.
- **UK to EEA:** the UK treats EEA states as adequate under its own rules. Confirm on the ICO's site.
- **UK to elsewhere:** UK GDPR has its own transfer regime. The ICO's tools are the International Data Transfer Agreement and the International Data Transfer Addendum to the Commission's clauses, with a transfer risk assessment. Read them in a browser at ico.org.uk before relying on this line.
- A startup established in the EU with UK customers is exporting to an adequate country, and may still need a UK representative under UK GDPR Art. 27 if it has no UK establishment and targets people there. Lawyer.

## 9. What to write in the DPA and the register

Per sub-processor, in Annex IV or the public list and in the vendor register:

| Field | Example (made up) |
|---|---|
| Entity and country | Example Mail, Inc. (United States) |
| Service and data | Sending transactional email to the customer's clients: name, email, message content |
| Processing location | United States |
| Access from | United States; support staff in [country] |
| Transfer basis | EU-US Data Privacy Framework (participant, checked [date]); standard contractual clauses, module 3, as fallback |
| Evidence | Link to the vendor's DPA and sub-processor page; dated DPF screenshot |
| Next check | [date, at most a year ahead, and whenever the vendor changes] |

In the cover terms, one sentence is enough: personal data is transferred outside the EEA only under an adequacy decision or the Commission's standard contractual clauses, as shown for each sub-processor in the list. Then show per vendor which of the two applies.
