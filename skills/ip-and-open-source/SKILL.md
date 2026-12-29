---
name: ip-and-open-source
description: Checks that a startup owns what it sells and prepares the papers - an IP ownership table with fixes, transfers of rights from founders, contractors and employees, an open-source inventory and licence policy, and the trademark file (clearance record, filing brief, transfer, licence, coexistence agreement, IP register for the data room, plan for a warning letter). Use when a founder asks "does the company own the code", "our freelancer wrote the app, is it ours", "do I need an IP assignment", "can I use this GPL or AGPL library", "should I register a trademark", "EUIPO or national", "the trademark is in my name, move it to the company", "we got a cease and desist letter", or when an investor asks for proof of IP. Covers Poland, Germany, France, the Netherlands, Estonia and the UK, AI-generated code, SBOMs and the SME Fund. Includes an offline licence script. Not for patents. Not for who owns AI output as such, use `ai-act-check`. Not for the founders' agreement, use `founders-agreement`.
license: MIT
metadata:
  author: Japonics
  version: "1.3.0"
  knowledge-date: "2026-12-27"
  stage: legal
---

# IP and open source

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

The founder walks away knowing, person by person and library by library, whether the company holds the rights to its product, what is missing, and how to repair it, plus a plan for protecting the name. Where a transfer is missing, the skill fills in a draft from `assets/ip-assignment.html` for the lawyer. It never calls that draft ready to sign: form requirements differ by country, and a void transfer looks exactly like a valid one until someone tests it.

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

Read `startup/brief.md`, `startup/founders/`, `startup/company/`, `startup/build/` and `startup/legal/` if they exist. If you have access to the repository, read its history and manifests yourself instead of asking.

Three parts. Run the ones the request needs; an investor's due diligence needs all three, and the IP register (step C6) on top.

| Part | Question | Result |
|---|---|---|
| A. Ownership | Did everyone who made the product transfer their rights to the company, validly? | Ownership table with gaps |
| B. Open source | Whose code is inside, and do its licences allow how we ship? | Inventory, risks, policy |
| C. Trademark | Is the name free, where do we protect it, and does the company own the mark? | Trademark plan and papers |

Ask only what you cannot find:

1. Company's country and date of incorporation; where each person who wrote code, designed or wrote copy lives and under what kind of contract.
2. How the product reaches users: SaaS only, a mobile or desktop app, on-premise installs, a browser front end, an SDK given to customers, hardware.
3. Was anything built before the company existed, at a previous job, at a university, or with grant money?
4. For the name: the name, what is sold under it, and the countries for the next three years.
5. Is a funding round, a sale or a large customer contract coming? It sets the urgency.

## Workflow

### Part A. Ownership

**A1. List the authors.** Everyone who contributed code, design, text, data models, the logo, the domain and the brand name: founders, employees, freelancers, agencies and their subcontractors, interns, students, friends. From a repository, the history gives names and dates:

```bash
git -C /path/to/repo shortlog -sne --all
git -C /path/to/repo log --all --format='%an|%ae|%ad' --date=short | sort -u | head -50
```

Commit authors are evidence, not the full list: pair programming, squashed merges and design work do not show. Ask who is missing.

**A2. For each author, find the default rule.** Load `references/ownership-by-country.md`. The law that matters is usually that of the author's country and contract, not the company's. In short: an employee's code written within their duties belongs to the employer in every country covered here (Directive 2009/24/EC Art. 2(3) and its national versions); everyone else keeps their rights until they transfer them in the form their law requires. Shares in the company transfer nothing.

**A3. Match the paper.** For each author: is there a contract with the company (not with a founder personally), does it transfer or exclusively license the rights, is it in the required form, does it name the ways the software may be used and allow changes, does it cover work done before it was signed, and when do the rights pass? Run the cookbook scorecard `who-owns-the-code` on the founder's answers taken from documents, not memory.

**A4. Check the special cases** (same reference, sections 8 to 10): work before incorporation; work done while employed elsewhere or at a university; code produced with AI assistants; code from a previous startup; open-source contributions by outsiders to the company's repository.

**A5. Write the table and the repair plan.** Use `assets/ownership-table.md`. Each gap gets a severity, the fix, and who signs. Load `references/assignment-checklist.md` for what the repairing document must contain per country, and prepare the brief for the lawyer: authors, countries, contract types, repositories, dates. Where the gap is a missing or doubtful transfer, fill in `assets/ip-assignment.html` (Tools), one document for each author: it covers work made before and after formation, by a founder, a contractor or an employee, with the wording switched by the author's country. In Germany it grants exclusive rights of use, because copyright cannot be transferred there. Order the repair as the cookbook advises: start with people still on good terms, sign a transfer of existing work listing repositories and a cut-off date, and if someone refuses, estimate the cost of rewriting their part.

Also check that the company holds the keys: repository, cloud, domain and app store accounts in the company's name. Access is not a right, and a right without access is not much use. `launch-readiness` covers accounts.

Done when: every author has a row, every row has a status (covered, gap, unknown) with the document that proves it, and each gap has a fix.

### Part B. Open source

**B1. Build the inventory.** Run the licence script on the repository (Tools section). It reads lockfiles, manifests, installed package metadata and SBOM files offline and lists each component with its licence and a risk class. For a GitHub repository, also export the SBOM (Insights, Dependency graph, Export SBOM) and feed it to the script: it includes transitive dependencies and licences GitHub has detected. Components the script reports as "unknown" need a look at the package's own licence file.

**B2. Establish how each component is used.** A licence's duties depend on what the user receives. For each flagged component record: does it ship to users (mobile, desktop, on-premise, browser bundle) or run only on the server; is it modified; is it linked into the product or run as a separate service; is it only a build or test tool. Load `references/open-source-licences.md`.

**B3. Decide per flagged component.** Run the cookbook tool `open-source-in-your-product` for each GPL, AGPL, unlicensed or custom-licensed component, then write one of: keep (with the duty to fulfil), keep with a boundary written down, replace, buy a commercial licence, ask a lawyer. A public repository without a licence gives no permission: treat it as "do not use".

**B4. Cover what scanners miss.** Code pasted from forums or generated by an assistant; fonts, icons, images, datasets and model weights, which have their own licences; "source-available" licences that are not open source (see the reference).

**B5. Attribution.** Almost every licence, permissive ones included, requires keeping the copyright and licence notices. Generate a third-party notices file for what ships, and check that it is in the app or the documentation.

**B6. Write the policy.** Fill `assets/licence-policy.md`: allowed without asking, allowed after approval, not used. Name the approver. Say that it covers pasted and AI-suggested code.

**B7. If the founder wants to publish their own code**, use the last section of the reference to choose a licence, and check Part A first: you can only license what the company owns.

Done when: the inventory has no unexplained "unknown" among components that ship, each strong-copyleft or unlicensed item has a decision, and the policy names a person.

### Part C. Trademark

Load `references/trademarks.md`.

**C1. Can the name be a mark?** Descriptive and generic names are refused. Say so before any money is spent.

**C2. Search.** Tell the founder how to search TMview for identical and similar marks in the relevant classes, and to check search engines, app stores, company registers and domains. If you have a browser tool, do the search and record the date and the hits. A similar earlier mark for similar goods is a stop sign: that is the moment for a trade mark attorney.

**C3. Choose classes and territory.** Usually class 9 (downloadable software) and 42 (software as a service), plus the class of the actual business where the product is a service in another field. Territory follows sales in the next three years: one country, the EU, the UK separately.

**C4. Cost it.** Open the fee page of each office (section 6 of the reference), read the fee for the number of classes, and note the page and the day. The cookbook calculator `trademarks` compares one country with the whole EU. It has no fees built in: give it the fees you have just read, in one currency. Say that fees exclude attorney fees, oppositions and searches.

**C5. Plan.** Word mark before logo; file in the company's name; check at EUIPO whether an SME Fund call is open before paying; put the opposition period and the renewal date in the calendar. Write `assets/trademark-plan.md`.

**C6. Prepare the papers the case needs.** Load `references/trademark-documents-by-country.md` first: a transfer in the wrong form is void.

| Situation | Document |
|---|---|
| Before money is spent on a name | `trademark-clearance`: what was searched, where, when, and the decision |
| Handing the filing to an attorney | `trademark-filing-brief`: owner, mark, goods in plain words, countries, priority |
| The mark is in a founder's, a holding's or an agency's name | `trademark-assignment`: moves it to the company. The better answer for the main brand |
| The owner keeps the mark | `trademark-licence`: the company may use it, also after a founder leaves, with a right to buy |
| An opposition or a dispute ends in a settlement | `trademark-coexistence`. Lawyer first, the other side second |
| An investor, a buyer or a bank asks what the company owns | `ip-register`: with the gaps, never without them |
| A warning letter arrived | `assets/warning-letter-plan.md`. First line of your reply: do not answer it, do not sign, call a lawyer today, note the deadline |

A logo carries copyright too. The mark's transfer does not move it: the designer signs `ip-assignment`. A design (icon, screen, packaging) can be registered within twelve months after the designer first showed it in public, so ask for that date.

Done when: the plan states the name's registrability risk, the search result with date, classes, offices, fees with the page and day read, and the next action with its owner; and each paper from C6 is a draft with the form of signature named for its country.

### Hand over

Before you write the result, open the articles it depends on: the author's country in `references/ownership-by-country.md`, the register's country in `references/trademark-documents-by-country.md`, or the search page in `references/official-sources.md`. Note page and day.

Lead with the worst gap. Then: what is covered, what is unknown, the three actions for this month, what the lawyer or trade mark attorney must confirm. Say plainly that no transfer is signed before a lawyer of the author's country has checked it, and no mark is filed or paid for before a trade mark attorney has read the search and the class list; the tax adviser looks at any transfer of work made before incorporation. Append decisions to `startup/decisions.md`.

## Tools

Run from this skill's folder.

```bash
# Scorecard: code ownership audit, 9 answers (y yes, p partly, n no), from documents.
python3 scripts/cookbook_tool.py show who-owns-the-code
python3 scripts/cookbook_tool.py run who-owns-the-code answers=y,p,n,n,y,p,n,n,y

# Decision tree: may we use this library. One number per question.
python3 scripts/cookbook_tool.py show open-source-in-your-product
python3 scripts/cookbook_tool.py run open-source-in-your-product answers=3,1

# Calculator: one country against the whole EU. Replace each <fee> with the amount read at the office today.
python3 scripts/cookbook_tool.py show trademarks
python3 scripts/cookbook_tool.py run trademarks classes=2 nfirst=<fee> nfree=1 nnext=<fee> nlater=<fee or 0> efirst=<fee> esecond=<fee> enext=<fee>

# Licence inventory from lockfiles, manifests, installed packages and SBOM files. Offline, read-only.
python3 scripts/license_inventory.py --help
python3 scripts/license_inventory.py /path/to/repo
python3 scripts/license_inventory.py /path/to/repo --sbom sbom.spdx.json --format markdown --out inventory.md
python3 scripts/license_inventory.py /path/to/repo --only-flagged
```

The transfer of rights, one file for each author:

```bash
python3 scripts/document.py start assets/ip-assignment.html startup/legal/ip/ip-assignment-<author>.json     # empty data file with every field
python3 scripts/document.py check assets/ip-assignment.html startup/legal/ip/ip-assignment-<author>.json     # what is missing
python3 scripts/document.py render assets/ip-assignment.html startup/legal/ip/ip-assignment-<author>.json --out startup/legal/ip/ip-assignment-<author> --md
```

Markdown is enough to read, correct and discuss. When the founder asks for a file to sign or send, use `--pdf` in place of `--md`; `--docx` makes a Word file if the other side wants one.

If the author works in Poland, use the Polish agreement `assets/ip-assignment.pl.html` in all three commands: `python3 scripts/document.py render assets/ip-assignment.pl.html startup/legal/ip/ip-assignment-<author>.json --out startup/legal/ip/ip-assignment-<author> --md`. It has no `law`. In both, `board_member` adds the person who signs for the company in place of an author who sits on its board. Dates are written out (`20 grudnia 2026 roku`), so that a sentence does not end with two full stops.

Decisions: `law` (pl, de, fr, nl, ee, uk, other: the author's country), founder, contractor or employee, existing and future work, when the rights pass, how the fee is set. The trademark papers work the same way. Each has an English version for a company in an EU country and a Polish one under Polish law (`.pl.html`):

```bash
python3 scripts/document.py start  assets/trademark-assignment.html startup/legal/ip/trademark-assignment.json
python3 scripts/document.py render assets/trademark-assignment.html startup/legal/ip/trademark-assignment.json --out startup/legal/ip/trademark-assignment --md
```

| Template | Polish | Who checks |
|---|---|---|
| `assets/trademark-clearance.html` | `assets/trademark-clearance.pl.html` | trade mark attorney |
| `assets/trademark-filing-brief.html` | `assets/trademark-filing-brief.pl.html` | trade mark attorney |
| `assets/trademark-assignment.html` | `assets/trademark-assignment.pl.html` | attorney and tax adviser |
| `assets/trademark-licence.html` | `assets/trademark-licence.pl.html` | attorney and tax adviser |
| `assets/trademark-coexistence.html` | `assets/trademark-coexistence.pl.html` | attorney, before anything is sent |
| `assets/ip-register.html` | `assets/ip-register.pl.html` | lawyer of the round or sale |

**Form.** Sign a transfer or licence by hand on paper or with qualified electronic signatures on both sides. Written form is a condition of validity for a transfer of an EU, Polish or Benelux mark and for a Polish licence, and the UK asks for signed writing for both. The act in Germany names no form. For France and Estonia the reference says what to open first.

The filled example next to each template shows every field; its companies are invented. Take values from the founder, leave unknown ones null, and never fill in `_status.reviewed_by` yourself. `--notes` prints an internal copy with the explanations: it does not go to the other side.

Tool ids used: `who-owns-the-code`, `open-source-in-your-product`, `trademarks`. The licence script never connects to a network: where a lockfile names a package without a licence (requirements.txt, Cargo.lock, go.mod), it reports "unknown" and says where to look. Its risk classes are a first sort by licence family, not a legal conclusion. If Python is not available, read the tool files in `tools/` and the manifests by hand.

## Output

Write to `startup/legal/ip/`:

- `ownership-table.md`: authors, country, relationship, period, what they made, default owner, document, form, status, gap, fix.
- `lawyer-brief-ip.md`: the facts a lawyer needs to draft the repairing documents.
- `ip-assignment-<author>.json`, `.md`: the draft transfer for the lawyer, with annexes for the works, the ways of use, outside parts and AI tools.
- `open-source-inventory.md`: components, licences, how used, risk, decision; date and method.
- `licence-policy.md`: the team's rules and the approver.
- `third-party-notices.md`: attribution for what ships (or where it is generated).
- `trademark-plan.md`: registrability, search, classes, offices, fees with page and day read, funding, calendar.
- `trademark-clearance`, `trademark-filing-brief`, `trademark-assignment`, `trademark-licence`, `trademark-coexistence`, `ip-register` (`.json`, `.md`): only those the case needs.
- `warning-letter-plan.md`: deadline, facts and options for the lawyer.

## Quality bar

- Does the ownership table include founders, and everyone before incorporation?
- For each non-employee, does it name the country's form requirement and whether the existing document meets it?
- Does each draft transfer use the author's country, list the works with a cut-off commit, and keep its draft marking?
- Is "rights transferred" never written where the only evidence is an invoice, an email or a platform's click-through?
- Does every strong-copyleft, network-copyleft, unlicensed or custom-licensed component that ships have a written decision?
- Does the inventory say how it was produced, on which commit and date, and what it could not see?
- Are fonts, images, datasets, model weights and AI-suggested code mentioned?
- Does the trademark plan carry a search date, classes with reasons, and fees read today on the office's page?
- Is the owner of each mark checked in the register, and is a mark in a founder's name shown as a gap?
- Does each transfer or licence name the form its register needs, and does somebody apply for the entry?
- Does the IP register show open gaps and leave out secrets?
- Was each act and article the result depends on opened today, with page and day noted, or marked "unchecked"?
- Is the UK handled separately in all three parts?
- Does each file keep its draft status line, and does the reply list what a lawyer and a trade mark attorney must confirm before anyone signs, files or pays?

## When to bring in a specialist

A lawyer for intellectual property in the author's country, with the ownership table and one contract of each type, when:

- any author outside employment has no valid transfer, which is nearly always;
- an author has left, is in dispute, or asks for payment to sign;
- code was written while someone was employed elsewhere, at a university or under a grant;
- the company and an author are in different countries;
- an AGPL or GPL component is modified or linked into something that ships and cannot easily be replaced;
- the company wants to dual-license or change the licence of its own open-source project;
- a funding round, acquisition or large contract asks for IP warranties.

A trade mark attorney, with the list of names, the product description, the countries and the search results, when: a similar earlier mark appears; the name is close to descriptive; the filing covers more than two classes or more than one office; an opposition or a demand letter arrives; a mark is transferred, licensed or shared. A tax adviser when money, shares or nothing is given for a mark between a founder or holding and the company.

What must be confirmed before the result is relied on: the form and wording of every transfer; the governing law of each contract; each "keep" decision on copyleft components; the class list and the similarity assessment.

Japonics writes software for clients, so in contracts like these it can be on the other side of the table. Have your own lawyer check the contract with any contractor, Japonics included.

## Related skills

- `company-documents`: the full set of papers a company needs and where this one belongs.
- `founders-agreement`: founders' duties, including assigning what they build.
- `employment-documents`: employment contracts, where an employee's IP clause lives.
- `first-hire`: whom to hire, and employee or contractor.
- `b2b-contracts`: the confidentiality agreement.
- `mvp-scope`: choosing a software house, and what its contract must transfer.
- `launch-readiness`: company-owned accounts, and checking AI-written code before launch.
- `ai-act-check`: whether AI output is protected at all, and vendor terms.
- `company-formation`: contributing pre-incorporation work to the new company.
- `cap-table-and-terms`: the IP warranties investors ask for.
- `brand-and-interface-copy`: the logo and name the trademark protects.
- `domain-and-email`: securing the domain before the name is public.
- `cyber-resilience-act`: software bill of materials and duties around open source.
- `contract-review`: IP clauses in a customer's contract.
- `specialist-review`: finds the specialist, packs the documents and records what was reviewed.

## Sources

- Japonics Startup Cookbook: [Does the company own the code](https://japonics.io/startups/cookbook/who-owns-the-code), [Open source in your product](https://japonics.io/startups/cookbook/open-source-in-your-product) and [Trademarks](https://japonics.io/startups/cookbook/trademarks), with the same tools in the browser.
- Directive 2009/24/EC on the legal protection of computer programs, Art. 2; national copyright acts listed in `references/ownership-by-country.md`.
- Choose a License (licence summaries); Mozilla MPL 2.0 FAQ; Apache Software Foundation third-party licence policy; European Commission, EUPL.
- Regulation (EU) 2017/1001 on the EU trade mark; Regulation (EU) 2026/715 on EU designs; the Benelux Convention, the Polish Industrial Property Law, the German MarkenG and the UK Trade Marks Act 1994, with articles in `references/trademark-documents-by-country.md`; national offices' fee pages, named in `references/trademarks.md`.
- The full list with notes is in `references/sources.md`; the pages opened while writing are in `sources.extra.json`.
