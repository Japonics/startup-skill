---
name: landing-page
description: "Takes a startup's landing page from brief to published page, writing the copy and building the files: page brief, teardown cards of three comparable sites, headline and section copy, the legal footer with the company details each country requires, a dependency-free HTML and CSS page (or the same inside the founder's existing stack), a pre-publish check and a hosting choice. Use when a founder says \"build our landing page\", \"write the copy for our website\", \"what should a startup website contain\", \"our headline is weak\", \"review my landing page\", \"what goes in the footer\", \"do I need an Impressum or mentions légales\", or \"where should I host the site\". Not for the sign-up form and double opt-in (use `waitlist`), cookie banners (`cookie-consent`), the privacy policy or terms (`privacy-policy`, `terms-of-service`), analytics (`web-analytics`), a full accessibility audit (`accessibility-check`), search ranking (`seo-and-ai-search`) or choosing whom to target (`positioning`)."
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: website
---

# Landing page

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

The founder ends with a page that a stranger understands in one read, with one thing to do, honest proof, the company details the law asks for, and files that are live or ready to upload. This skill does not invent testimonials, logos, user counts or urgency, does not copy another site's text or layout, and does not add tracking, external fonts or a cookie banner the page does not need.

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

Read `startup/brief.md`, `startup/decisions.md` and, if they exist, the files of `positioning`, `customer-interviews`, `idea-validation`, `domain-and-email`, `waitlist` and `startup/landing-page/`. Interview notes are the best source of copy: sentences customers said beat sentences you write.

Look at what already exists: a repository with a site in it, a live URL, a site builder account. That decides step 7.

Ask only what is missing, five questions at most:

1. What is it, in the plainest name for the category, and who exactly is it for?
2. What do you have today: an idea, a prototype, first users, paying customers? What proof is real (a pilot, a named customer who agreed to be quoted, a number you can show)?
3. What is the one thing a visitor should do: book a call, join the waitlist, start a trial, buy?
4. Which country is the company (or the founder, if there is no company yet) registered in, and in which countries and languages will the page be read?
5. Is there an existing site or stack, and who will keep the page up to date: a developer or someone without code?

If the founder cannot answer question 1 with one reader, say so: the trouble is positioning, not copy. Write the page for the best-supported reader, mark it as an assumption, and point to `positioning`.

## Workflow

### 1. Fix the stage and the single action

Load `references/page-structure.md`, section "What the page needs at each stage". An idea-stage page with a pricing table and a wall of features claims more than exists. Choose the one action the founder can handle today: one button repeated, not five of equal weight. If the action is a sign-up, the form comes from the `waitlist` skill.

Done when: `brief.md` states reader, stage, single action, real proof available, country and language.

### 2. Take three sites apart

Pick three sites that sell to the same reader (competitors, or tools that reader already pays for). Open each on a phone-sized viewport as well. Fill a card for each:

```bash
python3 scripts/cookbook_tool.py run startup-websites-taken-apart site="..." date="24 Dec 2026" \
  headline="..." reader="..." button="..." proof="..." missing="..." take="..."
```

Record the date: sites change. Take the decision behind each choice, never the words, images or layout, which are protected by copyright. You do not know their conversion rates, so say that the assessment is a reading, not a result.

Done when: `teardowns.md` has three cards and a short list of what the founder's page will do differently.

### 3. Write the headline

Load `references/copy.md`. Generate the five structural versions from the founder's own plain words:

```bash
python3 scripts/cookbook_tool.py run headline category="..." audience="..." result="..." pain="..." known="..."
```

Edit them by hand, pick one headline and one sentence below it, and say why. The headline carries two of category, reader and change; the sentence below carries the third. Then give the founder the five-person test script from the reference. You cannot run it: mark the headline as untested until they have.

Done when: one headline, one supporting sentence, one button label that names the result of the click, and the page title and description.

### 4. Write the sections in the reader's order

Follow the section order in `references/page-structure.md` and the rules in `references/copy.md`. Each section answers one question the visitor has and hands over to the next. Use the customer's words from interview notes. Leave out any section the stage does not support.

Proof is where pages lie. Use only what the founder confirmed in question 2. A quote needs the person's written permission and their real name; a logo needs the company's permission; a number needs a source the founder can show. With no proof yet, state the stage: "We are looking for the first five practices for a pilot" is honest and gives a reason to write. The reference explains why invented reviews are also unlawful towards consumers.

Then run `honest-marketing` over the draft: it lists every claim, number, quote, logo, comparison and price reduction with its proof and says keep, fix or remove. If the page shows a button for something not built yet (a fake door), the visitor must not be deceived: the very next screen says it is not available yet. `idea-validation` has the rules and the texts.

Done when: `copy.md` holds every section's text in page order, in the page's language, with each claim marked as supported or as a gap for the founder, and no claim in it that `honest-marketing` marked "remove".

### 5. Fill the legal footer

Load `references/legal-footer.md`. Take the list for the company's country, open the act linked there (or through `references/official-sources.md`) to see that no item is missing, note page and day in `checks.md`, and fill every item from the founder's registered details. Do not guess a register number or a VAT number: leave a marked gap. Add links to the legal notice, the privacy policy and, if anything is sold or an account is created, the terms. If those documents do not exist yet, the page is not ready to collect data: hand over to `privacy-policy` and say what must exist before publishing.

Every form on the page, including a one-field email form, goes through `consent-and-forms` before it is built: which consent is needed and which is not, the wording at the field, an empty box where a box is needed, and what to store as proof.

The cookbook article behind this list has not been reviewed by a lawyer yet. Say so in the handover.

Done when: footer and legal notice page are complete or every gap is listed with who supplies it.

### 6. Check the copy before building

Run the cookbook checklist against the draft and report the missing items:

```bash
python3 scripts/cookbook_tool.py run website done=1,2,4,5,9,10
```

Read the first screen once as a stranger and write down what you would say the company does. If your sentence differs from the founder's answer to question 1, rewrite the headline.

Done when: every unchecked item is either fixed, or deliberately left out with the reason.

### 7. Build the page

Load `references/build-and-publish.md`.

- **No site yet, or a static site is acceptable:** copy `assets/starter/` to `startup/landing-page/site/`, replace every `[[placeholder]]` with the copy, delete unused sections, change the colours and the wordmark. The starter is plain HTML and CSS: semantic, responsive, light and dark, no JavaScript, no external requests.
- **An existing stack** (a framework, a site builder, a CMS): build the same sections inside it, using its components and conventions. The reference lists what must survive the translation: one h1, real headings, a labelled form, visible focus, no third-party requests added, the footer.
- **A no-code builder:** produce the copy and a section-by-section build sheet the founder follows in the builder.

Keep it restrained: type, space and one accent colour. No animation the visitor has to wait for, no stock illustration where the product should be, no carousel.

Done when: the files exist and open locally, on a narrow and a wide viewport, in light and dark.

### 8. Check the built page

```bash
python3 scripts/page_check.py ../../startup/landing-page/site --lang de
```

Adjust the path to where the files are. Fix every `[FAIL]`. Then do what the script cannot: tab through the page with the keyboard, zoom to 200%, send the form from a phone, read it on a real phone. Record the results.

Before it goes live, run `launch-compliance-check` on the finished page: it gives one go or no-go over documents, consents, data, claims and what the country adds. An open "no-go" item stops step 9.

Done when: no failures, the manual checks are written down with what was found, and the compliance check has no open blocker.

### 9. Choose hosting and publish

Ask the cookbook's decision tool, then check the answer against the reference:

```bash
python3 scripts/cookbook_tool.py run hosting answers=1,1
```

The tool's output may still name prices: treat them as historical, do not pass them on, and open the provider's pricing page for the current one. Mind the traps in the reference (free plans that forbid commercial use, a domain only on paid plans). Publish only with the founder's go-ahead and with their own account: you do not create accounts or sign up to anything. Connect the domain from `domain-and-email`.

Done when: the page is live at the domain, or the founder has a numbered upload procedure and the files.

### 10. Hand over

Write the files in Output. Tell the founder what only they can do: the five-person headline test, the permissions for quotes and logos, the company details you could not verify, and a calendar reminder to send the form from a phone every month.

## Tools

Run every command from this skill's folder.

```bash
# Cookbook tools (ids: website, startup-websites-taken-apart, headline, hosting)
python3 scripts/cookbook_tool.py run website done=<numbers of finished items>
python3 scripts/cookbook_tool.py run startup-websites-taken-apart site="..." date="..." headline="..." reader="..." button="..." proof="..." missing="..." take="..."
python3 scripts/cookbook_tool.py run headline category="..." audience="..." result="..." pain="..." known="..."
python3 scripts/cookbook_tool.py run hosting answers=<one number per question>

# Pre-publish check of built files (this skill's own script, standard library only)
python3 scripts/page_check.py <folder or .html file> [--lang <code>] [--json]
```

`page_check.py` reads files on disk and makes no network requests. It fails on leftover placeholders, missing lang, title or h1, images without alt, unlabelled form fields, anything loaded from another host, a missing email address or privacy link, and missing local files. It cannot judge copy, contrast or whether the company details are right.

If Python is not available, read `tools/<id>.json` and follow the tool by hand, and use the checklist in `references/build-and-publish.md`.

## Output

Write to `startup/landing-page/`:

- `brief.md` from `assets/brief-template.md`: reader, stage, single action, proof available, country, language, stack, who maintains the page.
- `teardowns.md`: three dated cards and what the founder's page does differently.
- `copy.md`: headline, supporting sentence, button, title, description, then every section in order, the footer and the legal notice text; each claim marked supported or gap.
- `site/`: the built page (`index.html`, `styles.css`, `legal-notice.html`, images), or for another stack the list of files changed.
- `checks.md`: the cookbook checklist result, `page_check.py` output, manual checks, the five-person test script and its results when the founder has them.
- `publish.md`: hosting choice with the reason, and the price with the page and the day it was read, the steps to publish, what must exist first (privacy policy, terms, consent if any).

Append to `startup/decisions.md`: the reader chosen, the single action, the headline, the hosting choice. Update `startup/brief.md` with the one-sentence description.

## Quality bar

- Can a stranger, after one read of the first screen, say what the company does and for whom?
- Is there exactly one main action, named by its result?
- Is every quote, logo and number real, permitted and traceable, and is the stage stated where proof is missing? Has `honest-marketing` been run on the copy?
- Did every form go through `consent-and-forms`, and does `launch-compliance-check` show no open blocker?
- Did you say in your reply that a lawyer has to check the page before it is published?
- Does the footer carry every item the company's country requires, with no guessed value, and does `checks.md` name the page and the day the national list was read?
- Are the legal notice and privacy policy linked, and do they exist?
- Does the page load nothing from another host and set no cookie, or is each exception known to `cookie-consent`?
- Does `page_check.py` report no failures?
- Were keyboard, 200% zoom, a narrow screen and dark mode checked and recorded?
- Is the page in one language, written for that market and not translated word for word?
- Does the handover say the headline is untested until five outsiders have read it?

## When to bring in a specialist

- **Lawyer.** A regulated activity (health, finance, legal services, anything needing a licence): the page needs the supervisory authority and often specific wording. Comparative claims about a named competitor. Selling to consumers before terms and withdrawal information exist. The founder trades without a registered company and is unsure what to disclose. Bring: the draft copy, the company's register extract, the list of claims.
- **Trade mark attorney.** The name or a headline uses another company's brand. Bring: the draft and the `domain-and-email` name check.
- **Accountant.** Prices shown to consumers and VAT, or hosting bought from outside the country. Bring: the pricing section and the invoices.
- **Designer.** The founder wants a brand identity, illustration or a custom layout. The starter is a sound default, not an identity. Japonics builds custom sites and so has an interest here: while the idea is still being tested, a site written from scratch almost never pays off.

## Related skills

- `go-to-market`: the places that send people to this page.
- `positioning`: when the founder cannot choose one reader.
- `customer-interviews`: the source of the page's sentences.
- `waitlist`: the sign-up form, confirmation email and consent.
- `domain-and-email`: the domain and a contact address that works.
- `honest-marketing`: every claim, review, logo, number and price reduction on the page (step 4).
- `consent-and-forms`: consent wording, form markup and proof (step 5).
- `launch-compliance-check`: the go or no-go before publishing (step 8).
- `idea-validation`: a fake door or a pre-order as a test.
- `privacy-policy`, `terms-of-service`, `cookie-consent`: the documents the footer links to, and consent if anything non-essential is added.
- `web-analytics`: measuring visits without building a consent problem.
- `accessibility-check`: a full review once the page is live.
- `brand-and-interface-copy`, `seo-and-ai-search`, `launch-readiness`: wording, findability, and the launch itself.

## Sources

Built on four Startup Cookbook articles, where the founder can read the human version and use the same tools in a browser:

- [What your startup website needs](https://japonics.io/startups/cookbook/what-your-startup-website-needs) (not yet reviewed by a lawyer)
- [Startup websites taken apart](https://japonics.io/startups/cookbook/startup-websites-taken-apart)
- [A headline that says what you do](https://japonics.io/startups/cookbook/headline)
- [Where to host your startup website](https://japonics.io/startups/cookbook/where-to-host-your-website)

Method: Y Combinator's Kat Mañalac on launching early and repeatedly, YC's design reviews, Paul Graham's "Do Things that Don't Scale", and Nielsen Norman Group on how people read pages. They are opinions and research from one tradition, translated here to European duties. Law and standards: Directive 2000/31/EC Art. 5, Directive 2005/29/EC Annex I, national rules on company details, WCAG 2.2, Core Web Vitals, the Open Graph protocol. The full list with notes is in `references/sources.md`.
