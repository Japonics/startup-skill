# The field test: keep, change or stop

Load in step 3. Law: data must be adequate, relevant and limited to what is necessary for the purpose (GDPR Art. 5(1)(c)); kept no longer than necessary (Art. 5(1)(e)); and by default only what each purpose needs may be processed, which covers the amount, the extent of use, the storage period and who can reach it (Art. 25(2)). By default data must not become visible to an indefinite number of people without the person doing something. The EDPB's guidelines on Art. 25 tell controllers to ask first whether they need personal data at all (paragraph 74), then how identifiable it must be (75).

## 1. Seven questions per field

Ask in order. Stop at the first answer that decides.

1. **What happens with it, this month?** Name the screen, email or decision that uses it. "Might be useful" is not a purpose: stop collecting.
2. **What breaks without it?** If nothing breaks for the person, it is optional at most. Usually it goes.
3. **Could the product work without knowing who?** Counts instead of events per person, a random id instead of an email address.
4. **Would something coarser do?** See the table below.
5. **Is this the right moment?** Ask for the delivery address at delivery, the VAT number at the first invoice, the phone number when a call is booked.
6. **Who can see it who does not need to?** Narrow by role, hide by default.
7. **When does it stop being needed, and what removes it?** No answer means the period is "for ever", which fails.

Record the verdict: **keep**, **make optional**, **coarsen**, **ask later**, **restrict**, **shorten**, **stop**. Stopping has two parts: remove the input, and delete what was already collected.

## 2. Fields founders usually drop or coarsen

| Field | Usual reason given | Test result |
|---|---|---|
| Phone number on sign-up | "sales might call" | Stop, or optional with the use stated next to it |
| Date of birth | age limit | A yes or no to "I am 18 or older", or the year of birth. A full date only where law or the service needs it |
| Full name | greeting | One field "What should we call you?"; the legal name at the invoice |
| Title or gender | greeting, statistics | Stop. The greeting works without it |
| Company size, role, budget | lead scoring | One of them, optional, only if it changes what happens next |
| Home address | "for the profile" | Country for tax and language; address only for delivery or invoice |
| Exact location | nearby results | City, or a rounded position, used once and not stored |
| Identity document copy | trust | Rarely lawful to keep. Check and record the result, not the copy; ask a lawyer first |
| Contact list from a phone | invite friends | Let the user pick or type one contact |
| Full IP address in analytics | statistics | Country on arrival, then discard the address |
| Every click with a user id | "product analytics" | Named events that answer a written question |
| Full prompts and answers in logs | quality of the AI | Metadata by default; text only for a sample the customer has agreed to |
| Whole mailbox or drive | the agent may need it | Smallest scope, chosen folder, on demand |
| Free text "anything else?" | openness | Keep if someone reads it; add "please do not include health details or passwords" |

## 3. Privacy by default: settings to check

- Profile, workspace and shared links: private until the user shares. No public address that can be guessed.
- Search engines: user pages not indexed unless the user publishes them.
- Optional features that need more data: off until switched on.
- Newsletter, analytics with an id, personalisation, model improvement: off.
- Invites: the inviter types one address; no address book upload.
- New team member: lowest role. Export: owners only.
- Vendors: switch off what you do not use. The EDPB's guidelines say that functions of third-party software with no legal basis or no fit with the purpose must be off (paragraph 44). Typical ones are open tracking in email, session recording, request bodies in error reports, automatic capture of clicks, data sharing "to improve our services".

## 4. Data that needs a lawyer before a line of code

- **Special categories** (Art. 9(1)): racial or ethnic origin, political opinions, religious or philosophical beliefs, trade union membership, genetic data, biometric data used to identify someone, health, sex life or sexual orientation. Forbidden unless an exception in Art. 9(2) applies; in a start-up that is mostly explicit consent.
- **By inference.** A dietary field can show religion or illness; a calendar shows appointments; a photo used for face login is biometric.
- **By accident.** Free text, uploads and AI prompts will contain it. Say so, warn at the input, limit who can read, delete early.
- **Children.** Where an online service is offered directly to a child on the basis of consent, consent counts from the age of 16, and countries may lower it to no less than 13; below that a parent must give or authorise it (Art. 8(1)). Check the age in each country. If children could plausibly use the product, minimise harder: no profiling, private by default.
- **Criminal records** (Art. 10), **national identity numbers** (Art. 87, national rules), **precise location over time**, **employee monitoring**: stop and ask.
- **Impact assessment.** Required before processing likely to result in a high risk (Art. 35(1)), in particular large-scale special category data, systematic extensive evaluation of people with legal or similar effects, or large-scale monitoring of public places (35(3)). Authorities publish national lists.

## 5. Arguments, and the answer

- "We might need it for investors." Investors ask for counts. A count needs no phone number.
- "Storage is cheap." The cost comes with the first access request, breach or due diligence.
- "Everybody asks for it." Then the shorter form is an advantage. Compare completion before and after.
- "We will anonymise it." Replacing the name with a number is pseudonymisation: still personal data (Art. 4(5), recital 26).
- "They agreed." Consent does not replace necessity: Art. 5 applies to every legal basis.

## 6. After the verdict

Write each decision in the log (`assets/minimisation-log.md`): field, verdict, reason, who decided, what must be changed, what happens to old data. Then check the places that still carry the field: API documentation, exports, analytics events, test fixtures, the CRM, emails to the team.
