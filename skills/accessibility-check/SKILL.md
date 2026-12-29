---
name: accessibility-check
description: Checks a startup website or app against WCAG 2.2 level AA and says whether the European Accessibility Act applies to the company. Produces a ranked findings list with success criteria and fixes, a legal position note (Directive (EU) 2019/882, the micro-enterprise exemption, national law in Poland, Germany, France, the Netherlands, Estonia and the UK), a one-day fix plan and a draft accessibility statement. Ships a script for the faults detectable without a browser and a manual test script for keyboard, focus, zoom, screen reader, forms and motion. Use when a founder asks "is my site accessible", "does the European Accessibility Act apply to us", "do we need an accessibility statement", "check our page for WCAG", "a customer asked for WCAG 2.2 AA", "BFSG", or before launch. Not for wording of error messages and buttons, use `brand-and-interface-copy`. Not for the full pre-launch review, use `launch-readiness`.
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: website
---

# Accessibility check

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

The founder leaves with a list of what stops people from using the site, ranked so the first day's work is obvious, a plain answer on whether accessibility law covers the company today and when that would change, and an accessibility statement that says only what was actually tested. This skill does not certify conformance, does not treat a clean automated scan as a pass, and does not recommend overlay widgets as a fix.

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

Read, if they exist: `startup/brief.md`, `startup/decisions.md`, `startup/accessibility/`, `startup/landing-page/`, `startup/brand/` (colours, copy deck) and `startup/legal/` (terms, because the Act asks for accessibility information there).

You need these facts. Ask only for the missing ones:

1. **What to check.** The URL, or the HTML files, of the two or three paths that matter: the home page, the page with the form or sign-up, and the purchase path if there is one.
2. **Who buys.** Consumers, businesses or both, and in which countries.
3. **Size of the company.** Number of people employed, last two years' turnover and balance sheet total, roughly. This decides the micro-enterprise question.
4. **What is sold.** A service through a site or app, a physical device, e-books, banking, transport, telecoms. Most startups sell a service online.
5. **How the site is built and who can change it.** A builder (Carrd, Framer, Webflow, WordPress), a framework, an agency.

If you cannot open the site and cannot run a browser, say so at once. You can still run the script on a URL or on saved HTML and guide the founder through the manual test, with the founder reporting what they see.

## Workflow

1. **Answer the legal question first, briefly.** Load `references/law-eaa-and-countries.md`. Walk the decision: is it a service to consumers concluded through a site or app (e-commerce services, Directive 2019/882 Art. 3(30)); is the company a micro-enterprise (Art. 3(23): read the limits on persons employed and on turnover or balance sheet total there, and how the national act counts them); which countries' implementing acts matter; the United Kingdom separately. Open each article the answer depends on, through the links in that file or `references/official-sources.md`, and note page and day. State the result as one of: outside the Act today, probably inside, inside, or cannot tell without a lawyer. Give the date or event that would change it. Done when the founder has a paragraph with the article numbers and the uncertainty marked.

2. **Say why to do the basics anyway.** One short paragraph, not a sermon: the faults in the next steps stop real customers from sending the form, a business customer or public buyer may ask for WCAG 2.2 AA in a contract, and the exemption ends with growth. Then move on.

3. **Run the static check.** For each page in scope run `scripts/a11y_check.py`. It reports missing page language and title, images without alt text, fields without labels, buttons and links without names, vague link text, heading structure, duplicate ids that break labels, blocked zoom, contrast for colours it can read from inline styles and the page's own style block, removed focus outlines and a few more. Read its "did NOT check" list aloud to the founder: the script sees markup, not behaviour. Done when each page has a findings list.

4. **Run the cookbook scorecard with the founder.** `python3 scripts/cookbook_tool.py run accessibility answers=...` with ten answers from things actually tried (y, p or n). Mark only what was checked. This gives the founder the same score they can repeat on the website later.

5. **Do the manual checks.** Load `references/manual-test-script.md`. Seven short tests: keyboard, focus visibility, zoom and reflow, contrast with a checker, forms and errors, a screen reader smoke test on a phone, motion and media. If you can drive a browser, do them yourself and note what you saw. If not, give the founder the script one test at a time and record their answers. The cookie banner and the sign-up form are tested first because they block everything behind them. Done when every test has pass, fail or not tested, with the place where it failed.

6. **Write the findings list.** Load `references/wcag-checks.md` for criterion numbers, levels and fix patterns. Merge script and manual findings. For each: what is wrong, where, who it stops, the WCAG 2.2 success criterion and level, the fix, effort (minutes, hours, needs a developer), and how it was found (script, manual, not verified). Rank: first what stops someone from completing the main path, then what makes it hard, then the rest. Done when the top five can be handed to whoever edits the site.

7. **Make the one-day plan.** From the ranked list, pick what fits in a day for this stack. Load `references/fix-recipes.md` for the markup patterns, the builder notes and the contract clause for an agency. Say which fixes need the template or the agency.

8. **Draft the accessibility statement.** Load `references/accessibility-statement.md` and fill `assets/accessibility-statement.md`. State the standard aimed at, what was tested and how, the known limitations from the findings list, a contact route and the date. Never write "fully conforms" or "compliant" on the strength of this check. If the company is inside the Act, add the service information the Directive's Annex V asks for and tell the founder a lawyer should read it.

9. **Record and set the next check.** Append to `startup/decisions.md`: legal position with date, what will be fixed by when, who owns it. Set a yearly check of the micro-enterprise limits and a re-test after each redesign.

### Stop and say so

Tell the founder plainly, before doing more work, when one of these is true:

- **The main form cannot be completed with a keyboard.** Nothing else on the list matters until it can.
- **They want a sentence saying the site is compliant.** This check cannot support it. Offer the honest statement.
- **They plan to buy an overlay widget** to be covered by launch. It does not fix the code and the money is better spent on the form.
- **The company is inside the Act and has done nothing.** The duty applies now. Findings become a dated backlog and a lawyer reads the statement.
- **Headcount or turnover is near the limit.** Plan as if inside. The exemption can end within one financial year.
- **A physical device is part of the product.** Product conformity is outside this skill.

## Tools

Run from this skill's folder.

```bash
# Static check of one page (file or URL). One GET request to the URL, nothing else.
python3 scripts/a11y_check.py https://founder-site.example/
python3 scripts/a11y_check.py saved-page.html
python3 scripts/a11y_check.py https://founder-site.example/signup --json > signup.json
python3 scripts/a11y_check.py page.html --strict        # exit code 1 if any high finding

# Cookbook scorecard for the accessibility article (tool id: accessibility)
python3 scripts/cookbook_tool.py show accessibility
python3 scripts/cookbook_tool.py run accessibility answers=y,p,n,y,n,p,y,y,n,y
```

The scorecard takes ten answers in the order shown by `show`: y yes, p partly, n no. If Python is not available, read `tools/accessibility.json` and score by hand, and check the page source for the items in `references/wcag-checks.md`.

The cookbook article is marked as not yet reviewed by a lawyer. Read any figure, fine or deadline at its source before you state it.

## Output

Write to `startup/accessibility/`:

- `findings.md` from `assets/findings.md`: scope and date; legal position; summary; ranked findings table; what was not tested.
- `fix-plan.md`: the one-day plan, then the rest by week, with owner.
- `accessibility-statement.md` from `assets/accessibility-statement.md`, in the language of the site.
- `legal-position.md`: the decision walk, article numbers, country notes, the yearly check date and the open questions for a lawyer.

## Quality bar

- Does every finding carry a WCAG 2.2 success criterion number and level, a location and a fix?
- Are script findings and manual findings told apart, and is "not tested" written where it applies?
- Is the keyboard path through the main form tested, not assumed?
- Does the legal note give the Directive article for scope, for the micro-enterprise definition and for the exemption, and treat the United Kingdom separately?
- Does `legal-position.md` name the page and the day each article and limit was read, or the word "unchecked"?
- Does it say the exemption covers services only and ends with growth?
- Does the statement avoid any claim of full conformance?
- Is there no recommendation of an overlay or widget as the fix?
- Is every statistic dated and sourced?

## When to bring in a specialist

- **Lawyer** when the company sells to consumers and is near the micro-enterprise limits, sells to consumers in several countries, works in banking, transport, telecoms or e-books, makes or imports a device, wants to rely on "disproportionate burden", or has received a complaint or a letter from an authority. Bring: headcount, two years of turnover and balance sheet total, a description of what the consumer buys and how, the findings list and the draft statement.
- **Accessibility auditor** when a customer or tender asks for a conformance report, when the product is a complex web app, or after the first round of fixes for a company inside the Act. This skill is a first review, in the spirit of W3C's Easy Checks, not an audit.
- **People who use assistive technology every day**, once the basics pass. Ask one or two to complete the main path and pay them for their time.

## Related skills

- `brand-and-interface-copy`: labels, error messages and button text that the form tests will flag.
- `landing-page`: when headings and structure need rebuilding rather than patching.
- `cookie-consent`: the banner, which is often the first keyboard trap.
- `terms-of-service`: where the Act's service information belongs for a company inside it.
- `launch-compliance-check`: the go/no-go over the whole site before launch; `launch-readiness` for the technical side.
- `consent-and-forms`: when the form itself is being rewritten, so labels and consents are done once.
- `seo-and-ai-search`: titles, headings, alt text and page language help there too.
- `app-store-launch`: store labels and review of a mobile app.

## Sources

Built on the Japonics Startup Cookbook article [Website accessibility](https://japonics.io/startups/cookbook/accessibility), with [Interface copy](https://japonics.io/startups/cookbook/interface-copy) as its neighbour. The human version has the same ten-point score in the browser.

Standards: W3C WCAG 2.2 and the WAI material on Easy Checks, accessibility statements, contrast and target size. Law: Directive (EU) 2019/882 and the national pages listed in `references/law-eaa-and-countries.md`. Common faults: the WebAIM Million, a yearly study.

The full list is in `references/sources.md` (generated) and `sources.extra.json` (pages opened while writing, with dates).
