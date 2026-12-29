---
name: app-store-launch
description: "Gets a mobile app (native, React Native, Flutter, Capacitor, a wrapped website or one from an AI builder) ready for the App Store and Google Play: a pre-submission report with blockers first, listing texts within the limits, answers for Apple privacy details and Google Data safety that match the real SDKs and the policy, review notes with a demo account, an account deletion page, a release plan, and a reply when the app is rejected. Covers accounts and D-U-N-S, in-app purchase and EU web payments, age, trader status. Use when a founder says \"publish my app\", \"wypuścić aplikację w App Store\", \"App im Play Store veröffentlichen\", \"Apple rejected us under 4.2\", \"fill in the Data safety form\", \"do I need an app or is the web enough\", \"can I link to Stripe from my app\". Not for the privacy policy itself (use `privacy-policy`), a web launch (use `launch-readiness`), or choosing a payment provider (use `payments-europe`)."
license: MIT
metadata:
  author: Japonics
  version: "1.2.0"
  knowledge-date: "2026-12-25"
  stage: build
---

# App store launch

<!-- review:start -->
> **Review required.** This skill makes a base to work from, not a document ready to use, and it does not replace a lawyer and an accountant or tax adviser. Never call a result final, safe, compliant or ready to sign. Keep the draft status line at the top of each document until the founder names who reviewed it and when.
>
> **End every reply that has a legal, tax or accounting side with this note**, in the founder's language, also when you only answer a question and write no file. Fill in the brackets:
>
> - English: "This is a starting point, not legal or tax advice and not a document ready to use. Confirm it with a lawyer and an accountant or tax adviser in [country] before you publish, sign, file or pay. Ask first about: [the points that matter most here]."
> - Polish: "To baza do dalszej pracy, a nie porada prawna ani podatkowa i nie dokument gotowy do użycia. Potwierdź to z prawnikiem oraz księgowością lub doradcą podatkowym ([kraj]), zanim coś opublikujesz, podpiszesz, złożysz lub zapłacisz. Zapytaj najpierw o: [najważniejsze punkty]."
>
> **Check the law on the day.** This skill gives rules, article numbers and places, not the state of the law today. Before you rely on a rule, open its text through `references/official-sources.md`, see whether it applies and since when, and write the page and the day into the result.
<!-- review:end -->

The founder leaves with a report that says "submit", "submit after these fixes" or "stay on the web", and with everything the two consoles ask for, filled in. After a refusal: with the right answer to it.

This skill does not promise approval or a date. It does not hide a feature from a reviewer, does not write reviews, does not enter answers that the app does not keep, and does not submit anything itself: the founder presses the button.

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

Apps are rarely refused for bad code. They are refused because the log-in for the reviewer fails, because an account cannot be deleted, because a library sends data that the form denies, or because the app is a website in a frame. All of that can be seen before submission. So the order is: should it be an app at all, then facts from the project, then forms, then texts.

The privacy forms are public statements. When the form, the policy and the traffic differ, there are three problems at once: with the store, with the data protection authority and with the users. So the forms are filled from the data map, never from memory.

An installed version cannot be called back. So a release plan with a stop rule belongs to the result, not to the extras.

## Before you start

1. Read `startup/brief.md`, `startup/decisions.md`, the data map, the vendor register, the privacy policy, the terms and the price page, if they exist. Do not ask for what is there.
2. **A message from a store is on the table:** go to "Workflow: a rejection". A live app is removed or an account is closed: read `references/rejection-and-appeal.md` section 5 first and name the lawyer in the first sentence.
3. **First question: what does the app do that the website cannot?** If there is no answer, load `references/app-or-web.md` before anything else.
4. **Stop signs before any listing work:** medicine or body measurements, money and loans, crypto, gambling, VPN, an app for children. Load the section in `references/review-topics.md` and send the founder to `regulated-product-check` first where a permit may be needed.
5. Find the project folder. Look at how the app is built and whether the native folders exist.
6. Ask only what you cannot find out, at most five questions in one message: (1) countries at launch and who the users are, under 18 or not; (2) who owns the store accounts, a person or a company; (3) what costs money and where it is used, in the app or outside; (4) what other people can see of what a user writes, and whether content goes to an AI company; (5) the wished date and what depends on it.

## Workflow: launch

1. **Decide app or web.** Load `references/app-or-web.md`. Give a verdict with a reason. For a wrapped website name what is missing. Done when the verdict is in `startup/decisions.md`, and at "stay on the web" stop here with the plan for the web app.

2. **Start what takes calendar time.** Load `references/accounts-testing-release.md` sections 1 and 3: account type, D-U-N-S number, checks, public address, Google's test phase. Write the start date of each. Say now if the wished date does not fit. Done when each item has an owner and a date.

3. **Read today's minimum levels.** Open the two pages named in section 2 there and write number and date into the report. If you cannot open them, give the links and leave the number open.

4. **Scan and check by hand.** Run `store_scan.py`. Then go through `references/review-topics.md`, sections 1 to 3 and those that apply. Open each finding marked "likely" in the code and confirm it or remove it. Use the app on a phone or ask the founder for a recording. Done when each blocker has a place, a rule and a fix.

5. **Fill the privacy forms.** Load `references/privacy-forms.md`. Fill `assets/privacy-forms-worksheet.md`, one row for each data type with the number of the map row. Check library settings and the maker's page. Compare with the policy. Done when there is no row without a map row and no open difference. If the policy is wrong, correct it with `privacy-policy` first.

6. **Settle the money.** Only if something costs money or an account is paid elsewhere: load `references/payments-and-subscriptions.md`. For each thing sold: used in the app or outside, way to pay, seller, refunds, VAT, for each region. Recommend one way. Done when each has a line and the questions for the accountant are written.

7. **Age, trader, access, country.** Load `references/law-and-countries.md` for the company's country and the launch countries. Open the act or store page linked there (more in `references/official-sources.md`), read it as it applies today, and note page and day in the report. Prepare the answers to the age questionnaire, the trader declaration with the address, the accessibility labels that were tested. Done when each answer has a proof.

8. **Write the store page.** Load `references/listing-and-ratings.md`. Fill `assets/listing-texts.md` and the JSON file for each language, natively. Run `listing_check.py`. Done when there are no errors, each claim has a proof, and the pictures show this version.

9. **Write what the reviewer needs.** Fill `assets/review-notes.md` and test the demo account from a clean phone. Fill `assets/account-deletion-page.md` with what the server really deletes.

10. **Plan the release.** Fill `assets/release-checklist.md`: test tracks, steps, stop rule, who looks at crashes, what is switched off on the server. Say in plain words that there is no way back for people who have updated.

11. **Hand over.** Fill `assets/pre-submission-report.md`. Reply in this order: the verdict; blockers; what takes calendar time; what is ready to paste; what a lawyer and an accountant must check before submission, with the files to bring. Append decisions to `startup/decisions.md`.

## Workflow: a rejection

1. Load `references/rejection-and-appeal.md`. Take rule number, exact words, version and pictures from the message. Remove personal data.
2. Sort it: question, form, fault, rule, business model, account.
3. Open the rule at the source and compare it with the app. Say plainly whether the store is right. Most first refusals are.
4. Choose: answer, correct the console, new build, explanation, appeal, or leave the store. Give the reason and the days it takes.
5. Fix the cause. Run the scan again: the reviewer often names only the first problem.
6. Write the reply from `assets/rejection-reply-and-appeal.md`, in English, with the way to check it.
7. Record it, and add the check to the release checklist.

## Workflow: scan only

The founder wants a quick look. Run the scan, confirm the blockers in the code, and answer with at most ten lines: blockers, declarations, what the scan cannot see. Offer the full workflow.

## Tools

Run from this skill's directory. Both scripts work offline, change nothing and need only Python.

```bash
# Read a project. First without a level, then with the number you read today on Google's page
python3 scripts/store_scan.py ../my-app
python3 scripts/store_scan.py ../my-app --android-target NUMBER --out scan.md
python3 scripts/store_scan.py ../my-app --format json --fail-on blocker

# Check store texts: length, placeholders, forbidden words, keywords
python3 scripts/listing_check.py assets/listing.example.json
python3 scripts/listing_check.py --limits

# One-page exit plan for the dependency on a store
python3 scripts/cookbook_tool.py show platform-dependency
```

The scan reads Info.plist, the Xcode project, privacy manifests, entitlements, Android manifests, Gradle files, `pubspec.yaml`, `package.json`, Expo and Capacitor configuration, CocoaPods and Swift packages, and looks for a few signals in the code. "seen" stands in a file, "likely" is worked out: confirm it. An empty result is no approval. It ends with a list of what it cannot see: read that list to the founder. For Expo, make the native folders in a copy first and scan that.

Names of libraries and rules are in `scripts/scan_rules.json`, lengths in `scripts/listing_limits.json`, each with source and date. If the date is older than three months, open the sources again and tell the founder. If you see a library that is not in the list, look it up and add a row by hand to the worksheet.

Without Python: search the project for the same files and go through `references/privacy-forms.md` and `references/review-topics.md` by hand. Count the characters in the console.

## Output

Under `startup/launch/app-store/`:

| File | Content |
|---|---|
| `report.md` | verdict, blockers first, fixes, questions, what was not checked |
| `scan.md` | output of the scan with date and commit |
| `privacy-forms.md` | both forms side by side, libraries, permissions, differences to the policy |
| `listing.json`, `listing.<lang>.md` | texts for the consoles, reasons, claims with proof |
| `review-notes.md` | text for the reviewer and demo account check. No password in the file |
| `account-deletion.<lang>.md` | public page and build list |
| `release-plan.md` | accounts, dates, tests, steps, stop rule |
| `rejection-<date>.md` | message, cause, reply, result |
| `lawyer-and-accountant.md` | questions, each with the file and the sentence |

## Quality bar

- Does the report start with a verdict, and are blockers separate from wishes?
- Was "stay on the web" really considered, with a reason written down?
- Does every store rule and legal duty have its number or article, the page and the day it was read, or the word "unchecked"?
- Was every "likely" finding confirmed in the code or on a phone?
- Do both privacy forms, the manifest, the policy and the data map say the same, and are Apple's and Google's answers filled separately?
- Was the traffic recorded, or does the report say that it was not?
- Can an account be deleted in the app and on the web, and was the server checked afterwards?
- Did the listing check run without errors, and is each claim provable today?
- Does the demo account work from a clean phone without a code?
- Is it clear who the seller is, who refunds and who pays VAT for each thing sold?
- Does the founder know which address becomes public?
- Is there a stop rule, and does the founder know that installed versions stay?
- Are there no commissions, minimum levels or dates without a page and a day?
- Is every statement known, assumed or unknown?

## When to bring in a specialist

**Lawyer, before the first submission, every time.** The forms, the consent screens, the subscription screen and the trader declaration have legal effect. Bring: the privacy worksheet next to the policy, pictures of consent, subscription and deletion screens, the terms, the list of countries, `lawyer-and-accountant.md`. Ask: which library needs consent before it starts; is the AI company a processor; does the trader decision fit; what is missing for each country.

**Lawyer at once:** a live app removed, an account closed, payouts frozen, a letter from an authority or a rights holder. Also before any work on an app for children, health, money, gambling or with own encryption, and before leaving store billing in the EU.

**Accountant, before the first payout:** the sale through the stores, reverse charge, turnover against payout, VAT with own billing. Bring a sample report from the store and the agreement.

**Someone who uses a screen reader, and a native speaker for each language:** an hour of each finds more than a week of guessing.

Say this in the reply, with what to bring. Founders who have been through reviews know which points come up in practice: a [Founders Dojo](https://japonics.io/startups/founders-dojo) Circle is one place to ask. It does not replace the lawyer.

## Related skills

- `mvp-scope`: what belongs in the first version, before anyone thinks about a store
- `launch-readiness`: server, keys, backups, sign-in, monitoring behind the app
- `launch-compliance-check`: the whole legal check of product and website before going live
- `data-map-and-vendors`: the map from which the forms are filled
- `privacy-policy`: the policy that both forms must match
- `consent-and-forms`: consent screens, push messages, children, age questions
- `cookie-consent`, `web-analytics`: when measuring needs a yes
- `terms-of-service`: terms, subscriptions, user content and platform duties
- `payments-europe`: provider, merchant of record, own checkout
- `returns-and-refunds`: withdrawal and refunds, store purchases included
- `accessibility-check`: test and statement for the app
- `ai-act-check`: duties for AI functions
- `regulated-product-check`: health, finance, gambling before the store
- `cyber-resilience-act`: duties for software products sold in the EU
- `honest-marketing`: claims in the listing, reviews
- `brand-and-interface-copy`: name, tone and texts in the app
- `ip-and-open-source`: name, icon, licences, who owns code from a builder or agency
- `incident-and-breach-response`: when a released version leaks data
- `customer-support`: who answers mail and store reviews

## Sources

Built on the Startup Cookbook articles [An app from an AI builder](https://japonics.io/startups/cookbook/app-from-an-ai-builder) and [Platform dependency](https://japonics.io/startups/cookbook/platform-dependency).

Store rules come from the official pages of Apple and Google, law from EUR-Lex and legislation.gov.uk. Every page with its day is in `references/sources.md`. For the UK, read the guidance of the ICO and Ofcom yourself. Store rules change several times a year: open the page again before you rely on a point.
