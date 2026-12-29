---
name: launch-compliance-check
description: "Runs one check of a website, app or product before it goes live and gives a go or no-go sheet: every item with status, evidence, owner, fix and the skill that fixes it. Covers company data, privacy policy, cookies, consents, forms, terms, returns, checkout, analytics, where data goes, plug-ins, real reviews, promises and numbers that hold, accessibility, AI disclosure, email, image rights, children, regulated areas and local rules in six countries and elsewhere. Use when a founder asks \"can we go live\", \"what is missing on my site\", \"legal checklist before launch\", \"is my landing page legal\", \"do I need an Impressum\", \"which country's rules apply\", \"czy mogę wystartować ze stroną\", or is about to publish a page, shop, SaaS or AI product. Not for code, access control and backups: use `launch-readiness`. Not for writing one document: use `privacy-policy`, `terms-of-service` or `cookie-consent`. Not for comparing finished documents with each other: use `legal-docs-audit`."
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: legal
---

# Launch compliance check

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

The founder leaves with one sheet that says go, go with conditions or no-go for this launch, and for every item what was seen, who fixes it and how. This skill does not write the policies, does not certify a site as compliant, and does not give a small landing page the list of a shop.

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

1. Read `startup/brief.md`, `startup/decisions.md`, `startup/legal/`, `startup/landing-page/` and `startup/launch/` if they exist. An item already settled there needs a check that it still matches the site, nothing more.
2. Find the site or the build yourself: an address, a staging copy, a folder with HTML. If you can see it, look before you ask.
3. Ask only for what is missing, five questions at most, in one message:
   - What goes live and when: a page, a waitlist, a SaaS, a subscription, a shop, a marketplace, an app? Is there AI in it?
   - Who are the customers: companies, consumers or both? In which countries do you want them, and where is the company registered?
   - What does a person leave or pay on the site, and what happens to it next?
   - Which reviews, numbers and promises on the page can you prove today?
   - Who can change the site, and who decides about the launch?

If the product touches money of other people, health, food, credit, jobs, insurance, education or children, say in your first reply that this needs a specialist whatever the sheet says, and start with L20.

## Workflow

### 1. Name the situation and shorten the list

Load `references/scope-matrix.md`. Choose one base situation (landing page, waitlist, B2B SaaS, B2C subscription, shop, marketplace) and add a layer if it applies (AI product, mobile app). The matrix gives each of the 22 areas a level:

- **B**: blocks the launch if it fails.
- **T**: blocks it only if the trigger question is answered yes.
- **30**: fix within 30 days of launch.
- **-**: does not apply. Write "not applicable" and the reason in four words.

Tell the founder how many areas are left. A landing page that collects nothing usually has six or seven to look at, and you say so, because a founder who sees 22 items for one page stops reading.

Done when: the situation, the layers and the target countries are written at the top of the sheet.

### 2. Decide which countries' rules count

Load `references/local-rules.md`, section 1. Two questions: where is the company established, and at which countries is the site directed? For consumers the second one usually decides (Rome I, Art. 6). A site that can merely be opened in a country is not directed at it. A site in that country's language, with its currency, delivery or adverts, is.

Done when: a list of countries exists, each with the fact that puts it there. "All of Europe" is not an answer: name the two or three where the first customers are, and note that adding a country re-opens L22.

### 3. Pre-fill the sheet with the scanner

Run `scripts/launch_scan.py` (see Tools) on the pages that go live: home, pricing, sign-up, checkout. It fills in what a page shows and marks the rest "unknown". Three habits:

- `fail?` is a lead. Open the page, confirm it, then write `fail`.
- The scanner never writes "pass". A link called "Privacy policy" says nothing about what is behind it.
- If a page is built by a script, the scan sees an empty shell. Use a browser tool, or ask for the rendered page saved as a file.

If there is no site yet, run the same areas as an interview and write on the first line that nothing was seen.

### 4. Go through the areas

Load `references/area-tests.md`. For each area that applies there is one short test you can carry out yourself, what counts as a pass, and the skill to hand over to. Work in this order, because an early failure can end the exercise: L20 regulated activity, L01 identity, L02 to L05 data and consents, L06 to L08 contract and money, L12 to L14 truth, then the rest.

For each item record in `assets/evidence-log.md` what you opened, when, and what you saw. Four statuses only:

| Status | Meaning |
|---|---|
| pass | you saw it on the live or staging page, and it matches what the product does |
| fail | you saw that it is missing, wrong or untrue |
| not applicable | the matrix or the trigger question rules it out, with the reason |
| unknown | nobody has shown it yet. The founder's word alone stays unknown for a level B item |

Do not repeat the work of the other skills here. Find the gap, name the skill, move on. When the founder wants it fixed now, switch to that skill and come back to the row.

### 5. Add the local rules

For each country from step 2 take its section in `references/local-rules.md` and turn each line into a row under L22: mandatory company data, language, cancellation and withdrawal functions, complaint and dispute information, price display, registrations and authority. For a country without a section, follow section 9: seven questions and the official portals that answer them. Open the source for every rule that decides a go or no-go, at the link there or through `references/official-sources.md`, check that it applies on the launch day, and write page and day into the sheet.

### 6. Decide

Fill in `assets/go-no-go-sheet.md`.

- **No-go**: at least one level B item, or a T item with its trigger met, is `fail`.
- **No-go until answered**: such an item is `unknown`. An unknown blocker is not a small matter: the launch waits until somebody opens the page or asks the person who knows.
- **Go with conditions**: every blocker passes or does not apply, the lawyer's review is named with a date, and open 30-day items each have an owner and a date.
- **Go**: the same with no open items.

Blockers are failures that mislead people, take their data or money without a basis, or cannot be undone after launch. The list with reasons is in `references/scope-matrix.md`. Do not soften one because the launch date is near. Offer the smaller launch instead: remove the form, the checkout, the fake review or the country, and most blockers go with it. A page that says what the product is, who is behind it and how to write to them can usually go up this week.

A fake door (a button for something that does not exist yet) is allowed and is not a blocker by itself. It fails when the person is deceived: they pay, or leave data, or believe the product exists after they have clicked. The page after the click has to say openly that this is a test of interest. `honest-marketing` has the wording.

### 7. Hand over and set the next check

Tell the founder, in this order: the decision, the blockers with the fix for each, what can go live today if they cut something, what nobody has seen yet, and what the lawyer has to confirm. Then the 30-day list with owners.

Write the triggers from `assets/recheck-triggers.md` into the sheet: a new country, a new form, plug-in, tracker, price model, AI feature or claim re-opens the rows it touches. Append the decision to `startup/decisions.md`.

Say plainly that this is the legal half. Code, access control, secrets and backups are `launch-readiness`, and a product with sign-in needs both before the first user.

## Tools

Run from this skill's folder.

```bash
# Pre-fill the sheet from your own live or staging pages. GET only, no form is submitted.
python3 scripts/launch_scan.py https://www.example.com https://www.example.com/pricing --own-site --situation b2c
python3 scripts/launch_scan.py https://staging.example.com --own-site --situation b2b,ai --json

# From files: a build folder, or a page saved from the browser.
python3 scripts/launch_scan.py --html ./dist --situation waitlist

# The matrix of areas and situations.
python3 scripts/launch_scan.py --matrix

# Cookbook checklist of documents: pass the numbers of the finished items.
python3 scripts/cookbook_tool.py show documents-your-site-needs
python3 scripts/cookbook_tool.py run documents-your-site-needs done=1,3,4
```

Situations: `landing`, `waitlist`, `b2b`, `b2c`, `shop`, `marketplace`, and the layers `ai` and `app`. The scanner reads the pages you name, up to six legal pages they link to on the same site, and `/.well-known/security.txt`. It needs `--own-site`, which is the founder's confirmation: do not add it for a competitor's site. It prints cookie names and never values. If Python is not available, open the pages and go through `references/area-tests.md` by hand.

## Output

Write to `startup/legal/launch-check/`:

- `go-no-go.md` from `assets/go-no-go-sheet.md`: the situation, the countries, the decision, one row per area, the local rows, the conditions, the lawyer's list.
- `evidence-log.md` from `assets/evidence-log.md`: what was opened, when, what was seen, by whom.
- `recheck.md` from `assets/recheck-triggers.md`: which change re-opens which row, and the date of the next check.

Update `startup/brief.md` with the target countries and append the decision to `startup/decisions.md`.

## Quality bar

- Does the first line of the sheet say what was seen directly and what rests on the founder's word?
- Is every row one of pass, fail, not applicable or unknown, and does every pass point to a line in the evidence log?
- Is every level B item that nobody has seen marked unknown, and does the decision wait for it?
- Does each fail have an owner by name, a fix and a skill?
- Is the list short for a small page, with the reason for each item left out?
- Is there a row for each target country, with the act or authority, the page and the day it was opened, or the word "unchecked"?
- Were reviews, numbers and promises checked against proof, and not only for tone?
- Is a fake door judged by whether people are deceived, and not refused outright?
- Is the decision one of the four, without softening, and is there a smaller launch on offer when it is no-go?
- Did you tell the founder that a lawyer must review the result, and which questions to bring?

## When to bring in a specialist

- **A lawyer in the main market, before launch**, for every site that sells, opens accounts or collects personal data. Bring the go/no-go sheet, the evidence log, the drafts, the list of countries and the list of vendors. Ask them to confirm: which countries' law applies, the mandatory company data, the classification of blockers, the consents, the terms and the withdrawal set-up.
- **A lawyer in each further country** where consumers are targeted. One policy translated into five languages is not five countries' law.
- **A specialist at once** when L20 has a yes or a maybe, when children are users, or when special categories of data (GDPR Art. 9) are collected. The launch waits.
- **An accountant or tax adviser** before the first sale: invoices, VAT on sales to consumers in other countries, registration.
- **At once, before any reply**: a warning letter, a letter from a consumer or data protection authority, or a claim about an image or a font.

The cookbook article behind this skill has not yet been reviewed by a lawyer. Say so.

## Related skills

- `launch-readiness`: the technical half: secrets, access control, backups, incident page.
- `privacy-policy`: L02 and the notice for children in L19.
- `cookie-consent`: L03. `web-analytics`: L09.
- `consent-and-forms`: L04 and L05.
- `data-map-and-vendors`: L10 and L11. `data-processing-agreement`: the contract with each vendor found there.
- `terms-of-service`: L06. `returns-and-refunds`: L07. `payments-europe`: L08.
- `honest-marketing`: L12 to L14 and fake doors.
- `accessibility-check`: L15. `ai-act-check`: L16. `domain-and-email`: L17.
- `ip-and-open-source`: L18. `regulated-product-check`: L20.
- `legal-docs-audit`: once the documents exist, whether they agree with each other and with the site.
- `community-and-support`: where to find a lawyer, a clinic or an authority's help line.
- `app-store-launch`: the store layer when the product is a mobile app.
- `cyber-resilience-act`: when you ship an app, device or library, not only a website.
- `specialist-review`: turns the open legal points into one prepared visit.

## Sources

- Japonics Startup Cookbook: [Documents your site needs](https://japonics.io/startups/cookbook/documents-your-site-needs), with the same checklist in the browser. Not yet reviewed by a lawyer.
- Directive 2000/31/EC, Art. 5 and 6; Directive (EU) 2017/1132, Art. 26; Directive 2011/83/EU with Art. 11a added by Directive (EU) 2023/2673; Regulation (EC) No 593/2008 (Rome I), Art. 6; Directive 2013/11/EU, Art. 13; Regulation (EU) 2022/2065, Art. 11 to 16.
- Court of Justice, joined cases C-585/08 and C-144/09, on when a site is directed at a country.
- National acts and government portals for six countries, listed in `references/local-rules.md`.
- The full list with notes is in `references/sources.md`; the pages opened while writing are in `sources.extra.json`.
