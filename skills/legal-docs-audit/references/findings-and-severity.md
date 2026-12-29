# Findings: severity, format, unfair terms, outdated markers

Not reviewed by a lawyer.

## 1. Three severities

| Severity | Use when | Typical examples |
|---|---|---|
| **Blocker** | the law is plainly broken today, or people are told something false about their data or money, or a consumer contract does not bind. Fix before the next launch, campaign or due diligence | trackers or marketing cookies before consent; no privacy notice where data is collected; vendors receiving personal data that no document names; a transfer based on Privacy Shield; no withdrawal information for consumer sales; a wrong order button; no processing agreement for customers' data; no legal notice in a country that requires one; another company's name left in the text; a regulated product with self-made documents |
| **Serious** | a mandatory element is incomplete, a clause is probably void or unfair, or two documents contradict each other | "as long as necessary" as the only retention statement; "partners" instead of recipients; a liability cap shown to consumers; terms changeable at any time; different deletion periods in policy and terms; a wrong supervisory authority; no record of accepted versions; a retention promise with no deletion routine |
| **Minor** | wording, order, dated references without legal effect, missing good practice | an old authority address; an ODR paragraph; a repealed act cited; no table of contents; inconsistent naming |

Rules for assigning:

1. When torn between two levels, ask what happens if nothing is done for six months. A complaint, a warning letter or a lost deal: at least serious.
2. Reality beats text: a perfect policy over a site that tracks before consent is a blocker.
3. Do not inflate. A report with twenty blockers is not read. If the documents are a copied template, say that once at the top and recommend a rewrite instead of listing every symptom.
4. Fines exist (for the transparency rules the ceiling is in GDPR Art. 83(5)), but do not sell fear: for a small company the realistic costs are a customer's complaint, a competitor's warning letter in Germany, a failed enterprise security review and a red flag in investor due diligence. Say which of these applies.

## 2. Finding format

```text
[ID] SEVERITY: one-line statement of the problem
Document and place: which document, section, or which page and element
Evidence: quoted passage, scanner line, screenshot name or code path; seen, stated or inferred
Provision: article and act
Why it matters: one sentence in the founder's terms
Fix: the exact change. For text: the replacement wording or "[GAP: decision needed]". For product: what to build or switch off
Needs a lawyer: yes or no, and the question to ask
```

IDs: `P` privacy, `K` cookies, `T` terms, `D` processing agreement, `N` legal notice, `X` cross-document, `R` reality, `L` language and readability. Number within the letter.

An exact fix means the founder could apply it without asking again. "Improve the retention section" is not a fix. "Replace 'as long as necessary' in section 6 with one line per situation; for the contact form: 12 months after the last message, then deletion [GAP: confirm that 12 months is what you want and that a deletion routine exists]" is.

Where the fix depends on a fact you do not have, write the gap and who can fill it. Never fill it with a plausible number.

## 3. Unfair and void terms to look for

| Red flag | Provision |
|---|---|
| liability excluded or capped towards consumers; excluded for death or injury | Directive 93/13/EEC Annex (a), (b) |
| liability excluded for intent (any audience) | pl Kodeks cywilny art. 473 § 2; de § 276(3) BGB; ee VÕS § 106(2) |
| "as is", "no warranties" towards consumers | Directive (EU) 2019/770 Arts 7, 8 |
| unilateral change of terms, service or price without a reason in the contract, notice and exit | Annex (j), (k), (l) |
| the company may terminate at will, the customer may not; no notice | Annex (f), (g) |
| automatic renewal with an early objection deadline; cancellation harder than signup | Annex (h); national rules |
| "no refunds" or loss of withdrawal "on login" for a subscription | Directive 2011/83/EU Arts 9, 14, 16 |
| court at the company's seat or arbitration imposed on consumers | Annex (q); Regulation (EU) 1215/2012 Art. 18 |
| foreign law chosen with no note that the consumer's home protection stays | Regulation (EC) 593/2008 Art. 6(2); CJEU C-191/15 |
| the company alone interprets the contract or decides conformity | Annex (m) |
| consent to marketing or to "processing" folded into accepting the terms | GDPR Art. 7(2), 7(4) |
| "by using the site you accept" as the only acceptance | no active act; evidence problem |
| AI agent: the user answers for every action, with no approval, limit, stop or log | Annex (b) for consumers; national law on standard terms for businesses |
| data deleted at once when the contract ends, or export refused or charged as a penalty | Regulation (EU) 2023/2854 Arts 13(5), 23, 25; Directive (EU) 2019/770 Art. 16 for consumers |
| suspension or removal of content with no reasons and no review | Regulation (EU) 2022/2065 Art. 17 |

An unfair term does not bind the consumer (Directive 93/13/EEC Art. 6). The fix is a fair clause, not a softer version of the same idea. Each of these goes on the lawyer's list for the national rule.

## 4. Outdated markers

Each one is a small finding by itself and a strong sign that nobody has maintained the document. The scanner flags most of the text markers automatically in the legal pages it reads; the rest need reading.

| Marker | What it means now |
|---|---|
| link to `ec.europa.eu/consumers/odr` or a paragraph about the ODR platform | the platform no longer exists (Regulation (EU) 2024/3228). Remove |
| "Privacy Shield", "Safe Harbor" | not a transfer mechanism. Check each US vendor on the Data Privacy Framework list, or rely on standard contractual clauses |
| standard contractual clauses "of 2010" or "of 2001" | replaced by Decision (EU) 2021/914; the old clauses no longer cover a transfer |
| "Directive 95/46/EC" as the governing law | replaced by the GDPR (Art. 94) |
| "§ 5 TMG", "§ 13 TMG", "TTDSG" (Germany) | now DDG and TDDDG |
| "art. 172 Prawa telekomunikacyjnego" (Poland, marketing) | art. 398 and 400 of Prawo komunikacji elektronicznej |
| "art. 173 Prawa telekomunikacyjnego" (Poland, cookies) | art. 399 and 400 of Prawo komunikacji elektronicznej |
| "GIODO", UODO at ul. Stawki 2 (Poland) | UODO; take the address from [its contact page](https://uodo.gov.pl/) |
| "art. 6-III LCEN" (France) | art. 1-1 LCEN |
| "Information Commissioner's Office" written out as the UK regulator | the body is called the Information Commission. The short form "ICO" alone is no finding: check the name on https://ico.org.uk/ |
| Universal Analytics (`UA-` identifiers), products that no longer exist | the vendor list is not maintained |
| "[Company Name]", "lorem ipsum", another company's name, a template vendor's footer | the document was never finished |
| a "last updated" date older than the product's last major change, or no date | review everything |
| no mention of AI features that the product advertises | policy and terms predate the feature |
| SaaS terms with no word on switching or export | Chapter VI of the Data Act (Regulation (EU) 2023/2854) was not considered |
| consumer terms with no word on the online withdrawal function | Directive 2011/83/EU Art. 11a was not considered. Check the national act of each customer country before you rate it |

## 5. What always goes to a lawyer

- every liability clause and every clause on the unfair-terms list;
- the withdrawal handling and the checkout texts for each country sold to;
- the controller and processor split, and the transfer mechanisms;
- legitimate interest used for anything beyond security and simple business contact;
- anything involving health, biometric or children's data, financial services, or automated decisions about people;
- every point marked "unchecked" that the audit relied on;
- any finding where the fix changes what the company promises customers in money or liability.

Brief the lawyer with the report, the evidence log and the documents. The cookbook builder `template-library` produces the brief text.

## 6. Stop conditions for the audit itself

If the product processes health data at scale, biometric data, children's data, or is a financial or other licensed service, say so in the first lines. Still deliver the factual part of the audit (what the site does, which documents exist, contradictions), because that saves the lawyer time. Do not rate the documents as acceptable and do not propose replacement legal text for the regulated parts.
