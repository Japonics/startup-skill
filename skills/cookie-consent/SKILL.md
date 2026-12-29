---
name: cookie-consent
description: Decides whether a website or app needs a cookie banner at all, then produces a cookie table (name, provider, purpose, lifetime, category), lawful banner copy, a cookie policy and an audit of the existing setup with fixes, for the EU and the UK. Use when a founder asks "do I need a cookie banner", "is my cookie banner legal", "write our cookie policy", "can I use Google Analytics without consent", "set up Consent Mode", "which analytics need no banner", "audit my cookies", or has just added a pixel, a chat widget or an embedded video. Covers the ePrivacy rule on storing and reading information on a device and its national versions in Poland, Germany, France, the Netherlands, Estonia and the United Kingdom. Not for the privacy policy itself, use `privacy-policy`. Not for choosing an analytics tool on product grounds, use `web-analytics`. Not for form checkboxes and marketing consent, use `consent-and-forms`.
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: legal
---

# Cookie consent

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

The founder walks away with a list of everything their site stores or reads on a visitor's device, a decision on whether a banner is needed, and, if it is, banner copy, a cookie policy and a tested setup. This skill does not certify a site as compliant, and it does not design a banner around rules that are still a draft.

The cookbook article behind this skill has not yet been reviewed by a lawyer. Say so when you hand over the result, and list what a lawyer must confirm (see "When to bring in a specialist").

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

Read `startup/brief.md`, `startup/legal/privacy/` and `startup/landing-page/` if they exist. Read `startup/legal/data-map/` too, if it exists. Take the company's country, the markets and the list of suppliers from there.

Facts you need. Ask only for those you cannot find:

1. Which countries are the visitors in, and where is the company established? The rule is national law in each country, so the answer changes what "exempt" means.
2. The site's address, or the repository, or a HAR file. Without one of them you can only write a plan, and you say so.
3. What the founder wants from statistics and ads in the next three months: nothing, visitor counts, conversion tracking for paid ads, remarketing, session recordings.
4. Is the site aimed at children, or does it handle health or other sensitive topics? If yes, stop at the inventory and send the founder to a lawyer with it.
5. Who can change the site: the founder, a developer, an agency, a site builder. This decides how concrete the fixes have to be.

## Workflow

### 1. Take the inventory

The law is about the device, not about cookies. Everything a site stores on, or reads from, a visitor's device counts: cookies, localStorage, sessionStorage, IndexedDB, tracking pixels, tracking links, fingerprinting scripts and SDKs in a mobile app. Load `references/what-counts-and-what-is-exempt.md` for the test.

Build the inventory from evidence, in this order of preference:

- **A HAR file from a fresh browser profile.** Ask the founder to record one (the steps are in `references/audit-method.md`), or record it yourself if you have a browser tool. Then run the scanner from the Tools section.
- **The source code.** Run the scanner on the repository or the built site. It finds known third-party scripts, embeds and storage calls.
- **The live page.** With the founder's agreement, run the scanner with `--url`. It downloads that one page and nothing else.

The scanner lists candidates. It cannot see what a script does after it loads, so mark its output "found by scan, purpose assumed" until the founder or the vendor's documentation confirms the purpose.

Done when: every entry has a name, who sets it, where it was seen and a purpose with its evidence, in the table from `assets/cookie-table.md`.

### 2. Classify every entry

For each entry decide one category and write the reason next to it:

- **Transmission**: needed only to carry the communication (load balancing).
- **Strictly necessary**: without it the service the visitor explicitly asked for does not work (login session, cart, CSRF token, the consent choice itself).
- **Country exemption**: audience measurement or site improvement that a specific national rule exempts, with every condition of that rule met. Load `references/law-by-country.md`, open the national provision linked there and see that it applies today; note page and day.
- **Consent**: everything else. Statistics by default, advertising, remarketing, session recording, most embeds, A/B testing that follows people.

"Useful to us" is not "necessary for the visitor". The data protection authorities' taskforce noted that sites label things essential that are not (EDPB Cookie Banner Taskforce report, paragraphs 26 to 30), and that the site owner must be able to show why each one is essential. When in doubt, classify as consent.

Done when: no entry is left as "unknown", or the unknown ones are listed for the founder to ask the vendor about.

### 3. Decide: no banner, a smaller setup, or a banner

Run the cookbook tool `cookies-and-consent` with the founder's answers and compare with your classification. Then put the three options to the founder in this order, because the first is cheapest and safest:

1. **Remove what needs consent.** Drop the tracker, load the embed only after a click, self-host the font. Result: no banner. For a site with a few hundred visits a month this is usually the right answer, and you say so.
2. **Replace with something exempt.** A statistics tool that stores nothing on the device, or one configured to meet a national exemption. This works only in countries where such an exemption exists and only if the test in step 6 confirms the vendor's claim. A vendor saying "no banner needed" is the vendor's statement about its own product.
3. **Keep it and ask for consent.** Then the banner must be a real one.

If visitors come from several countries, design for the strictest country on the list. Say which one that is.

Append the decision to `startup/decisions.md` with the date, the options considered and who decided.

Done when: the founder has chosen, and each consent entry is either removed, replaced or kept behind consent.

### 4. Design the banner (only if option 3)

Load `references/banner-and-consent-mode.md`. Write the copy from `assets/banner-copy.md` in the language of each market. The banner must do all of this:

- Nothing in the consent category loads before the choice. A banner in front of scripts that already run is decoration.
- "Reject" on the same layer as "Accept", as a button of the same kind and weight.
- No box ticked in advance (GDPR recital 32, CJEU C-673/17 Planet49).
- A choice per purpose (statistics, marketing, embedded content), with the vendors named.
- No wall: access to the site does not depend on accepting, except where a national authority accepts a specific paid alternative, which is lawyer territory.
- A permanent "Cookie settings" link or icon to change the choice, as easy as giving it (GDPR Art. 7(3)).
- A record of the choice that the founder can show later (GDPR Art. 7(1)): what was shown, what was chosen, when, which version of the text.
- A set time after which the choice is asked again, and no asking again on every visit after a refusal.

If the founder uses Google tags, set Consent Mode v2 as that reference describes, in the basic implementation unless a lawyer has approved the advanced one. Explain the trade-off in one paragraph: basic loses modelled data for people who refuse, advanced sends requests to Google before any consent.

Done when: the copy exists for each market, and a developer could build the behaviour from your description without asking a question.

### 5. Write the cookie policy

Fill `assets/cookie-policy-template.md` from the table. One row per entry, grouped by category. Each row: name, provider and country, purpose in plain words, lifetime, category, whether data leaves the EEA. State how to change the choice and where the privacy policy is. The policy describes what the site does today, not what it might do.

If `startup/legal/privacy/` holds a privacy policy, check that every provider in the cookie table also appears there as a recipient. Report any mismatch. Do not edit the privacy policy from this skill: that is `privacy-policy`.

Done when: every row of the table is in the policy and nothing is in the policy that the scan did not find.

### 6. Audit the setup

Follow `references/audit-method.md`. Three recordings in a fresh profile: before any choice, after "Reject", after "Accept". Run the scanner with all three. A consent entry seen in the first or second recording is a finding, whatever the banner says.

Write each finding with: what was seen, where, which rule it touches, how serious, the fix, and who can make it. Use `assets/audit-report.md`.

If you could not test (no browser, no HAR, the site is not live), say that the audit is a desk review of the code and that the three-state test is still to be done by the founder. Give them the steps.

Done when: the audit lists findings with fixes, or states "no findings in this test" with the date, the browser and the pages tested.

### 7. Hand over

Tell the founder, in this order: the decision, what must change before launch, what was tested and what was not, what a lawyer must confirm, and when to repeat the check (after every new plugin, tag, embed or site redesign, and at least every six months).

## Tools

Run from this skill's folder.

```bash
# Cookbook decision tree: is a banner needed. One number per question; run with fewer to see the next question.
python3 scripts/cookbook_tool.py show cookies-and-consent
python3 scripts/cookbook_tool.py run cookies-and-consent answers=1,1,1

# Scanner: lists cookies, storage use, third-party hosts and known trackers. Offline unless --url is given.
python3 scripts/storage_audit.py --help
python3 scripts/storage_audit.py --source /path/to/site-or-repo
python3 scripts/storage_audit.py --har before.har
python3 scripts/storage_audit.py --har before.har --after-reject reject.har --after-accept accept.har --site example.eu
python3 scripts/storage_audit.py --url https://example.eu --format json
```

The scanner reads files you give it and, with `--url`, downloads that single page. It sends nothing else anywhere. A HAR file can contain session cookies and form contents: ask the founder to record it logged out, and do not copy cookie values into any file you write. The scanner prints names and never values.

If Python is not available, read `tools/cookies-and-consent.json` and follow the questions by hand, and do the inventory with the browser steps in `references/audit-method.md`.

## Output

Write to `startup/legal/cookies/`:

- `cookie-table.md`: the inventory with category and reason per entry, the date and how it was collected.
- `decision.md`: banner or no banner, the option chosen, the strictest country designed for, known, assumed and unknown.
- `banner-copy.md`: first layer, settings layer, button labels, per market language. Only if a banner is needed.
- `cookie-policy.md`: the policy as a draft for the lawyer, per market language, with the status line on top.
- `audit.md`: the three-state test, findings, fixes, owner, retest date.

Update `startup/brief.md` with the analytics and advertising tools in use, and append the decision to `startup/decisions.md`.

## Quality bar

- Is every entry in the table backed by a scan, a recording or the vendor's documentation, and marked which?
- Does each "strictly necessary" entry say which requested service breaks without it?
- For each country the site serves, does the result name the national provision and the authority, with the page and the day you read them, or "unchecked"?
- Is any exemption for statistics tied to a specific country and to all of its conditions, not applied EU-wide?
- Does the banner have Reject next to Accept, no pre-ticked box, a per-purpose choice and a way back?
- Does the result say plainly whether scripts were tested to wait for the choice, or that this was not tested?
- Does the policy list exactly what the table lists?
- If a change of the cookie rule comes up: did you open the procedure file and follow section 10 of the country reference?
- Did you say that the source article is not yet lawyer-reviewed and list what a lawyer must confirm?

## When to bring in a specialist

Send the founder to a data protection lawyer in their main market, with the cookie table and the audit, when:

- the site is aimed at children, or deals with health, sexuality, religion, politics or other sensitive subjects;
- they want to measure visitors without cookies by device features, by IP address or by "server-side" tagging, and call it consent-free;
- they plan "accept or pay", or to block content for people who refuse;
- they want Consent Mode in its advanced form, or any signal sent to an advertising company before consent;
- they rely on a national exemption for statistics with a tool run by a large advertising company;
- an authority or a claimant has written to them. In Germany, warning letters from competitors and associations are common: do not answer one without a lawyer.

What a lawyer must confirm before the result is relied on: the classification of each "strictly necessary" and "country exemption" entry, the choice of strictest country, the consent record and its retention, and the wording of the banner in each language.

## Related skills

- `privacy-policy`: the policy that names the same providers as recipients and explains transfers.
- `web-analytics`: which statistics tool to use and what to measure.
- `legal-docs-audit`: a check of all the site's documents together.
- `landing-page`: where the banner and the settings link sit on the page.
- `consent-and-forms`: checkboxes, newsletter and marketing consent, app permission prompts. A choice in the banner covers none of them.
- `data-map-and-vendors`: which companies, plug-ins and SDKs receive data. Its list and the cookie table have to match.
- `launch-compliance-check`: the go or no-go over the whole site before launch.
- `data-processing-agreement`: the contract with each analytics or consent tool vendor.

## Sources

- Japonics Startup Cookbook: [Cookies and consent](https://japonics.io/startups/cookbook/cookies-and-consent), with the same decision tool in the browser. Not yet reviewed by a lawyer.
- Directive 2002/58/EC (ePrivacy), Art. 5(3), and its national versions listed in `references/law-by-country.md`.
- Regulation (EU) 2016/679 (GDPR), Art. 4(11), 6, 7, 13 and recital 32.
- EDPB, Report of the Cookie Banner Taskforce.
- EDPB, Guidelines 2/2023 on the technical scope of Art. 5(3), version 2.0.
- CNIL, cookies and other trackers: questions and answers, and audience measurement.
- UK: PECR regulation 6 and Schedule A1.
- The full list with notes is in `references/sources.md`; the pages opened while writing are in `sources.extra.json`.
