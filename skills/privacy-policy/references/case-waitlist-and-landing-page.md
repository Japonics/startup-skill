# Reference case: waitlist and landing page

Anonymous. Put together in our own words from reading several public policies of young companies, form tools and waitlist services. No company is named, linked or hinted at, and no text is taken from any of them. Periods are examples to test against your own system. Not reviewed by a lawyer.

## The product in this case

There is no product yet. There is one page, a form for people who want to hear about the launch, perhaps an optional newsletter box, a contact address, visit statistics and a hosting provider. Two founders read every sign-up. The page may also be a test of demand before anything is built.

## What decides the quality of this policy

It is short, and everything in it is true today. The usual failure is the opposite: a template for a grown company that describes payments, accounts and advertising partners, and does not mention the one thing the page does.

If the page tests demand for something that does not exist yet, the policy and the page say so in the same words. "Join the list: we are deciding whether to build this" is fine. An order button that ends in "sold out" collects data under a false purpose, which breaks fairness and transparency under Art. 5(1)(a) and consumer law on top. The page's wording belongs to `honest-marketing`.

## Processing situations

| Situation | Data | Purpose | Legal basis | Retention logic | Recipients |
|---|---|---|---|---|---|
| Signing up, before confirmation | email, answer to the question if any, time, IP address, consent text version | send one message asking to confirm | Art. 6(1)(f), keeping other people's addresses off the list, or Art. 6(1)(a) as the consent being completed: lawyer's choice | a few days, then automatic deletion | hosting, email provider |
| On the list, after confirmation | the same, plus time and IP address of the confirmation | tell the person about the launch, and whatever else the consent text says | consent, Art. 6(1)(a), with the national rule on marketing messages | until launch, with an outer limit in months, or until the person leaves | hosting, email provider |
| Proof of consent | email, times, IP addresses, text version, time of withdrawal | show that consent was given | Art. 7(1) and 5(2) with Art. 6(1)(c) while it runs; Art. 6(1)(f), defending claims, afterwards | limitation period chosen with a lawyer | hosting |
| Source of the sign-up | campaign parameters, referring domain, first page | see which channel works | Art. 6(1)(f), if nothing is stored on the device for it | with the entry; count it, then drop it | hosting |
| Newsletter (separate box) | email, proof of consent | send it | Art. 6(1)(a) with the national rule | until withdrawal | email provider |
| Early-bird price or invitation | email, used or not | keep the promise made | Art. 6(1)(b), steps at the person's request | until redeemed or expired; then a minimal mark against double use | hosting |
| A conversation with the founder | notes, calendar slot | learn about the problem | Art. 6(1)(f); recording only with consent | notes without names after [n] months | calendar, notes tool |
| Contact by email | address, message | answer | Art. 6(1)(f) or (b) | [n] months after the last message | mailbox provider |
| Visit statistics | pages, referrer, country, or a cookie id | see whether the page works | nothing personal kept, or Art. 6(1)(a) | tool setting | analytics provider |
| Loading the page | IP address, browser, time | deliver and protect the page | Art. 6(1)(f) | host's log rotation in days | hosting, and every outside font, video, map or script on the page |

## What good policies do

- Explain the two steps: form, message with a link, button. And what happens if nobody presses it.
- Name the consent proof, down to the IP address, and say how long it outlives the sign-up and why.
- Treat waitlist and newsletter as two choices with two exits.
- Say what ends the list: launch, a date, or the decision not to build.
- Disclose where sign-up sources come from, and that they are saved with the person's entry if they are.
- Name the email and hosting providers. There are only two or three, so there is no excuse for "service providers".
- Say that the founders read answers personally. It is true, and people like it.
- Get updated on the day the product opens.

## What weak policies do

- "By visiting this site you agree."
- Buttons, web beacons, mobile advertising ids and tagging listed because the template had them.
- No basis at all for the list, or "legitimate interest" for launch emails in a country that demands consent.
- No legal name and address, only a brand and a contact form.
- "We keep your data as long as necessary." For a waitlist everybody knows the event: the launch.
- A single box for list, newsletter and partners' offers.
- A form tool or bot check from another company that appears nowhere in the text.
- Referral schemes where a person enters friends' addresses: those people consented to nothing.

## Model wording

> **The waitlist.** You leave your email address and, if you like, answer one question. We send you a single message with a link. You are on the list only after you press the button on the page it opens. Without that, we delete your details after [n] days and send nothing else.

> **What you get.** One message when [product] opens and [at most n messages asking about (problem)]. We write because you agreed to it (Art. 6(1)(a) GDPR and [national rule]). Every message has a link to leave the list.

> **What we keep as proof.** When and from which IP address you signed up and confirmed, and the text you agreed to. When you leave the list we delete everything else and keep this proof for [period], so that we can show that we wrote to you with your consent.

> **If we do not build it.** [Product] does not exist yet. If we decide against it, we tell you once and delete the list within [n] days.

> **Who helps us.** [Host, legal entity (country)] runs the page and the database. [Email provider, legal entity (country)] sends the messages. Nobody else receives your address.

## Questions the inventory must answer for this type

1. Which outside hosts does the page contact before anyone types a word? Scan it: `data-map-and-vendors`.
2. Does the deletion of unconfirmed entries run by itself, and has anyone seen it run?
3. Where do copies of the list live: spreadsheet, chat channel, mail notifications to the founders?
4. Which consent text was live on which day?
5. Is every sentence of the policy true for a company with no product?

Form and handler: `waitlist`. Wording and proof for every other form: `consent-and-forms`.
