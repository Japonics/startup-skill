# Eligibility screen, glossary and state-aid basics

Load this at step 1 of the workflow and whenever a programme's rules use a word from the glossary. This is general information: a signed declaration in a grant application has legal consequences, so an accountant or lawyer checks it before signature, and in doubt the founder asks the funder in writing and keeps the answer.

This file names the measure and the article and leaves out ceilings, rates and amounts, because they are amended. Open the article on EUR-Lex at the link given, take the version that applies today, and write the page and the day beside the figure before the founder signs anything that rests on it.

## Contents

1. The eight screening questions
2. SME status
3. De minimis aid
4. Undertaking in difficulty
5. Incentive effect: do not start before you apply
6. Aid intensity, own share and what the money may pay for
7. TRL
8. Glossary of grant terms
9. United Kingdom
10. Mistakes that cost the grant

## 1. The eight screening questions

Run these before looking at any programme. Each one removes whole groups of programmes.

| # | Question | Why it decides | Evidence to collect |
|---|---|---|---|
| 1 | Where is the company registered, and where does the work happen? | Almost every public programme funds a local establishment. EIC Pre-Accelerator takes only "widening" countries. | Register extract, address of the team |
| 2 | Does a company exist, since when, in which legal form? | Some programmes need no company yet (EXIST, aws Preseed, the Polish employment office grant) and are lost the day one is registered or soon after. Others set a minimum or maximum age. | Registration date, date of first revenue |
| 3 | Is it an SME once partner and linked enterprises are added? | A startup majority-owned by a large group is a large enterprise. | Cap table with every holder of 25% or more, the founders' other companies |
| 4 | How much de minimis aid has the single undertaking had in the last three years? | There is a ceiling per member state. Services and training count. | Aid certificates, register extract |
| 5 | Is the company an undertaking in difficulty? | Most state-aid schemes exclude it, with an exemption for young companies. | Last balance sheet: equity against share capital |
| 6 | Has any of the planned work started, been ordered or been paid for? | Costs before the application usually do not count and can void the aid. | Dates of contracts, orders, deposits |
| 7 | Who owns the technology? | Funders want freedom to operate. University results without a licence fail. | Assignment or licence agreements, employment and contractor clauses |
| 8 | Is there cash for the own share and for the months before the first payment? | A grant that covers part of the cost needs the rest from elsewhere, and reimbursement needs all of it up front. | Bank balance, investor letters, runway |

Two further questions apply to some founders only: is the founder registered as unemployed or on benefit (opens the personal start-up grants in pl, de, fr), and does a woman founder hold a top role and a real share (Women TechEU).

Record each answer as known, assumed or unknown in `assets/eligibility-screen.md`. An unknown on questions 3 to 6 is resolved before any writing starts.

## 2. SME status

Source: Annex to Commission Recommendation 2003/361/EC, https://eur-lex.europa.eu/eli/reco/2003/361/oj/eng . The General Block Exemption Regulation repeats the definition in its Annex I, and for block-exempted aid that annex is the binding text.

Art. 2 sorts companies into micro, small and medium by three measures: staff in annual work units, yearly turnover, balance sheet total. The staff ceiling must be met, plus one of the two money ceilings. Above the medium class a company is large. Read the nine figures in Art. 2 and give them to the script below.

How to count (Art. 3 to 6):

- **Autonomous**: nobody holds 25% or more of capital or votes, and the company holds no such stake elsewhere. Use the company's own figures.
- **Partner**: a holding of 25% to 50%. Add the partner's staff, turnover and balance sheet in proportion to the stake, using the higher of the capital and voting percentage (Art. 6(2)).
- **The partner's own group comes along**: first add 100% of every company linked to the partner, then apply the percentage (Art. 6(3)). A 30% holder with ten people of its own but a parent with a thousand brings in about three hundred. Skip a company only if the partner's consolidated accounts already contain it.
- **Linked**: majority of votes, the right to appoint or remove most of the board, dominant influence by contract, or sole control of a majority through a shareholders' agreement. Add 100% (Art. 3(3), Art. 6(2)), and the linked company's own partners in proportion (Art. 6(3)).
- **Investors that do not count as partners** even at 25% to 50%, as long as they are not linked: public investment corporations and venture capital companies, business angels up to a total investment set in the article, universities and non-profit research centres, institutional investors including regional development funds, and small local authorities (Art. 3(2)).
- **Through a person**: companies linked through one person or a group of persons acting jointly are linked when they operate in the same or adjacent markets (Art. 3(3)). A founder's other company in the same field is the usual case.
- **Public ownership**: 25% or more controlled by public bodies means the company is not an SME, whatever its size, apart from the investors listed above (Art. 3(4)). Run the script with `--public-25`.
- **Staff** are annual work units: full-time equivalents, including owner-managers and partners who work in the business. Apprentices and people on parental leave are left out (Art. 5).
- **Two-year rule**: crossing a threshold changes the class only if it happens in two consecutive accounting periods (Art. 4(2)). It protects against growth. Do not rely on it after a takeover by a large group: ask the funder in writing how it treats the change.
- **New company with no closed accounts**: a good-faith estimate made in the course of the financial year (Art. 4(3)).

Use `python3 scripts/sme_status.py` for the arithmetic, and the Commission's own self-assessment tool, linked at https://single-market-economy.ec.europa.eu/smes/sme-fundamentals/sme-definition_en , as a second check. Neither can judge who is "acting jointly".

Made-up example: a six-person startup, 60% owned by a 400-person group, is a large enterprise. The same startup with a venture fund at 30% and no other ties stays a micro enterprise.

## 3. De minimis aid

Small amounts of aid that the EU does not treat as state aid, as long as the total per recipient stays under a ceiling. Most national start-up grants and accelerator packages are de minimis aid; the call text says so.

Source: Regulation (EU) 2023/2831, https://eur-lex.europa.eu/eli/reg/2023/2831/oj/eng

- **Ceiling**: one amount per single undertaking and member state, in Art. 3(2). Read it at the link above and pass it to the calculator.
- **Window**: any period of three years. It rolls: on the day new aid is granted, look back three years.
- **Single undertaking**: all enterprises tied by a majority of voting rights, the right to appoint most of the board, dominant influence, or a voting agreement, including indirect ties (Art. 2(2)). A company the first one controls adds to the total. Two companies owned by the same private person are not automatically one undertaking under this article, but national practice differs: ask the funder.
- **What counts**: any form of aid, valued as gross grant equivalent: grants, subsidised advice, training, accelerator service packages, cheaper loans and guarantees (Art. 3 and 4). The day that counts is the day the legal right to the aid is conferred, not the payment day.
- **Excluded**: primary farming, fishery and aquaculture, aid tied to exports or to using domestic goods (Art. 1).
- **Stacking**: de minimis aid cannot be added to other state aid for the same eligible costs if the total passes the highest intensity allowed for those costs (Art. 5).
- **Register**: each grant is recorded in a central register, national or the EU's eAidRegister (Art. 6). Aid granted before the register began may be missing: the founder adds certificates by hand for the full three years.

| Country | Where to look up aid received | Note |
|---|---|---|
| pl | SUDOP, run by UOKiK: search by beneficiary | Farming and fishing are in a separate system |
| de | EU eAidRegister | Offices may still ask for a De-minimis-Erklärung: keep certificates |
| fr | The national state-aid platform of the economy ministry | Ask Bpifrance or the granting body if an entry is missing |
| nl | EU eAidRegister | A de-minimisverklaring may still be attached to applications |
| ee | National register kept by the Ministry of Finance | Ask the granting institution for the company total |
| uk | No EU rule: see section 9 | Keep every Minimal Financial Assistance letter |
| other | The Commission lists the options: https://competition-policy.ec.europa.eu/state-aid/aid-beneficiaries_en | Ask the granting body which register it writes to |

Run the `grant-glossary` tool with the founder's figures and the ceiling just confirmed. Over the limit means the programme is out, unless it is not de minimis aid at all. EIC grants are EU funding managed directly by the Commission and are not de minimis aid.

## 4. Undertaking in difficulty

Source: the General Block Exemption Regulation (GBER). There are two texts a scheme can rest on: Regulation (EU) No 651/2014 ("old") and its successor, Regulation (EU) 2026/2814 ("new"). The start of the new one, the correlation table and the note on transition are at https://competition-policy.ec.europa.eu/state-aid/gber-review_en . Schemes set up under the old text can run on for a transition period, so the date of the call does not settle the question. Look in the call text for the regulation number; if it is not there, ask the funder. Then use only that column below.

**The test** (new GBER Art. 2, point 16; old Art. 2(18)). A limited company is in difficulty when more than half of its subscribed share capital, share premium included, has disappeared through accumulated losses. Other triggers: collective insolvency proceedings or meeting the criteria for them, and rescue or restructuring aid still running. The new text lets quasi-equity that can absorb losses be added to equity.

**The exemption for young companies differs between the two texts, and it decides many startup cases:**

| | Old GBER (No 651/2014) | New GBER |
|---|---|---|
| Lost-capital test does not block | An SME that has existed for less than three years | An SME within five years of registration (Art. 1(5)(a)) |
| Innovative start-ups | No separate rule | Within ten years of registration (Art. 1(5)(b)) |
| Still blocks | Insolvency, unreturned rescue aid | The same |

An "innovative start-up" in the new text is an autonomous company of limited size, under ten years from registration, that is innovative by its R&D spending or by an external expert's evaluation (Art. 2, points 20 and 21).

Why it matters: a company that has spent investor money shows accumulated losses larger than half its share capital and fails the test on paper, even with cash in the bank. The founder asks the accountant for the calculation before applying, and before a capital increase if one would fix it. Individual programmes, EU ones included, may apply their own financial capacity check on top.

## 5. Incentive effect: do not start before you apply

Aid must change what the company does. So the written application has to reach the funder before work on the project starts (GBER Art. 6(2), in the old and the new text). The application names the company, describes the project with start and end dates, its location, its costs and the public funding needed.

"Start of works" is the first of: construction, the eligible activity itself, or the first legally binding commitment such as an order. Permits, feasibility studies and buying land do not count. The new GBER tolerates commitments below a small share of project cost; do not rely on it without the funder's written word, because a programme can be stricter.

In practice: no signed supplier contract, no order, no deposit and no hiring for the project before the date the rules allow. Each programme states its own start date for eligible costs. Tax reliefs that are a legal right work differently: there the law itself is the incentive.

## 6. Aid intensity, own share and what the money may pay for

Aid intensity is the share of eligible costs public money may cover. The GBER sets maximums; a programme may go lower. Read the rate in the article, for the type of work and the size class, and the programme's own rate in the call.

| Type of work | Where the maximum stands: new GBER | Old GBER |
|---|---|---|
| Industrial research | Art. 31(6), (7) | Art. 25(5), (6) |
| Experimental development, the lowest base rate | Art. 31(6), (7) | Art. 25(5), (6) |
| Mixed "applied research" | Art. 31(6), (7) | no such category |
| Feasibility study | Art. 31(6), (8) | Art. 25(5), (7) |

In every line medium enterprises get a supplement and small ones a larger one. Bonuses (collaboration, wide publication of results, assisted regions) add to it, up to an overall cap in the same article. Most software work is experimental development. There are separate articles for young enterprises and innovative start-ups (new Art. 28, old Art. 22), for projects with a Seal of Excellence (new Art. 32, old Art. 25a) and for innovation services to SMEs (new Art. 41, old Art. 28); their amounts are in the text.

Eligible R&D costs (new Art. 31(4), old Art. 25(3)): staff working on the project, instruments and equipment for the time used, contract research and licences bought at arm's length, project consultancy, and overheads, for which a flat rate is possible. Refundable VAT is not eligible (Art. 7). Costs need clear, specific and contemporary documents.

Horizon Europe programmes work differently: the work programme sets the funding rate, and lump sums are paid against completed work packages. **Combining** EU money with national aid for the same cost is limited by the most favourable rate in the applicable rules (new Art. 8(2)).

## 7. TRL

Technology readiness levels as used in Horizon Europe. The examples are made up and describe a mould sensor for warehouses.

| TRL | Meaning | Evidence an evaluator accepts | Example |
|---|---|---|---|
| 1 to 2 | Principle observed, concept described | Paper, sketch | An article and a drawing |
| 3 | Experimental proof of concept | Lab notebook, raw data | The sensor reacts to a sample on a desk |
| 4 | Validated in a laboratory | Dated test report with method and numbers | The whole device measures in a controlled chamber |
| 5 | Validated in a relevant environment | Test report from a site close to real use | A week in a friendly warehouse |
| 6 | Demonstrated in a relevant environment | Pilot report, ideally signed by the host | A month of continuous measurement |
| 7 | Prototype demonstrated in real operation | A customer's statement, usage logs | A customer uses it in daily work |
| 8 to 9 | Complete, qualified, proven in operation | Sales, certification, service records | You sell and service it |

Rules of use:

- "Starts at TRL 4" means TRL 3 is completed and proven.
- The level is judged for the final application, not for single components. A model that scores well on a public benchmark is not TRL 6 for a hospital.
- Claim the level you can prove with dated documents. Too high and the project is too mature for the call or the expert sees the tests never happened; too low and it looks unready.
- For software and AI, evidence is an evaluation with a fixed data set, method, baseline and date, then logs from a pilot with a named host.
- Software built from existing components with no technical uncertainty rarely fits the scale. That is a sign that research programmes are the wrong place, and a loan, a customer or an investor is the right one.

## 8. Glossary of grant terms

- **Eligible costs**: spending the programme contributes to. Everything else is paid by the company.
- **Own share (co-financing)**: the part of eligible costs the company pays. Ask whether the team's unpaid work counts: usually not.
- **Aid intensity**: the percentage of eligible costs the grant covers.
- **Pre-financing (advance)**: money paid before the work. **Reimbursement**: the company pays first and claims later, so it finances the whole cost for months.
- **Lump sum**: a fixed amount per completed work package, with no accounting for each invoice. Unfinished package, no payment.
- **Gross grant equivalent**: the value of a loan, guarantee or service expressed as if it were a grant.
- **Durability period**: time after the project during which the result must be kept in use and in the region. The grant agreement gives the length: ask for it before signing, because it also limits selling or moving the company.
- **Seal of Excellence**: a certificate for a proposal that scored above the threshold but was not funded.
- **PIC**: the participant number a company gets when it registers on the EU Funding and Tenders portal.
- **NCP**: National Contact Point, a free public adviser for Horizon Europe.
- **Widening country**: an EU or associated country with lower research and innovation performance, given extra access in Horizon Europe.
- **Operator**: an accelerator chosen by an agency to run a programme. The startup applies to the operator, not the agency.
- **Cut-off**: a date on which applications received so far are evaluated in a continuously open call.

## 9. United Kingdom

EU state-aid rules do not apply. The Subsidy Control Act 2022 does.

- **Minimal Financial Assistance**: a ceiling per enterprise over the elapsed part of the current financial year and the two before it, valued gross (s. 36). Read the current figure at https://www.legislation.gov.uk/ukpga/2022/23/section/36 . The granting body confirms the amount in writing: keep each confirmation.
- SME definitions follow each scheme's own text. Innovate UK states the size rules and intensity in each brief.
- SEIS counts other de minimis aid received in the three years up to the investment against its own limit (GOV.UK SEIS guidance).
- UK companies apply to Horizon Europe as an associated country; for the EIC Accelerator's equity part check the Commission's list of participating countries.

## 10. Mistakes that cost the grant

1. Counting only the company and forgetting a controlled sister company in the de minimis total.
2. Treating a free accelerator package or training as "not aid". The agreement states its value.
3. Signing an order or paying a deposit before the application date.
4. Taking an investment from a large company between application and signature and losing SME status.
5. Declaring a TRL with no dated test behind it.
6. Charging the same invoice to two grants. Double funding is forbidden everywhere.
7. Budgeting VAT the company can deduct.
8. Assuming the own share can be the founders' unpaid time.
9. Applying the difficulty test from the wrong GBER, in either direction.
