# Design, proof, withdrawal, old lists

Load this in workflow steps 4 to 6. EDPB paragraphs refer to Guidelines 05/2020 on consent, version 1.1. Not reviewed by a lawyer.

## Contents

1. What a valid request looks like
2. The layered notice
3. Accessible forms
4. Proof: what to store
5. Withdrawal
6. The suppression list
7. Consent fatigue
8. How long consent lasts
9. Lists you already have, or move from another tool
10. Checks before going live

## 1. What a valid request looks like

| Rule | Source |
|---|---|
| The person does something: ticks, presses, types. Silence, a ticked box and scrolling are not consent | GDPR recital 32; CJEU C-673/17 (Planet49); EDPB 79, 86 |
| One purpose, one choice. Several purposes in one box means no freedom | GDPR recital 43; EDPB 42 to 44 |
| Separate from terms: not the same act, and visibly distinct | GDPR Art. 7(2); EDPB 81 |
| The service does not depend on a consent it does not need | GDPR Art. 7(4) |
| Refusing costs nothing: no fee, no worse service, no guilt, no extra step | GDPR recital 42; EDPB 46 to 48. CJEU C-61/19 (Orange Romania): having to fill in an extra form to refuse makes the consent invalid |
| The text says at least: who, each purpose, which data, the right to withdraw. Where it applies: automated decisions, risks of transfers | EDPB 64 |
| Other companies that will rely on the consent are named | EDPB 65 |
| Plain words, not legal ones | EDPB 67 |

Tests on the finished form:

- Read the box aloud. Can you say what the person will receive, from whom, how often?
- Send the form with every optional box empty. It must work, with the same confirmation page.
- Is any box ticked, or any "yes" preselected?
- Is "no" as easy to see as "yes"? For two buttons: same size and style.
- Does the label use a double negative? "Untick if you do not want" fails.
- An **objection** box ("I do not want offers by email") is allowed for the existing-customer route only. It is unticked too: a tick means "no".

## 2. The layered notice

GDPR Art. 13 information is given **when** the data is collected. A policy link in the footer alone is weak. Two layers work:

1. **Next to the form**, two to four short sentences: who you are, what this data is for, how long, the one thing that would surprise the person (a recipient, a transfer, AI processing), and the link.
2. **The privacy policy**, at the section for this form, with everything else from Art. 13. Link to the section, not to the top.

The notice sits above or beside the button. It has no checkbox. It uses the same names for purposes as the policy: run `privacy-policy` if the policy does not mention this form.

## 3. Accessible forms

A choice that cannot be read or operated is not informed or free, and for many consumer services accessibility is also law (`accessibility-check`).

- Every field has a visible `<label>` bound with `for` and `id`. A placeholder is not a label.
- Required and optional are written in words. Colour or an asterisk alone is not enough.
- The checkbox label contains the whole sentence. A link inside it works by keyboard and does not toggle the box.
- Groups of choices sit in `<fieldset>` with a `<legend>`.
- Errors are text, name the field, are bound with `aria-describedby`, and keep what was typed. An error never ticks a box, and never resets one that the person set.
- The touch area of the box includes the label.
- `autocomplete` values are set, so people do not retype.
- The page works without JavaScript, or fails with a message.

## 4. Proof: what to store

GDPR Art. 7(1): you must be able to show that this person consented. Pointing at a correctly configured website is not enough (EDPB 108), and proof must not become a reason to collect much more data (EDPB 106).

Store per event, append-only:

| Field | Why |
|---|---|
| subject reference (internal id, not the address in clear if avoidable) | whose consent |
| purpose code and channel | what for |
| action: requested, confirmed, given, refused, withdrawn, objected, expired | the history, not only the current state |
| time in UTC | when |
| text version id, with the full wording, language and a picture of the form kept once | what the person saw |
| where: form id, address of the page without parameters, app version | how |
| method: checkbox, single-purpose form, double opt-in link, spoken, paper | how it was expressed |
| evidence reference: id of the confirmation email or the recording | the second half of double opt-in |
| expiry date where a rule sets one | France, phone |

The schema is `assets/consent-log.sql`. The tests of the design: can you print, for one person, the exact sentence and the time? Can you list everybody with a valid consent for purpose X today? Does a withdrawal survive a new import?

- **IP address:** contested. It adds little proof (the German guidance, citing the Federal Court of Justice, says a stored IP address does not prove consent) and is personal data. Leave it out unless a lawyer in your market asks for it, then set a short period.
- **Do not store the state in the mailing tool only.** Change the tool and the proof is gone. Export the history first.
- **Terms and consumer requests** (T1, W1, W2) go to the order record, not to the consent log: another law, another period.
- **Refusals:** store that the question was answered with no only if you would otherwise ask again.

**How long:** while you rely on the consent, then as long as needed to defend against a claim (EDPB 107, GDPR Art. 17(3)(e)). The period follows national limitation rules, so a lawyer or the accountant's retention table sets it. Fixed periods we found: Germany five years for calls to consumers (UWG § 7a), France at least three years for calls to consumers. Write the period in the policy.

## 5. Withdrawal

As easy as giving, at any time, free (GDPR Art. 7(3)). Given with one click on a website, it is taken back with about one click on a website. A phone line in office hours fails (EDPB 114, 115).

- **Every marketing message:** an unsubscribe link that works without login. The page shows one button. No "are you sure", no required reason, no login.
- **One-click header** (`List-Unsubscribe`, RFC 8058): large mailbox providers ask bulk senders for it. Set-up is in `domain-and-email`.
- **In the account:** one page lists every consent, its state, the date, the text, a switch. Saving withdraws at once.
- **By reply:** an email saying "stop" is a withdrawal. Someone reads the reply address.
- **Effect:** stop the use for that purpose at once, across tools and profiles; delete what only the consent justified; keep the proof; tell recipients (Art. 19). What was done before stays lawful.
- **Do not swap the basis.** If consent is withdrawn, you cannot say "then we rely on legitimate interests" for the same thing (EDPB 120, 122, 123).
- **Objection** to direct marketing (GDPR Art. 21(2) and (3)) is absolute. No balancing.

Test it like the consent: subscribe, unsubscribe, wait for the next send, check that nothing arrives. Then import an old list and check again.

## 6. The suppression list

A deleted address comes back with the next import. So keep a minimal list of people who said no: a keyed hash of the normalised address, the channel, the date. Nothing else. Check it on **every** import and **every** send. Basis: legal duty and legitimate interest in honouring the objection. Name it in the policy.

Normalise the same way every time (trim, lower case). Use a keyed hash (HMAC) with a secret kept outside the database: plain hashes of addresses are easy to reverse by guessing.

## 7. Consent fatigue

People stop reading after the third question (EDPB 87, 88). So:

- Count the choices on each page. More than two optional boxes on one form is a sign that a purpose should go.
- Ask when it matters: camera when the person presses "scan", newsletter after the first success, not everything on the first screen.
- Do not repeat a refused question on each visit. Put it in settings. A new reason justifies a new question. "It has been a week" does not.
- One good question outperforms three bad ones: fewer complaints, cleaner list.

## 8. How long consent lasts

GDPR sets no end date (EDPB 110). It ends when the purpose or the processing changes considerably, and the EDPB recommends refreshing it at intervals (111). German authorities advise renewing consents unused for more than two years. France sets one year for calls to consumers. Our rule of thumb: ask people who have not opened, clicked or bought for 24 months whether they want to stay, and delete those who do not answer.

## 9. Lists you already have, or move from another tool

Sort the list first. Send nothing.

| Group | Evidence | What to do |
|---|---|---|
| A | text, time and source known, valid when given, same purpose | keep, import with the original date and text |
| B | buyers, addresses from the sale, country has the exception, objection offered at collection | keep for own similar products, with opt-out |
| C | consent existed, but the box was ticked in advance, bundled or the text is lost | not valid today (EDPB 168). Do not mail. See below |
| D | bought, scraped, business cards, "everyone we ever wrote to" | delete, or contact one by one only where the law on first contact allows: `first-customers` |
| E | unsubscribed, objected, bounced | suppression list, moved **first** |

**Re-permission.** A mass email asking "do you still want our emails" to group C can itself count as marketing, and it goes to people without a valid consent. Do not send it without a lawyer's written advice for that country. Ask at the next contact the person starts: a banner after login, a line in the support reply, the checkout. For group A, a confirmation of interest is fine.

**Poland, consents given under the repealed acts:** they count if the way they were given meets the Electronic Communications Law (Art. 100 of [its introducing act](https://api.sejm.gov.pl/eli/acts/DU/2024/1222/text.pdf)). Check the wording against section 1.

**A move between tools, in order:** export contacts, consent history and unsubscribes from the old tool; load the suppression list; load only A and B; set the source and original date in the new tool; send to yourself; compare counts; sign the new provider's processing agreement (`data-processing-agreement`); update the policy; delete at the old provider and keep its confirmation.

**Buying or merging a company:** the consent named the old one. Lawyer.

## 10. Checks before going live

1. Submit with only required fields: works.
2. Submit with optional boxes empty: no record of consent appears, nothing is sent.
3. Tick one of two boxes: exactly one record, with the right text version.
4. Double opt-in: opening the link does not confirm, the button does, the second press does no harm.
5. Unsubscribe without login, in one step. The next campaign skips the address.
6. Change the text: a new version appears, old records keep the old one.
7. Keyboard only, and a screen reader on the checkbox labels.
8. `python3 scripts/form_check.py` finds nothing above "review" that you cannot explain.
