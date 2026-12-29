---
name: web-analytics
description: Produces a measurement plan for a startup website or app with the question the numbers must answer, three to five events, one tool with setup notes for the founder's stack, a weekly review sheet and the lines to add to the privacy and cookie policies. Chooses between analytics that need no consent banner and analytics that do, with the legal consequences in Europe (ePrivacy Art. 5(3), CNIL's audience measurement exemption, the UK statistics exception, Google Analytics and US transfers). Use when a founder asks "which analytics tool should I use", "do I need a cookie banner for analytics", "Plausible or Google Analytics", "set up PostHog", "what should I track", "is Google Analytics legal in the EU" or wants a tracking plan. Not for the consent banner itself, use `cookie-consent`. Not for revenue, retention and product-market fit numbers, use `metrics-and-pmf`. Not for the whole privacy policy, use `privacy-policy`.
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: website
---

# Web analytics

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

The founder leaves with one page that says which question the numbers must answer, the three to five events that answer it, one tool chosen for stated reasons, how to install it on their stack, what the choice means for consent in their visitors' countries, and a fifteen-minute weekly review. This skill does not set up five tools, does not promise that a "cookieless" label settles the legal question, and does not read meaning into ten visits.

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

Read, if they exist: `startup/brief.md`, `startup/decisions.md`, `startup/analytics/`, `startup/legal/` (privacy policy, cookie policy, record of the consent decision), `startup/landing-page/` and `startup/metrics/`. Do not ask for what is already there.

You need five facts. Ask only for the missing ones:

1. **What exists and how busy it is.** A site with a few visits a day, a site with real traffic, or an app people log in to. Rough visits per week.
2. **The question for this month.** What decision is waiting for a number? "Is the headline clear", "which channel brings enquiries", "where do people drop out of sign-up".
3. **Where the visitors are.** Countries of the company and of the visitors. The stricter country sets the rule.
4. **Paid advertising.** Whether Google, Meta or LinkedIn ads run now or within three months. Ad platforms need their own tags and consent.
5. **The stack and what is already installed.** Site builder or framework, any tags or consent tool in place, who can edit the code.

If the founder gives a URL, run the tracker scan (see Tools) before asking question 5. It often answers it.

## Workflow

1. **Decide whether to measure at all.** Run the cookbook decision tool with the founder's answers. With a few visits a day a chart shows noise: the honest result is Search Console, a count of forms, and asking each person how they found the site. Say this plainly and stop the tool discussion there. Done when the founder has a result id (`none`, `simple`, `ga4`, `posthog`) and you have explained why.

2. **Turn the question into numbers.** Load `references/what-to-measure.md`. Write the founder's question, the decision it feeds, and three to five events that answer it. For a marketing site the default is the cookbook's four numbers read top to bottom: visits, sources, clicks on the main button, forms sent. For an app, follow the Y Combinator funnel: sign-up, one core action, payment. Reject any event that would not change what the founder does next week: measuring only what is needed is also a legal duty (GDPR Art. 5(1)(c)). Switch off automatic capture of everything if the tool offers it. Done when every event has a name, a trigger, at most three properties, and the decision it informs, and nothing else is collected.

3. **Check what is already running.** If there is a site, run `scripts/tracker_scan.py` on the home page and the page with the form. List each tool found, whether it loads before consent, cookies set by the first response, and personal data in addresses. This is where most surprises appear: an old pixel, a tag manager nobody opened for a year, an email address in a thank-you URL. Tell the founder the scan reads raw HTML only and that the browser test in the reference is the real one. Done when the list is in the plan under "Current state".

4. **Choose the consent path.** Load `references/consent-and-law.md`. Two paths exist. Path A: a tool that stores nothing on the device and reads nothing from it, so ePrivacy Art. 5(3) is not triggered, and GDPR still applies to the processing. Path B: a tool that uses cookies or similar storage, which needs prior consent in most of Europe, with national exemptions for plain statistics in France, the Netherlands and the United Kingdom under conditions. Apply the country table for every country with meaningful traffic and take the strictest. Before you write the verdict, open the provision for each of those countries (links in the table and in `references/official-sources.md`), see that it applies today, and note page and day. Write the reasoning, not only the verdict, and mark the provider's own statements as the provider's. Done when the plan states: path, legal basis under GDPR, whether a banner is needed and in which countries, and what remains unknown.

5. **Pick one tool and write the setup.** Load `references/tools-and-setup.md`. One tool for the site. A second only when there is an app with users (product analytics) or paid ads (the ad platform's own measurement). Write install steps for the founder's actual stack, the configuration that keeps the chosen consent path true (region, retention, IP, replay masking, consent mode), goal or event definitions, how to exclude the team, and UTM conventions. Write the table "what goes to whom": for each kind of data the company that receives it, its role, the country, and whether it may use the data for itself. State no price or plan limit from memory: name what to compare and read the provider's page. Done when a non-technical founder could hand the section to whoever edits the site.

6. **Write the policy lines.** Load `references/policy-lines.md`. Produce the paragraph for the privacy policy and the row for the cookie policy or cookie table, filled in for the chosen tool: purpose, data, legal basis, recipient and country, retention, how to object. If `startup/legal/` holds a policy, write the lines as an insert and say where they go. Do not rewrite the policy: that is `privacy-policy`. Done when the lines name the real provider and the real retention period.

7. **Set the weekly review.** Copy `assets/weekly-review.md`. Fill in the events, the first week's numbers if any, and one change to make. Explain the small-numbers rule from the reference: below roughly a hundred events a week, a change is a hint and several similar weeks are evidence. Done when a calendar slot, an owner and the first "one thing to change" exist.

8. **Record the decision.** Append to `startup/decisions.md`: tool, consent path, countries considered, date, what would make the founder revisit it (ads start, an app launches, a law changes). Update `startup/brief.md` if the stack changed.

### Stop and say so

Tell the founder plainly, before doing more work, when one of these is true:

- **A few visits a day.** No tool will teach them anything this month. Search Console, a count of forms and conversations.
- **No question.** If they cannot name a decision that waits for a number, do not install anything yet.
- **A second or third tool "to be safe".** Each one adds a processor, a policy entry and often a banner. Refuse until a question needs it.
- **Session recording on screens with health, financial or children's data.** Not before a lawyer has seen the setup.
- **The scan shows advertising tags loading before consent.** Fixing that comes before any new measurement.
- **An A/B test at low traffic.** With a few hundred visits the result would be chance. Offer five conversations instead.

## Tools

Run from this skill's folder.

```bash
# Cookbook decision tool for the analytics article (tool id: analytics)
python3 scripts/cookbook_tool.py show analytics
python3 scripts/cookbook_tool.py run analytics answers=2,2      # a site people visit, no Google ads
python3 scripts/cookbook_tool.py run analytics answers=3,1      # an app, find where people stop

# What is already on the site, before any consent choice
python3 scripts/tracker_scan.py https://founder-site.example/
python3 scripts/tracker_scan.py saved-page.html --json
```

`tracker_scan.py` sends one GET request to the address given and nothing else. It reads raw HTML: tags injected by a tag manager or after a click are invisible to it. If Python is not available, read `tools/analytics.json` and follow the questions by hand, and view the page source for script tags.

The cookbook tool gives no prices or plan limits: read them on the provider's page. The analytics article is marked as not yet reviewed by a lawyer: repeat that where the plan relies on its country notes.

## Output

Write to `startup/analytics/`:

- `measurement-plan.md` from `assets/measurement-plan.md`: question and decision; current state from the scan; event table; tool and reasons; consent path with country table and what is unknown; setup steps; policy lines; review routine; when to revisit.
- `events.md`: the event table alone, for whoever implements it (name, trigger, properties, where it fires, how to test it).
- `weekly-review.md` from `assets/weekly-review.md`.
- An insert for `startup/legal/` if a policy exists there, named `analytics-policy-lines.md`, kept in `startup/analytics/` until the founder or `privacy-policy` merges it.

## Quality bar

- Does the plan start with a question and a decision, not with a tool?
- Are there five events or fewer, each tied to something the founder would change?
- Is exactly one site analytics tool recommended, with the reason a second one is or is not added?
- Does the consent section name ePrivacy Art. 5(3) or its national version for each country considered, and mark vendor statements as vendor statements?
- Does each national rule carry the page and the day it was read, or the word "unchecked"?
- Are prices and plan limits left out, or read today on the provider's page with the address and date?
- Does the plan say, for each kind of data, which company receives it, in which country, and whether it reuses it?
- Is everything collected tied to an event in the table, with automatic capture switched off or justified?
- Do the policy lines name the provider, the data, the legal basis, the retention and how to object?
- Is there a line saying what the numbers cannot show at this traffic level?
- Did you tell the founder that the country notes have not been reviewed by a lawyer?

## When to bring in a specialist

- **Privacy lawyer** when analytics are linked to a user account or a customer record, when session recording is planned, when visitors include children, patients or bank customers, when a regulator or a customer's security questionnaire asks about transfers to the United States, or when the founder wants to rely on a statistics exemption in a country where the authority has not published one. Bring: the list of tools from the scan, what each stores on the device, the country where each keeps data, the provider's data processing agreement, and the draft policy lines.
- **Developer** when events must fire from server code, when a tag manager already holds tags nobody can explain, or when the site is a single-page app and page views are not counted.
- No specialist is needed to install one cookieless tool on a brochure site and add a paragraph to the privacy policy.

Japonics builds software for startups, so it has an interest in founders wanting more engineering. Installing analytics on a marketing site is not a reason to hire anyone.

## Related skills

- `cookie-consent`: the banner, the consent record and the cookie table when the chosen path needs consent.
- `data-map-and-vendors`: the list of all companies that receive data. Add the analytics provider there.
- `consent-and-forms`: what the measured forms may ask, and consent for a newsletter.
- `privacy-policy`: the full policy that the lines from step 6 go into.
- `metrics-and-pmf`: revenue, retention and the signs of product-market fit once people use the product.
- `landing-page`: when the weak number is clicks on the main button.
- `marketing-channel`: when the weak number is visits.
- `seo-and-ai-search`: Search Console and what people searched for.
- `data-processing-agreement`: the contract with the analytics provider.

## Sources

Built on the Japonics Startup Cookbook article [Analytics to begin with](https://japonics.io/startups/cookbook/analytics), with [Cookies and consent](https://japonics.io/startups/cookbook/cookies-and-consent) and [First metrics](https://japonics.io/startups/cookbook/first-metrics) as neighbours. The human version has the same decision tool in the browser.

Method: Y Combinator Startup School, the lectures by Adora Cheung on goals and by Ilya Volodarsky on analytics, retold in our own words in `references/what-to-measure.md`. Law: Directive 2002/58/EC Art. 5(3), GDPR, the national rules and regulator pages listed in `references/consent-and-law.md`. Vendor facts come from the vendors' own documentation and are marked as such.

The full list is in `references/sources.md` (generated) and `sources.extra.json` (pages opened while writing, with dates).
