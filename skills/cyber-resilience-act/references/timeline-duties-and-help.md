# What applies when, relief, penalties, help

## 1. The stages, and where their dates stand

Open [Regulation (EU) 2024/2847](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R2847), current consolidated version. Copy each date into the founder's plan with the page and the day you read it, then compare it with today.

| Stage | What | Where the date stands |
|---|---|---|
| Notified bodies | rules on them, Arts 35 to 51 | Art. 71(2), second subparagraph |
| **Reporting** | **Art. 14, also for products already on the market** (Art. 69(3)) | Art. 71(2), second subparagraph |
| **Main date** | everything else: Annex I, risk assessment, file, declaration, CE, user information, importers, distributors, stewards | Art. 71(2), first subparagraph |
| Old products | the day before which a product must have been placed to stay outside the main duties | Art. 69(2), the same day as the main date |

- **The date has passed:** the duty applies now and goes to the top of the list.
- **The date is ahead:** the duty goes into the plan with an owner and a month.
- **The page shows another date than a guide or a slide:** the regulation decides.

**One entry point for several reports.** The proposal COM(2025) 837, part of the "Digital Omnibus", would create one entry point for incident reports under several acts. Look it up in the [Legislative Observatory](https://oeil.europarl.europa.eu/oeil/en), and see whether Art. 14 or 16 has changed in the consolidated text. If not adopted, or adopted but not applying yet, report as in `reporting-article-14.md`. If it applies, follow the new wording.

## 2. What to do, in order

1. Decide scope, role and class per product.
2. Make reporting work: someone reads the security mailbox, a decision tree, two personal EU Login accounts with a second factor.
3. Publish a contact and a disclosure policy. Free, one day, and reports begin to reach you before they reach the press.
4. SBOM in the release build.
5. Risk assessment for the next version, with the roadmap in it.
6. Decide the support period before you sell a device or a lifetime licence.
7. Class I, II or critical: talk to a notified body before anything else on this list costs money.
8. A gap list with months that end one quarter before the main date, so that the declaration is not written in the last week.

Contracts run ahead of the law. Business customers ask for SBOMs, support periods and disclosure policies before any date: `security-questionnaire`.

## 3. Relief for small companies

There is no exemption by size. What exists:

- No fine for a micro or small company that misses the **24 hour** early warning (Art. 64(10)(a)). The first publication has a wrong cross-reference here, so read the consolidated text or the corrigendum on EUR-Lex. The duty stays, and the 72 hour and final reports are not covered.
- Lower fees at notified bodies (Art. 32(6)).
- Simplified technical documentation, once the Commission has set the form (Art. 33(5)).
- Help from member states: training, a channel for questions, support for testing, and sandboxes where a state sets them up (Art. 33(1), (2)).
- A helpdesk at the CSIRTs for reporting questions, small companies first (Art. 17(6)).
- Size counts when a fine is set (Art. 64(5)).

"Micro" and "small" follow Recommendation 2003/361/EC, linked and partner companies included. A startup owned by a large group is not small.

## 4. Penalties

[Art. 64](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R2847) sets the ceilings, each as a sum in euro and a share of worldwide annual turnover. The higher of the two is the cap. States set the rest. Read the figures there, never from memory.

| Breach | Read the ceiling in |
|---|---|
| Annex I, Arts 13 and 14 | Art. 64(2), the highest tier |
| Other duties, such as importers, distributors, declaration, CE, file, conformity route | Art. 64(3) |
| Wrong, incomplete or misleading information to notified bodies or authorities | Art. 64(4) |

For a small company the practical risk is different: an order to correct, restrict or withdraw the product (Art. 54), a customer who ends the contract, and an injured person who uses the breach in court (`product-liability-and-updates.md`). Consumer associations can sue (Art. 65).

## 5. Authorities by country

Start with the Commission's page on [member states](https://digital-strategy.ec.europa.eu/en/policies/cra-member-states). It links to the official lists of [market surveillance authorities](https://webgate.ec.europa.eu/single-market-compliance-space/market-surveillance/ms-authorities?filter=legislationId:9021) and [notifying authorities](https://webgate.ec.europa.eu/single-market-compliance-space/notified-bodies/notifying-authorities?filter=legislationId:167953). They load in a browser only. If a country has no entry, look for a national act on Regulation (EU) 2024/2847 in the place below. If there is none, write "no authority named, looked on (day)" and ask the CSIRT.

| Country | Market surveillance and notification: where to look | CSIRT that receives reports |
|---|---|---|
| pl | [ISAP](https://isap.sejm.gov.pl/) and [bills in the Sejm](https://www.sejm.gov.pl/sejm10.nsf/proces.xsp), search "2024/2847" or "cyberodporność" | CERT Polska, https://cert.pl/en/cvd/ |
| de | BSI for both, under the BSI-Gesetz §§ 65 and 66, inserted by the [act carrying out the CRA](https://www.recht.bund.de/bgbl/1/2026/355/VO.html) | BSI, CERT-Bund, https://www.bsi.bund.de/EN/CERT-Bund/ |
| fr | ANSSI as notifying authority (décret 2026-944, on [Légifrance](https://www.legifrance.gouv.fr/)). For market surveillance read the Commission's list | CERT-FR, https://www.cert.ssi.gouv.fr/contact-us/ |
| nl | Rijksinspectie Digitale Infrastructuur ([RDI](https://www.rdi.nl/)): check on the list and in the [legislative calendar](https://wetgevingskalender.overheid.nl/) that its act is in place | NCSC, https://www.ncsc.nl/contact |
| ee | the list, then [Riigi Teataja](https://www.riigiteataja.ee/en/); ask [RIA](https://www.ria.ee/en) or [TTJA](https://ttja.ee/en) | CERT-EE at RIA, https://www.ria.ee/en/cyber-security/handling-cyber-incidents-cert-ee |
| uk | outside the CRA. Products sold in the EU are inside whoever makes them. UK rules: `uk-connectable-products.md` | |
| other | the Commission's two lists | [ENISA's list of coordinators](https://www.enisa.europa.eu/topics/product-security/vulnerability-services/eu-incident-response-and-cyber-crisis-management/single-reporting-platform-srp/list-of-csirts-designated-as-coordinators) |

## 6. Free help

- Commission: guidance C/2026/6013, questions and answers on the CRA, pages on reporting, conformity assessment and standardisation.
- ENISA: the reporting platform with its own questions and answers and user guide.
- Commission page for small companies: lists projects under the Digital Europe Programme that give money or technical help for CRA work, and ENISA's playbook on secure design. Calls open and close: check the page.
- National CSIRT and cyber agency: usually free workshops and templates.
- Digital Innovation Hubs and national funds sometimes pay for security tests: `grants-and-programmes`.

Be careful with paid "CRA certificates" for default products. The law knows no such certificate: self-assessment needs none, and no seal replaces the file.
