---
name: brand-and-interface-copy
description: Produces a brand basics sheet good enough to launch (name checks for trade mark, domain and meaning in the target languages; a wordmark and icon that work at 16 px; favicon and app icon files; a voice sheet; who owns a logo made by a freelancer or with AI) and a rewritten copy deck for the founder's screens (buttons, empty states, errors, confirmations, onboarding, emails) with before, after and the rule. Covers writing for translation into European languages (length growth, plural forms, Sie/du, vous/tu, Pan/Pani or Ty) and the order button wording consumer law prescribes. Ships a script that lints UI strings and one that writes a starter icon kit. Use when a founder asks "is this name OK", "do I need a logo before launch", "make a favicon", "rewrite the text in my app", "what should this button say", or "du or Sie in our app". Not for the landing page headline, use `landing-page`. Not for filing a trade mark, use `ip-and-open-source`.
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: website
---

# Brand basics and interface copy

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

The founder leaves with a name that has passed three checks, a mark and icon files they can ship today, one page of rules for how the company looks and sounds, and their real screens rewritten so that a stranger understands every button and every error. This skill does not design a finished identity, does not clear a name legally, and does not polish words on a product nobody has used yet beyond what launch needs.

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

Read, if they exist: `startup/brief.md`, `startup/decisions.md`, `startup/brand/`, `startup/positioning/` (category, customer, words they use), `startup/domain-and-email/`, `startup/landing-page/` and any strings file or screenshots the founder gives.

The skill has two halves. Ask which the founder needs: the brand basics (steps 1 to 5), the interface copy (steps 6 to 10), or both. Then ask only for what is missing:

1. **The name and its state.** Final or still open; whether anyone searched a trade mark database.
2. **Markets and languages.** Countries for the next three years and the languages of the product, now and planned.
3. **Where the mark is seen most.** A site and invoices, a phone's home screen, packaging or a sign.
4. **The screens.** Screenshots, a strings file (JSON, CSV) or pasted text of the screens to rewrite, in order of how many people see them. Start with sign-up, the first empty screen, the most frequent error and anything that deletes or charges.
5. **Who the user is and how they are addressed.** Private people or professionals, their age and trade, and whether existing text says du or Sie, tu or vous, Ty or Pan/Pani.

If the name is not final, do step 1 and stop the brand half there. Money spent on a logo for a name that fails the check is lost.

## Workflow

### Brand basics

1. **Check the name three ways.** Load `references/name-checks.md`. Trade marks: search TMview for identical and similar names in the founder's classes and markets, and say plainly that a search is a first filter, not clearance. Domain and handles: the exact name on the top-level domains that matter in their markets. Meaning: what the word means, sounds like and looks like in each target language, and whether it can be said on the phone. You can run the searches yourself if you have a browser, without adding any detail about the founder beyond the candidate name. Otherwise give the founder the exact steps. Result: pass, pass with a known risk, or change the name. If the evidence says change, say so first. Done when each check has a dated result and the open risks are listed.

2. **Decide which mark is needed now.** Run the cookbook decision tool. Its results: the name first, the name alone set well, a simple shape that works small, or hire a designer. Most startups need the second: the name set in a font, plus a square icon. Explain the result with the reasoning in `references/logo-and-icons.md`: a company with no advertising budget cannot teach people an abstract symbol.

3. **Make the minimum set.** Load `references/logo-and-icons.md`. With the founder: choose a font with an open licence that has every letter of every target language; set the name in three variants so there is something to compare; add at most one detail; make the icon from the first letter or one simple shape; pick one main colour and check its contrast. `scripts/icon_kit.py` writes a legible letter icon, the manifest and the head lines so the site can launch while the real mark is made. Done when the wordmark, the icon and the colour code exist as files or as exact instructions for the founder's tool.

4. **Test before anything is printed.** The five tests in the reference: 16 pixels in a browser tab, one colour, dark background, a crowd of competitors' icons, contrast. Add the cookbook's memory test: show the icon to five people for a moment, hide it, ask them to draw it. Record pass or fail for each. A mark that fails at 16 pixels goes back to step 3.

5. **Settle ownership and write the brand basics sheet.** Load the ownership section of `references/logo-and-icons.md`. Who made the mark decides what the company owns: an employee, a freelancer (a written transfer is needed, paying the invoice is not enough), a logo maker (read the licence), an AI generator (copyright is uncertain, protect the sign as a trade mark and keep a record of the human work). Fill `assets/brand-basics.md`: name and checks, the mark and its files, colour, font and licence, what not to do with the mark, ownership evidence, and the voice sheet from step 6. If a designer will be hired, fill `assets/designer-brief.md`.

### Interface copy

6. **Write the voice sheet and the glossary first.** Load `references/interface-copy-rules.md`. Six lines: who we talk to, how we address them in each language, three things we always do, three things we never do, the ten terms and their one name each, and the fixed labels for save, delete and cancel. Without this, every rewrite is taste. Take the terms from the product, not from the code. Done when the founder has confirmed the form of address per language.

7. **Lint, then read.** If there is a strings file, run `scripts/copy_lint.py` on it. It finds vague buttons, empty errors, blame, technical words, plural and concatenation problems, and labels that will not fit after translation. Then read each screen as a stranger: what is this, what can I do, what happens if I press this. The script cannot do that part.

8. **Rewrite, screen by screen.** For each string: before, after, the rule. Use the patterns in the reference for buttons, empty states, errors, confirmations of destructive actions, waiting, onboarding and transactional emails. For each real error run the cookbook builder so the message has all four parts: what failed, why, what happened to data and money, what now. Keep what the user typed. Never joke in a bad moment: the reference tells why, with Susan Kare's two stories. Where a text reveals something about a person (whether an account exists), prefer the safe wording.

9. **Check the texts the law decides.** The button that places a paid consumer order must say so in words: Directive 2011/83/EU Art. 8(2), with national wording in the country table of the reference. Open the article of each country sold to, there or through `references/official-sources.md`, and note page and day in the deck. If the founder sells to consumers online, find that button and fix it, and note the withdrawal function required for online contracts. Then hand over to `terms-of-service`. The cookbook article is marked as not yet reviewed by a lawyer.

10. **Prepare for translation.** Load `references/writing-for-translation.md`. Mark every string with a count (plural forms), every string built from pieces (word order), every short label (length growth), and the form of address per language. Add a context note for each string a translator could misread. Done when the copy deck has a "notes for translators" column filled for those strings.

11. **Hand over.** Write the copy deck to `assets/copy-deck.md` format. Append to `startup/decisions.md`: the name decision with check dates, the form of address per language, the terms fixed in the glossary. Tell the founder what was not checked: legal clearance of the name, and how the words work for real users, which only watching five people use the product will show.

### Stop and say so

Tell the founder plainly, before doing more work, when one of these is true:

- **The name fails a check.** A similar registered mark in the same field, or an embarrassing meaning in a target language, comes before any logo.
- **The mark imitates a competitor.** Refuse to draw it and send the founder to a trade mark attorney.
- **They are about to print or file with a logo from a generator or a template site.** Ownership first.
- **Weeks are going into the logo before there are customers.** A wordmark and a letter icon are enough.
- **The paid order button for consumers says "Continue".** Fix it today: the consumer is not bound by the order.
- **Nobody has watched a user go through the screens.** Rewritten copy is a guess until five people try it.

## Tools

Run from this skill's folder.

```bash
# Cookbook decision tool: which mark you need now (tool id: logo-and-icons)
python3 scripts/cookbook_tool.py show logo-and-icons
python3 scripts/cookbook_tool.py run logo-and-icons answers=2,1      # name checked; seen on the site and invoices

# Cookbook builder: an error message in four parts (tool id: interface-copy)
python3 scripts/cookbook_tool.py show interface-copy
python3 scripts/cookbook_tool.py run interface-copy action="send the invoice" reason="The bank did not answer in time." data="The invoice is saved and nothing left your account." next="Try again in a few minutes." button="Send again" help="help@example.com"

# Lint UI strings (JSON i18n file, CSV with key,text, or one string per line). No network.
python3 scripts/copy_lint.py locales/en.json
python3 scripts/copy_lint.py strings.csv --max-button 24 --json

# Starter icon kit: SVG letter icon, manifest, head lines, contrast check. No network.
python3 scripts/icon_kit.py --letters J --bg "#C8102E" --fg "#FFFFFF" --name "Example" --out ./icons
```

If Python is not available, read `tools/logo-and-icons.json` and `tools/interface-copy.json` and follow them by hand, and apply the rule list in `references/interface-copy-rules.md` to each string.

## Output

Write to `startup/brand/`:

- `brand-basics.md` from `assets/brand-basics.md`: name and the three checks; mark, icon and file list; colour and font with licence; rules of use; ownership evidence; voice sheet and glossary.
- `copy-deck.md` from `assets/copy-deck.md`: per screen, each string before and after, the rule, notes for translators, and the legally fixed texts.
- `icons/` with the starter kit, if generated.
- `designer-brief.md` from `assets/designer-brief.md`, if a designer will be hired.

## Quality bar

- Does the name section show three checks with dates and say that a database search is not legal clearance?
- Was the mark tested at 16 pixels, in one colour and on a dark background, with results written down?
- Does the sheet say who made the mark and what document gives the company the rights?
- Does every rewritten string have before, after and the rule?
- Does every error say what failed, what happened to the person's data or money, and what to do now?
- Do buttons name the action and its object, with no bare "OK" or "Submit" on anything that deletes, sends or charges?
- Is the form of address decided per language and used consistently?
- Are strings with counts and concatenation flagged for the translator?
- If consumers pay online: does the order button meet the wording rule for each country sold to, with the page and the day the article was read?
- Are all examples you added marked as made up, and nothing claimed about user research that was not done?

## When to bring in a specialist

- **Trade mark attorney or IP lawyer** before filing, when the search shows a similar earlier mark in the same field, when the name is descriptive, or before spending on print and signage. Bring: the name, the classes, the countries, the search results with dates.
- **Lawyer** for the contract with a designer or agency (transfer of rights, the wording differs by country), and for an order button wording of the founder's own invention together with the whole order screen.
- **Designer** when the mark goes on packaging, a sign or clothing and nobody on the team designs marks professionally. That is the cookbook tool's own result.
- **Native-speaking translator or reviewer** for every language nobody on the team writes well. Give them screenshots.

Japonics builds software for startups, so it has an interest in founders polishing products. A wordmark, an icon and clear errors are enough to launch.

## Related skills

- `ip-and-open-source`: trade mark filing, who owns AI output and commissioned work.
- `domain-and-email`: the domain itself.
- `positioning`: the category and the customer's own words.
- `landing-page`: headline and sales copy.
- `accessibility-check`: contrast, labels and error identification, tested on the page.
- `terms-of-service`: consumer checkout duties behind the order button.
- `consent-and-forms`: wording of consents and notices in forms.
- `honest-marketing`: claims, urgency and dark patterns in the copy.
- `seo-and-ai-search`: favicon in search results, one company description everywhere.
- `onboarding-and-retention`: first-run texts and messages after sign-up.
- `customer-support`: replies to customers and the help centre.

## Sources

Built on two Japonics Startup Cookbook articles: [Logo and icons to begin with](https://japonics.io/startups/cookbook/logo-and-icons) and [Interface copy](https://japonics.io/startups/cookbook/interface-copy), with [Trademarks](https://japonics.io/startups/cookbook/trademarks) and [Who owns AI output](https://japonics.io/startups/cookbook/who-owns-ai-output) as neighbours. The human versions have the same decision tool and error message builder in the browser.

Canon: Susan Kare's talk for Y Combinator on designing the original Macintosh icons (one designer's experience, not research); Paul Graham's essay "Change Your Name"; Nielsen Norman Group on error messages, empty states and button labels; W3C on text size in translation; Unicode CLDR plural rules; the SIL Open Font License FAQ; Google's favicon rules; Directive 2011/83/EU Art. 8.

The full list is in `references/sources.md` (generated) and `sources.extra.json` (pages opened while writing, with dates).
