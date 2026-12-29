# Is consent needed here

Load this in workflow step 2. Not reviewed by a lawyer. The country layer is in `law-by-country.md`; official texts are in `official-sources.md`.

## Contents

1. Four things people call "consent"
2. The order of questions
3. The decision table
4. Lines to delete on sight
5. Worked example (made up)

## 1. Four things people call "consent"

They come from different laws, fail in different ways and must not share a checkbox.

| Name | Law | What it does | Can it be required to continue? |
|---|---|---|---|
| Privacy consent | GDPR Art. 4(11), 6(1)(a), 7; Art. 9(2)(a) for sensitive data | Makes a use of personal data lawful when nothing else does | No, if the use is not needed for the service (Art. 7(4)) |
| Permission to contact | ePrivacy Directive Art. 13 and national versions | Lets you send marketing by email, SMS or phone | No. It has to meet the same standard as privacy consent |
| Acceptance of a contract | National contract law | Makes the terms part of the deal | Yes |
| Consumer's request or acknowledgement | Consumer Rights Directive (CRD) Art. 8(2), 8(8), 16(a), 16(m), 22 | Confirms the duty to pay, an early start, the effect on the right to withdraw, paid extras | The duty to pay, yes. The rest needs a free, active choice |

Reading a privacy policy is none of the four. GDPR Art. 13 obliges the company to **inform**. Nobody has to accept being informed.

## 2. The order of questions

Ask them for each purpose, not for each form. One form can have three purposes with three answers.

1. **Is the data needed at all?** If the purpose works without it, delete the field. No legal basis repairs data that is not necessary (GDPR Art. 5(1)(c)).
2. **Does the person ask for something that cannot be done without this data?** Answering the message, running the account, delivering the order: contract or steps before a contract at the person's request, Art. 6(1)(b). No checkbox.
3. **Does a law oblige you to do it?** Invoices, records of a withdrawal: Art. 6(1)(c). No checkbox.
4. **Is it a reasonable use the person expects, with low impact?** Fraud prevention, replying to a business contact, a log of errors: legitimate interests, Art. 6(1)(f), after a short written balancing, with a right to object. No consent box.
5. **Is it marketing by email, SMS, automated call or phone?** Go to the country table first. Consent is the default. The existing-customer exception has conditions.
6. **Does it store or read something on the device?** That is `cookie-consent`, not this skill.
7. **Is it sensitive (Art. 9), about a child, or a use the person would not expect?** Load `special-cases.md`.
8. **Nothing above fits?** Then consent, separate for each purpose, free to refuse.

Do not ask for consent "to be safe" where 2, 3 or 4 applies. The EDPB says consent is not the appropriate basis for data that is needed for the contract (Guidelines 05/2020, paragraph 31). A person who withdraws would expect the use to stop, and you could not stop it. Asking for a permission you do not need also misleads the person about their choice.

## 3. The decision table

"No box" means a short notice next to the form and nothing to tick. Wording ids point to `assets/wording.md`.

| Form element | Consent needed? | Legal basis or rule | Separate checkbox? | Wording |
|---|---|---|---|---|
| Contact form: answering the message | No | Art. 6(1)(b) if about buying, otherwise Art. 6(1)(f) | No box | N1 |
| Demo or offer request: arranging and holding it | No | Art. 6(1)(b), or 6(1)(f) for an employee of a company | No box | N2 |
| Demo request: later newsletter | Yes | ePrivacy Art. 13(1), Art. 6(1)(a) | Yes, optional | C1 |
| Sign-up: running the account | No | Art. 6(1)(b) | No box | N3 |
| Sign-up: terms of service | Not a privacy consent | Contract | One required box, or a clear sentence at the button. A box is better proof | T1 |
| "I accept the privacy policy" | No, never | Art. 13 is a duty to inform | Remove it | N1 to N7 instead |
| Newsletter form with one purpose | Yes | ePrivacy Art. 13(1) | No box needed if the form does nothing else and says so: typing an address and pressing "Subscribe" is the clear action | C2 |
| Waitlist: one message when it opens | Yes, treat it as such | Same | Same as the newsletter. Other news needs its own optional box | C3 |
| Email about your own similar products to a buyer | No, where the country has the exception (Poland has not) and all conditions hold | The national version of ePrivacy Art. 13(2) alone, no Art. 6 basis on top (CJEU C-654/23) | An unticked **objection** box or link at collection, and an opt-out in every message | O1 |
| Marketing by SMS | Yes | Same as email | Own box or own choice of channel | C4 |
| Marketing by phone | By country | ePrivacy Art. 13(3) and national law | Own box | C5 |
| Data passed to a partner for its marketing | Yes | Art. 6(1)(a) and the partner's own permission to contact | Own box, partners named | C6 |
| Checkout: duty to pay | Not privacy | CRD Art. 8(2) | No box. The label of the button does it | B1 |
| Checkout: terms | Not privacy | Contract | One required box | T1 |
| Checkout: service starts within 14 days | Consumer's express request | CRD Art. 8(8), 16(a) | Own box, unticked | W1 |
| Checkout: digital content starts within 14 days | Prior express consent and acknowledgement | CRD Art. 16(m) | Own box, unticked, and a confirmation by email | W2 |
| Checkout: paid extra | Express consent | CRD Art. 22 | Own control, never preselected | X1 |
| Invoice data | No | Art. 6(1)(c) | No box | N4 |
| Event registration | No | Art. 6(1)(b) | No box | N5 |
| Event: diet, accessibility needs | Often health or belief data: explicit consent, or offer a free-text "tell us what you need" with a reason | Art. 9(2)(a) | Own box beside the field | S1 |
| Event: photographs, sharing the attendee list | Yes for portraits and for passing the list to sponsors | National image right, Art. 6(1)(a) | Own box, not a condition of entry | P1, C6 |
| Job application: this vacancy | No | Art. 6(1)(b) and national labour law | No box | N6 |
| Job application: keep for later vacancies | Yes | Art. 6(1)(a) | Own box, with a period | C7 |
| File upload | No for the service requested | Art. 6(1)(b) | No box. Say what not to upload | N7 |
| Case study, quote, logo, photo release | Yes for a person. A licence from the company for the logo | Art. 6(1)(a), image right, contract | A separate signed or logged release, not a form checkbox | P2 |
| Training models on user content | See `special-cases.md` | Art. 6(1)(a) or (f), contract, Art. 9 | A setting, off by default | A1 |
| Recording or transcribing a meeting | Treat as yes, from everyone, before it starts | GDPR and national criminal law | A spoken or clicked yes before recording | A2 |
| Location, camera, microphone, contacts in an app | The system prompt is a technical permission, not a full GDPR consent | ePrivacy Art. 5(3), GDPR | Explain first, then the system prompt | M1 |
| Tracking across companies' apps on iOS | Yes | Apple's rule plus ePrivacy Art. 5(3) and GDPR | System prompt and your own consent layer | M2 |

## 4. Lines to delete on sight

- "I consent to the processing of my personal data in accordance with the privacy policy." It names no purpose, covers needed and unneeded uses together, and suggests a choice that does not exist.
- "I have read and accept the privacy policy." The policy is information. If the founder wants proof that it was shown, log the version displayed.
- "By signing up you agree to receive our newsletter." Consent cannot be given by the same act as accepting terms (Guidelines 05/2020, paragraph 81).
- "I agree to the terms, the privacy policy and to receiving offers." Three things in one box. Split or delete.
- "I agree to be contacted by us and our trusted partners." Partners must be named.
- A tick box "I am aware that I can withdraw". It is information: put it in the text.
- "Your data is safe with us." Not information under Art. 13.

## 5. Worked example (made up)

A two-person company in Gdańsk sells scheduling software to beauty salons in Poland and Germany. The demo form had name, email, phone (required), salon name, number of employees, birthday, and a required box: "I consent to the processing of my data and to receiving commercial information by email and phone from us and our partners."

| Purpose | Decision |
|---|---|
| Arrange the demo | No consent. Name, email and salon name stay. Phone becomes optional with the reason "if you prefer a call" |
| Birthday | Deleted: no purpose |
| Number of employees | Kept, optional, "so we can prepare the right example" |
| Newsletter by email | Own unticked optional box. Double opt-in |
| Marketing calls | Removed. Nobody at the company calls. In Poland it would need prior consent, for companies too |
| Partners | Removed: there are no partners |

Result: from seven fields and one invalid consent to five fields, two of them optional, and one valid consent.
