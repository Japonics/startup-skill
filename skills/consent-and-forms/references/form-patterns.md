# Form by form

Load this in workflow step 3, the section for each form the founder has. Every section: purpose, fields, what to ask, what not to ask, traps. The HTML is in `assets/form-snippets.html`, the sentences in `assets/wording.md`.

## Contents

1. Contact form
2. Demo or offer request
3. Sign-up
4. Waitlist and newsletter
5. Checkout
6. Phone and SMS
7. Partner marketing and gated content
8. Event registration
9. Job application
10. File upload
11. Case study, quote and photo
12. Required, optional, needed

## 1. Contact form

- **Purpose:** answer this message. **Fields:** message, email. Name optional.
- **Ask:** nothing. Notice N1 next to the button: who answers, what for, how long kept, link to the policy.
- **Traps:** a required box "I agree to the processing of my data so that you can answer". It asks permission for the thing the person has just requested. A subject list with "complaint" or "health question" may collect sensitive data: say in the field's hint what not to write.
- Do not add the address to a newsletter. The person wrote to ask a question.

## 2. Demo or offer request

- **Fields:** name, work email, company, one open question. Phone only as an optional choice of contact.
- **Ask:** nothing for arranging the demo and a normal follow-up about it. A newsletter gets its own unticked box.
- **How far does follow-up go?** Answering the request, sending the agreed offer and asking once or twice whether it is still current is part of the request. A sequence about new features months later is marketing: country table. This line is our reading, mark it "assumed" and have it confirmed for Germany and Poland.
- **Traps:** company size, budget and role made required "for sales". Each is a field the person leaves over. If the demo works without it, it is optional or gone.
- A calendar tool embedded here is a recipient and may set cookies: `data-map-and-vendors`, `cookie-consent`.

## 3. Sign-up

- **Fields:** email and a way to log in. Name if the product shows it. Everything else later, when a feature needs it.
- **Ask:** acceptance of the terms (contract). Product news: own unticked box, or the existing-customer route where the country allows and the conditions hold.
- **Service messages are not marketing:** password reset, invoice, outage, security, a change of terms. Do not put an offer into them, or they become marketing.
- **Social login:** the button sends data between two companies. Request the smallest scope. Put notice N3 above the buttons, not only above the email form.
- **Team invitations:** the invited colleague never saw the form. The first message says who invited them, what data you hold and how to decline (GDPR Art. 14). One invitation and at most one reminder is a rule of thumb.
- **Traps:** "By continuing you accept the terms and privacy policy". Split it: accept the terms, read the policy.

## 4. Waitlist and newsletter

The waitlist, with working handlers for double opt-in, is built in `waitlist`. The rules that hold for both:

- **One purpose, one form:** no checkbox needed. The text above the button says what arrives, from whom, how often, and that the person can leave at any time.
- **Double opt-in:** GDPR does not name it. It is the practical proof that the owner of the address agreed, and German authorities expect it. Use it in all countries, one process for all.
- **The confirmation email** has one job: confirm. No offer, no logo wall, no discount. In it: what the person agreed to, the button, "ignore this if it was not you".
- **The link:** opening it must not confirm by itself, because mail scanners open links. Show a page with a button that sends a POST.
- **Unconfirmed addresses:** one confirmation message, no reminder campaign, deleted after a few days (7 is a rule of thumb).
- **Tracking opens and clicks** needs its own answer. The pixel reads from the device (`cookie-consent`). Switch it off by default. If the founder needs it, name it in the text and offer it as a separate choice.
- **A reward for subscribing** (guide, discount): allowed only if the text is honest that the newsletter is the price, and the person can leave right after. Safer: give the guide to everyone and offer the newsletter beside it. Mark the first version "lawyer to confirm".

## 5. Checkout

Order on the page, top to bottom: items, total price with taxes and, for a subscription, period, renewal and minimum term; customer data; payment method; the consumer requests; terms; the button. The main facts (CRD Art. 6(1)(a), (e), (o), (p)) sit directly before the button (Art. 8(2)).

- **Button B1.** Only the words that say the order obliges to pay. Same in a trial that turns paid. Table of words in `law-by-country.md`, section 5.
- **Terms T1.** Required, unticked, linked, readable and savable before the order. It is acceptance of a contract, so making it required is right.
- **Early start, a service (W1).** Hosted software, consulting, a course with a teacher. If the consumer wants it within the 14 days, they make an express request (Art. 8(8)). They lose the right to withdraw only once the service is **fully performed** (Art. 16(a)). A monthly subscription is not fully performed on day two, so the consumer can still withdraw and pays for the part used. Without the request you may not be able to charge for that part (Art. 14(4)(a)). Never write "you lose your right to withdraw" for a running subscription.
- **Early start, digital content (W2).** A downloaded file, an e-book, a template pack. Consumer gives prior express consent, acknowledges the loss of the right, and you confirm it on a durable medium, normally the order email (Art. 16(m)). Miss one of the three and the right remains.
- **Service or content?** An account that runs over time is usually a service, a one-off file is content. Mixed products: lawyer.
- **The box W1 or W2** is separate from terms, unticked, and the other choice is real: "Start after 14 days". If the business cannot offer a later start, say so before the order and let a lawyer confirm the design.
- **Business customers:** the CRD does not protect them. Keep the button wording anyway, and ask "I buy as a company" only where the terms differ. Some countries treat sole traders as consumers in part (Poland does): ask a lawyer.
- **Extras (X1).** Setup, priority support, insurance: never preselected (Art. 22). If they were, the consumer gets that money back.
- **Marketing** at checkout: own unticked box, away from the button. Or the existing-customer route with objection O1.
- **Do not ask:** date of birth unless the age matters by law, phone unless the carrier needs it and you say so, account creation for a one-off order unless needed.

Refunds, complaints and the withdrawal function: `returns-and-refunds`. Payment texts and provider: `payments-europe`. The contract: `terms-of-service`.

## 6. Phone and SMS

- A phone number given for delivery or for a call-back is not permission to sell by phone.
- The box names the channel. "Email" and "phone" are separate choices, because the person gives up something different and because the rules differ.
- In France the consent for calls to consumers lapses after one year at most and is not renewed silently. Store an expiry date.
- An email double opt-in does not prove who owns the phone number (German authorities' guidance). For SMS send a code to the number. For calls, ask at the start of the first call and note it.
- An automated or AI voice calling people falls under the stricter rule for automatic calling machines (ePrivacy Art. 13(1)): prior consent, for everybody the country protects. Also see `ai-act-check`.

## 7. Partner marketing and gated content

- Name every partner that will use the data for its own purposes. "Selected partners" is not informed consent (EDPB Guidelines 05/2020, paragraph 65).
- Preferred design: do not hand over the list. Send the partner's offer yourself, with consent for "offers from [partner]" (C6).
- Joint webinar: the registration serves the webinar. Each organiser that wants to write later has its own box with its own name.
- When consent is withdrawn, everyone who received the data has to be told (GDPR Art. 19). Without a process for that, do not share.
- Bought lists: no. You cannot prove a consent you never saw.

## 8. Event registration

- **Fields:** name, email. Company if it goes on the badge, and say so.
- **Diet and accessibility:** ask "Do you need anything from us to take part?" instead of a list of conditions. The answer can reveal health or belief: S1, seen only by whoever arranges it, deleted after the event.
- **Photos:** say at registration and at the entrance that pictures are taken. Wide shots of the room are one thing, portraits need P1. Offer a visible way out (a coloured badge, a zone without cameras).
- **Recording an online event:** say it before registration. Offer camera and microphone off and questions in writing.
- **Attendee list to sponsors:** C6, or do not do it.

## 9. Job application

- **Fields:** name, contact, the documents or answers for this role. One link field, optional.
- **Ask:** nothing for this vacancy. The old Polish line "I consent to the processing of my personal data for recruitment" is not needed for the data listed in the Labour Code.
- **Later vacancies:** C7, optional, with a period the founder chooses and keeps (12 months is a rule of thumb). A calendar job deletes at the end.
- **CV screening software:** say it is used. Automated decisions fall under GDPR Art. 22, and recruitment AI is a high-risk use under the AI Act: `ai-act-check` before switching it on.
- **Pay:** ask for expected pay at most. Never current or earlier pay, a payslip or "last salary": Directive (EU) 2023/970 Art. 5(2), Poland Labour Code Art. 22¹ § 1(6). State the starting pay or its range yourself.
- **Do not ask:** current or earlier pay, photo, date of birth, marital status, children, nationality (ask "do you have the right to work in [country]"), health, criminal record without a legal ground.
- **Where it goes:** a form tool or shared inbox is a recipient. More in `first-hire`.

## 10. File upload

- Say before the button: what the file is for, who opens it, how long it stays, types and size, and what not to upload (identity documents, health data, other people's data).
- Identity documents: only if a law requires the check. Never "to verify your account" by email.
- If the file goes to an AI model or a conversion service, name that service in the notice.
- Security belongs to the developer: virus scan, private storage, links that expire, no public address.

## 11. Case study, quote and photo

- A checkbox in the product's settings is not a release. Use the text P2, one page, signed or confirmed by email, showing the exact words and pictures to be published.
- Two permissions: the **company** licenses its name and logo; the **person** agrees to name, function, quote and photo. An employee may refuse although the employer agreed.
- Name the places: website, social media, presentations, paid ads. Ads separately.
- Withdrawal: say what you can undo (your site, future posts) and what you cannot (printed brochures, other people's shares).
- A paid release is a contract, and then withdrawal follows the contract. Lawyer. Disclose payment: `honest-marketing`.

## 12. Required, optional, needed

Test each field with one sentence: "Without [field] we cannot [what the person asked for], because [reason]." If the sentence is not true, the field is optional or deleted.

| Field | Usually needed for | Usually not needed for |
|---|---|---|
| Phone | delivery by carrier, a call-back the person chose | newsletter, contact, sign-up |
| Date of birth | an age limit in law | sign-up, newsletter. For an age limit ask "Are you over 18?" or the year first |
| Postal address | delivery, invoice | contact, demo |
| Gender, title | almost nothing | everywhere. Write to people by name |
| National identity number | tax or payroll duty | any form on a website |
| Current or earlier pay | nothing: an employer may not ask | job application. Expected pay, if you need it |
| Company size, budget, role | nothing the person asked for | demo: optional at most |
| "How did you hear about us" | useful to you | always optional |

Mark which fields are required **in words**, and say why where it is not obvious. Art. 13(2)(e) GDPR asks you to tell people whether they must give the data and what happens if they do not. When most fields are required, mark the optional ones with "(optional)".
