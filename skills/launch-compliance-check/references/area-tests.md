# One short test per area

Load this for step 4. Each area has: what you do, what passes, what fails, and where it goes. The tests are short on purpose. They find the gap. The skill named at the end closes it.

## Contents

1. L20 Regulated activity
2. L01 Identity
3. L02 to L05 Data and consents
4. L06 to L08 Contract and money
5. L09 to L11 What runs in the background
6. L12 to L14 Truth
7. L15 to L19, L21 The rest
8. Layers: AI, mobile app, marketplace

## 1. L20 Regulated activity

**Test.** Read the headline, the three main claims and the steps of one customer. Does other people's money pass through the company? Does the product say anything about a person's health? Is something eaten or put on the body? Does the result decide about a job, credit, insurance or education?

- Pass: four times no, each with its reason, or a finished memo in `startup/legal/regulated/`.
- Fail: a yes with no answer from a specialist.
- Goes to `regulated-product-check`; for AI that decides about people, `ai-act-check`.

## 2. L01 Identity

**Test.** Open the footer, the contact page and the legal page on the live site. Put the register extract next to them. Compare letter by letter: full company name with legal form, registered address, register and number, tax or VAT number, email. Then write to the address shown and see whether a person receives it.

- Pass: every item agrees with the extract, is reachable from every page in one or two clicks, and the test message arrived.
- Fail: an item is missing or old, a brand name stands where the company should be, the address is a former one, or the only way to write is a form.
- Before a company exists, the person who runs the site is the provider: their name and address belong there (Directive 2000/31/EC, Art. 5(1)). A founder who does not want a home address online can use a business address where they really receive post. An invented company is a fail.
- The minimum in the EU: name, geographic address, email for quick contact, register and number, supervisory authority if a permit is needed, VAT number if there is one (same article). Limited companies also state legal form and registered office on the website (Directive (EU) 2017/1132, Art. 26). Countries add more: `references/local-rules.md`.

This area belongs to this skill: write the block yourself from the extract the founder gives you, and mark what is missing.

## 3. L02 to L05 Data and consents

**L02 Privacy policy.** Take three things you saw the site do (a form, a tool, an embed) and look for each in the policy. Look for the controller's name, the rights, the authority and a date.
Pass: all three are there and nothing describes a different product. Fail: missing, placeholders, a tool on the site that the policy does not name. Goes to `privacy-policy`.

**L03 Cookies, storage and banner.** Open the site in a fresh browser profile with the storage and network panels open, and touch nothing. Then refuse, reload, look again.
Pass: before a choice and after refusal there is only what the page needs, or the site needs no banner. Fail: a statistics or advertising cookie or request before the choice, or refusing takes more clicks than accepting. Goes to `cookie-consent`.

**L04 Required consents.** For each form write: what is sent to the person afterwards? If the answer contains news, offers or partners, there has to be a separate, unticked, optional consent for it.
Pass: consent only where it is needed, one per purpose. Fail: one box for terms and marketing together, a box that says "I consent to the processing of my data" for something the contract needs anyway, a consent nobody can prove. Goes to `consent-and-forms`.

**L05 Forms.** Submit each form with your own data. Look at the fields, the text next to the button, the message after it and the first email.
Pass: a short notice with a link to the policy at the form, only needed fields required, the email matches what was promised. Fail: a ticked box, a required phone number nobody uses, no notice, an email series nobody asked for. Goes to `consent-and-forms`.

## 4. L06 to L08 Contract and money

**L06 Terms.** Try to read and save the terms before signing up. Pick the price, the notice period and the way to end the contract, and compare with the pricing page and the product.
Pass: readable before the contract, savable, the version recorded at acceptance, and they agree with the site. Fail: shown only after payment, copied from another company, or silent about ending the contract. Goes to `terms-of-service`.

**L07 Withdrawal, returns, refunds, complaints.** As a consumer, find out how to withdraw, how to cancel and how to complain, starting on the home page and signed out.
Pass: the information is there before the purchase, a function for withdrawal exists where the contract is concluded online and the right applies (Directive 2011/83/EU, Art. 11a), a complaint has an address. Fail: "no refunds" for consumers without a legal exception, cancellation only by phone. Goes to `returns-and-refunds`.

**L08 Checkout and prices.** Walk to the last step before paying. Is the total there, with tax and delivery, the length of a subscription, the renewal price? What does the last button say?
Pass: the total appears before the last step and the button says that ordering means paying (Directive 2011/83/EU, Art. 8(2)). Fail: a fee appears at the end, a trial turns into a paid plan without saying so next to the button, the button says "Continue". Goes to `payments-europe`; the price itself to `pricing`.

## 5. L09 to L11 What runs in the background

**L09 Analytics.** Name the tool and the three questions it answers. Pass: a tool, a purpose, and the L03 test holds. Fail: a tool nobody looks at (remove it: that is the quickest fix on this list). Goes to `web-analytics`.

**L10 Only needed data, and where it goes.** For each field and each event ask: what stops working without it, who receives it, in which country, until when? Pass: a list exists in `startup/legal/data-map/` or can be made in ten minutes, and there is a contract with each processor. Fail: date of birth "for statistics", a customer list in a tool nobody mentioned. Goes to `data-map-and-vendors`, contracts to `data-processing-agreement`.

**L11 Plug-ins and embeds.** Take the host list from the scanner or the network panel. For each host: who is it, what is it for, does it load before a choice, could it be replaced by something on your own server? Pass: each host is explained and named in the policy. Fail: an unknown host, or a video, map, font or chat that loads at once without need. Goes to `data-map-and-vendors`.

## 6. L12 to L14 Truth

Go through the page sentence by sentence with the founder and ask one question: "How do we know?"

**L12 Reviews.** For every quote, logo, star and case study: who, when, did they use the product, where is the permission? A review from a friend who never used it, a generated face or a logo of a company that once opened a trial are fails. Rating markup in the page code counts as a review.

**L13 Promises.** For every "always", "guaranteed", "secure", "compliant", "unlimited": what happens on the day it is not true, and what do the terms say? If the terms exclude what the headline promises, the headline fails. Feature lists describe what works today. Plans are labelled as plans.

**L14 Numbers.** For every number: source, date, how it was counted. "10,000 users" when 9,000 are sign-ups from an import fails. "Saves 5 hours a week" needs a measurement or goes.

Pass: proof in the evidence log. Fail: no proof today. The fix takes minutes: delete it or say what is true ("In a test with our first four customers ..."). Wording, price reductions, scarcity, fake doors: `honest-marketing`.

## 7. L15 to L19, L21 The rest

**L15 Accessibility.** Put the mouse away. Sign up or buy with the keyboard only, then with the page at 200% zoom. Pass: possible, and you always see where you are. Fail: a trap, an unlabelled field, text you cannot read against its background. Goes to `accessibility-check`.

**L16 AI disclosure.** Open every place where a person talks to the product or sees generated content. Does it say so at the first contact, in the same place (Regulation (EU) 2024/1689, Art. 50(1) and (5))? Obvious cases need no label, but "obvious" is judged from the visitor's side. Check the current timetable of the Act on EUR-Lex. Goes to `ai-act-check`.

**L17 Email authentication.** Send a message from the product to a mailbox at another provider and open its source: SPF, DKIM and DMARC each say "pass". Fail: any other result, or the sign-up email lands in spam. Goes to `domain-and-email`.

**L18 Rights.** List every photo, illustration, icon, font, template, text and library that someone else made. For each: where from, which licence, does it cover this use, is a credit due? Pictures from an image search, a competitor's text with changed words and a trial font are fails. For generated pictures check the tool's terms and that no real person or brand is recognisable. Goes to `ip-and-open-source`.

**L19 Children.** Ask who really uses it, and look at the pictures, the language and the prices. Pass: not aimed at under-18s and no sign that they come. Otherwise: consent of a holder of parental responsibility below the national age (GDPR Art. 8, between 13 and 16), plain language, no profiling for advertising, and a lawyer before launch. Goes to `privacy-policy` and `regulated-product-check`.

**L21 Security contact and basics.** Is there an address where a stranger can report a weakness, and does someone read it? A file at `/.well-known/security.txt` (RFC 9116) is the usual place. For a product with accounts, the real test is the report of `launch-readiness`: pass only if it says go or go with conditions.

## 8. Layers

**AI product.** In addition to L16: is personal data sent to a model supplier, is that in the policy and in a contract, is it used for training? Does the page promise accuracy the tests do not show? Can a person reach a human?

**Mobile app.** The store page is part of the launch: its privacy details must agree with the policy, the developer named there is the company, the policy opens from the store and from inside the app, permissions are asked when needed and explained. SDKs count as plug-ins (L11). An account made in the app can be deleted in the app: read the store's current rule. The Cyber Resilience Act may apply to the app itself: `launch-readiness` has the test.

**Marketplace.** The buyer has to see who the seller is and whether it is a business. People need an electronic way to report illegal content, and the terms say what is removed and who decides (Regulation (EU) 2022/2065, Art. 14 and 16). There is a public point of contact for users and one for authorities (Art. 11 and 12). Small and micro companies are spared the additional platform rules (Art. 19), not these.
