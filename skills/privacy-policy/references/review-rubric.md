# Review rubric for a privacy policy

Use in review mode on someone's existing policy, and on your own draft before handing it over. Each check has a severity, the provision behind it and the usual fix. A finding always quotes the passage and says what to write instead.

## Severities

| Severity | Meaning | What the founder does |
|---|---|---|
| **Blocker** | the document says something untrue, hides a processing, or lacks an item the GDPR requires and a regulator or customer would notice at once; or the case needs a lawyer before anything is published | fix before publishing or keep the old page down |
| **Serious** | a required item is vague or incomplete, or two documents contradict each other | fix within days; safe to publish meanwhile only if the statement is not false |
| **Minor** | wording, order, readability, missing nice-to-have | fix in the next edit |

A breach of Arts 12 to 22 falls in the higher fine tier of GDPR Art. 83(5), a fixed ceiling or a share of worldwide yearly turnover: read both there. Small companies rarely see fines of that kind. What they do see: a complaint from one annoyed user, a business customer's security questionnaire, and in Germany a warning letter from a competitor. Say this plainly instead of scaring the founder.

## A. Truth: does the policy match what happens

| # | Check | Severity | Provision |
|---|---|---|---|
| A1 | every situation found in the inventory, code or site has a row | Blocker if a whole situation is missing (analytics, AI, payments, a form) | Art. 13(1)(c), Art. 5(1)(a) |
| A2 | every vendor found in code, scripts or contracts is named or covered by a specific category | Blocker for vendors receiving customer data; Serious otherwise | Art. 13(1)(e) |
| A3 | no row describes processing that does not happen (copied template) | Serious | Art. 5(1)(a) |
| A4 | every form field appears in a data list | Serious | Art. 13(1)(c) |
| A5 | retention periods match what the system does (deletion jobs, backups, soft delete) | Blocker if the policy promises deletion that does not happen | Art. 5(1)(e), 13(2)(a) |
| A6 | "we do not" statements are true (no card data, no training, no selling, no tracking) | Blocker if false | Art. 5(1)(a) |
| A7 | trackers and non-essential cookies fire only after consent, as the policy says | Blocker if they fire before | national e-privacy rule; Art. 6 |
| A8 | the policy, terms, DPA and cookie list agree on vendors, periods and roles | Serious | consistency; Art. 5(2) |

## B. Completeness: Art. 13 and Art. 14

Run every item of `references/art-13-14-checklist.md`. Default severities:

| Missing or wrong | Severity |
|---|---|
| controller identity (legal name, address) | Blocker |
| purposes or legal basis for a situation | Blocker |
| legal basis present but not tied to purposes | Serious |
| legitimate interest not named | Serious |
| recipients only as vague categories | Serious |
| transfers outside the EEA not mentioned although they happen | Blocker |
| transfer mechanism missing or dead (Privacy Shield, Safe Harbour) | Serious |
| retention as "as long as necessary" | Serious |
| rights list incomplete, or no way to exercise them | Serious |
| withdrawal of consent missing where consent is used | Serious |
| complaint authority missing, wrong country or outdated address | Serious (missing), Minor (outdated address) |
| required or optional data and the consequence | Minor to Serious |
| automated decisions: silence | Minor; Blocker if the product makes such decisions |
| source of data not obtained from the person (Art. 14) | Serious |
| DPO contact where a DPO is mandatory | Blocker, and a lawyer |
| EU or UK representative where needed | Blocker, and a lawyer |

## C. Lawful basis quality

| # | Check | Severity |
|---|---|---|
| C1 | consent is not used where it cannot be freely given or is not needed (contact form, account, employees) | Serious |
| C2 | consent is separate from accepting the terms and not pre-ticked | Blocker if marketing consent is bundled or pre-ticked |
| C3 | contract is not stretched to marketing, analytics or "improvement" | Serious |
| C4 | legal obligation names the kind of law | Minor |
| C5 | marketing rows cite the national e-communications rule and respect it (soft opt-in only where the country allows) | Serious; Blocker if messages go out without the consent the country requires |
| C6 | special category data has an Art. 9(2) ground, or the policy says the product is not meant for it | Blocker if such data is core to the product: lawyer |
| C7 | children: an age limit and what happens below it, if children could plausibly sign up | Serious; Blocker and lawyer if the product targets children |

## D. Roles

| # | Check | Severity |
|---|---|---|
| D1 | where business customers enter data about their own people, the policy states the processor role and names the customer as controller | Blocker if the company presents itself as controller of customer content, or is silent |
| D2 | separate controllers (payment provider, sign-in provider, merchant of record) are described as such | Minor to Serious |
| D3 | the role statement matches the terms and the DPA | Serious |

## E. Form and currency

| # | Check | Severity |
|---|---|---|
| E1 | dated, with a version or change log | Serious if no date at all; Minor otherwise |
| E2 | reachable from every page and from every form; in apps before download | Serious |
| E3 | written in the language of the market | Serious |
| E4 | plain language: no "may" where a fact is known, no undefined jargon | Minor |
| E5 | no dead law: Directive 95/46/EC, repealed national acts, Privacy Shield, renamed regulators, old authority addresses | Serious for transfer mechanisms; Minor for names and addresses |
| E6 | no foreign-law filler (CCPA sections, "Do Not Track") unless the company really sells there | Minor |
| E7 | no placeholder left in (brackets, "Company Name", lorem ipsum) | Blocker |
| E8 | changes are announced through a real channel, not "check this page regularly" | Minor |
| E9 | UK users: a way to complain to the company, with acknowledgement within 30 days | Serious if the product targets the UK |

## F. Stop conditions: say this first

If any of these is true, the first line of the review says so, and the founder is sent to a lawyer before the document is changed:

- health, biometric or genetic data is processed as part of the product, or any special category at scale
- the product is aimed at children or knowingly used by them
- financial services, credit decisions, insurance, recruitment decisions or other automated decisions with significant effects
- large-scale tracking or profiling, location tracking, monitoring of employees
- a data breach has happened and the policy is being changed because of it
- a regulator, a court or a claimant's lawyer has written to the company

## Writing a finding

```text
[B-07] SERIOUS: retention is not stated for the contact form
Where: section 3, "We keep your data as long as necessary to handle your enquiry."
Why: Art. 13(2)(a) GDPR requires the period or criteria; WP260 rev.01 says this phrase is not enough.
Evidence: the support mailbox holds messages older than two years (founder, [date]).
Fix: "We keep your message while we handle it and for 12 months after our last reply, in case you come back to the same matter. Then we delete it." [GAP: confirm that old messages are really deleted]
Needs a lawyer: no.
```

Rules for findings:

- Quote the passage. A finding the founder cannot locate will not be fixed.
- One provision per finding, with the article. If you cannot name the provision, it is a style note, not a finding.
- The fix is the sentence to write, in the document's language, with gaps marked. Not "consider clarifying".
- Separate what you verified (code, site, contract) from what the founder told you and what you assume.
- Order the report by severity, then by where the passage appears.
- Count them at the top: "3 blockers, 6 serious, 9 minor. Not safe to publish as is."
- Close with the list of points a lawyer must confirm. It is never empty: at least the lawful basis choices, the transfer mechanisms and the retention periods go on it.

## What a review by this skill cannot establish

- whether the company's processing itself is lawful: the review covers the document and its match with what you could see
- anything in systems you were not shown
- how a national authority would rule on a contested point
- that the document is complete for countries whose layer you did not check

Write these limits into the report.

## Sources

- GDPR Art. 83: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679#art_83
- WP260 rev.01: https://www.edpb.europa.eu/system/files/documents/2023-09/wp260rev01_en.pdf
- EDPB Guidelines 05/2020 on consent: https://edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-052020-consent-under-regulation-2016679_en
