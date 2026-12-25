# What applies when, relief, penalties, help

## 1. On 25 December 2026

| Date in the law | What | State on the knowledge date |
|---|---|---|
| 10 December 2024 | entry into force (Art. 71(1)) | done |
| 11 June 2026 | rules on notified bodies, Arts 35 to 51 | in force |
| **11 September 2026** | **reporting under Art. 14, also for products already on the market** (Arts 69(3), 71(2)) | **in force** |
| **11 December 2027** | everything else: Annex I, risk assessment, file, declaration, CE, user information, importers, distributors, stewards | **not yet** |

The date for you is the date in the current text. Before you quote it, open the regulation on EUR-Lex, choose the consolidated version and look for amendments.

**Proposal, not law:** the "Digital Omnibus", COM(2025) 837, would create a single entry point for incident reports under several acts. The Council agreed its position on 21 October 2026 and Parliament had not voted its own on the knowledge date. Until it is adopted and applies, report as in `reporting-article-14.md`. The part on artificial intelligence was split off and adopted separately: it does not change the CRA dates.

## 2. What to do now, in order

1. Decide scope, role and class per product.
2. Make reporting work: someone reads the security mailbox, a decision tree, EU Login account prepared.
3. Publish a contact and a disclosure policy. Free, one day, and reports begin to reach you before they reach the press.
4. SBOM in the release build.
5. Risk assessment for the next version, with the roadmap in it.
6. Decide the support period before you sell a device or a lifetime licence.
7. Class I, II or critical: talk to a notified body now.
8. A gap list with dates up to autumn 2027, so that the declaration is not written in December.

Contracts already run ahead of the law. Business customers ask for SBOMs, support periods and disclosure policies today: `security-questionnaire`.

## 3. Relief for small companies

There is no exemption by size. What exists:

- No fine for a micro or small company that misses the **24 hour** early warning (Art. 64(10)(a)). A corrigendum of 2 July 2025 repaired the cross-reference, so read the corrected text. The duty stays, and the 72 hour and final reports are not covered.
- Lower fees at notified bodies (Art. 32(6)).
- Simplified technical documentation, once the Commission has set the form (Art. 33(5)).
- Help from member states: training, a channel for questions, support for testing, and sandboxes where a state sets them up (Art. 33(1), (2)).
- A helpdesk at the CSIRTs for reporting questions, small companies first (Art. 17(6)).
- Size counts when a fine is set (Art. 64(5)).

"Micro" and "small" follow Recommendation 2003/361/EC, linked and partner companies included. A startup owned by a large group is not small.

## 4. Penalties

Maximum amounts are in Art. 64. States set the rest. The higher of the two values is the cap.

| Breach | Up to |
|---|---|
| Annex I, Arts 13 and 14 | EUR 15 000 000 or 2.5% of worldwide turnover |
| Other duties listed in Art. 64(3), such as importers, distributors, declaration, CE, file, conformity route | EUR 10 000 000 or 2% |
| Wrong, incomplete or misleading information to notified bodies or authorities | EUR 5 000 000 or 1% |

For a small company the practical risk is different: an order to correct, restrict or withdraw the product (Art. 54), a customer who ends the contract, and an injured person who uses the breach in court (`product-liability-and-updates.md`). Consumer associations can sue (Art. 65).

## 5. Authorities by country

National set-up was still moving. The Commission's page https://digital-strategy.ec.europa.eu/en/policies/cra-member-states links to the official lists of notifying and market surveillance authorities. The lists load in a browser only and could not be read for this skill: open them on the day you need them.

| Country | Found on the knowledge date | CSIRT that receives reports |
|---|---|---|
| pl | no act naming the market surveillance authority was confirmed: check | CERT Polska, https://cert.pl/en/cvd/ |
| de | BSI for market surveillance, notification and as CSIRT, in the implementing act passed by the Bundestag on 14 October 2026. Publication and entry into force were not confirmed | BSI, CERT-Bund, https://www.bsi.bund.de/EN/CERT-Bund/ |
| fr | ANSSI as notifying authority, decree 2026-944 of 9 October 2026. Market surveillance: not confirmed | CERT-FR, https://www.cert.ssi.gouv.fr/contact-us/ |
| nl | bill names the RDI for market surveillance and notification, in Parliament | NCSC, https://www.ncsc.nl/contact |
| ee | market surveillance: not confirmed | CERT-EE at RIA, https://www.ria.ee/en/cyber-security/handling-cyber-incidents-cert-ee |
| uk | outside the CRA. Products sold in the EU are inside whoever makes them. UK rules: `uk-connectable-products.md` | |
| other | Commission's page and ENISA's list of coordinators | ENISA's list |

## 6. Free help

- Commission: guidance C/2026/6013, questions and answers on the CRA, pages on reporting, conformity assessment and standardisation.
- ENISA: the reporting platform with its own questions and answers and user guide.
- Commission page for small companies: lists projects under the Digital Europe Programme that give money or technical help for CRA work, and ENISA's playbook on secure design. Calls open and close: check the page.
- National CSIRT and cyber agency: usually free workshops and templates.
- Digital Innovation Hubs and national funds sometimes pay for security tests: `grants-and-programmes`.

Be careful with paid "CRA certificates" for default products. The law knows no such certificate: self-assessment needs none, and no seal replaces the file.
