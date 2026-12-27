# What each document is, and which skill makes it

Load at step 5. The same list as `assets/documents.json`, which the script reads. Files are in the `assets/` folder of the skill named. A template `x.html` usually has a Polish version `x.pl.html`, drafted under Polish law, and an example with invented data. The English version is a base for a lawyer in an EU country, not a finished national document.

## Founders

| Document | Skill | Start from | First done |
|---|---|---|---|
| Founders' agreement | `founders-agreement` | founders-heads-of-terms.html, founders-agreement.html | nothing |
| Co-founder exit clause | `founders-agreement` | founders-agreement.html | Founders' agreement |
| Founder exit agreement | `cofounder-conflict` | founder-exit-agreement.html | nothing |

## Company

| Document | Skill | Start from | First done |
|---|---|---|---|
| Incorporation documents: articles, first resolutions, appointments, shareholder list | `company-formation` | articles-worksheet.html, shareholders-resolution.html, board-resolution.html, board-member-consent.html, share-register.html | nothing |
| Beneficial owner filing | `corporate-compliance` | beneficial-owners.html | Incorporation documents: articles, first resolutions, appointments, shareholder list |
| Contract between the company and a board member | `company-formation` | shareholders-resolution.html, founder-loan.html | Incorporation documents: articles, first resolutions, appointments, shareholder list |
| Legal compliance file: obligations, dates, evidence | `corporate-compliance` | compliance-file.html, annual-resolution.html, signing-authority.html, conflict-declaration.html, integrity-policy.html, whistleblowing-procedure.html, sanctions-check.html | Incorporation documents: articles, first resolutions, appointments, shareholder list |

## Rights and secrets

| Document | Skill | Start from | First done |
|---|---|---|---|
| NDA | `b2b-contracts` | nda.html | nothing |
| IP assignment | `ip-and-open-source` | ip-assignment.html | nothing |
| Trademark: search, filing, transfer to the company | `ip-and-open-source` | trademark-clearance.html, trademark-filing-brief.html, trademark-assignment.html, trademark-licence.html, ip-register.html | nothing |

## People

| Document | Skill | Start from | First done |
|---|---|---|---|
| Contractor agreement with transfer of rights | `first-hire` | contractor-agreement.html | nothing |
| Offer letter | `employment-documents` | offer-letter.html | nothing |
| Employment contract and information on conditions | `employment-documents` | employment-contract.html, employee-privacy-notice.html, employment-conditions.pl.html, non-compete.pl.html | Incorporation documents: articles, first resolutions, appointments, shareholder list |
| HR policy | `employment-documents` | staff-handbook.html | Employment contract and information on conditions |
| ESOP: plan, resolution, grant agreements | `employee-options` | option-plan.html, virtual-option-plan.html, grant-agreement.html, shareholders-resolution.html, board-resolution.html, employee-explainer.html, exercise-notice.html | Cap table |

## Product

| Document | Skill | Start from | First done |
|---|---|---|---|
| Terms of service | `terms-of-service` | example-terms-b2b-saas.md, example-terms-consumer-app.md, example-terms-ai-agent.md | Incorporation documents: articles, first resolutions, appointments, shareholder list |
| Privacy policy | `privacy-policy` | privacy-policy-outline.md, example-privacy-policy-ai-saas.md | nothing |
| Data processing agreements with suppliers and customers | `data-processing-agreement` | dpa.html | nothing |
| Withdrawal, refunds and complaints | `returns-and-refunds` | model-withdrawal-form.md | Terms of service |
| Contract with business customers | `b2b-contracts` | order-form.html, saas-agreement.html, pilot-agreement.html, sla.html | IP assignment |
| AI Act classification | `ai-act-check` | classification-one-page.md | nothing |

## Shares and money

| Document | Skill | Start from | First done |
|---|---|---|---|
| Cap table | `cap-table-and-terms` | cap-table.example.json, cap-table-statement.html | Incorporation documents: articles, first resolutions, appointments, shareholder list |
| Pitch deck | `pitch-deck` | deck-outline-template.md | nothing |
| Financial model | `financial-model` | financial-model-template.md | nothing |
| Term sheet | `cap-table-and-terms` | term-sheet.html | Cap table, IP assignment |
| Shareholders' agreement | `shareholders-agreement` | shareholders-agreement.html, deed-of-adherence.html | Cap table, IP assignment |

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
