---
name: waitlist
description: "Designs and builds a waitlist that teaches the founder something and is lawful in Europe: a plan (what to learn, the honest promise, one qualifying question, end date), versioned consent texts, a working sign-up with double opt-in, unsubscribe, proof of consent, automatic deletion and source attribution without cookies, the emails, the privacy-policy section, and a weekly reading of the numbers. Ships tested reference handlers in Node/TypeScript and Python, plus a no-code route. Use when a founder says \"set up a waitlist\", \"collect emails before launch\", \"is my sign-up form GDPR compliant\", \"do I need double opt-in\", \"what consent text do I need\", \"can I add waitlist people to my newsletter\", or \"what do my waitlist numbers mean\". Not for the page around the form (use `landing-page`), SPF, DKIM and DMARC (`domain-and-email`), the full privacy policy (`privacy-policy`), newsletters or cold outreach (`marketing-channel`, `first-customers`), or judging the idea (`idea-validation`)."
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: website
---

# Waitlist

<!-- review:start -->
> **Review required.** This skill makes a base to work from, not a document ready to use, and it does not replace a lawyer. Never call a result final, safe, compliant or ready to sign. Keep the draft status line at the top of each document until the founder names who reviewed it and when.
>
> **End every reply that has a legal, tax or accounting side with this note**, in the founder's language, also when you only answer a question and write no file. Fill in the brackets:
>
> - English: "This is a starting point, not legal or tax advice and not a document ready to use. Confirm it with a lawyer in [country] before you publish, sign, file or pay. Ask first about: [the points that matter most here]."
> - Polish: "To baza do dalszej pracy, a nie porada prawna ani podatkowa i nie dokument gotowy do użycia. Potwierdź to z prawnikiem ([kraj]), zanim coś opublikujesz, podpiszesz, złożysz lub zapłacisz. Zapytaj najpierw o: [najważniejsze punkty]."
>
> **Check the law on the day.** This skill gives rules, article numbers and places, not the state of the law today. Before you rely on a rule, open its text through `references/official-sources.md`, see whether it applies and since when, and write the page and the day into the result.
<!-- review:end -->

The founder ends with a sign-up that works, can show who consented to what and when, deletes what it should, and a habit of writing to every person within days. This skill refuses to build single opt-in lists, pre-ticked or bundled consent, invented counters and queues, and it will not treat a number of sign-ups as proof of demand.

## Ground rules

1. **Work in the founder's language.** Reply in the language they write in. Write documents in the language of the market they are for.
2. **Europe first.** Ask which country the company and its customers are in before anything that depends on law, tax or money. Amounts in euro unless the country section says otherwise. Never present US practice as the default.
3. **Known, assumed, unknown.** Mark every important statement as one of the three. An assumption is never written as a fact.
4. **Say the uncomfortable thing.** If the evidence says stop, wait or start over, say so first and plainly, then show the evidence.
5. **Nothing invented.** No made-up numbers, quotes, customers, statistics, legal provisions or links. If you cannot support it, say what to check and where.
6. **Nothing stale.** Laws, rates, fees, deadlines, prices, programme terms and platform rules change, so this skill gives the rule and the place to read it, not today's state. Before you say that a rule applies now, or name a current figure, open the official page and say where and when you read it. If you cannot open it, give the link and say the point is unchecked.
7. **A base, not a finished document.** Everything here is general information and working material, not legal, tax, financial or medical advice, and never ready to use as it is. Whenever an answer has a legal, tax or accounting side, a short answer in chat included, end it with a note in the founder's language: this is a starting point, a lawyer, tax adviser or accountant in the right country must confirm it before they publish, sign, file or pay, and these are the points to ask about.
8. **Protect people's data.** Do not put customers' or employees' personal data, secrets or credentials into prompts, searches or files you publish.
9. **Do the work.** Ask at most five questions, then produce the result. Prefer a finished draft with marked gaps over a list of things the founder could do.

## Before you start

Read `startup/brief.md`, `startup/decisions.md` and, if they exist, the files of `landing-page`, `domain-and-email`, `privacy-policy`, `customer-interviews` and `startup/waitlist/`. Look at the project: is there a backend, serverless functions, a site builder, a mailing tool already in use?

Work out which situation this is:

- **Nothing yet:** start at step 1.
- **A form exists:** audit it against the Quality bar first, report what fails, then fix from the step concerned.
- **A list exists and the question is what it means:** go to step 8.

Ask only what is missing, five questions at most:

1. What do you need to find out from this list, and by when will you decide?
2. Who is it for, and what exactly will they get from you after signing up (launch news only, a call, an early price)?
3. Which country is the company in, and in which countries and languages will people sign up?
4. What is there to build on: a developer and a backend (which language), or a site builder and no code?
5. Is there a newsletter today, and will you personally write to every person who signs up within a few days?

If the answer to the last part is no, say first that the list will teach little: the value is in the conversations. Build it anyway if they wish, and write the risk into the plan.

Never ask for, or paste into a prompt, the list itself with addresses. Work with counts and with answers stripped of names.

## Workflow

### 1. Decide what to learn and when it ends

Load `references/design.md`, sections 1 and 2. Write into `plan.md`, before any form exists: the question the list should answer, the end date, and the results that will mean build, change or stop, counted in conversations and pre-payments. Decide who is not counted (friends, family).

If fewer than about ten people are expected and the founder knows them, say that no form is needed: write to them.

Done when: `plan.md` has the question, the date and the three results.

### 2. Write the promise and the one question

Load `references/design.md`, sections 3 to 6. The promise says exactly what arrives and how often; it is also the scope of the consent. One open question about the past, optional. No name, phone or company field without a stated purpose. No counter, no queue position, no "only N places" unless literally true. If the founder wants the price test, design the price step as the reference describes and take no money without `terms-of-service`.

**If the product does not exist yet, say so.** A page or button that tests demand before anything is built (a fake door) is allowed, and useful. Deceiving people is not: before anyone leaves an address, the page says that the product is not available yet and what the sign-up is for; a "Buy" or "Start" button leads at once to that message; no card details are taken, no launch date, customers, reviews or screenshots of a working product are invented. Wording in `assets/texts.md`; claims in general: `honest-marketing`.

Done when: promise, question, "what happens next" sentence and button label are in `plan.md` in the page's language.

### 3. Fix the legal ground and the consent texts

Load `references/legal-basis.md` and take the row for each country people will sign up from. Open the provision linked in that row, see that it applies today, and note page and day in `consent-versions.md`. The ground is consent under GDPR Art. 6(1)(a) and the national rule on marketing email; the existing-customer exception does not apply to a waitlist. Write the consent texts from `assets/texts.md`: one for the waitlist, a separate optional one for the newsletter only if a newsletter exists, and the line under the form. Give them a version and save the exact wording in `consent-versions.md`.

Set the retention periods with the founder: unconfirmed sign-ups (a few days), confirmed entries (until launch, with a hard limit), proof of consent (a fixed period after the end). State that these are a pattern, not law, and that a lawyer should confirm them. The cookbook article has not been reviewed by a lawyer yet: say so.

Done when: versioned texts and the three periods are written down, with the countries they were checked for.

### 4. Choose the route

Load `references/build.md`, section 1. A developer and a backend: adapt the reference handler in the stack's language. No developer: the no-code route, checking each tool against the table in section 11 on the tool's own documentation that day. Do not recommend a tool from memory, and do not sign up to anything yourself.

Done when: the route and, for no-code, the tools and the result of each check are in `plan.md`.

### 5. Build it

**With code.** Copy `assets/python/waitlist.py` or `assets/node/waitlist.ts` and its tests into the project. Implement storage for the project's database, wire the five routes as in `references/build.md` section 3, connect the mail provider, schedule the daily job. Keep the rules that the tests protect: one confirmation email only; the same answer whether or not an address is known; the link's GET changes nothing and the button's POST confirms; signed, expiring, single-use confirmation tokens; unsubscribe without login; consent logged with version, time and IP address; unconfirmed entries deleted. Set the constants to the periods from step 3. Put the form from `assets/form.html` into the page.

**Without code.** Write a build sheet for the founder: each setting to switch on in the tool, the texts to paste, and how to verify each one.

Before the first real email: the sending domain passes SPF, DKIM and DMARC. If `domain-and-email` has not been done, stop here and do it.

Done when: the automated tests pass, or for no-code every row of the checklist is confirmed by a test sign-up.

### 6. Write the emails and the privacy section

From `assets/texts.md`: the confirmation email (bare, no promotion), the welcome email, the personal follow-up, the launch email, each in the page's language with the company's details and a way to leave. Fill the privacy-policy section and hand it to `privacy-policy`. The form must not go live before the policy with this section is published and linked next to the form.

Done when: `emails.md` and `privacy-section.md` are complete, with gaps marked.

### 7. Test and go live

Run the automated tests, then the manual run in `references/build.md` section 10 with addresses at three mailbox providers, including a keyboard-only pass. Go through the go-live checklist in section 13. Record results in `checks.md`. Go live only with the founder's go-ahead.

Done when: every checklist item is ticked or listed as an open point with an owner.

### 8. Read the numbers and write to people

Load `references/after-signup.md`. Each week, with counts only:

```bash
python3 scripts/cookbook_tool.py run waitlist visits=400 signups=48 talks=9 paid=2
```

Pass the founder's own numbers and say which were defaults or unknown. Report confirmation rate, share who answered, source mix by conversations, reply rate to the personal email. Give the uncomfortable reading first when the numbers call for it. Draft the personal follow-up for the founder to send by hand to each person, quoting that person's answer; the founder pastes in the details, you do not handle the list.

Done when: `log.md` has this week's dated numbers and reading, and the founder has the follow-up drafts.

### 9. Decide at the end date

On the date from step 1, write the decision (build, change, stop) with the evidence into `startup/decisions.md` and hand the conversation notes to `idea-validation`. At launch or at a stop, follow sections 6 and 7 of `references/after-signup.md`: last email, deletion, privacy policy updated.

## Tools

Run every command from this skill's folder.

```bash
# Cookbook tool (id: waitlist)
python3 scripts/cookbook_tool.py show waitlist
python3 scripts/cookbook_tool.py run waitlist visits=<n> signups=<n> talks=<n> paid=<n>

# Tests of the reference handlers
cd assets/python && python3 -m unittest -v
cd assets/node && node --test waitlist.test.ts     # Node 23.6+; see the file for older versions
```

The tool's thresholds (20 sign-ups, 10%) are the cookbook's own rule of thumb, not research; repeat that when you quote its verdict. If Python is not available, read `tools/waitlist.json` and work the ratios by hand.

Assets: `assets/form.html` (form, confirmation and unsubscribe pages), `assets/texts.md` (consent texts, emails, privacy section), `assets/python/` and `assets/node/` (handlers and tests). They are references to adapt and review, not finished software.

## Output

Write to `startup/waitlist/`:

- `plan.md`: what to learn, end date, results that mean build, change or stop, who is not counted; promise, question, button; countries; route and tools with their checks; retention periods; open points.
- `consent-versions.md`: each version of each consent text and of the line under the form, with dates and where a screenshot of the form is kept.
- `emails.md`: confirmation, welcome, personal follow-up, launch.
- `privacy-section.md`: the filled-in section for `privacy-policy`.
- `build.md`: what was built or configured, where the code or settings live, routes, the secret's location (never its value), the daily job, processors and their DPAs.
- `checks.md`: automated and manual test results, the go-live checklist.
- `log.md`: weekly dated numbers, the reading, what was done.

Never write the list itself, addresses or tokens into the workspace. Append to `startup/decisions.md`: the end date and results named in advance, each change of consent text, the final decision.

## Quality bar

- Is there an end date and a result, named before launch, that means build, change or stop?
- If the product does not exist yet, does the page say so before the address is entered?
- Does the form ask for an email address and one open question about the past, and nothing without a purpose?
- Does the consent text say who will write and exactly what will arrive, in an unticked box, separate from the newsletter and from any terms?
- Did you open the marketing rule of each sign-up country, and are page and day noted, or "unchecked"?
- Is nothing but one bare confirmation email sent before the address is confirmed?
- Does opening the confirmation link change nothing, with a button doing the confirming?
- Is consent recorded per person with text version, timestamps and IP address, and is each text version saved?
- Does every email name the sender and let the person leave in one step, without login?
- Are unconfirmed sign-ups deleted after a few days and confirmed ones at a stated limit, by a job that actually runs?
- Is the sign-up source recorded without cookies or stored identifiers?
- Is bot protection free of third-party tracking, and usable with keyboard and screen reader?
- Is the waitlist section in the published privacy policy, and are the processors' DPAs saved?
- Does the weekly reading lead with conversations and pre-payments, not sign-ups?
- Is every legal statement given with its article and marked as not reviewed by a lawyer?

## When to bring in a specialist

- **Lawyer (data protection, marketing law).** Before launch: the consent texts, the retention periods and the privacy section, once per country. Always: emailing anyone who did not sign up themselves (imported or bought lists, event contacts); a product for children; a question that collects health or other special-category data; a warning letter, a complaint to an authority or a regulator's letter. Bring: `plan.md`, `consent-versions.md`, `privacy-section.md`, the list of processors, and for a complaint the consent log entry of the person.
- **Lawyer (consumer and contract law).** Taking pre-payments or promising prices and discounts to the list. Bring: the offer, the delivery date, the refund terms.
- **Developer or security reviewer.** The adapted handler before it goes live: it stores personal data and sends email in the company's name. Bring: the code, the tests, `build.md`.
- **Accountant.** Pre-payments: invoicing and VAT. Bring: the amounts and the buyers' countries.

## Related skills

- `go-to-market`: where to announce, once there is something to try.
- `landing-page`: the page, headline and legal footer around the form.
- `domain-and-email`: the sending domain's records; must be done before the first email.
- `privacy-policy`, `cookie-consent`, `data-processing-agreement`: the policy, any consent for storage on the device, and the processors.
- `consent-and-forms`: consents and forms beyond the waitlist, with proof.
- `data-map-and-vendors`: which companies receive the addresses, and whether each field is needed.
- `honest-marketing`: claims, reviews and demand tests that do not mislead.
- `customer-interviews`: how to run the conversations the list produces.
- `idea-validation`: judging what the conversations and pre-payments mean.
- `terms-of-service`, `pricing`: before taking money or promising a price.
- `web-analytics`: counting visits without a consent problem.
- `marketing-channel`, `first-customers`: what comes after the list.
- `onboarding-and-retention`: the first run and the first weeks of the people you invite.

## Sources

Built on the Startup Cookbook article [A waitlist that teaches you something](https://japonics.io/startups/cookbook/waitlist), where the founder can read the human version and use the same calculator in a browser. Its legal part has not been reviewed by a lawyer yet.

Law opened for this skill: GDPR Art. 4(11), 5, 6, 7 and 8 with recitals 32, 42 and 43; Directive 2002/58/EC Art. 13; EDPB Guidelines 05/2020 on consent; Poland's Prawo komunikacji elektronicznej Art. 398; Germany's § 7 UWG and the Federal Court's double opt-in judgment; France's CNIL guidance; the Dutch ACM's rules for senders; UK PECR regulation 22. Method: Joel Gascoigne on Buffer's first pages, Y Combinator's Kat Mañalac and Eric Migicovsky, Paul Graham. The full list with notes is in `references/sources.md`.
