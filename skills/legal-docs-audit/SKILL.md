---
name: legal-docs-audit
description: "Audits the public legal documents of a European product as a set, privacy notice, cookie information and banner, terms, processing agreement and legal notice, against the law, against each other and against what the site and product really do. Ends with a findings report by severity (blocker, serious, minor) with the provision, the evidence, the exact fix and the points a lawyer must confirm. Includes a standard-library scanner that reports cookies set before consent, third-party hosts, tracker signatures, legal links and form fields. Use when a founder says \"check our legal pages\", \"audit my privacy policy and terms\", \"are we GDPR compliant\", \"sprawdź regulamin i politykę prywatności\", \"is our site legally ready for launch\", \"due diligence asked for our policies\", \"we copied our terms from a template\", \"does my site set cookies before consent\", or pastes URLs of legal documents. Not for writing a document from scratch: use `privacy-policy`, `terms-of-service`, `cookie-consent` or `data-processing-agreement`."
license: MIT
metadata:
  author: Japonics
  version: "1.2.0"
  knowledge-date: "2026-12-25"
  stage: legal
---

# Legal documents audit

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

The founder walks away with one report: what is wrong in the public legal documents, how bad each problem is, the provision behind it, the exact fix, and what a lawyer must confirm. The audit reads the documents as a set and tests them against the live site and, where available, the codebase.

The report is a check by an AI agent. It is not legal advice and not a certificate of compliance, and its first lines say so. It does not replace a lawyer's review: it makes that review shorter and cheaper.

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

## Why an audit of the set

Legal documents fail together. The policy names four vendors, the processing agreement six, the site loads nine. The terms promise deletion in 30 days, the policy in 90, and no job deletes anything. A banner offers "reject" and the trackers load anyway. None of this shows when one document is read alone, and all of it is what a regulator, a competitor's lawyer, an enterprise buyer's security review or an investor's due diligence finds first.

So the audit has three sides: the law, the documents, the product. It reports only what it can support with evidence, marks what it could not see, and prefers fixing the product over rewording the document.

The cookbook this collection is built on warns against document generators, and Y Combinator's legal talk for founders makes a similar point from the US side: use standard paper for the simple cases and pay a lawyer where the product is sensitive. An audit is where that advice becomes concrete, because it shows which parts of a company's documents are standard and which are not. The cookbook articles behind this skill are marked as not yet reviewed by a lawyer. Say so in the report.

## Before you start

1. Read `startup/brief.md`, `startup/decisions.md` and everything in `startup/legal/` (drafts, inventories, vendor lists, earlier audits).
2. Get the inputs: URLs or files of the documents, the site address, and the codebase if it is in the working directory. Find the documents yourself from the footer before asking for them.
3. Confirm that the site is the founder's own or that they were asked to audit it. Do not scan anyone else's site.
4. **Stop check.** If the product handles health data at scale, biometric data or children's data, or is a financial, insurance, gambling or other licensed service, say in your first lines that the documents need a specialist lawyer whatever this audit finds. Deliver the factual part only (what the site does, what exists, contradictions) and do not rate the documents or draft replacement text for the regulated parts. Use `regulated-product-check` if unsure.
5. Ask only what you cannot find out, at most five questions in one message. Usually: (1) company country and customer countries; (2) businesses, consumers or both, and do customers' own users use the product; (3) what is sold and how it is paid; (4) which documents exist outside the site (processing agreement, sub-processor list); (5) what triggered the audit: launch, a complaint, a customer's questionnaire, due diligence.

## Workflow

1. **Fix the scope and collect the set.** Load `references/audit-method.md`. List every document with URL, language, date line and version, and name the ones that are missing. Run the cookbook checklist `documents-your-site-needs` to see what should exist. Start the evidence log from `assets/evidence-log.md`. Done when the scope line and the document table are written.

2. **Observe the site.** Run `python3 scripts/site_scan.py <url>` on the home page and on every page with a form, a checkout or an embed. Read its limits: it does not run JavaScript and does not click the banner. Then do the browser check from `references/audit-method.md` section 3b if you have a browser tool. If not, give the founder the six steps and ask for the result, and mark those findings as pending. Run the cookbook decision tool `cookies-and-consent` with what was observed. Done when you know what is stored and called before consent, after reject and after accept, or have written that you could not find out.

3. **Read the product.** If the codebase is available, check what the documents promise: forms and fields, vendors and SDKs, deletion and retention jobs, consent and acceptance records, billing and renewal configuration, AI providers. Print names, never secret values. Done when each promise in the documents is marked seen, stated or inferred.

4. **Check each document for completeness.** Load `references/document-checklists.md`. Go through the lists for the privacy notice, cookies, terms, processing agreement, points of collection and readability. Use the cookbook builder `privacy-policy` to see the minimum sections a notice needs. For terms, also use the reference case for the product type as a yardstick: they are in the `terms-of-service` skill, listed in `references/document-checklists.md` section 4. A difference from a case is not a finding by itself. It becomes one when a provision, a contradiction or a practical risk stands behind it. Done when every checklist line is met, failed or not applicable with a reason.

5. **Check consistency.** Load `references/consistency-checks.md`. Fill the table of facts across documents, then the table of documents against reality. Every differing cell is a finding. Done when the table is filled.

6. **Check national information.** Load `references/country-mandatory-info.md` for the company's country and each country it sells to: legal notice, order and cancellation functions, withdrawal function, mediator or dispute statement, marketing rule, authority. Before you write a finding, open the article it depends on, at the link in that file or through `references/official-sources.md`, check that it applies today, and note page and day. For a country not listed, look the rules up and cite them, or put the question on the lawyer's list. Done when each country has its lines checked.

7. **Check unfair terms and currency.** Load `references/findings-and-severity.md`, sections 3 and 4. For consumer sales, test the refund logic with the cookbook calculator `selling-to-consumers`. Done when each red flag and outdated marker is checked.

8. **Write the findings.** Use the format and severity rules in `references/findings-and-severity.md`. Each finding has evidence, provision, an exact fix and whether a lawyer is needed. Where a fix depends on a fact you do not have, write a gap, not a guess. Blockers first.

9. **Write the report.** Fill `assets/audit-report.md`: the verdict in the first lines, counts, findings, the consistency table, a fix plan with product fixes before text fixes, the lawyer's list, and what the audit could not see. Save it and the evidence log. Use the cookbook builder `template-library` to write the brief for the lawyer.

10. **Hand over.** Tell the founder in this order: whether the documents can stay online as they are; what to switch off or fix today; what to rewrite and with which skill (table "Who repairs what" below); what goes to the lawyer. Append the date and the verdict to `startup/decisions.md`.

### Who repairs what

This skill finds and proves. The repair belongs to the skill that owns the subject:

| Finding about | Hand over to |
|---|---|
| terms: a clause, an audience, an AI agent, API, marketplace or beta | `terms-of-service` |
| withdrawal, returns, refunds, complaints policy | `returns-and-refunds` |
| checkboxes, marketing consent, text at forms, proof of consent | `consent-and-forms` |
| vendors nobody listed, data flows, places of processing, too much data collected | `data-map-and-vendors` |
| reviews, claims, price reductions, urgency, security or "GDPR compliant" badges | `honest-marketing` |
| privacy notice | `privacy-policy` |
| banner, cookies, analytics | `cookie-consent`, `web-analytics` |
| processing agreement, sub-processor list | `data-processing-agreement` |

Name the skill in the "Fix" line of the finding. Give it the finding and the evidence, so that nothing is asked twice.

## Variants

- **Quick check before a launch.** Steps 1, 2, 5 and 9 only: what exists, what the site does before consent, the contradictions. Say in the report that completeness and national rules were not checked.
- **One document.** If the founder brings only a privacy notice or only terms, still collect the others from the site: the consistency table needs them. For a deep review of one document use the review mode of `privacy-policy` or `terms-of-service`.
- **Re-audit.** Start from the last report. For each earlier finding write fixed, open or changed, with new evidence, then look for what is new since: vendors, features, countries, prices.
- **No access to the site.** Audit the texts, mark every reality check as not done, and give the founder the browser check and the list of flows to walk.
- **Questionnaire or due diligence.** Answer only what the evidence supports. An honest "open, fix planned by [date]" costs less than a claim that a buyer's own scan disproves.

## Tools

The scanner ships with this skill. It needs only Python 3, sends a generic User-Agent, makes GET requests to the page you name, to the legal pages it links and to same-site scripts, and never executes JavaScript.

```bash
python3 scripts/site_scan.py --help
python3 scripts/site_scan.py https://founder-site.example
python3 scripts/site_scan.py https://founder-site.example/signup --json
python3 scripts/site_scan.py https://founder-site.example --no-follow
```

Cookbook tools, run from this skill's directory:

```bash
python3 scripts/cookbook_tool.py run documents-your-site-needs done=1,3
python3 scripts/cookbook_tool.py run cookies-and-consent answers=1,2
python3 scripts/cookbook_tool.py show privacy-policy
python3 scripts/cookbook_tool.py run selling-to-consumers price=120 period=365 used=10 informed=1 asked=1
python3 scripts/cookbook_tool.py show template-library
```

Use `show` first to see each tool's inputs. Pass the founder's own values and say which were defaults. If Python is not available, read the files in `tools/` (for example `tools/documents-your-site-needs.json`) and follow them by hand, and do the browser check instead of the scan.

To hand a document over, export it. The script reads Markdown, needs no installation beyond a browser for PDF, and sends nothing:

```bash
python3 scripts/document.py check startup/legal/audit/audit-<date>.md                                  # text in [square brackets] is still missing
python3 scripts/document.py render startup/legal/audit/audit-<date>.md --out startup/legal/audit/audit-<date> --pdf
python3 scripts/document.py compare startup/legal/audit/audit-<date>.md returned.docx --out startup/legal/audit/changes.md
```

Send the lawyer the audit and `lawyer-brief.md`, in the format they ask for. In a repeat audit, compare the saved text of each public document with today's (`compare old.md new.md`): it shows what changed on the site since the last check, also when the date line did not change. The export stays marked as a draft. `--final` works only when nothing is missing and `--reviewed-by` and `--reviewed-on` carry the name and date the founder gave you; never fill them in yourself. After `compare`, go through every difference: accept, refuse or answer. It also lists changes made in Word without tracking.

## Output

| File | Content |
|---|---|
| `startup/legal/audit/audit-<date>.md` | the report from `assets/audit-report.md`, in the founder's language |
| `startup/legal/audit/evidence-<date>.md` | the evidence log |
| `startup/legal/audit/scan-<page>-<date>.json` | scanner output per page |
| `startup/legal/audit/lawyer-brief.md` | the questions for the lawyer with the documents listed |

The audit does not edit the published documents. Corrected drafts are written by the document skills into `startup/legal/`, each with its change log and "to confirm with a lawyer" list.

## Quality bar

- Do the first lines say that this is not legal advice or a certificate, and give the verdict plainly?
- Is the uncomfortable finding first?
- Does every finding carry evidence, a provision, an exact fix and a lawyer flag?
- Is each fact marked as seen, stated or inferred, with nothing inferred presented as seen?
- Were the documents compared with each other in one table, and with the live site?
- Was the cookie behaviour tested before consent and after reject, or is it marked as not tested?
- Are national duties checked for each country sold to?
- Does each legal finding name the page and the day its article was opened, or the word "unchecked"?
- Are the severities calibrated, with no pile of blockers hiding the one that matters?
- Does the report list what the audit could not see?
- Is the lawyer's list made of specific questions tied to clauses?
- Does each finding name the skill that repairs it?
- Is there no invented period, vendor or provision in any proposed fix?

## When to bring in a specialist

Always, for the lawyer's list in the report: liability and unfair-terms clauses, withdrawal handling, the controller and processor split, transfer mechanisms, and every point marked unchecked. Bring the report, the evidence log, the documents and phone screenshots of signup, checkout and the banner. Ask for a tracked-changes review of the corrected drafts, not for new documents.

Before relying on the audit at all: regulated products, health, biometric or children's data, automated decisions about people, employee monitoring, a complaint or letter already received from an authority or a competitor's lawyer. In the last case stop, change nothing on the site until the lawyer has seen it, and preserve the current versions.

A security specialist, when the audit finds security claims with nothing behind them.

A founder who has been through a customer's security questionnaire or a funding due diligence can tell which findings buyers and investors really ask about: a Founders Dojo Circle is one place to ask, https://japonics.io/startups/founders-dojo .

## Related skills

- `launch-compliance-check`: the wider go or no-go check before launch. It covers everything the law asks of the product and its marketing, and uses this audit for the part about published documents. Use it when the question is "can we launch", and this skill when the question is "are our documents right"
- `privacy-policy`: rewrite the notice from an inventory
- `terms-of-service`: rewrite terms clause by clause; holds the reference cases by product type
- `returns-and-refunds`: withdrawal, returns, refunds and complaints
- `consent-and-forms`: consents and texts at every form
- `data-map-and-vendors`: where data goes, which companies receive it
- `honest-marketing`: reviews, claims, prices, offers
- `cookie-consent`: the banner, the consent record and the cookie information
- `data-processing-agreement`: the contract for customers' data and the sub-processor list
- `web-analytics`: analytics choices that need no consent, or need it
- `ai-act-check`: AI features and their disclosures
- `accessibility-check`: the accessibility statement and what stands behind it
- `regulated-product-check`: whether sector law applies
- `launch-readiness`: where this audit sits before launch
- `contract-review`: somebody else's contract that you are asked to sign.
- `specialist-review`: prepares the lawyer's visit from the findings.
- `security-questionnaire`: questions from a buyer about security.

## Sources

Built on five articles of the Japonics Startup Cookbook, where the same tools run in the browser: [Documents your site needs](https://japonics.io/startups/cookbook/documents-your-site-needs), [Template library](https://japonics.io/startups/cookbook/template-library), [Privacy policy](https://japonics.io/startups/cookbook/privacy-policy), [Cookies and consent](https://japonics.io/startups/cookbook/cookies-and-consent) and [Selling to consumers](https://japonics.io/startups/cookbook/selling-to-consumers). All are marked as not yet reviewed by a lawyer.

Primary sources opened for this skill are listed in `references/sources.md`: the GDPR and Directive 2002/58/EC, the EDPB guidelines on transparency and consent, the consumer directives, the Digital Services Act, and the national statutes for pl, de, fr, nl, ee and uk. Method credit: Y Combinator, "Startup legal mechanics" (Carolynn Levy, Jon Levy, Jason Kwon).

The scanner was tested on https://example.com .
