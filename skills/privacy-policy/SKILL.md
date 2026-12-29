---
name: privacy-policy
description: Writes or reviews a privacy policy for a European product, built from an inventory of what it does with personal data. Ends with a draft in the market's language, an inventory and points for a lawyer. Has reference cases for B2B SaaS, consumer apps, AI products and waitlists. Use when a founder says "write our privacy policy", "we need a GDPR privacy notice", "polityka prywatności", "Datenschutzerklärung", "politique de confidentialité", "check my privacy policy", "what do I put in the policy for the waitlist, newsletter, analytics or AI features", or "our AI feature sends customer text to a model, what do we tell people". Covers GDPR Art. 13 and 14, lawful bases, retention, recipients, transfers including the EU-US Data Privacy Framework, and national rules for pl, de, fr, nl, ee and uk. Not for finding out which vendors get data (use `data-map-and-vendors`), the cookie banner (use `cookie-consent`), the data contract with customers (use `data-processing-agreement`) or terms (use `terms-of-service`).
license: MIT
metadata:
  author: Japonics
  version: "1.2.0"
  knowledge-date: "2026-12-25"
  stage: legal
---

# Privacy policy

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

The founder walks away with a privacy policy drafted from what the product does: one row per real situation, each with its data, purpose, legal basis with the article, retention with its reason, and named recipients. Or, in review mode, with a findings report on an existing policy. Every result is a draft for a lawyer's review and says so in its first lines.

This skill does not produce a policy from a template, does not guess facts it could not confirm, and does not draft for health data at scale, children, financial services or biometric data before the founder has seen a lawyer.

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

## Why this skill works the way it does

The Japonics Startup Cookbook decided not to ship a privacy policy generator, because a wrong legal document is worse than none: it makes promises the company does not keep and names someone else's suppliers. This skill answers that risk in three ways, and you must keep all three:

1. **Inventory first.** Nothing enters the policy that is not a row in the inventory, and every row has evidence.
2. **Gaps, not guesses.** A fact nobody confirmed is written as `[GAP: ...]` in the draft and listed for the founder. A draft with open gaps that touch a legal basis, a transfer or a retention period is not publishable, and you say so.
3. **Rubric before hand-over.** You review your own draft with the same rubric used on other people's policies, and you list exactly what a lawyer must confirm.

Y Combinator's own legal talk for founders takes the view that online generators are fine for basic terms and policies, that a tricky or sensitive product is where lawyer money is well spent, and that generators probably do not cover what the GDPR needs. In Europe the GDPR case is the normal case. So the default here is the careful route: a specific draft built from facts, then a short and cheap lawyer review of a short list, instead of either a generic template or an open-ended legal project.

The underlying cookbook articles carry the mark "not yet reviewed by a lawyer". Say so when you hand over.

## Before you start

1. Read `startup/brief.md`, `startup/decisions.md` and anything in `startup/legal/` (the data map and vendor register of `data-map-and-vendors`, an earlier inventory, the terms, a cookie list, a DPA). Do not ask for what is there.
2. Decide the mode: **write** (no policy yet, or the old one is a template to replace) or **review** (a policy exists and the founder wants to know what is wrong). If a policy exists and is poor, do a short review first and then write.
3. Check what you can inspect: a codebase in the working directory, a live URL, vendor dashboards the founder can read out. Inspection beats questions.
4. **Stop check.** If the product processes health, genetic or biometric data as part of what it does, is aimed at children, provides financial services, makes automated decisions with significant effects, or tracks people at scale, tell the founder now that a lawyer comes first, explain why in two sentences, and offer to prepare the inventory and the lawyer brief only. Do not draft the policy. If such data can only turn up by accident, continue and handle it as `references/lawful-bases.md` describes.
5. Ask only what you cannot find out, at most five questions in one message. The usual five are in `references/inventory-method.md`, section 4. Company country and target countries are always needed.

## Workflow: write mode

1. **Collect evidence.** If `startup/legal/data-map/` exists, start from it and only check what changed. Load `references/inventory-method.md`. Inspect the codebase (forms, schema, environment variable names, dependencies, scheduled jobs, logging, AI calls, mobile permissions) and the live site (forms, cookies, third-party scripts, emails). Never print secret values. Done when you can list every place data enters, where it goes and when it leaves, or have a gap for it.

2. **Fill the inventory.** Copy `assets/data-inventory.md` to `startup/legal/privacy/data-inventory.md` and `assets/vendor-list.md` to `startup/legal/privacy/vendor-list.md`. One row per situation, with evidence codes. The vendor list is an extract of the vendor register in `startup/legal/data-map/`: do not keep two lists. Use the cookbook tool `privacy-policy` only as a memory aid for the fields of one row. Done when each row has all columns filled or marked as a gap.

3. **Settle roles.** For each data set decide controller, processor for a customer, separate controller or joint controller (`references/inventory-method.md`, section 6). If business customers enter data about their own people, the policy covers only the company's controller part, states the split clearly, and you tell the founder that a processing agreement is needed: `data-processing-agreement`. Done when every row has a role.

4. **Choose a legal basis per purpose.** Load `references/lawful-bases.md`. One basis per purpose with its Art. 6(1) letter; the Art. 9(2) ground for special categories; the national e-communications provision in every marketing row (the existing-customer exception stands alone, without an Art. 6 letter). Write a four-line balancing note for each legitimate-interest row. Done when no row says "consent" where consent is not needed and no row says "legitimate interest" without naming it.

5. **Set retention.** Load `references/retention-periods.md`. Use what the system does. Where the law fixes a period, use it and name the kind of law. Add backups, logs and what survives deletion. Describe deletion per role. Done when each row has a period with a reason, or a gap.

6. **Check recipients and transfers.** Take entity, country, role and mechanism from the vendor register if there is one. Load `references/international-transfers.md`. For each vendor: contracting entity, job, region, access from outside the EEA, mechanism. Ask the founder to look up each US vendor on the Data Privacy Framework list and to open the vendor's data processing agreement; record the date. Run the cookbook tool `customer-data-in-ai` for each AI use. Done when no vendor has "unknown" without a matching gap.

7. **Apply the country layer.** Load `references/country-layer.md`. Take the authority with its address, the child age, the marketing rule and the language for the countries involved. For the UK add the complaints procedure. Open every article and page the draft depends on, see that it applies today, and note page and day in the inventory. Done when the authority line is copied from the authority's own page and each rule has its page and day, or is marked "unchecked" and on the lawyer list.

8. **Compare with a reference case.** Load the one or two cases that fit: `references/case-saas-b2b.md` (controller and processor split), `references/case-consumer-app.md`, `references/case-ai-product.md` (prompts, training, agents with access to mail or files), `references/case-waitlist-and-landing-page.md`. They are anonymous and their periods are examples. Use the table to find situations the inventory missed and the closing questions to test it. A row enters the policy only if the product does it; a row the case has and the product lacks is not a gap. Done when every question at the end of the case has an answer or a gap.

9. **Show the inventory before drafting.** Give the founder the filled inventory, the vendor list and the gap list in one message. Ask them to correct errors and answer gaps that block. This is the one moment to wait for input. If they cannot answer now, continue and keep the gaps.

10. **Draft.** Load `references/wording-patterns.md` and `references/art-13-14-checklist.md`. Build the document from `assets/privacy-policy-outline.md`, deleting every section whose situation does not exist. Write natively in the market's language with the correct legal terms; if several markets, write one language first and treat the others as separate drafts. Keep the status line at the top. Compare depth and tone with `assets/example-privacy-policy-ai-saas.md`, a finished policy of an invented company; never copy its facts, periods or sentences. Done when every checklist item is present or expressly not applicable.

11. **Review your own draft.** Load `references/review-rubric.md`. Run sections A to F. Fix what you can, turn the rest into gaps or lawyer points. Done when no blocker remains except open gaps, which you list.

12. **Hand over.** Write the files listed under Output. Tell the founder in this order: that the draft is a base and is published only after a lawyer has confirmed it; the gaps that block; the points for the lawyer; what else they need (cookie information, processing agreement, a short notice next to each form, a line in the terms). Append the decisions taken to `startup/decisions.md`.

## Workflow: review mode

1. Fetch or read the policy and note its date line. Read the other legal pages too if they exist, because contradictions between them are findings.
2. Collect evidence about the product as in write mode, steps 1 and 3, as far as access allows. Without access, say that the review covers the text only, which roughly halves its value.
3. Run `references/art-13-14-checklist.md` item by item: present, specific, true.
4. Run `references/review-rubric.md` sections A to F and the country layer for the countries involved. Load the reference case that fits and check the policy against its lists of what good and weak policies do.
5. Write the report from `assets/review-report.md`: verdict first, stop conditions, findings by severity with the quoted passage, the provision, the evidence and the exact replacement sentence.
6. Offer to produce the corrected draft in write mode, reusing the evidence.

For a check of all legal pages against each other and against the live site, hand over to `legal-docs-audit`.

## Tools

Run from this skill's directory.

```bash
# Fields of a single notice row, as a memory aid (builder)
python3 scripts/cookbook_tool.py show privacy-policy
python3 scripts/cookbook_tool.py run privacy-policy company="..." contact="..." data="..." purpose="..." basis="..." receivers="..." time="..." required="..." authority="..."

# May this data go into an AI tool? (decision tree; pass answers so far)
python3 scripts/cookbook_tool.py show customer-data-in-ai
python3 scripts/cookbook_tool.py run customer-data-in-ai answers=1,2
```

The builder's output is one generic block. It is never the policy: use it to check that a row has every field. If Python is not available, read `tools/privacy-policy.json` and `tools/customer-data-in-ai.json` and follow them by hand.

To find the companies that receive data, use the scanner of the `data-map-and-vendors` skill if it is installed: `python3 ../data-map-and-vendors/scripts/vendor_scan.py <repository>`.

Optional, if the `legal-docs-audit` skill is installed next to this one: `python3 ../legal-docs-audit/scripts/site_scan.py <url>` lists server-set cookies, third-party hosts, tracker signatures and form fields of a page the founder owns. It does not run JavaScript.

To hand a document over, export it. The script reads Markdown, needs no installation beyond a browser for PDF, and sends nothing:

```bash
python3 scripts/document.py check startup/legal/privacy-policy.<lang>.md                                  # text in [square brackets] is still missing
python3 scripts/document.py render startup/legal/privacy-policy.<lang>.md --out startup/legal/privacy-policy.<lang> --pdf --lang <lang>
python3 scripts/document.py compare startup/legal/privacy-policy.<lang>.md returned.docx --out startup/legal/changes.md
```

Before the final export move the change log, the lawyer list and the gaps into `privacy/lawyer-brief.md`: the script prints everything in the file. The policy itself is published as a web page; a PDF is for the lawyer and the version archive, made when it is needed. `--lang` takes en, pl, de, fr, nl or et. The export stays marked as a draft. `--final` works only when nothing is missing and `--reviewed-by` and `--reviewed-on` carry the name and date the founder gave you; never fill them in yourself. After `compare`, go through every difference: accept, refuse or answer. It also lists changes made in Word without tracking.

## Output

All under `startup/legal/`:

| File | Content |
|---|---|
| `privacy-policy.<lang>.md` | the draft in the market's language (`pl`, `de`, `fr`, `en`, ...), with the status line on top, a change log, the "to confirm with a lawyer" list and the open gaps at the end |
| `privacy/data-inventory.md` | the situations table with evidence, cross-cutting facts, balancing notes, gap list |
| `privacy/vendor-list.md` | recipients as the policy names them: entity, job, role, transfer mechanism and date checked; extract of the vendor register |
| `privacy/lawyer-brief.md` | from `assets/lawyer-handoff.md`: what to confirm and what is attached |
| `privacy/review-<date>.md` | review mode only: the findings report |

Also write a short notice for each form (who, why, link to the policy) into the draft's appendix or pass it to the `landing-page` or `waitlist` skill.

## Quality bar

- Is the first line of the draft the status line, and does your reply say that a lawyer must review it before it is published?
- Is every row of the policy backed by an inventory row with evidence?
- Does each purpose have exactly one legal basis with its article (existing-customer mail: the national exception alone), and each legitimate interest a name?
- Did you open each national rule, period and transfer decision the text relies on, with page and day in the inventory, or "unchecked"?
- Does each period have a number or an event, and a reason?
- Is every recipient named with what it does, and every transfer given a mechanism per vendor?
- Is the complaint authority correct for the country, with a current address?
- Are the controller and processor roles stated where customers enter other people's data?
- Did you compare the inventory with the reference case for this type of product, and answer its closing questions?
- Is every sentence and period from the founder's facts, with none carried over from a case or from the worked example?
- Is there no sentence that is true of any company, and no "may" where the fact is known?
- Are all unconfirmed facts visible as gaps, and is the lawyer list specific to this product?
- Was the draft written in the market's language with its legal terms, not translated word for word?
- Does it agree with the terms, the cookie information and the processing agreement on periods, vendors and roles?

## When to bring in a specialist

A lawyer who works with data protection, before drafting:

- health, genetic or biometric data as part of the product, or any special category at scale
- a product for children, or one children plainly use
- financial services, credit, insurance, recruitment or other decisions about people made by software
- large-scale tracking, profiling, location data or employee monitoring
- a mandatory data protection officer or an Art. 27 representative may be needed
- joint controllership (shared products, some advertising set-ups)
- a company in the UK, or outside Europe selling into it

A lawyer, after drafting, for every policy: the points in `privacy/lawyer-brief.md`. Bring the draft, the inventory, the vendor list and screenshots of signup, forms and the banner. A review of a short, specific list costs far less than "please write our privacy policy".

At once, with a lawyer: a personal data breach. The 72-hour clock for notifying the authority (GDPR Art. 33) does not wait for a document.

Founders who want to compare notes on how others handled their first policies and reviews can do that in a Founders Dojo Circle: https://japonics.io/startups/founders-dojo . Peers are no substitute for the lawyer.

## Related skills

- `data-map-and-vendors`: which data exists, whether it is needed, and every company that receives it; run it first when nobody knows
- `consent-and-forms`: which consents are needed, the wording and proof for each form
- `cookie-consent`: what the site stores in the browser, the banner and the cookie list
- `data-processing-agreement`: the contract when you process a customer's data, and the agreements with your own vendors
- `terms-of-service`: terms for business customers, consumers and end users, which must agree with this policy
- `legal-docs-audit`: all public legal pages checked as a set against the live product
- `ai-act-check`: duties for AI features beyond data protection
- `web-analytics`: choosing analytics that fit the consent rules
- `waitlist`: signup forms, double opt-in and consent wording
- `regulated-product-check`: whether the product falls in a regulated sector
- `app-store-launch`: the store privacy forms, which must say the same as the policy.
- `incident-and-breach-response`: when personal data has leaked.
- `specialist-review`: finds the specialist, packs the documents and records what was reviewed.

## Sources

Built on two articles of the Japonics Startup Cookbook, where the same tools run in the browser: [Privacy policy and data processing](https://japonics.io/startups/cookbook/privacy-policy) and [Customer data in AI tools](https://japonics.io/startups/cookbook/customer-data-in-ai). Both are marked as not yet reviewed by a lawyer.

Primary sources opened for this skill are listed in `references/sources.md`: the GDPR articles, the transparency guidelines WP260 rev.01, EDPB Guidelines 05/2020 on consent and 1/2024 on legitimate interest, the European Commission's adequacy page, the standard contractual clauses, and the national acts and regulators for pl, de, fr, nl, ee and uk. Method credit: Y Combinator, "Startup legal mechanics" (Carolynn Levy, Jon Levy, Jason Kwon), for the rule of spending lawyer time where the product is sensitive.

The reference cases and the worked example are anonymous or invented. They are written in our own words after reading several public policies; no company behind them is named, and none should be guessed at in front of the founder.
