# Why customers ask: the laws behind the questionnaire

Not reviewed by a lawyer. The status of national laws changes: open the official page before you state it to a customer, and write the day next to it.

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
- **The burden on small suppliers is a known problem.** A Commission proposal, [2026/0012(COD)](https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2026/0012(COD)), would change NIS2 and plans guidelines on the security requirements that entities pass to their suppliers, to prevent obligations from being passed on without need. Open the procedure. No final act: it is a proposal, do not cite it as law. Final act: read Art. 21 in the consolidated [directive](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32022L2555) and look for the guidelines.

## 3. NIS2 in the countries of this collection

The directive binds companies through the national act. Read there who is covered, from when, and the transitional provisions at the end.

| Country | Open | What to look for |
|---|---|---|
| Poland | Act on the national cybersecurity system in [ISAP](https://isap.sejm.gov.pl/), and the [ministry's page on the duties](https://www.gov.pl/web/cyfryzacja/nowelizacja-ustawy-o-krajowym-systemie-cyberbezpieczenstwa-ksc---obowiazki-podmiotow-kluczowych-i-waznych) | Transitional periods in Art. 33 of the amending act Dz.U. 2026 poz. 252: an entity may still be preparing. The supply chain is part of the security management system (Art. 8) |
| Germany | [BSI Act § 30](https://www.gesetze-im-internet.de/bsig_2025/__30.html), [BSI page for companies](https://www.bsi.bund.de/DE/Themen/Regulierte-Wirtschaft/NIS-2-regulierte-Unternehmen/nis-2-regulierte-unternehmen_node.html) | Supply chain security: § 30(2) no. 4. Who is covered: § 28 |
| Netherlands | Cyberbeveiligingswet, title search in [Wettenbank](https://wetten.overheid.nl/), and [NCTV](https://www.nctv.nl/onderwerpen/c/cyberbeveiligingswet) | Duty of care and the rules of the sector |
| France | The [Senate's file on the law](https://www.senat.fr/dossier-legislatif/pjl24-033.html), then the law on [Légifrance](https://www.legifrance.gouv.fr/) | When each duty starts, and whether the decrees are out |
| Estonia | Küberturvalisuse seadus, title search in [Riigi Teataja](https://www.riigiteataja.ee/en/) | § 7, security measures. Take the newest version, not the first one found |
| United Kingdom | NIS2 does not apply. [NIS Regulations 2018](https://www.legislation.gov.uk/uksi/2018/506/contents), and the page of the [Cyber Security and Resilience Bill](https://bills.parliament.uk/bills/4035) | No Royal Assent: the bill is not law. Royal Assent: read the commencement section and the regulations, and which managed service providers are covered |
| Other EU country | [The Commission's page on transposition](https://digital-strategy.ec.europa.eu/en/policies/nis-transposition) | The national act and its registration duty |

A customer that says "NIS2 requires you to have ISO 27001" is mistaken as a rule: Art. 21 names no certificate. It may still want one. Ask politely for the provision.

## 4. DORA: banks, insurers, payment firms and others

[Regulation (EU) 2022/2554](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32022R2554) applies to financial entities (Art. 2). A company that provides them digital and data services on an ongoing basis is an *ICT third-party service provider*. Software as a service usually falls under it. The duties reach you through the contract.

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
