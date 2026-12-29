---
name: data-map-and-vendors
description: 'Finds out what personal data a product collects, whether each field is needed, and every outside company that receives it. Ends with a data map (field, purpose, who sees it, where, how long), a list of data to stop collecting, a vendor register (role, entity, country, transfer mechanism, contract) and tested deletion paths. Use when a founder says "what data do we collect", "where does our data go", "who gets our users'' data", "do we need the phone number field", "which plug-ins send data out", "list our sub-processors", "can we load Google Fonts, a map or reCAPTCHA", "jakie dane zbieramy", "Datensparsamkeit", or before a privacy policy or data processing agreement is written. Covers hosting, email, payments, analytics, chat, error tracking, AI providers, fonts, maps, video, bot checks, pixels, sign-in buttons and CMS plug-ins. Not for the policy text (use `privacy-policy`), the cookie banner (use `cookie-consent`) or contract review (use `data-processing-agreement`).'
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: legal
---

# Data map and vendors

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

The founder walks away knowing which personal data the product collects, why, who can see it, where it sits and when it goes, with a shorter list than they started with and one register of every company that receives any of it. The other privacy documents are written from this map. This skill does not call a vendor "GDPR compliant", does not fill unknown cells with typical answers, and does not defend a field nobody uses.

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

Read `startup/brief.md` and anything in `startup/legal/` (an earlier map, the policy, the cookie list, vendor contracts). Then look for evidence yourself before asking: the repository, the live address, a HAR file, screenshots of the form builder or plug-in list.

Ask only for what you cannot find:

1. In which country is the company, and where are the people whose data it holds?
2. Which tools outside the code hold people's data: mailbox, CRM, spreadsheets, chat, support, accounting, AI assistants, call recorders? The card statement is the best list.
3. Do customers store other people's data in the product? Then the company is a processor for that part.
4. Can children use it, or does it touch health, biometrics, beliefs, sex life, criminal records or precise location? If yes, see "When to bring in a specialist" before step 3.
5. Who can change the site and the vendor settings?

With no code, page or recording, build the map from the answers, mark every row `founder` or `assumed`, and say that nothing has been verified.

Work with names of fields, tables and variables. Never open rows of real people, print values from `.env`, or copy a HAR into the project.

## Workflow

1. **Scan for recipients.** Run `scripts/vendor_scan.py` on the repository, and on a HAR of the first page load if there is one. Every match is a question, not a finding. Done when each row is marked in use, unused or unknown, with the evidence.

2. **Map the data.** Load `references/building-the-map.md`. Read the schema, the forms and the API inputs; go through the list of data nobody lists. Fill `assets/data-map.md`, one row per field or group with the same answers. Done when one invented person can be followed from first visit to deletion and every step touches a row.

3. **Test every field.** Load `references/field-test-and-minimisation.md`. Seven questions per field, one verdict: keep, make optional, coarsen, ask later, restrict, shorten, stop. Then check the defaults (Art. 25(2) GDPR). Record each change in `assets/minimisation-log.md`, with what happens to data already collected. Done when no field stays with "might be useful" as its purpose.

4. **Look at plug-ins, embeds and SDKs.** Load `references/plugins-and-embeds.md`. For each: what leaves on page load, does the page need it, what is the lighter alternative. Decide keep, configure, load on click, self-host, remove. Done when nothing on the first page load is unexplained.

5. **Fill the vendor register.** Load `references/vendor-roles-and-contracts.md`. For every vendor that stays: legal entity and country from its contract, role with the reason, region, access from outside the EEA, mechanism with the date checked, contract status. Open the vendor's own pages, and the law a verdict depends on (GDPR articles, the Commission's adequacy page for a transfer, links in `references/official-sources.md`); note page and day. If one does not load, write a gap. Use `assets/vendor-register.md`. Done when every row that leaves the company on the map names a register row, and the reverse.

6. **Trace deletion.** Load `references/logs-backups-deletion.md`. Logs, backups and one path per kind of person, in the second part of `assets/data-map.md`. Where nothing deletes the data, write that. Done when each period on the map names the job or setting that carries it out, or is marked as not working yet.

7. **Order the fixes.** At most ten, by harm to people first, effort second. Usual top places: secrets or full text in logs, a recipient contacted before consent, a processor without a contract, public by default, a promised deletion that does not run. If you can change the code and the founder agrees, make the small ones: remove a field, self-host fonts, scrub error reports. Do not delete stored data or switch off a live service yourself.

8. **Hand over.** Tell the founder what to stop collecting, who receives data, and the gaps. State that a lawyer must review roles, legal bases and transfers before anything built on the map is published or signed. Pass the map to `privacy-policy`, the register to `data-processing-agreement`, anything stored on devices to `cookie-consent`.

**Repeat** when a vendor, a form field, an AI feature or a country is added, and at least once a year. Run the scan again and compare with the register.

## Tools

Run from this skill's folder.

```bash
# Likely recipients from code, configuration, variable names, policy headers and WordPress plug-ins
python3 scripts/vendor_scan.py --help
python3 scripts/vendor_scan.py /path/to/repo --site example.eu
python3 scripts/vendor_scan.py /path/to/repo --format json --out vendors.json
python3 scripts/vendor_scan.py --har home.har --page saved.html --site example.eu

# Cookbook tools
python3 scripts/cookbook_tool.py list
python3 scripts/cookbook_tool.py show platform-dependency
python3 scripts/cookbook_tool.py show customer-data-in-ai
```

The scanner reads files only, makes no network requests and prints names, never values. It knows about 200 services, listed in `scripts/vendor_signatures.json`; hosts and API keys it does not know appear as "unknown". It cannot see tools used outside the code, what a tag manager loads, or whether a dependency is used. An empty result proves nothing.

`platform-dependency` builds a one-page exit plan for a vendor the product cannot run without; `customer-data-in-ai` sorts which data may go into an AI tool. If Python is not available, search the manifests, the variable names and the templates for the names in the signature file, and read `tools/*.json` for the questions.

## Output

Write into `startup/legal/data-map/`:

| File | Content |
|---|---|
| `data-map.md` | every field with purpose, source, place, access, period, evidence; logs and backups; deletion paths (`assets/data-map.md`) |
| `vendor-register.md` | every company that receives data; the only list, from which the policy and the agreement take extracts (`assets/vendor-register.md`) |
| `minimisation-log.md` | what is no longer collected, what was coarsened or shortened, and why (`assets/minimisation-log.md`) |

These are internal working papers, not texts to publish. In the reply: the three most important facts, the fields to stop collecting, the ordered fixes, the gaps with who can close them.

## Quality bar

- Does every row have evidence, and are `assumed` rows counted as gaps?
- Is each purpose an action somebody in the company can point to?
- Was at least one field questioned, and is the reason for keeping each sensitive field written down?
- Does every vendor have a role with a reason, and not only the word "processor"?
- Are entity, region and mechanism taken from the vendor's own page or contract, with a date, or marked as a gap?
- Did you open the rule behind each verdict on a role, a sensitive field or a transfer, with page and day noted, or "unchecked"?
- Are tools outside the code included?
- Do social plug-ins, pixels, fonts, maps and bot checks appear, although "we only embed them"?
- Do AI prompts, traces and embeddings have their own rows?
- Does each period name what carries it out?
- Do the map and the register agree with the published policy, and is every contradiction reported?
- Are there no values of secrets, no real people's records and no HAR contents in the files?
- Does the reply say that a lawyer must review the result?

## When to bring in a specialist

Send the founder to a data protection lawyer, with the map and the register, when:

- special category data, children, criminal records, identity numbers, face or voice recognition, or tracking of location or employees is involved: before collecting, not after;
- an impact assessment may be required (Art. 35);
- a vendor's role is disputed or joint, or a pixel sends customer lists to an advertising company;
- data goes to a country without an adequacy decision;
- the scan finds data going somewhere it should not: this may be a personal data breach with a 72-hour clock for notifying the authority (Art. 33). Same day.

For keys found in the code or an open storage bucket, bring in a security specialist at once and replace the keys. For retention of invoices and payroll data, ask the accountant.

Every result needs a lawyer's review before the policy or agreement built on it is published or signed.

## Related skills

- `privacy-policy`: turns the map into the text people read
- `data-processing-agreement`: contracts with customers and vendors, breach and request procedures
- `cookie-consent`: what is stored on the device, and the banner
- `consent-and-forms`: wording and proof of consent for the fields that stay
- `web-analytics`: measuring with less data
- `ai-act-check`: duties for AI features beyond data protection
- `launch-compliance-check`: all legal checks before going live
- `legal-docs-audit`: published pages compared with what the product does
- `incident-and-breach-response`: when one of these vendors reports a breach.
- `app-store-launch`: SDKs inside a mobile app and the store privacy forms.
- `data-act-and-switching`: leaving a vendor with your data.
- `security-questionnaire`: the same vendor list as an answer to a buyer.

## Sources

Built on three articles of the Japonics Startup Cookbook: [Privacy policy and data processing](https://japonics.io/startups/cookbook/privacy-policy), [Customer data in AI tools](https://japonics.io/startups/cookbook/customer-data-in-ai) and [Platform dependency](https://japonics.io/startups/cookbook/platform-dependency).

Opened for this skill: the GDPR articles named in the references, the EDPB's guidelines on data protection by design and by default and on controllers and processors, two judgments of the Court of Justice on social networks, a Munich judgment on remotely loaded fonts, the CNIL's guide for developers, and the documentation of several vendors, whose terms change: read the page again before relying on it. The list is in `references/sources.md`.
