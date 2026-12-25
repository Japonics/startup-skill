# Why customers ask: the laws behind the questionnaire

Read on 25 December 2026. Not reviewed by a lawyer. The status of national laws changes: open the official page before you state it to a customer.

Knowing the reason helps twice. It tells you which questions the customer cannot drop, and which came along with a template.

## Contents

1. GDPR: any customer that gives you personal data
2. NIS2: essential and important entities
3. NIS2 in the countries of this collection
4. DORA: banks, insurers, payment firms and others
5. Is your own company covered?
6. Questions to send back

## 1. GDPR: any customer that gives you personal data

- A controller may use only processors that give *sufficient guarantees* (Art. 28(1)). The questionnaire is how it checks them.
- The contract must cover security, help, sub-processors, deletion, and information and audits (Art. 28(3)).
- Security must fit the risk. The law names pseudonymisation and encryption, confidentiality and resilience, restoring data in time, and regular testing (Art. 32(1)). It has no list of required products or certificates.
- An approved code of conduct or certification can help to show this (Art. 28(5), 32(3)). ISO 27001 is not a GDPR certification. Nobody is "GDPR certified" by having it.
- As a processor you report a breach to your customer without undue delay (Art. 33(2)). The 72 hours are the controller's (Art. 33(1)).

## 2. NIS2: essential and important entities

Directive (EU) 2022/2555 obliges certain companies in listed sectors to manage cyber risks. Art. 21(2) names the measures: risk analysis, incident handling, business continuity with backups, **supply chain security with direct suppliers**, secure development and vulnerability handling, checks of effectiveness, cyber hygiene and training, cryptography, access control and staff, multi-factor sign-in.

Art. 21(3) says that the entity looks at the vulnerabilities of *each direct supplier* and the quality of its products and practices, including secure development. Hence the questionnaire, addressed to you although the directive may not cover you.

For some digital companies (cloud, data centres, managed services, online marketplaces and others) Implementing Regulation (EU) 2024/2690 is more detailed. Its annex, point 5.1, asks them for criteria to select suppliers and for contracts that cover, where appropriate, security requirements, training, checks of staff background, notice of incidents, audits, vulnerabilities, subcontracting and the end of the contract.

Two things to know:

- **"Appropriate and proportionate"** (Art. 21(1)) works in your favour. A supplier of a lunch-planning tool does not need the measures of a grid operator. Say what your product touches and what happens if it stops.
- **The burden on small suppliers is a known problem.** On 20 January 2026 the Commission proposed changes to NIS2. The Parliament's summary says it plans guidelines on the security requirements that entities pass to their suppliers, to prevent obligations from being passed on without need. On the knowledge date this was a proposal. Do not cite it as law. Check its state in the Legislative Observatory.

## 3. NIS2 in the countries of this collection

| Country | What was found | Check |
|---|---|---|
| Poland | The amended act on the national cybersecurity system is in force since 3 April 2026. Entities covered on that day have until 3 April 2027 to put the duties in place (Ministry of Digital Affairs) | gov.pl, Ministry of Digital Affairs |
| Germany | The act implementing NIS2 is in force since 6 December 2025. Supply chain security: BSI Act § 30(2) no. 4 | bsi.bund.de |
| Netherlands | The Cyberbeveiligingswet applies since 15 August 2026 (NCTV) | nctv.nl |
| France | Law no. 2026-1234 of 23 December 2026 on critical infrastructure and cybersecurity, published on 24 December 2026 (Senate file). When each duty starts and the decrees were not read | Légifrance and the national agency's NIS2 page |
| Estonia | The Cybersecurity Act was amended with effect from 1 January 2026; a later version was to follow in autumn 2026 | riigiteataja.ee, Küberturvalisuse seadus |
| United Kingdom | NIS2 does not apply. The Cyber Security and Resilience Bill amends the UK's own NIS rules. On the Parliament record updated 18 December 2026 it was waiting for Royal Assent, and much needs further regulations. Managed service providers that are small or micro are outside the planned group | bills.parliament.uk |
| Other EU country | Look for the national act and its registration duty | The Commission's page on the state of transposition |

A customer that says "NIS2 requires you to have ISO 27001" is mistaken as a rule: Art. 21 names no certificate. It may still want one. Ask politely for the provision.

## 4. DORA: banks, insurers, payment firms and others

Regulation (EU) 2022/2554 applies since 17 January 2025 to financial entities. A company that provides them digital and data services on an ongoing basis is an *ICT third-party service provider*. Software as a service usually falls under it. The duties reach you through the contract.

**The question that decides everything: do we support a critical or important function?** The customer decides this. A function is critical or important if its failure would materially harm the entity's finances, the continuity of its services or its compliance (Art. 3(22)).

| | Every ICT contract (Art. 30(2)) | In addition for critical or important functions (Art. 30(3)) |
|---|---|---|
| Content | Clear description, places of service and data, data protection and security, access and return of data at the end or on insolvency, service levels, help in an incident at no extra or a pre-agreed cost, cooperation with authorities, termination rights, training | Exact service levels, reports of important developments, tested contingency plans, participation in threat-led tests, wide rights of access, inspection and audit, exit with a transition period |
| Subcontractors | Whether subcontracting is allowed is for critical functions | Delegated Regulation (EU) 2025/532: conditions, monitoring, notice of changes, right to object, passed-on audit rights |

Also: the financial entity may contract only with providers that meet appropriate security standards (Art. 28(5)), keeps a register of these contracts (Art. 28(3)), and needs exit strategies for critical functions (Art. 28(8)). It may use third-party certificates and pooled audits, but not certificates alone over time for critical functions (Delegated Regulation (EU) 2024/1773, Art. 8). If other clients' rights are affected, other assurance levels can be agreed (Art. 30(3)(e)(ii)).

For a company of five, a critical function at a bank is a serious step: on-site audits, contingency tests, exit plans, subcontractors who must accept the same. Price it, or start with a function that is not critical. A lawyer who knows DORA must read the contract. The clauses go to `contract-review`.

## 5. Is your own company covered?

Do not assume that you are outside because you are small. NIS2 covers some providers whatever their size, such as trust services and certain digital infrastructure, and national law can add more. Check sector and size with the national tool or authority if the product is cloud, hosting, managed IT, managed security, a marketplace, a search engine, a network, or serves health, energy or transport.

Other rules on your own product: `cyber-resilience-act` for products with digital elements sold in the EU, `regulated-product-check` for sector rules.

## 6. Questions to send back

Send these before you answer 200 lines:

1. Which law or policy requires this assessment, and which risk class did you give us?
2. Will our product support a critical or important function (DORA) or an essential service (NIS2)?
3. Which data will you put in, about how many people? Can we start without personal data?
4. Do you accept existing documents: our overview, CAIQ, the provider's reports?
5. Which points are a condition for signing, and which are for information?
6. Will the answers become part of the contract?
