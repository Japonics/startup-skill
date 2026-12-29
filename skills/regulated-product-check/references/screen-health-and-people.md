# Screen: health, food, children, work, advice, gambling

Not yet reviewed by a lawyer. "Cookbook" means the cookbook article; "pointer" means the law is named for the specialist: open it before you rely on it.

## Contents

1. Medical software and devices
2. Healthcare and telemedicine
3. Health data
4. Children
5. Food supplements, food and cosmetics
6. Recruitment, temporary work and platform work
7. Legal, tax and other reserved advice
8. Gambling and prize games
9. Education

## 1. Medical software and devices

**Trigger.** Any statement, in the product, the website, the app store listing or a pitch, that the software diagnoses, prevents, monitors, predicts, gives a prognosis for, treats or alleviates a disease, injury or disability in individual people. Intended purpose is what the manufacturer says. "Note your mood" and "detect depression" are two different products with the same code (cookbook).

**Regime.** Regulation (EU) 2017/745 on medical devices (MDR); Regulation (EU) 2017/746 for in vitro diagnostics. Guidance: MDCG 2019-11 on qualification and classification of software: take the newest revision from the Commission's page of [MDCG documents](https://health.ec.europa.eu/medical-devices-sector/new-regulations/guidance-mdcg-endorsed-documents-and-other-guidance_en).

**Is it medical device software? The guidance's steps, in our words:**

1. Is it software, a set of instructions that processes input data and creates output data?
2. Is it a device listed in Annex XVI, an accessory to a medical device, or software that drives or influences a hardware device? Then it falls under the Regulation by that route.
3. Does it act on data beyond storage, archival, communication, simple search or lossless compression? If it only does those, it is not medical device software.
4. Is the action for the benefit of individual patients? Software for populations, statistics or administration is not.
5. Does it have a medical purpose listed in the definition of a medical device (MDR Art. 2(1))? If yes, it is medical device software.

**Class** (MDR Annex VIII, Rule 11, as set out in the guidance):

| What the software does | Class |
|---|---|
| Provides information used to take decisions with diagnostic or therapeutic purposes | IIa |
| Such decisions may cause death or an irreversible deterioration of health | III |
| Such decisions may cause a serious deterioration of health or a surgical intervention | IIb |
| Monitors physiological processes | IIa |
| Monitors vital physiological parameters where variations could result in immediate danger to the patient | IIb |
| All other software | I |

From class IIa upward a notified body assesses conformity before CE marking. That means a quality management system, clinical evaluation and technical documentation: typically a year or more and a budget to match. Ask a regulatory consultant for figures. We state none.

**Reform.** The EU is revising the medical device rules; check where the procedure stands on EUR-Lex. Until a new text is in force, the current rules apply.

**Usually outside** (cookbook, with our examples): appointment booking; step counting and general fitness; a diary without interpretation; a library of general health information; storage and display of records without analysis. Each can cross the line with one feature or one sentence.

**AI.** Medical device software that needs a notified body is also high-risk under the AI Act (Art. 6(1)); `ai-act-check` has the way to read the current date.

**Regulators.** pl: the Office for Registration of Medicinal Products, Medical Devices and Biocidal Products (URPL). de: BfArM, which also assesses reimbursed health apps (DiGA). fr: ANSM. nl: the Health and Youth Care Inspectorate (IGJ). ee: the Health Board (Terviseamet). uk: MHRA; a separate system, registration with the MHRA, and a foreign manufacturer needs a UK responsible person (cookbook). Links are in `routes-and-regulators.md`.

**Routes.** Limit the intended purpose to what the product does and remove medical claims; build on a CE-marked component from a manufacturer who carries the conformity work; become a manufacturer; start in a research setting under clinical investigation rules.

**First call.** A regulatory affairs consultant with software experience, for a written qualification and classification opinion. Bring: the intended purpose statement, every claim, the screenshots, the algorithm's inputs and outputs.

**Y Combinator's advice** to biotech founders about the US regulator applies in spirit: think about the regulatory path once the technology might work; prepare your experiments, indications, comparable products and the pathway you believe applies before hiring a consultant for a specific outcome; investors want a clear regulatory story. In Europe the counterpart is a notified body, not an agency meeting, and notified body capacity is a real constraint: ask for lead times.

## 2. Healthcare and telemedicine

**Trigger.** Clinicians diagnose, treat or advise individual patients through the product; the company employs or contracts them; prescriptions are issued.

**Regime.** National. An online consultation is still healthcare, and who may provide it, after what registration, is set country by country (cookbook). Professional rules (medical chambers) add limits on advertising and remote treatment.

**What decides it.** Is the company the provider of care, or does it connect a patient with an existing registered provider who contracts with the patient?

**Regulators.** pl: providing care needs entry in the register of entities carrying out medical activity (cookbook). de, fr, nl, ee: the health ministry or inspectorate and the professional chambers: ask. uk: the Care Quality Commission registers providers in England.

**Routes.** Marketplace for registered providers who contract directly with patients; partnership with a registered clinic; own registration.

## 3. Health data

**Trigger.** Anything about a person's physical or mental health, including that someone booked a psychologist, mood entries, cycle tracking, simple notes (cookbook).

**Regime.** GDPR Art. 9: processing is prohibited unless a condition in Art. 9(2) applies, such as explicit consent or provision of health care under professional secrecy. Art. 35: an impact assessment is likely required. National health-record laws and professional secrecy add rules. The European Health Data Space Regulation (EU) 2025/327 applies in stages: read its last article (pointer).

**Routes.** Collect less; keep it on the device; explicit consent with a clear separate statement; processors in the EEA; no health data in advertising tools or analytics. `privacy-policy` and `data-processing-agreement` do the work.

**Regulator.** The data protection authority.

## 4. Children

**Trigger.** The service is aimed at under-18s, or is likely to be used by them (games, learning, social features, anything popular with teenagers).

**Regime.**

- GDPR Art. 8: where consent is the legal basis for an online service offered directly to a child, it is valid from the age of 16; member states may lower this to no less than 13. Below the age, a holder of parental responsibility consents. Check the age in each country served.
- Digital Services Act, Regulation (EU) 2022/2065, Art. 28: online platforms accessible to minors take measures for their privacy, safety and security and do not show them advertising based on profiling (pointer).
- Unfair commercial practices law: direct exhortations to children to buy are banned (pointer).
- uk: the ICO's Age appropriate design code, and the Online Safety Act 2023 (pointer).
- AI Act Art. 5(1)(b): exploiting vulnerabilities due to age is prohibited.

**What decides it.** The audience in fact, not the terms' "18+" line; the legal basis; what is shown and sold to minors.

**Routes.** Design for adults and gate with more than a checkbox; parental consent flows; no profiling-based advertising; high-privacy defaults.

**Regulators.** Data protection authority; the Digital Services Coordinator; consumer authority.

## 5. Food supplements, food and cosmetics

**Trigger.** Someone eats, drinks or applies the product.

**Food supplements.** Directive 2002/46/EC (Commission page): harmonised lists of vitamins and minerals and their permitted forms (Annexes I and II); labelling rules; maximum levels are national as long as the EU has set none: the Commission's page says so or gives them; a member state may require notification when the product is placed on its market (Art. 10). Notifying one country does not settle another (cookbook). Other substances (botanicals, amino acids) are largely national.

| Code | Where to notify or ask (cookbook) |
|---|---|
| pl | Chief Sanitary Inspectorate (GIS), label in Polish |
| de | BVL, even if already notified elsewhere |
| fr | Compl'Alim, when first placed on the market |
| nl | Rules collected on Business.gov.nl; NVWA answers questions |
| ee | Agriculture and Food Board (PTA), label in Estonian |
| uk | Register as a food business with the local authority; separate system |
| other | The Commission keeps the list of competent authorities |

**Claims.** Health and nutrition claims on food are limited to those authorised under Regulation (EC) No 1924/2006; claims to prevent, treat or cure a disease are not allowed for food at all (pointer). This is where supplement startups get into trouble, on websites and through influencers.

**Food generally.** Food business registration with the local authority, hygiene rules, labelling under Regulation (EU) No 1169/2011, and novel food authorisation for ingredients without a history of consumption in the EU before 15 May 1997 (pointer).

**Cosmetics.** Regulation (EC) No 1223/2009: a responsible person in the EU, a product safety report, notification in the EU portal before placing on the market (pointer). The UK has its own portal.

**Borderline.** A product presented as treating disease can be a medicine by presentation, whatever its ingredients.

**First call.** The national food authority's guidance page, then a food-law consultant for the label and claims.

## 6. Recruitment, temporary work and platform work

**Trigger.** The company places candidates with employers for a fee; employs workers and hires them out; organises and pays work through an app; screens or ranks candidates.

**Regime.**

- Employment agencies and temporary work agencies are registered or licensed nationally in several countries, among them Poland (register of employment agencies) and Germany (permit for hiring out workers). Pointer: confirm the current requirement with the labour authority.
- Directive 2008/104/EC on temporary agency work: equal treatment (pointer).
- Directive (EU) 2024/2831 on platform work: a presumption of employment and rules on algorithmic management, applied through national laws (pointer: confirm transposition in the country).
- AI Act Annex III point 4: recruitment and worker management systems are high-risk; when the duties start is for `ai-act-check`.
- GDPR and national employment data rules for candidate data.

**What decides it.** Who is the employer; who pays the worker; whether the platform sets price, allocates tasks and sanctions.

**Routes.** Job board without placement; software for agencies; registration as an agency; an employer-of-record partner.

## 7. Legal, tax and other reserved advice

**Trigger.** The product gives an individual person advice on their case in a field reserved to a profession, drafts documents for a specific case, or represents them.

**Regime.** National. Germany reserves out-of-court legal services under the Rechtsdienstleistungsgesetz; France reserves legal consultation and drafting to regulated professions; England and Wales reserve only listed activities under the Legal Services Act 2007; tax advice is reserved in Germany and Poland; medical advice is healthcare (section 2). All pointers: confirm with the bar or chamber.

**What decides it.** General information and document templates are usually allowed; individual assessment of a specific case usually is not, without a qualified professional who takes responsibility.

**Routes.** Software for professionals; a platform connecting clients with professionals who advise under their own name; clear general-information framing with no case assessment; in Germany, registration for the limited areas the act allows.

**Also.** Professional rules restrict fee-sharing and referral payments: check before designing the business model.

## 8. Gambling and prize games

**Trigger.** Users pay a stake (money, or something bought with money) for a chance to win something of value, and the outcome depends at least partly on chance. Loot boxes, paid prize draws, fantasy sports and skill games with entry fees sit near the line.

**Regime.** There is no sector-specific EU law on gambling services; member states regulate, some with licences and some with monopolies (Commission). A licence in one country gives no right to offer in another. Free prize promotions fall under consumer and promotion law, which also differs by country.

**Regulators.** pl: Ministry of Finance. de: Gemeinsame Glücksspielbehörde der Länder. fr: ANJ. nl: Kansspelautoriteit. ee: Tax and Customs Board. uk: Gambling Commission. Links are in `routes-and-regulators.md`.

**Routes.** Remove the stake or the prize of value; make the outcome depend on skill alone, and have that tested by a lawyer; license per country; a licensed operator as partner.

**Do not** launch across the EU on one country's licence.

## 9. Education

Regulated when the company awards recognised diplomas or professional qualifications; usually not when it runs courses with its own certificate (cookbook). National ministries decide: ask. Proctoring and grading by AI are Annex III areas under the AI Act.
