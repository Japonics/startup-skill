---
name: data-processing-agreement
description: Produces the data processing paperwork a European startup needs on both sides - the annexes of a data processing agreement (DPA) for its own business customers, built on the European Commission's standard clauses, and a clause-by-clause review of a DPA that a vendor or customer sent. Also produces a records of processing starter, a vendor and sub-processor register, a breach response sheet, a data subject request procedure and a check of AI tools before customer data goes into them. Use when a founder says "a customer asked for our DPA", "write our data processing agreement", "review this DPA", "who are our sub-processors", "do we need a record of processing", "we had a data breach", "someone asked us to delete their data", "can we put customer data into ChatGPT or Claude", or fills in a security questionnaire. Not for the public privacy notice, use `privacy-policy`. Not for cookies, use `cookie-consent`. Not for the terms themselves, use `terms-of-service`.
license: MIT
metadata:
  author: Japonics
  version: "1.2.0"
  knowledge-date: "2026-12-25"
  stage: legal
---

# Data processing agreement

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

The founder walks away with a role map (where the company is a controller and where a processor), a DPA draft for their customers, a reviewed position on any DPA they were sent, and the four working documents that make the DPA true in practice: records of processing, a vendor register, a breach sheet and a request procedure. This skill does not rewrite the Commission's clauses, does not invent security measures the company does not have, and does not sign off a contract.

The cookbook articles behind this skill have not yet been reviewed by a lawyer. Say so when you hand over the result, and list what a lawyer must confirm.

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

Read `startup/brief.md`, `startup/legal/data-map/` (data map, vendor register), `startup/legal/privacy/` (privacy policy, inventory), `startup/legal/terms/` and `startup/build/` if they exist. The data map and the supplier list are the raw material: do not ask for them again if they are there.

Pick the mode from the request. Several can run in one session.

| Mode | The founder says | You produce |
|---|---|---|
| A. Draft | "a customer wants our DPA" | role map, DPA annexes, cover terms, sub-processor list |
| B. Review | "look at this DPA" | a review with a position per clause and the changes to ask for |
| C. Housekeeping | "what else do we need", "we had an incident", "someone wants their data" | records of processing, vendor register, breach sheet, request procedure |
| D. AI tools | "can we use AI on customer data" | a check per tool and a go, change or stop |

Ask only what you cannot find:

1. Company's country, and the countries of its customers and of the people whose data is processed.
2. What the product does with customer data, in two sentences, and whether any of it is health, biometric, children's, financial or location data.
3. The suppliers that touch that data: hosting, database, email, SMS, support desk, analytics, error tracking, AI models. Name, country, what they do. With access to the code, `data-map-and-vendors` finds most of them for you.
4. The security measures that exist today, not planned ones.
5. For mode B: the document, which side the founder is on, and what the deal is worth to them. A small monthly subscriber and a hospital group do not get the same negotiating effort.

## Workflow

### 1. Draw the role map

For every flow of personal data, decide who decides why and how it is processed. That party is the controller (GDPR Art. 4(7)); whoever processes on its behalf is the processor (Art. 4(8)). Load `references/roles-and-art-28.md`, section 1, for the tests and the cases that fool people. Before you write a role, a period or a transfer tool into a document, open the article behind it (`references/official-sources.md`) and note page and day.

A typical B2B startup has three rows:

- its own users, leads and staff: controller, covered by the privacy policy;
- data its business customers put into the product: processor, needs a DPA with each customer;
- its suppliers: the startup is their customer, as a controller for its own data and as a processor passing customers' data on to sub-processors.

Write the map before anything else. A DPA drafted for the wrong role is worse than none, and a processor that starts deciding purposes itself is treated as a controller for that processing (Art. 28(10)).

Done when: every flow has a role, a reason, and the document that covers it.

### 2. Mode A: draft the DPA for the startup's customers

Choose the body first:

- **The Commission's clauses** (Implementing Decision (EU) 2021/915): the first choice for a processor with many customers in several countries, or when a customer's lawyer will read every line.
- **Our own agreement, `assets/dpa.html`**: when both sides want one short document, when the customer asks for terms the clauses do not allow inside them (use of data by AI features, a fee for extra help, a liability rule), or when a supplier with no DPA must sign one with the startup as the controller. It covers every point of Art. 28(3), but nobody has declared it sufficient, so a data protection lawyer reads it first. Fill it with the commands under Tools, then go to points 5 and 6 below.

The Commission's clauses meet Art. 28(3) and (4) by decision of the Commission, exist in every EU language, and a customer's lawyer has little to argue with. Load `references/commission-clauses-how-to.md`.

With the Commission's clauses:

1. **Do not edit the clauses.** Clause 2 allows only filling in and updating the annexes. Anything else goes into the main contract or a cover page, and must not contradict the clauses.
2. **Choose the options.** Clause 7.7: general authorisation for sub-processors with a notice period (the usual choice for a product with many customers) or specific authorisation per sub-processor. Clause 5 (others may join): keep it if resellers or group companies will accede.
3. **Fill the four annexes** from `assets/dpa-annexes-template.md`: parties; description of processing; technical and organisational measures; sub-processors. Annex III lists what is true today. A measure the company does not run is a breach of contract waiting to be found.
4. **Write the cover terms**: how the DPA is concluded (accepted with the terms, electronically, Art. 28(9)), the notice period for new sub-processors and what the customer can do if it objects, the hours for breach notice, audit mechanics, deletion and return periods, which document prevails. Each is a commercial choice inside what the clauses allow; the reference gives the usual range and the reason.
5. **Check transfers.** For every sub-processor outside the EEA, name the transfer tool. Load `references/international-transfers.md` and open the adequacy page and the participant list it names; note page and day.
6. **Check it against Art. 28 item by item** with the table in `references/roles-and-art-28.md`, section 2.

If a customer is in the UK, or the founder's company is, say what changes (same reference, section 7).

Done when: the annexes contain no bracket the founder cannot fill, each sub-processor has a country, a service and a transfer basis, and every Art. 28(3) letter maps to a clause.

### 3. Mode B: review a DPA someone sent

Load `references/review-checklist.md`. Read the whole document first, then:

1. State which side the founder is on and whether the roles in the document match the role map. If they do not, stop and say so: the rest of the review depends on it.
2. Go through the checklist. For each point give: what the document says (clause number), whether it meets Art. 28, whether it is usual, and a position: accept, ask to change (with proposed wording in plain terms), or refuse.
3. Separate the legal minimum from the commercial ask. Art. 28 does not require unlimited liability, a 24-hour breach notice or audit rights at any time: those are negotiating positions, and the founder may accept or resist them according to the deal.
4. Flag what the founder cannot actually do. A promise to delete all data within 7 days when backups roll for 35 is a promise to break.
5. Rank: three things to change first, then the rest.

Write it with `assets/dpa-review-template.md`. Do not paste the counterparty's whole document into the output.

Done when: every checklist row has a position and the top three asks are worded so the founder can send them.

### 4. Mode C: the working documents

Load `references/controller-housekeeping.md` and produce what is missing:

- **Records of processing** (Art. 30): one file as controller, one as processor. Start from `assets/ropa-controller.csv` and `assets/ropa-processor.csv`. Small companies are not exempt for processing that is not occasional, and customer accounts are not occasional.
- **Vendor and sub-processor register** from `assets/vendor-register.csv`. If `startup/legal/data-map/vendor-register.md` exists (the `data-map-and-vendors` skill writes it), copy its rows and add only the contract columns; if it does not and nobody can name the suppliers, run that skill first. One row per supplier with the role, the data, the country, the DPA and its date, the transfer tool, and where the public sub-processor list lives. The data protection authorities expect a controller to have the identity of every processor and sub-processor to hand at all times (EDPB Opinion 22/2024).
- **Breach response sheet** from `assets/breach-response-sheet.md`: who decides, the 72-hour clock, the customer notice as a processor, the log.
- **Data subject request procedure** from `assets/dsr-procedure.md`: one month to answer, how to verify identity, what a processor does with a request that belongs to its customer.

If an incident is happening now, skip everything else: go to the breach sheet, start the log with the time the company became aware, and tell the founder to call a lawyer today if personal data is involved.

Done when: each document names a person, not a role nobody holds.

### 5. Mode D: customer data and AI tools

Run the cookbook tool `customer-data-in-ai` for the specific file or use. Then check each AI tool with `references/ai-tools-and-customer-data.md`: plan type, training, retention, DPA, sub-processors, location. Where the startup is a processor, an AI model provider that receives customers' data is a sub-processor: it goes into Annex IV or the public list, with the notice period the DPA promises, before it is switched on.

Done when: each tool has a verdict (use, change plan or settings first, do not use for this data) with the page where the founder can verify it.

### 6. Hand over

Tell the founder: what was produced, what is marked assumed or unknown, the three things to do this week, what a lawyer must confirm, and the dates to review (sub-processor list on every change; everything once a year). Append decisions to `startup/decisions.md`.

## Tools

Run from this skill's folder.

```bash
# Draft privacy notice for one purpose. Use it to cross-check that every sub-processor is also named as a recipient.
python3 scripts/cookbook_tool.py show privacy-policy
python3 scripts/cookbook_tool.py run privacy-policy company="..." contact="..." data="..." purpose="..." basis="..." receivers="..." time="..." required="..." authority="..."

# Decision tree: may this specific text or file go into an AI tool. One number per question.
python3 scripts/cookbook_tool.py show customer-data-in-ai
python3 scripts/cookbook_tool.py run customer-data-in-ai answers=1,2,2,1
```

Our own agreement, with a folder per customer:

```bash
python3 scripts/document.py start assets/dpa.html startup/legal/dpa/<customer>/dpa.json     # empty data file with every field
python3 scripts/document.py check assets/dpa.html startup/legal/dpa/<customer>/dpa.json     # what is missing
python3 scripts/document.py render assets/dpa.html startup/legal/dpa/<customer>/dpa.json --out startup/legal/dpa/<customer>/dpa --md
```

Markdown is enough to read, correct and discuss. When the founder asks for a file to sign or send, use `--pdf` in place of `--md`; `--docx` makes a Word file if the other side wants one.

Under Polish law and in Polish, use `assets/dpa.pl.html` in all three commands: `python3 scripts/document.py render assets/dpa.pl.html startup/legal/dpa/<customer>/dpa.json --out startup/legal/dpa/<customer>/dpa --md`. Dates are written out (`20 grudnia 2026 roku`), so that a sentence does not end with two full stops.

Decisions in the data file: our role, general or specific consent to sub-processors, transfers, use by AI features, liability. The filled example next to the template shows every field; its companies are invented. Take values from the founder, leave unknown ones null, and never fill in `_status.reviewed_by` yourself. `--notes` prints an internal copy with the explanations: it does not go to the other side.

When a customer sends the Word file back: `python3 scripts/document.py compare sent.docx returned.docx --out changes.md`, then review the changes with mode B.

Tool ids used: `privacy-policy`, `customer-data-in-ai`. If Python is not available, read `tools/privacy-policy.json` and `tools/customer-data-in-ai.json` and follow them by hand.

## Output

Write to `startup/legal/dpa/`:

- `role-map.md`: flows, roles, reasons, covering document.
- `dpa-annexes.md`: Annexes I to IV of the Commission's clauses, filled in, plus the chosen options.
- `dpa-cover-terms.md`: conclusion, sub-processor change procedure, breach notice hours, audits, deletion and return, hierarchy, transfers.
- `<customer>/dpa.json`, `dpa.md`: our own agreement, if it was chosen instead of the Commission's clauses.
- `sub-processors.md`: the public list, with the date and the change log.
- `review-<counterparty>.md`: one per DPA reviewed.
- `records-of-processing-controller.csv`, `records-of-processing-processor.csv`.
- `vendor-register.csv`.
- `breach-response.md`, `dsr-procedure.md`.
- `ai-tools.md`: the check per tool.

Update `startup/brief.md` with the roles and the supplier list.

## Quality bar

- Does the role map explain each role by who decides purposes and means, not by who pays?
- Are the Commission's clauses left untouched, with every company-specific term in an annex or the cover terms?
- If `assets/dpa.html` was used: is the reason for not using the Commission's clauses written down, does `check` report no gap, and does the reply say that a lawyer has not read it?
- Does Annex II list categories of people and of data concretely enough that a stranger could tell what the product holds?
- Is every measure in Annex III one the company runs today?
- Does each sub-processor have a legal name, country, service, data received and transfer basis?
- Does every period (notice of new sub-processors, breach notice, deletion) carry a number, and can the company keep it?
- Did you open the provisions and decisions the result rests on (GDPR Art. 28, the transfer decision, the form rules of the chosen law), with page and day noted, or "unchecked"?
- In a review: does every finding cite the clause and separate legal minimum from commercial ask?
- Is every adequacy or framework statement dated, and was a US vendor's participation in the Data Privacy Framework checked on the official list or marked unknown?
- Did you say that the source articles are not yet lawyer-reviewed and list what a lawyer must confirm?

## When to bring in a specialist

A data protection lawyer, with the role map, the annexes and the vendor register, when:

- the product processes health, biometric, genetic or children's data, criminal records, or data used to decide about people's jobs, credit or insurance;
- a customer is a bank, insurer, hospital, public body or a company with its own mandatory DPA and a deal that matters;
- a counterparty asks for unlimited liability, indemnities or penalties tied to data protection;
- data goes to a country without an adequacy decision and the supplier cannot show its transfer tool;
- the roles are not clear, or the company and its customer both decide purposes (joint controllers, Art. 26);
- there is a breach with a likely risk to people: the 72 hours run from awareness, so call the same day;
- a data protection authority writes to the company.

What a lawyer must confirm before the DPA is relied on: the role map; the option chosen in Clause 7.7 and the notice period; liability wording in the main contract against the DPA; the transfer basis per sub-processor; the governing-law and UK variants; the breach and deletion periods against what the company can deliver.

Japonics builds software for startups and can be the processor or the sub-processor in a contract like this. Have your own lawyer check any DPA with a software supplier, Japonics included.

## Related skills

- `data-map-and-vendors`: which data exists, whether it is needed and every company that receives it. The register there feeds Annex IV here.
- `privacy-policy`: the notice to people whose data the company controls.
- `terms-of-service`: the main contract the DPA attaches to, including liability.
- `cookie-consent`: device storage and tracking on the website.
- `legal-docs-audit`: checks that the documents agree with each other.
- `launch-readiness`: security, backups and access, which Annex III must describe truthfully.
- `ai-for-founders`: the team's rules for AI tools.
- `ai-act-check`: duties when AI is part of the product.
- `first-customers`: where security questionnaires and DPA requests come up in a sale.
- `incident-and-breach-response`: the full procedure when data leaks, with clock, triage and notices.
- `b2b-contracts`: the main contract this agreement is attached to.
- `customer-support`: recognises data requests that arrive as ordinary messages.
- `security-questionnaire`: the customer's questions on security and vendors.
- `contract-review`: the customer's main contract around its own DPA.
- `specialist-review`: finds the specialist, packs the documents and records what was reviewed.

## Sources

- Japonics Startup Cookbook: [Privacy policy and data processing](https://japonics.io/startups/cookbook/privacy-policy) and [Customer data in AI tools](https://japonics.io/startups/cookbook/customer-data-in-ai), with the same tools in the browser. Neither has been reviewed by a lawyer yet.
- Regulation (EU) 2016/679 (GDPR), Art. 4, 26, 28, 29, 30, 32, 33, 34, 44 to 49.
- Commission Implementing Decision (EU) 2021/915: standard contractual clauses between controllers and processors.
- EDPB Guidelines 07/2020 on the concepts of controller and processor; EDPB Opinion 22/2024 on processors and sub-processors.
- European Commission: adequacy decisions; standard contractual clauses for transfers (Decision 2021/914).
- The full list with notes is in `references/sources.md`; the pages opened while writing are in `sources.extra.json`.
