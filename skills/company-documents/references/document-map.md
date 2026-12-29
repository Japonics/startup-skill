# What each document is, and which skill makes it

Load at step 5. The tables are printed by `python3 scripts/documents.py map` from `assets/documents.json`, which the report reads too. Files are in the `assets/` folder of the skill named. "Polish version" means templates `x.pl.html` drafted under Polish law; their names are in `files_pl`. The English version is a base for a lawyer in an EU country, not a finished national document. Every template comes with an example that holds invented data.

## Founders

| Document | Skill | Start from | Polish version | First done |
|---|---|---|---|---|
| Founders' agreement | `founders-agreement` | founders-heads-of-terms.html, founders-agreement.html | yes | nothing |
| Co-founder exit clause | `founders-agreement` | founders-agreement.html | yes | Founders' agreement |
| Founder exit agreement | `cofounder-conflict` | separation-heads.html, founder-exit-agreement.html | yes | nothing |
| Trial agreement with a possible co-founder | `cofounder-search` | trial-agreement.html | no | nothing |

## Company

| Document | Skill | Start from | Polish version | First done |
|---|---|---|---|---|
| Incorporation documents: articles, first resolutions, appointments, shareholder list | `company-formation` | articles-worksheet.html, shareholders-resolution.html, board-resolution.html, board-member-consent.html, share-register.html | yes | nothing |
| Registrations: tax, VAT, e-invoices, official mailbox, identity checks | `company-formation` | the lists of the skill | no | Incorporation documents: articles, first resolutions, appointments, shareholder list |
| Beneficial owner filing | `corporate-compliance` | beneficial-owners.html | yes | Incorporation documents: articles, first resolutions, appointments, shareholder list |
| Contract between the company and a board member | `company-formation` | shareholders-resolution.html, founder-loan.html | yes | Incorporation documents: articles, first resolutions, appointments, shareholder list |
| Legal compliance file: obligations, dates, evidence | `corporate-compliance` | compliance-file.html, annual-resolution.html, signing-authority.html, conflict-declaration.html, integrity-policy.html, whistleblowing-procedure.html, sanctions-check.html | yes | Incorporation documents: articles, first resolutions, appointments, shareholder list |

## Rights and secrets

| Document | Skill | Start from | Polish version | First done |
|---|---|---|---|---|
| NDA | `b2b-contracts` | nda.html | yes | nothing |
| IP assignment | `ip-and-open-source` | ip-assignment.html | yes | nothing |
| Trademark: search, filing, transfer to the company | `ip-and-open-source` | trademark-clearance.html, trademark-filing-brief.html, trademark-assignment.html, trademark-licence.html, ip-register.html, trademark-coexistence.html | yes | nothing |

## People

| Document | Skill | Start from | Polish version | First done |
|---|---|---|---|---|
| Contractor agreement with transfer of rights | `first-hire` | contractor-agreement.html | yes | nothing |
| Offer letter | `employment-documents` | offer-letter.html | yes | nothing |
| Employment contract and information on conditions | `employment-documents` | employment-contract.html, employee-privacy-notice.html, contract-amendment.html | yes | Incorporation documents: articles, first resolutions, appointments, shareholder list |
| HR policy | `employment-documents` | staff-handbook.html | yes | Employment contract and information on conditions |
| ESOP: plan, resolution, grant agreements | `employee-options` | option-plan.html, virtual-option-plan.html, grant-agreement.html, shareholders-resolution.html, board-resolution.html, employee-explainer.html, exercise-notice.html | yes | Cap table |

## Product and customers

| Document | Skill | Start from | Polish version | First done |
|---|---|---|---|---|
| Terms of service | `terms-of-service` | example-terms-b2b-saas.md, example-terms-consumer-app.md, example-terms-ai-agent.md | no | Incorporation documents: articles, first resolutions, appointments, shareholder list |
| Privacy policy | `privacy-policy` | privacy-policy-outline.md, example-privacy-policy-ai-saas.md | no | nothing |
| Data processing agreements with suppliers and customers | `data-processing-agreement` | dpa.html | yes | nothing |
| Withdrawal, refunds and complaints | `returns-and-refunds` | model-withdrawal-form.md, withdrawal-function.html | no | Terms of service |
| Contract with business customers | `b2b-contracts` | order-form.html, saas-agreement.html, pilot-agreement.html, design-partner-letter.html, statement-of-work.html, sla.html, amendment.html | yes | IP assignment |
| Changes to a large customer's contract | `contract-review` | special-terms.html | no | nothing |
| Security overview for customers | `security-questionnaire` | information-security-overview.html | no | nothing |
| Contract with a reseller, agent or referral partner | `partnerships-and-expansion` | partner-agreement.html | no | nothing |
| Permission to use a customer's name, logo or words | `honest-marketing` | testimonial-permission.html | yes | nothing |
| Data Act annex: switching and access to data | `data-act-and-switching` | switching-annex.html | no | Terms of service |
| Cyber Resilience Act: scope, file and declaration | `cyber-resilience-act` | declaration-of-conformity.html | no | nothing |
| Annex on what the AI agent may do | `ai-agent-liability` | ai-agent-annex.html | no | nothing |
| AI Act classification | `ai-act-check` | classification-one-page.md | no | nothing |
| Plan for a data breach or outage | `incident-and-breach-response` | incident-plan.html, first-hour-card.html, processor-notice.html, authority-notification.html, letter-to-people.html | yes | nothing |

## Shares and money

| Document | Skill | Start from | Polish version | First done |
|---|---|---|---|---|
| Cap table | `cap-table-and-terms` | cap-table-template.md, cap-table.example.json, cap-table-statement.html | yes | Incorporation documents: articles, first resolutions, appointments, shareholder list |
| Pitch deck | `pitch-deck` | deck-outline-template.md, deck.example.md | yes | nothing |
| Financial model | `financial-model` | financial-model-template.md, model.example.json | yes | nothing |
| Term sheet | `cap-table-and-terms` | term-sheet.html | yes | Cap table, IP assignment |
| Shareholders' agreement | `shareholders-agreement` | shareholders-agreement.html, deed-of-adherence.html | yes | Cap table, IP assignment |

## What founders ask for under another name

| They say | They usually mean |
|---|---|
| certificate of incorporation, bylaws | the articles and the register extract. The US pair does not exist here |
| stock option plan, ISO, 409A, 83(b) | US tax terms. In Europe: `employee-options`, by country |
| at-will contract | does not exist in EU employment law. Notice, reason and form are set by national law |
| vesting agreement | a clause of the founders' or shareholders' agreement, in the form of a share transfer |
| SAFE | a US instrument. European versions and convertible loans: `cap-table-and-terms` |
| legal pack, compliance docs | the compliance file, sorted by size and activity: `corporate-compliance` |
| data room | the signed set plus an index: `fundraising-strategy` |

## Not covered by a template

- the articles themselves: the notary, the state form or the lawyer makes them from the worksheet;
- a dismissal letter: the reason, form and date are too easy to get wrong. `employment-documents` says what to clarify with the lawyer first;
- a contract for work between the company and a board member: tax and social insurance decide the type first. `company-formation` explains it;
- a share purchase agreement for the sale of the company: `exit-or-shutdown` prepares the talk;
- a full investment agreement of a fund: the fund's lawyers write it, `shareholders-agreement` helps to read it.
