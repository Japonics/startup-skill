# International transfers: what to check and what to write

The list of adequate countries and the status of single vendors change: check both on the day and note page and day. Not reviewed by a lawyer.

A transfer happens when personal data goes to, or can be accessed from, a country outside the European Economic Area (EU plus Norway, Iceland, Liechtenstein). A European subsidiary of a US vendor with servers in Frankfurt still leads to a transfer if staff or systems in the US can reach the data. That is why careful policies name the European contracting entity and then say that the US parent may access data, and on what basis.

GDPR Art. 13(1)(f) requires the policy to say that a transfer is intended, whether an adequacy decision exists, and otherwise which safeguards apply and how to get a copy of them. The transparency guidelines add: name the article and the mechanism, and as a rule name the countries (WP260 rev.01, annex).

## The three routes

### 1. Adequacy decision (Art. 45)

The European Commission has decided that the country protects data adequately. No further safeguard is needed. The list changes, so it is not repeated here:

1. Open the [Commission's page](https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/adequacy-decisions_en) and look for the country. Not on it: route 2.
2. Read the scope: some decisions cover part of a country only, for Canada commercial organisations, for the United States companies in the Data Privacy Framework.
3. Note page and day in the vendor list.

Notes:

- **United Kingdom:** a third country with its own adequacy decisions. They carry an end date: read it in the decision, confirm that they are in force, and do not print it in the policy.
- **United States:** not the whole country. See the next section.
- Open the page again before publishing.

### EU-US Data Privacy Framework (DPF)

[Commission Implementing Decision (EU) 2023/1795](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023D1795) covers transfers to US companies that have certified under the framework, and only those. For each US vendor:

1. Search the official participant list at https://www.dataprivacyframework.gov/list (the page needs a browser: ask the founder to look the vendor up if you cannot open it).
2. Check that the status is active, that the certifying entity is the one the founder contracts with or that receives the data, and that the certification covers the kind of data involved. Certifications distinguish human-resources data from other data.
3. Record the date of the check in the vendor list.

If the vendor is not on the list or the status is not active, the DPF does not apply and route 2 is needed.

Legal status to be honest about: the decision has been challenged (case T-553/23, Latombe v Commission; appeal C-703/25 P). It is valid unless and until the Court of Justice annuls it. Look the appeal up on curia.europa.eu before you rely on the DPF. Pending or dismissed: the DPF stands. Decision annulled: route 2 for every US vendor, and the policy changes the same week. This is why careful policies name the DPF and standard contractual clauses together for US vendors: if one falls, the other is already in the contract. Check that the vendor's data processing agreement really includes the clauses before writing that.

### 2. Appropriate safeguards (Art. 46)

The usual one is the Commission's **standard contractual clauses**: [Implementing Decision (EU) 2021/914](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32021D0914), four modules:

| Module | Exporter to importer | Typical case for a startup |
|---|---|---|
| One | controller to controller | sending data to a US partner that uses it for its own purposes |
| Two | controller to processor | the startup uses a US vendor for its own data |
| Three | processor to processor | the startup is a processor for its customers and uses a US sub-processor |
| Four | processor to controller | an EU processor sending data back to a non-EU customer |

The clauses are normally built into the vendor's data processing agreement. The founder's job is to find the agreement, confirm that the clauses and the right module are in it, and save the file with the date. A vendor agreement that relies on the older clauses (Decisions 2001/497/EC or 2010/87/EU) is out of date: ask for the new one.

With clauses the exporter must also assess whether the law of the destination country undermines them and add supplementary measures if needed (EDPB Recommendations 01/2020, version 2.0). For a small company using mainstream vendors this assessment usually rests on the vendor's own published analysis. Say in the lawyer's list that it was not done independently.

Other safeguards exist (binding corporate rules, approved codes, certification) and are rare for startups.

### 3. Derogations (Art. 49)

Explicit consent after being told about the risks, necessity for a contract with the person, and a few others. These are for occasional transfers, not for the daily flow to a hosting or email vendor. A policy that bases its routine US transfers on consent is wrong.

## United Kingdom as the exporter

Transfers from the UK follow the UK GDPR and the UK's own list of adequate countries and its own transfer documents. Start at ico.org.uk, "international transfers", in a browser. If the founder's company is in the UK, or the product has a UK entity, the lawyer writes this part.

## The vendor table

Fill `assets/vendor-list.md` before writing the section. One row per recipient:

| Column | What to record |
|---|---|
| Vendor and contracting entity | the legal name and country from the contract or invoice, not the brand |
| What it does for you | hosting, email sending, payments, support tickets |
| Which data | categories, and whether customers' data (processor role) is included |
| Role | processor, separate controller, joint controller |
| Where data is stored | region setting, from the dashboard or contract |
| Access from outside the EEA | yes, no, unknown |
| Transfer mechanism | none needed, adequacy (which decision), DPF (date checked), SCCs (module), unknown |
| Agreement | link or file name of the DPA, date saved |
| Evidence | code, contract, dashboard, founder |

"Unknown" is a valid entry and becomes a gap. Never write "DPF" for a vendor nobody looked up.

## How the section reads when it is good

Pattern, to be written in the document's language and with the founder's real vendors:

> We process data in the European Economic Area as a rule. Our servers are in [country]. Some of our suppliers are in the United States or can access data from there:
>
> - [Vendor A, Inc.] (email delivery): takes part in the EU-US Data Privacy Framework; our contract also includes the European Commission's standard contractual clauses.
> - [Vendor B, Inc.] (support tickets): standard contractual clauses.
>
> You can ask us for a copy of the safeguards at [address].

What makes it good: the default is stated first, each vendor is named with its job, the mechanism is per vendor, conditional wording is used only where the fact is truly conditional ("if the provider takes part in the framework, otherwise standard contractual clauses" for a group of AI providers checked on a given date), and the reader is told how to get the documents.

## Common mistakes

| Mistake | Fix |
|---|---|
| "Your data may be transferred to third countries" with nothing else | name the countries, the vendors and the mechanism |
| "Privacy Shield" or "Safe Harbour" | both were annulled by the Court of Justice (C-362/14, C-311/18). Replace after checking the DPF list and the vendor's DPA |
| "All data stays in the EU" while analytics, email or AI vendors are American | list them, or change the vendors |
| DPF claimed for a vendor that is not certified, or whose certification lapsed | check the list, record the date, fall back to SCCs |
| EU subsidiary named, US access ignored | add the access and its basis |
| The policy lists vendors the DPA annex does not, or the other way round | one vendor list feeds both documents |
| UK treated as an EU country | it is a third country with an adequacy decision: say so if UK vendors are used |

## Sources

- European Commission, adequacy decisions: https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/adequacy-decisions_en
- Appeal against the DPF judgment, OJ C/2025/6610: https://eur-lex.europa.eu/eli/C/2025/6610/oj/eng
- Standard contractual clauses, Decision (EU) 2021/914: https://eur-lex.europa.eu/eli/dec_impl/2021/914/oj
- EDPB Recommendations 01/2020 on supplementary measures: https://www.edpb.europa.eu/our-work-tools/our-documents/recommendations/recommendations-012020-measures-supplement-transfer_en
- GDPR Arts 44 to 49: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679#art_44
- WP260 rev.01: https://www.edpb.europa.eu/system/files/documents/2023-09/wp260rev01_en.pdf
