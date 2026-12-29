# Roles, and Article 28 item by item

Open the text behind each rule before you rely on it (links here and in `official-sources.md`), check that it applies today, and write the page and the day into the result. Not reviewed by a lawyer. Article numbers are from Regulation (EU) 2016/679 (GDPR). The UK GDPR has the same article numbers and wording for these points; check it separately all the same.

## Contents

1. Controller or processor: the tests
2. Article 28 item by item
3. What the EDPB expects beyond the text
4. Sub-processors: authorisation, the list, the chain
5. Words for the same contract in different countries
6. Worked example (made up)

## 1. Controller or processor: the tests

The controller decides the purposes and the essential means of processing (Art. 4(7)). The processor processes on the controller's behalf (Art. 4(8)). The contract's label does not decide it: the facts do (EDPB Guidelines 07/2020).

Ask these in order for each flow of data:

| Question | If yes |
|---|---|
| Do we decide why this data is collected and what it is used for? | Controller |
| Does someone else decide that, and we only carry it out with our software and people? | Processor |
| Do we use the same data for a purpose of our own (product analytics on customers' end users, training a model, selling insights)? | Controller for that purpose, and we need our own legal basis and must tell the people. Art. 28(10): a processor that determines purposes and means is treated as a controller for that processing |
| Do we and the other party decide purposes and means together? | Joint controllers, Art. 26: a different arrangement from a DPA. Lawyer |
| Are we two separate businesses each using the data for our own ends (a marketplace and its sellers, a company and its accountant in some countries)? | Two independent controllers: no DPA, but each needs a basis for the sharing |

Cases that fool people:

- **Account owners at a business customer.** The name and email of the person who signs up for the startup's product: the startup is controller (it needs them to run the contract and bill). The records that person then enters about their own clients or staff: the startup is processor.
- **Support access.** Looking at a customer's data to fix a bug is processing on the customer's instruction. Still processor.
- **Logs and security monitoring.** Often mixed. Keeping access logs to secure the service the customer bought is part of the processor role; using them to study behaviour for the startup's own roadmap is a controller purpose.
- **AI features.** Sending a customer's records to a model provider to produce a summary for that customer: processor, with the model provider as sub-processor. Using those records to improve the startup's own models: controller, and most customers will forbid it.
- **Integrations the customer connects with its own account.** A service that the customer links through its own account with that provider is usually not treated as the processor's sub-processor: the customer has its own contract there, and the data moves on the customer's instruction. Say so explicitly in the DPA, because customers ask.
- **Freelancers and agencies.** A contractor working inside the startup's systems under its direction is usually treated like staff, bound by confidentiality. An agency that hosts or processes data on its own systems is a processor or sub-processor.

## 2. Article 28 item by item

The contract must be in writing, including electronic form (Art. 28(9)), and must set out the subject matter and duration of the processing, its nature and purpose, the type of personal data, the categories of data subjects and the controller's obligations and rights (Art. 28(3), opening words).

| GDPR | What the contract must say | In the Commission's clauses (Decision 2021/915) | What goes wrong |
|---|---|---|---|
| Art. 28(1) | Controller uses only processors giving sufficient guarantees | Recitals; Annex III | No evidence of how the processor was chosen. Keep the vendor check |
| Art. 28(2) | No sub-processor without prior specific or general written authorisation; with general authorisation, the processor informs of intended changes so the controller can object | Clause 7.7 (a), Options 1 and 2; Annex IV | "We may change sub-processors at any time" with no notice and no right to object |
| Art. 28(3) opening | Subject matter, duration, nature, purpose, data types, categories of people | Clause 6, Annex II | One line: "data needed to provide the service" |
| Art. 28(3)(a) | Process only on documented instructions, including for transfers outside the EEA, unless EU or member state law requires otherwise; then inform the controller first unless that law forbids it | Clauses 7.1, 7.8 | "Unless required by applicable law" covering any country's law. EDPB Opinion 22/2024 says a clause widened to third-country law in general does not by its wording alone achieve compliance |
| Art. 28(3)(b) | People authorised to process are bound by confidentiality | Clause 7.4 (b) | Missing for contractors |
| Art. 28(3)(c) | All measures required by Art. 32 | Clause 7.4, Annex III | Generic measures. The annex to the Commission's clauses says they must be described specifically, not generically |
| Art. 28(3)(d) | Respect the conditions for engaging sub-processors | Clause 7.7 | Sub-processors not bound to the same terms |
| Art. 28(3)(e) | Assist the controller, by appropriate measures and as far as possible, in answering data subject requests | Clause 8 (a), (b) | No route for forwarding requests, no export or deletion function |
| Art. 28(3)(f) | Assist with security, breach notification, impact assessments and prior consultation (Art. 32 to 36) | Clauses 8 (c), (d), 9 | No time for breach notice |
| Art. 28(3)(g) | At the controller's choice, delete or return all personal data at the end, and delete copies unless law requires storage | Clause 10 (d) | No period; backups forgotten |
| Art. 28(3)(h) | Make available all information needed to show compliance, and allow and contribute to audits, including inspections, by the controller or an auditor it mandates | Clause 7.6 | Audit limited to "our certificate, nothing else" |
| Art. 28(3) last sentence | Processor informs the controller at once if an instruction infringes data protection law | Clause 7.1 (b) | Missing |
| Art. 28(4) | Same obligations flow down to each sub-processor by contract; the first processor stays fully liable for them | Clause 7.7 (b) to (e) | Vendor's terms are weaker than what was promised to customers |
| Art. 28(9) | Written form, including electronic | Art. 2 of the Decision; acceptance with the terms is enough | A DPA "available on request" that nobody concluded |
| Art. 28(10) | A processor that determines purposes and means is a controller for that processing | Clause 7.2 (purpose limitation) | Product analytics on customers' end users without a basis |
| Art. 29 | Processor and anyone under it process only on the controller's instructions | Clause 7.1 | |
| Art. 30(2) | Processor keeps its own record of processing categories per controller | Not in the clauses: the processor's own duty | Forgotten entirely |
| Art. 33(2) | Processor notifies the controller of a breach without undue delay after becoming aware | Clause 9.2 | "Within 30 days" |

## 3. What the EDPB expects beyond the text

From Guidelines 07/2020 (final version after consultation), which the authorities use when they read a DPA:

- **Do not restate the GDPR.** The agreement should not merely repeat the provisions: it should include more specific, concrete information on how the requirements will be met and on the level of security required (paragraph 112; the point is made again for the duties of assistance at paragraph 133).
- **Instructions are documented.** It is recommended to include a procedure and a template for giving further instructions (paragraph 118). For a self-service product the usual formula is that the instructions are the contract, the account configuration and the actions of the customer and its users in the product.
- **A time for breach notice.** The GDPR says "without undue delay". The guidelines say it may be appropriate to set a specific time, such as a number of hours, and a contact point (paragraph 136). Customers who are controllers have 72 hours themselves (Art. 33(1)), so they ask for 24 to 48.
- **Audits.** The controller decides on the auditor; the processor may propose one. The contract can set the practicalities: notice, frequency, remote or on site, confidentiality. The guidelines note that the GDPR does not settle who pays, that this is a commercial matter, and that fees so high they deter audits should not be written in (paragraph 145).
- **Unlawful instructions.** The processor must say at once if it thinks an instruction infringes the law.
- **Sub-processors.** See section 4.

## 4. Sub-processors: authorisation, the list, the chain

| Point | Rule | Source |
|---|---|---|
| Two models | Specific authorisation: each sub-processor approved one by one; silence means no. General authorisation: an agreed list plus advance notice of changes; silence within the period means yes | Guidelines 07/2020, paragraphs 153 to 157 |
| The list | Belongs in the contract or an annex and is kept up to date | paragraph 154 |
| The period | The contract states the time for approval or objection and how the parties communicate about it. It must be reasonable for the type and complexity of processing | paragraph 158 |
| After an objection | The contract states what happens next, for example a time within which the parties decide whether processing ends | paragraph 158 |
| Liability | The processor stays fully liable to the controller for its sub-processors | Art. 28(4); paragraph 159 |
| The whole chain | The controller should have the identity (name, address, contact person) of all processors and sub-processors, all the way down, readily available at all times, whatever the risk. The processor should provide this proactively and keep it current | EDPB [Opinion 22/2024](https://www.edpb.europa.eu/system/files/2024-10/edpb_opinion_202422_relianceonprocessors-sub-processors_en.pdf), executive summary |
| Transfers | Each onward transfer outside the EEA needs its own tool, and the controller remains responsible for checking it | Opinion 22/2024; Art. 44 |

Usual numbers in SaaS practice (commercial choices, not law): 14 to 30 days' notice of a new sub-processor; notice by email to the account owner or by a subscribable page; on an unresolved objection the customer may end the contract before the change takes effect and gets back the unused prepaid fee.

What a good list entry holds: legal entity and country; the service it provides; the data it receives (which categories from Annex II); where processing happens; the transfer basis if any part is outside the EEA. "AWS" is not an entry. "Amazon Web Services EMEA SARL (Luxembourg): hosting and database; all categories in Annex II; servers in Frankfurt; support access from the US under the Data Privacy Framework and standard contractual clauses" is.

## 5. Words for the same contract in different countries

| Code | Usual name | Notes |
|---|---|---|
| pl | umowa powierzenia przetwarzania danych osobowych | Commonly built into the terms as a section plus annexes |
| de | Auftragsverarbeitungsvertrag (AVV), Vertrag zur Auftragsverarbeitung | Customers often send their own form and expect a detailed measures annex ("TOM") |
| fr | contrat de sous-traitance (de données personnelles) | "Sous-traitant" means processor. CNIL publishes guidance and sample clauses |
| nl | verwerkersovereenkomst | |
| ee | Look up the term AKI uses on aki.ee | Open the Estonian text of the GDPR on EUR-Lex, Art. 28, and take the word for processor ("volitatud töötleja") and contract from there |
| uk | data processing agreement or addendum | UK GDPR Art. 28. The Commission's clauses are an EU instrument: see `commission-clauses-how-to.md`, section 7 |
| other | Search the national authority's site for its Art. 28 template | Several authorities publish one. The Commission's clauses are available in every EU language |

## 6. Worked example (made up)

A staff rota app in Porto sells to restaurants across Portugal and Spain.

| Flow | Role of the app's maker | Reason | Covered by |
|---|---|---|---|
| Restaurant owner's account, billing | Controller | Decides what it needs to sign up and bill | Privacy policy |
| Staff names, phones, shifts, sick notes entered by the restaurant | Processor | The restaurant decides whose data and why | DPA with each restaurant; sick notes are health data: flagged in Annex II with extra safeguards |
| Usage statistics per feature, aggregated | Controller | Own purpose: improving the product | Privacy policy; aggregated before use |
| Hosting, SMS reminders, error tracking | Customer of those suppliers; they are sub-processors for restaurant data | They process on the app maker's behalf | Supplier DPAs, listed in Annex IV |
| Restaurant connects its own payroll software with its own login | Neither processor nor controller for the payroll provider's processing | Data moves on the restaurant's instruction to a provider the restaurant chose | One sentence in the DPA |

Every name in this example is invented.
