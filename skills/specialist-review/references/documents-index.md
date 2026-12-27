# Which document of this collection goes to whom

Use it to complete the output of `review_pack.py`. The script guesses from folder names. This table corrects it. Other skills are named in backticks, their files without a path.

## 1. Documents by specialist

| Specialist | Documents | Made by |
|---|---|---|
| **company lawyer**, notary | heads of terms between founders, separation terms, trial agreement between possible founders | `founders-agreement`, `cofounder-conflict`, `cofounder-search` |
| | founders' agreement with exit clause, founder exit agreement | `founders-agreement`, `cofounder-conflict` |
| | choice of legal form, articles, first resolutions | `company-formation` |
| | annual resolutions, owner filings, compliance file | `corporate-compliance`, with the accountant |
| | sale or closure | `exit-or-shutdown` |
| **investment lawyer**, tax adviser | term sheet review, cap table | `cap-table-and-terms` |
| | draft term sheet, shareholders' agreement, deed of adherence | `cap-table-and-terms`, `shareholders-agreement` |
| | accelerator contract | `accelerator-selection`, `yc-application` |
| | statements in deck, application and data room | `pitch-deck`, `fundraising-strategy` |
| **employment lawyer**, payroll | contractor agreement | `first-hire`, `company-operating-system` |
| | offer, employment contract, handbook, staff privacy notice | `employment-documents` |
| | option plan, grant agreements, resolutions, with the tax adviser and the company lawyer | `employee-options` |
| **contract lawyer** | NDA, order form, SaaS agreement, service levels, pilot, statement of work, amendment | `b2b-contracts` |
| | special terms and comments on the other side's contract | `contract-review` |
| | partner agreement | `partnerships-and-expansion` |
| | AI agent annex, responsibility table | `ai-agent-liability` |
| **IT and consumer lawyer** | terms of service, terms for a beta | `terms-of-service` |
| | withdrawal, returns, refunds, complaints | `returns-and-refunds` |
| | checkboxes and consents, waiting list texts, order button | `consent-and-forms`, `waitlist`, `landing-page`, `brand-and-interface-copy` |
| | store texts and subscriptions | `app-store-launch` |
| **data protection lawyer** | privacy notice, record of processing | `privacy-policy`, `data-map-and-vendors` |
| | processing agreement, its annexes, a buyer's version | `data-processing-agreement` |
| | cookies and analytics | `cookie-consent`, `web-analytics` |
| | notice to the authority, letters to people | `incident-and-breach-response` (deadline: do not wait for a pack) |
| | interview and testimonial consent | `customer-interviews`, `honest-marketing` |
| **regulatory lawyer** | licence screening | `regulated-product-check` |
| | AI Act classification | `ai-act-check` |
| | declaration of conformity, vulnerability process | `cyber-resilience-act` |
| | switching and data access terms | `data-act-and-switching` |
| | accessibility statement | `accessibility-check` |
| **IP lawyer**, patent or trade mark attorney | assignment of rights, ownership table, trade mark plan, licence report | `ip-and-open-source` |
| **competition lawyer** | claims, comparisons, reviews, price reductions | `honest-marketing`, `marketing-channel` |
| **tax adviser** | tax questions, moving, founder's pay, VAT | `startup-taxes-europe` |
| | VAT and invoices at checkout | `payments-europe`, `pricing` |
| **accountant** | cash plan and unit economics before an investor or bank sees them | `runway-and-unit-economics` |
| | financial model | `financial-model` |
| | eligible costs and state aid history | `grants-and-programmes` |
| **insurance broker** | question list on the AI agent | `ai-agent-liability` |
| **security professional**, not a lawyer | request for a security review, answers in a buyer's questionnaire | `launch-readiness`, `security-questionnaire` |

If a skill has been added since, look at its section "When to bring in a specialist".

## 2. Briefs and question lists that already exist

Do not write these again. Fill the one of the skill, attach it, and put its most expensive questions into the brief.

| Skill | File in its assets |
|---|---|
| `terms-of-service` | lawyer-handoff.md |
| `privacy-policy` | lawyer-handoff.md |
| `regulated-product-check` | questions-for-lawyer.md |
| `company-formation` | adviser-brief.md |
| `first-hire` | lawyer-questions.md |
| `cap-table-and-terms` | lawyer-brief-template.md |
| `exit-or-shutdown` | lawyer-brief-template.md |
| `startup-taxes-europe` | accountant-questions.md |
| `contract-review` | lawyer-questions.md |
| `ai-agent-liability` | lawyer-questions.md, insurance-questions.md |
| `legal-docs-audit` | writes lawyer-brief.md into `startup/legal/audit/` |
| `b2b-contracts` | writes review-list.md beside the contract |

Review forms for a document of the **other** side: `cap-table-and-terms` (term sheet), `data-processing-agreement` (processing agreement), `accelerator-selection` (programme contract), `contract-review` (customer contract).

Technical, not legal: `launch-readiness` (review-request-template.md), `skill-authoring` (security-review-record.md). `review_pack.py` finds the filled files by their names.

## 3. Documents that depend on each other

Send them together, or the reviewer sees half the picture.

- terms, refund policy, order page, confirmation email
- B2B agreement, order form, service levels, processing agreement, AI annex
- privacy notice, vendor list, cookie list, processing agreements with suppliers
- founders' heads of terms, assignment of rights, articles, cap table
- term sheet, cap table, assignment of rights
- offer or contractor agreement, description of an ordinary working week, assignment of rights

`legal-docs-audit` finds contradictions between them. Run it **before** the review: a lawyer should not be paid to notice that two texts name different periods.
