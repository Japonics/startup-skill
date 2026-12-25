# Completeness checklists per document

Read on 2026-12-24 and 2026-12-25 at the texts listed in the sources of this skill. Law changes: before a finding relies on a line, open the source and say when you read it. Not reviewed by a lawyer. Each line gives the provision so that a finding can cite it. Deeper explanations live in the skills `privacy-policy`, `terms-of-service`, `cookie-consent` and `data-processing-agreement`: use them to repair what this audit finds.

## 1. Which documents should exist

| Situation | Documents |
|---|---|
| any company website | legal notice or company details; privacy notice if any personal data is collected (a contact form is enough) |
| the site stores or reads anything non-essential in the browser | consent mechanism and cookie information |
| online service with accounts | terms |
| sales to consumers | terms with consumer information, withdrawal instructions and model form, checkout statements |
| business customers whose personal data you process | processing agreement and sub-processor list |
| users store or publish content | content rules, reporting route and contact points in the terms |
| AI features facing users | disclosure in the product and a clause in the terms |

Run the cookbook checklist: `python3 scripts/cookbook_tool.py run documents-your-site-needs`.

## 2. Privacy notice

| # | Must contain | Provision |
|---|---|---|
| P1 | controller's identity and contact details; representative if outside the EU | GDPR Art. 13(1)(a), Art. 27 |
| P2 | DPO contact, if one is appointed | Art. 13(1)(b) |
| P3 | each purpose with its legal basis | Art. 13(1)(c) |
| P4 | the legitimate interest named, where that basis is used | Art. 13(1)(d) |
| P5 | recipients or categories of recipients | Art. 13(1)(e) |
| P6 | transfers outside the EEA with the mechanism and how to get a copy | Art. 13(1)(f) |
| P7 | retention period or the criteria for it | Art. 13(2)(a) |
| P8 | rights: access, rectification, erasure, restriction, portability, objection | Art. 13(2)(b); objection presented clearly and separately, Art. 21(4) |
| P9 | right to withdraw consent at any time | Art. 13(2)(c) |
| P10 | right to complain to a supervisory authority | Art. 13(2)(d) |
| P11 | whether providing data is required and what follows if not | Art. 13(2)(e) |
| P12 | automated decision-making including profiling, with the logic and consequences | Art. 13(2)(f), Art. 22 |
| P13 | for data not obtained from the person: categories and source | Art. 14(1)(d), 14(2)(f) |
| P14 | concise, transparent, intelligible, plain language; easy to reach | Art. 12(1) |
| P15 | date, and a way to see what changed | transparency guidelines WP260 rev.01 |

Quality flags, from the transparency guidelines: "we may", "partners", "as long as necessary", "including but not limited to", "for improving our services" with no specifics. Each is a finding against Art. 12(1) together with the item it leaves empty.

Structural flags: consent used as the basis for everything; one basis for a bundle of purposes; the processor role not separated from the controller role in a B2B product; an authority named that is not the competent one or with an old address; Privacy Shield or Safe Harbor named as a transfer mechanism.

## 3. Cookies and similar technologies

| # | Check | Provision |
|---|---|---|
| K1 | nothing non-essential is stored or read before consent | Directive 2002/58/EC Art. 5(3) as implemented nationally. The rule covers any storing of or access to information on the device, so local storage and similar techniques count |
| K2 | the exemption is used only for what is strictly necessary for a service the user explicitly asked for (login, cart, language, security) | Art. 5(3), second sentence |
| K3 | consent is a clear affirmative act: no pre-ticked boxes, no consent by scrolling or continuing to browse | GDPR Art. 4(11), Art. 7; EDPB Guidelines 05/2020 |
| K4 | access to the site is not made conditional on accepting tracking | EDPB Guidelines 05/2020 on conditionality |
| K5 | consent is specific per purpose and can be withdrawn as easily as it was given | GDPR Art. 7(3) |
| K6 | the company can show who consented to what and when | GDPR Art. 7(1) |
| K7 | information: what is stored, by whom, for what, for how long | Art. 5(3) with GDPR Art. 13 |
| K8 | the list equals what the browser check found | consistency |

National regulators differ on the details of banners (for example whether refusing must be on the first layer): take those from the `cookie-consent` skill and the regulator of the country. United Kingdom: PECR, with additional exemptions since 5 February 2026 under the Data (Use and Access) Act 2025.

## 4. Terms

| # | Must contain or do | Provision |
|---|---|---|
| T1 | provider's identity, address, email, register number | Directive 2000/31/EC Art. 5 |
| T2 | available before the contract in a form that can be stored and reproduced | Directive 2000/31/EC Art. 10(3) |
| T3 | steps to conclude the contract, error correction, languages (consumers; businesses unless agreed otherwise) | Directive 2000/31/EC Art. 10(1) |
| T4 | consumers: main characteristics, total price, duration, renewal and termination conditions, complaint handling, digital functionality and compatibility | Directive 2011/83/EU Art. 6(1) |
| T5 | consumers: right of withdrawal, conditions, model form; or the statement that there is none and when it is lost | Art. 6(1)(h), (k); Annex I |
| T6 | consumers: order button with the obligation to pay; key information directly before it | Art. 8(2) |
| T7 | consumers: confirmation on a durable medium | Art. 8(7) |
| T8 | consumers: online withdrawal function where the contract is concluded through an online interface | Art. 11a, applied from 19 June 2026; check whether the buyer's country has carried it out (Poland had not on 25 December 2026) |
| T9 | consumers: legal conformity rights not excluded; changes to the service only under stated conditions | Directive (EU) 2019/770 Arts 7, 8, 14, 19 |
| T10 | no unfair terms | Directive 93/13/EEC Art. 3 and Annex |
| T11 | consumers keep their home protection and courts | Regulation (EC) 593/2008 Art. 6(2); Regulation (EU) 1215/2012 Arts 17 to 19 |
| T12 | hosting services: content restrictions and moderation described; reporting route; reasons for restrictions; contact points | Regulation (EU) 2022/2065 Arts 11, 12, 14, 16, 17 |
| T13 | platforms with business users: grounds for suspension, notice for changes and termination, ranking | Regulation (EU) 2019/1150 Arts 3 to 5 |
| T14 | no link to the EU ODR platform | closed on 20 July 2025 under Regulation (EU) 2024/3228 |
| T15 | date and version; earlier versions available | evidence of content |
| T16 | SaaS and other cloud services: switching and erasure on request, notice of at most two months, transition of at most 30 calendar days, at least 30 calendar days to retrieve data, lists of exportable and excluded data, charges | Regulation (EU) 2023/2854 Arts 25, 29 |
| T17 | the same services: public page on formats, procedures and the jurisdiction of the infrastructure, named in the contract | Regulation (EU) 2023/2854 Arts 26, 28 |
| T18 | consumers: a trial that becomes a paid plan is explained with price and date before it starts | Directive 2011/83/EU Arts 6, 8(2); CJEU C-565/22 |
| T19 | AI features: people are told that they deal with AI; use of inputs for training is stated | Regulation (EU) 2024/1689 Art. 50(1), (5); GDPR Arts 5, 13 |
| T20 | AI agents: types of action, approval, limits, stop, log, and who answers for actions | contract law; no single provision, so describe the risk |
| T21 | marketplaces: who the contract is with, trader or private seller, split of duties, ranking | Directive 2011/83/EU Art. 6a |
| T22 | API: limits, and notice for breaking changes | contract law |
| T23 | beta or pilot: end date, export before deletion, no automatic paid plan | Directive 2011/83/EU Arts 8(2), 27 |

**Yardstick by product type.** The `terms-of-service` skill has a reference case for each type, drawn from several public documents and anonymous on purpose. If it is installed next to this skill, open the clause map that fits and read its "weak documents" column against the text you audit:

| Product | Case |
|---|---|
| B2B SaaS | `../terms-of-service/references/case-b2b-saas.md` |
| consumer app or subscription | `../terms-of-service/references/case-consumer-app.md` |
| AI assistant or agent | `../terms-of-service/references/case-ai-agent.md` |
| API or developer platform | `../terms-of-service/references/case-api-platform.md` |
| marketplace or two-sided platform | `../terms-of-service/references/case-marketplace.md` |
| free beta or pilot | `../terms-of-service/references/case-free-beta.md` |

Without that skill, lines T1 to T23 are enough for an audit. Never tell the founder that a clause is wrong only because the case has another one.

## 5. Processing agreement (B2B)

Present whenever the company processes personal data for its customers. It must cover (GDPR Art. 28(3)): subject matter and duration, nature and purpose, types of data and categories of people; processing only on documented instructions; confidentiality; security measures; conditions for sub-processors (Art. 28(2), (4)); help with people's requests; help with security, breach notification and impact assessments; deletion or return at the end; information and audits. Check the sub-processor list against the vendors observed. Use `data-processing-agreement` for a full review.

## 6. Legal notice

Content is national: see `references/country-mandatory-info.md`. For every country: the details equal the public register entry, and the notice is reachable from every page.

## 7. Points of collection

Where data is collected, the information must be there, not only in a document:

- every form links to the privacy notice at the point of collection (Art. 13: "at the time when personal data are obtained");
- consent boxes are unticked, one per purpose, with wording that names the purpose and the sender;
- marketing consent is not a condition of signup (GDPR Art. 7(4));
- the signup form does not ask for more than the purpose needs (Art. 5(1)(c));
- the newsletter confirmation and every marketing email carry an unsubscribe link.

## 8. Readability

Legal documents addressed to consumers and to people whose data is processed must be in plain and intelligible language (GDPR Art. 12(1); Directive 93/13/EEC Art. 5; Regulation (EU) 2022/2065 Art. 14(1)). Check:

- the language of the market, written natively, not a machine translation;
- headings that say what the section answers; tables for repeated structures;
- sentences a customer can act on: who, what, by when, how;
- no undefined jargon, no capitalised defined terms that are never defined, no cross-references to sections that do not exist;
- readable on a phone, with a table of contents for long documents;
- the same thing is called by the same name in every document.

Unclear terms are read against the company: readability findings are not cosmetic.
