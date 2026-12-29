# Lawful bases: choosing one per purpose

Open the text behind each rule before you rely on it (links here and in `official-sources.md`), check that it applies today, and write the page and the day into the result. Not reviewed by a lawyer.

Each purpose in the inventory needs exactly one basis from GDPR Art. 6(1), named with its letter. One situation often has several purposes and so several bases: a waitlist signup can involve consent (the emails), pre-contract steps (the promised discount), legal duty or legitimate interest (keeping proof of the consent). Write them separately. A row that says "Art. 6(1)(a), (b) and (f)" without saying which purpose goes with which letter fails review.

The basis is chosen before the processing starts and cannot be swapped later because the first choice became inconvenient. If consent is withdrawn, the processing that relied on it stops. That is why a wrong "consent" is the most expensive mistake in this file.

## The six bases

| Letter | Basis | Fits | Does not fit |
|---|---|---|---|
| 6(1)(a) | Consent | newsletters and other marketing messages to people who are not customers; non-essential cookies and trackers; optional profile fields used for marketing; publishing a testimonial with a name | anything the service cannot work without; anything where refusing has a cost; employees (EDPB 05/2020 para 21: imbalance of power) |
| 6(1)(b) | Contract, or steps before a contract at the person's request | creating and running the account; delivering the paid service; billing; support; answering a request for a quote; honouring a promised discount | marketing; analytics; "improving the service"; anything the person would be surprised to find in the contract. The contract must be with the person, not with their employer |
| 6(1)(c) | Legal obligation | keeping invoices and accounting records; answering lawful requests from authorities; keeping records the law requires | "it is good practice". Name the law |
| 6(1)(d) | Vital interests | emergencies | ordinary products: almost never |
| 6(1)(e) | Public task | public bodies | private startups: almost never |
| 6(1)(f) | Legitimate interests | security logs; preventing fraud and abuse; answering business enquiries; defending legal claims; product analytics without tracking across sites where national e-privacy law allows it; contacting an existing customer about the service | intrusive profiling or tracking across sites (EDPB 1/2024 para 119: very unlikely to pass the balance); anything e-privacy law puts behind consent, which comes first (paras 113 to 116) |

## Consent: the conditions that make it valid

From GDPR Art. 4(11), Art. 7 and EDPB Guidelines 05/2020 (version 1.1):

- **Freely given.** Not bundled with acceptance of the terms and not a condition of a service that does not need it (Art. 7(4), para 26). Refusing or withdrawing costs the person nothing (para 46).
- **Specific and granular.** One consent per purpose (para 44). Waitlist news and a general newsletter are two purposes.
- **Informed.** Who asks, for what, and that it can be withdrawn.
- **Unambiguous act.** No pre-ticked boxes; silence, inactivity, scrolling or simply continuing to use the service is not consent (paras 79 and 86).
- **Provable.** The controller must be able to demonstrate it (Art. 7(1)). Record when, how and what wording was shown (paras 104 to 108). After the processing ends, keep the proof only as long as a legal duty or possible claims require.
- **As easy to withdraw as to give** (Art. 7(3), paras 113 to 117). One click in, one click out.
- **No fixed lifetime.** The guidelines set none. It depends on context and expectations, and refreshing at sensible intervals is best practice (paras 110 to 111).
- **Children.** Where consent is the basis for an online service offered directly to a child, a parent must give or authorise it below the national age: 16 in the GDPR, which a country may lower to 13 (Art. 8). See `references/country-layer.md`.

What a good policy says about consent, in every careful policy we read: what exactly is recorded as proof (date, IP address, version of the consent wording), that signup is confirmed by a link in an email before any other message is sent (double opt-in), what happens to unconfirmed signups and after how many days, each way to withdraw, and how long the proof is kept after withdrawal and why.

Double opt-in is not named in the GDPR. It is the usual way to meet Art. 7(1) for email, and German practice expects it. Describe it if the product does it. Do not describe it if it does not.

## Contract: the necessity test

The question is whether the service this person asked for can be delivered without this processing. If yes, it is not contract. Typical overreach:

- "Personalised offers" as part of the contract: no, that is marketing.
- "Service improvement" and analytics: no, legitimate interest or consent.
- Fraud checks: usually legitimate interest, sometimes legal obligation.
- An employee using an account the employer pays for: the contract for the service is with the employer. If the employee accepts terms of their own (some products let each invited user conclude a free account contract), contract can work for the account data. Otherwise use legitimate interest of the company and the employer, and say so.

## Legal obligation: name the law

Write the duty and where it comes from in words a reader understands, then the article: "we keep invoices because tax and accounting law requires it (Art. 6(1)(c) GDPR)". The retention period follows the same law. See `references/retention-periods.md`.

Keeping proof of consent can be framed as the accountability duty of Art. 5(2) and Art. 7(1) while the consent is live, and as legitimate interest in defending claims after withdrawal. Careful policies make exactly this split. Have the lawyer confirm the framing for the founder's country.

## Legitimate interests: the three-step test

EDPB Guidelines 1/2024 (version 2.0) give three cumulative conditions (para 6):

1. **A legitimate interest**: lawful, clearly stated, real and present, not speculative.
2. **Necessity**: no equally effective and less intrusive way.
3. **Balance**: the person's interests and rights do not take precedence, counting the impact, what they would reasonably expect and the safeguards in place.

Do the assessment and write it down before the processing starts (para 7). It is not a fallback for when nothing else fits (para 9).

In the policy (Art. 13(1)(d), paras 65 to 66): state that the basis is Art. 6(1)(f) and name the specific interest in the same sentence. "Our legitimate interest" with nothing after it fails. It is advisable to add that information from the balancing test is available on request. And tell people about the right to object clearly and apart from other information (Art. 21(4)).

A short written test per legitimate-interest row goes into `startup/legal/privacy/legitimate-interest-notes.md`: the interest, why nothing milder works, what the person would expect, what protects them (short retention, no sharing, opt-out). Four lines per row are enough for a small company.

## Special categories (Art. 9) and criminal data (Art. 10)

Art. 9(1) covers data revealing racial or ethnic origin, political opinions, religious or philosophical beliefs, trade union membership, genetic data, biometric data used to identify a person, health data, and data about sex life or sexual orientation. Processing is forbidden unless an Art. 9(2) exception applies as well as an Art. 6 basis. The ones a startup meets: explicit consent (a), employment and social security law (b), data the person has manifestly made public (e), legal claims (f), health care under professional secrecy (h).

Rules for this skill:

- If special category data is the purpose of the product, or processed at scale, stop and send the founder to a lawyer before drafting. See "When to bring in a specialist" in SKILL.md.
- If it can only arrive by accident (a user types a diagnosis into a free-text field, a support screenshot), say in the policy that the product is not meant for it and ask people not to enter it. In a B2B product, say where the customer may enter it and that the customer needs its own Art. 9(2) ground. Careful B2B products do this and also keep such fields away from AI features and from message content.
- Inferred data counts. A booking for a specific medical treatment, a dietary flag, a note about pregnancy are health data.

## Automated decisions (Art. 22)

A decision made solely by automated means with a legal or similarly significant effect on the person (refusing credit, rejecting a job applicant, blocking an account for good, setting a personal price that matters) is allowed only when necessary for a contract, authorised by law, or based on explicit consent, and for the first and third the person can get a human to look, give their view and contest (Art. 22(3)). The policy must describe the logic, the significance and the consequences (Art. 13(2)(f)).

If nothing of the kind happens, say so in one sentence. If an automated filter exists with a milder effect (spam scoring, a content check that a human can override), describe what it checks and how to get a human review. Do not write "no automated decisions" next to a feature that blocks accounts automatically.

## Marketing messages: two laws at once

An email or SMS with marketing content needs a GDPR basis for using the address and must also satisfy the national rule that implements the ePrivacy Directive. The second is usually stricter and differs per country, including whether business addresses are covered and whether existing customers can be mailed without consent. The table is in `references/country-layer.md`. Cite both in the row.

Two routes, and only two:

| Route | What the row says | When |
|---|---|---|
| Consent | GDPR Art. 6(1)(a) and the national provision | always possible; the only route in Poland (art. 398, companies included) and for people who bought nothing |
| Existing customers (soft opt-in) | the national version of ePrivacy Art. 13(2) alone. No Art. 6(1)(f) next to it and no balancing note: where all conditions of Art. 13(2) are met, Art. 6(1) does not apply on top (GDPR Art. 95, [CJEU C-654/23](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62023CJ0654)) | the country has the exception and every condition holds: address obtained in a sale, similar own products, easy opt-out at collection and in each message |

The rest of the GDPR stays in both routes: the person is told, can object at any time (Art. 21(2) and (3)), and the suppression entry has its own basis. Conditions, countries and the limits of the judgment are in `consent-and-forms`.

## Typical mistakes, with the fix

| Mistake | Why it is wrong | Fix |
|---|---|---|
| Consent box "I agree to the processing of my data" on a contact form | consent is not needed to answer a message and can be withdrawn mid-conversation | legitimate interest or pre-contract steps, with a short notice under the form |
| Consent to the privacy policy at signup | a policy is information, not something to agree to | "I have read" at most; acceptance belongs to the terms |
| One basis for the whole policy | hides which purpose relies on what | one basis per purpose row |
| Contract as the basis for analytics or marketing | fails the necessity test | legitimate interest with a balancing note, or consent |
| Legitimate interest without naming it | breaches Art. 13(1)(d) | name the interest in the same sentence |
| Legitimate interest for trackers that national law puts behind consent | e-privacy consent comes first | consent, collected by the banner |
| "Legal obligation" with no law named | cannot be checked | name the act or the kind of duty |
| Consent from employees for HR data | not freely given | contract, legal obligation or legitimate interest |
| Keeping data "for marketing" after an objection | Art. 21(3): after an objection to direct marketing the processing for that purpose stops | keep only a suppression entry so the person is not contacted again |
| Calling pseudonymous data anonymous | a user id or cookie id still identifies | describe it as an identifier |

## Sources

- GDPR Arts 6, 7, 8, 9, 21, 22: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679#art_6 (and the matching article pages)
- EDPB Guidelines 05/2020 on consent, v1.1: https://edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-052020-consent-under-regulation-2016679_en
- EDPB Guidelines 1/2024 on Art. 6(1)(f), v2.0: https://www.edpb.europa.eu/documents/guidelines/guidelines-12024-on-processing-of-personal-data-based-on-article-61f-gdpr_en
