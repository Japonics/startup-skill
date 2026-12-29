---
name: company-formation
description: Produces a written decision on the legal form and the country of a European startup, with reasons, costs and what stays unknown, then the incorporation documents (articles worksheet, first shareholders' and board resolutions, board member's consent, share register, founder loan) and a dated first-month calendar. Use when a founder asks "sole trader or limited company", "sp. z o.o. or PSA", "GmbH or UG", "SAS or SARL", "should I open an OÜ with e-Residency", "do I need a Delaware C-corp", "should we flip", "is a company in Estonia cheaper", "can I set up an EU Inc", "which documents do I need to register", "founder loan agreement", or "the company is registered, what now". Covers PL, DE, FR, NL, EE, UK and a method for other countries. Not for dividing equity or vesting terms (use `founders-agreement`), not for tax rates, VAT or social insurance (use `startup-taxes-europe`), not for round documents (use `cap-table-and-terms`), not for yearly company duties (use `corporate-compliance`).
license: MIT
metadata:
  author: Japonics
  version: "1.2.0"
  knowledge-date: "2026-12-27"
  stage: founders
---

# Company formation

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

The founder leaves with a decision they can defend: which legal form, in which country, formed when, at what cost, with the reasons and the open questions written down. If a company already exists or is about to, they also get the incorporation documents as drafts, a calendar of the first month with real dates, and a brief that makes one hour with a lawyer and one with an accountant enough. This skill does not register anything, does not replace the deed or the state form (it prepares the decisions they ask for) and does not say that a structure is "safe" or "tax-efficient": those are a lawyer's and a tax adviser's calls.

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

1. Read `startup/brief.md`, `startup/decisions.md`, and if they exist `startup/founders/` (who the co-founders are and what each brings), `startup/funding/` (an investor or accelerator in sight) and `startup/taxes/`. Do not ask for anything written there.
2. The references explain rules and name the official page for every fee, threshold and stage of legislation. Open that page before you state one, and note the page and the day. If it does not open, give the link and no number.
3. Ask only what is missing, five questions at most, in one message:
   - In which country does each founder live and work, and where are the customers?
   - Who will own the business: you alone, or co-founders? What does each person put in (money, work, existing code or a brand)?
   - What happens in the next 12 months: first invoices, a larger contract, a hire, an investor, an accelerator or a grant? Is anything already agreed in writing?
   - What could a mistake cost a customer, and do you already sell anything (in whose name)?
   - Is a company already registered or signed? If so: which form, the date the articles were signed and the date of the register entry.

The country of residence comes first because tax and social insurance follow where people live and where the business is run, whatever the register says. A founder who starts with "which country is cheapest" is asking the question in the wrong order: say so, and take them through step 4.

## Workflow

### 1. Decide whether a company is needed now

Y Combinator tells applicants plainly that they do not need to be incorporated to apply, and many European founders register too early for the same wrong reason: it feels like progress. A company costs money every month and starts clocks (step 8). Load `references/decision-rules.md`, section "When to form", and test the founder's situation against the triggers: a co-founder, a first larger contract, an investor, real liability, a hire, a grant that requires a legal entity.

If none applies, say that the honest answer is "not yet", write what the founder may do meanwhile in their country (trading in their own name, or in Poland unregistered activity under the limit explained in `references/legal-forms-by-country.md`), name the trigger that will change the answer, and skip to step 9 with a short decision file. Done when you can state in one sentence why a company is or is not needed this quarter.

### 2. Run the decision tree, then check it against the country

Run from this skill's folder:

```bash
python3 scripts/cookbook_tool.py show legal-form
python3 scripts/cookbook_tool.py run legal-form answers=2,1
```

The tree returns one of five routes: own name on a small scale, sole trader with a plan for later, a one-person limited company, an ordinary limited company, or a company whose shares move easily. It gives the route, not the national form. Translate it with `references/legal-forms-by-country.md`: load only the founder's country section (and "other" if the country is not one of the six). For each candidate form write down capital, set-up cost, time, who is liable, what a change of shareholder costs, and whether work can pay for shares.

Then apply the rules in `references/decision-rules.md`, section "Choosing between the forms". The ones founders most often get wrong:

- **Minimum capital is not a budget.** A company with one euro of capital cannot pay its first invoice. Ask what the set-up, the accountant and three quiet months cost, and plan to pay in that much.
- **Work rarely pays for share capital.** In most forms a co-founder who brings work, not cash, pays a small sum for shares and the work is secured by vesting. That is `founders-agreement`'s job: if co-founders have nothing written, stop and say that the agreement comes before the notary.
- **A form chosen for this year's tax rate.** Rates change every budget. Co-founders, liability and the cost of moving shares stay.
- **A sole owner of a company may pay social insurance like a sole trader.** This is so in Poland. Send the question to `startup-taxes-europe` before the form is fixed.

Done when there is one recommended form, one runner-up, and a sentence on why the runner-up lost.

### 3. Test investor-readiness honestly

Only if an investor, an accelerator or employee options are plausible within 24 months. Load "Investors, shares and vesting" in `references/decision-rules.md`. Check four things for the chosen form: how a new shareholder enters and what each entry costs (a notary on every transfer adds up), whether shares can vest or be bought back from a leaver and at what minimum price, whether an option plan has a recognised route in that country, and whether a tax scheme the company uses would end when a fund joins.

Do not recommend a form because "investors prefer it" unless a specific investor said so in writing. If the founder has such a requirement, it outranks the general rules: record who asked, for what, and by when.

### 4. Answer the foreign-company question, if it came up

Two different questions hide here. Keep them apart.

**"A company in Estonia or the UK, because it is cheaper."** Load `references/foreign-company-and-tax-residence.md`. Run the comparison with the founder's own numbers. The tool has no rates of its own: read the three it asks for at the tax authorities (`references/official-sources.md`), pass them and note page and day. Then take them through the four rules that usually cancel the saving (place of effective management, permanent establishment, the founder's own tax residence, controlled foreign company rules) and the six questions to answer in writing:

```bash
python3 scripts/cookbook_tool.py run uk-estonia-taxes profit=40000 payout=60 extra=2500 home=<rate> ukrate=<rate> eerate=<rate>
```

Without the three rates the tool stops. If a page does not open, skip the numbers and answer with the rules. Say which other inputs were the tool's defaults. If no customer, employee or investor requires the foreign company, the answer is a company where the founder lives. Say that first, then show the numbers. A founder who genuinely is moving gets the exit-tax paragraph and a tax adviser, not a calculation.

**"A US parent, because of YC or a US investor."** Load `references/us-parent-and-flip.md`. Establish whether the requirement exists in writing. YC's deal page lists the few countries in which a company it funds may be incorporated and says an existing foreign company must put a parent in one of them; its FAQ says nothing needs to be set up before applying. Open both for today's terms. So for an applicant the answer is to wait. For a founder with an offer, run the readiness scorecard and the yearly cost:

```bash
python3 scripts/cookbook_tool.py run delaware-flip answers=y,y,p,n,y,y,n,p
python3 scripts/delaware_franchise_tax.py --authorized 10000000 --issued 9000000 --assets 600000
```

The second script has no rates of its own. It prints how each method counts and which rates are missing: read them at corp.delaware.gov/frtaxcalc/ and pass them (`--help` lists the options).

Count "yes" only for things in writing or already done. The flip can create tax in the founder's home country with no cash received, and the amount grows with the valuation: this is the point at which you stop and name the two specialists (step "When to bring in a specialist"). Never estimate the tax itself.

Done when each question has a written answer with its evidence, or is marked "did not come up".

### 5. Put numbers on the choice

For the recommended form and the runner-up, fill the cost table in `assets/formation-decision.md`: one-off cost (capital to pay in, register fee, notary or lawyer, tax on the articles where it exists) and yearly cost (bookkeeping, annual filings, an address, a director's minimum salary where the law expects one). Read the minimum capital in the article the reference names. Before you write a number or a duty into the file, open the article or page it rests on (the reference names it, `references/official-sources.md` has the rest) and write the page and the day in the last column. Bookkeeping and notary prices are not in any source: write "ask for two quotes" and leave the cell marked unknown. Do not fill it with a typical figure from memory.

Hand the tax and insurance side to `startup-taxes-europe` if the founder has not done it; note the hand-over in the decision file.

### 6. Check EU Inc only as far as it matters

Founders ask whether to wait for the single European company form. Load `references/eu-inc-status.md`, open the Parliament's procedure page listed there, and use the table in that file to read the stage. Then run:

```bash
python3 scripts/cookbook_tool.py run eu-inc answers=1,2,2
```

Give the stage with the day you read it. Until the regulation applies, the form cannot be used, and a company that needs to exist now should be a national one kept in good order (cap table, IP assigned, clean contracts) so that converting later is cheap. Anyone selling an "EU Inc registration" before that is selling something else: tell the founder to ask what company is actually formed and where.

### 7. Prepare the incorporation documents

When the form and the country are decided. Print the list for this company, then load the founder's country in `references/incorporation-documents.md`:

```bash
python3 scripts/incorporation_documents.py --country pl --form sp-zoo --founders 2 --route notary --loan --ip --before-entry
```

Read the article beside each row before the founder relies on it. Set the flags from facts: `--loan` a founder lends money, `--ip` a founder brings code or a name, `--before-entry` something was signed already, `--own-clauses` a leaver rule or classes of shares belong in the articles, `--outside-eu` a board member lives outside the EU. Read the warnings it prints aloud to the founder first.

Then prepare the templates the list names, in this order. Each has an English version for a company in the EU and a Polish version (`*.pl.html`) drafted under Polish law, with the same keys. How to work with them:

```bash
python3 scripts/document.py start assets/articles-worksheet.html startup/company/documents/articles-worksheet.json
python3 scripts/document.py check assets/articles-worksheet.html startup/company/documents/articles-worksheet.json
python3 scripts/document.py render assets/articles-worksheet.html startup/company/documents/articles-worksheet.json --out startup/company/documents/articles-worksheet --md --notes
```

Markdown is enough to read, correct and discuss. When the founder asks for a file to sign or send, use `--pdf` in place of `--md`; `--docx` makes a Word file if the other side wants one.

| Template | What it is for | Form of the real document |
|---|---|---|
| `assets/articles-worksheet.html` | decisions the notary or the state form asks for | the deed or the form itself: see the reference |
| `assets/shareholders-resolution.html` | first resolutions: board, acts before registration, loan, who signs opposite a board member | ordinary writing; a change of the articles needs its own form |
| `assets/board-resolution.html` | bank, accountant, who files what, share register | ordinary writing |
| `assets/board-member-consent.html` | consent, address, no bar to office | the register's own form comes first (Germany: certified; France: official declaration) |
| `assets/share-register.html` | who owns what, with a document behind each line | ordinary; in Germany and Estonia only a working copy |
| `assets/founder-loan.html` | money a founder lends to the company | ordinary writing after the shareholders' consent; Poland: notarial deed if the only shareholder is the only board member |

Rules that decide validity:

- **Nobody signs for both sides.** A contract with a board member needs the right signatory for the company: in Poland a supervisory board or an agent appointed by the shareholders (KSH art. 210), and for a loan also their consent (art. 15). Prepare the resolution before the contract and date it earlier.
- **The worksheet must agree with the founders' agreement.** If vesting is in one and the articles say nothing about a leaver, tell the founder which paper wins and send the question to the lawyer.
- **Do not fill a gap with the example.** Leave it marked. Never write a name into `_status`.

Done when every row of the list is either prepared, assigned to the notary or register with a date, or marked "does not apply" with the reason.

### 8. Build the first-month calendar

When a company exists or the signing date is set. Load `references/first-30-days.md` for the founder's country. Generate the dated list:

```bash
python3 scripts/first_month_calendar.py --country pl --signed 2027-01-11 --registered 2027-01-14 --online-template
python3 scripts/cookbook_tool.py run first-30-days-of-a-company done=1,2,3
```

For a PSA add `--form psa`: it files no PCC-3. The script computes only deadlines written into an act, prints the provision beside each and tells you to confirm it in the current text (do that before you hand the calendar over), adds a reminder three days before each, and lists the remaining tasks by week without inventing dates for them. It does not shift dates for weekends or public holidays: tell the founder to treat a deadline that falls on one as due the working day before, unless their accountant confirms otherwise.

Go through three items by hand, because they are where new companies get hurt:

- **A contract with yourself.** A founder who wrote code before the company existed must transfer the rights to it, and stands on both sides of that contract. Many countries have a special rule for this (who signs for the company, in what form). The reference has the Polish rule; elsewhere it is a question for the notary or lawyer at formation. Hand the transfer itself to `ip-and-open-source`.
- **Contracts signed before the register entry.** In some countries the person who signs for a company in formation is personally liable until the company takes the contract over. Ask what was signed and when.
- **Letters that look official.** After the entry, private "business registers" send payment demands. Nothing is owed. Check every sender against the real register's website.

Done when every dated deadline has an owner and the founder knows which three things happen this week.

### 9. Write the result and log the decision

Write the files in "Output". Append to `startup/decisions.md`: date, the decision ("form X in country Y, to be registered by Z" or "no company yet, revisit when T"), the two or three reasons, the evidence, and who decided. If the founder has not decided, log the open question and what would settle it. Read the result against "Quality bar" before you hand it over.

## Tools

Run every command from this skill's folder. If Python is unavailable, read `tools/<id>.json` and follow it by hand.

| Command | Use |
|---|---|
| `python3 scripts/cookbook_tool.py run legal-form answers=1,2` | decision tree: which route to start on |
| `python3 scripts/cookbook_tool.py run first-30-days-of-a-company done=1,3` | first-month checklist, twelve items in three groups |
| `python3 scripts/cookbook_tool.py run delaware-flip answers=y,p,n,y,y,y,n,p` | scorecard: is this the right time to flip (8 answers) |
| `python3 scripts/cookbook_tool.py run uk-estonia-taxes profit=30000 payout=50 extra=3000 home=<rate> ukrate=<rate> eerate=<rate>` | home, the UK and Estonia on paper, with the rates you read today, plus the extra yearly cost |
| `python3 scripts/cookbook_tool.py run eu-inc answers=1,2,2` | decision tree: wait for EU Inc or register now |
| `python3 scripts/first_month_calendar.py --country de --signed 2027-02-01 --registered 2027-02-19` | example dates; dated statutory deadlines and reminders; `--format ics` writes calendar events; `--help` lists countries and flags |
| `python3 scripts/incorporation_documents.py --country ee --form ou --founders 2 --route template` | documents to register this company: who signs, form, where it goes, article; `--help` lists forms and flags |
| `python3 scripts/document.py render assets/founder-loan.html data.json --out x --md` | turns a template and its data into a draft; `fields`, `start`, `check` and `compare` are the other commands |
| `python3 scripts/delaware_franchise_tax.py --authorized 10000000 --issued 8000000 --assets 500000` | Delaware franchise tax by both official methods and the lower of the two; needs the rates from the state's page (`--help`) |

The scripts use the standard library only and make no network calls. The calendar, the document list and the Delaware script write nothing unless `--out` is given. Only a PDF needs an installed Chrome or Chromium. Always pass the founder's own numbers and say which inputs were defaults.

## Output

Write to `startup/company/`:

- `formation-decision.md` from `assets/formation-decision.md`: the decision in one sentence; facts about the founders and the next 12 months; recommended form and runner-up with capital, cost, time, liability, share transfers; why the runner-up lost; the foreign-company and US-parent answers if they came up; EU Inc status with its date; known, assumed, unknown; what would change the decision.
- `documents/`: the list from the script as `documents.md`, then for each template a JSON data file and the draft in Markdown. A copy with `--notes` goes to the lawyer, one without to co-founders. Only when the form is decided.
- `first-month-calendar.md`: the script's dated list plus the three hand-checked items, each with an owner. Only when a company exists or a signing date is set.
- `adviser-brief.md` from `assets/adviser-brief.md`: what to bring and the questions for the lawyer or notary and for the accountant or tax adviser, already filled with this founder's facts.

In the reply: the decision first, then the two strongest reasons, the biggest unknown, and the next action with a date. Then plainly: this is a draft; a lawyer or notary must check the form and the articles before anything is signed, and an accountant or tax adviser the cost, tax and insurance side before anything is filed or paid. `adviser-brief.md` is what to bring.

## Quality bar

- Does the first line say what to do, including "do not form a company yet" when that is the answer?
- Was every fee and threshold read on the official page today, with the page named, and every deadline confirmed in the current act? Is anything you could not open marked "not confirmed" with no number?
- Did you open the articles and pages this result depends on, and does each rule, rate and deadline show the page and the day?
- Is every row of the cost table marked known, assumed or unknown, with quotes requested where no source exists?
- Did you ask where the founders live and work before saying anything about another country?
- If a foreign or US company came up: is there a named customer, employee or investor who requires it, in writing? If not, did you say so?
- Did you avoid estimating tax on a flip or on a move abroad, and name the adviser instead?
- Does the EU Inc line give the stage read on the Parliament's page and the day you read it?
- Does every prepared document say in your reply which form it needs in this country, and is anyone signing for both sides?
- Do the worksheet, the share register and the founders' agreement give the same shares for the same people?
- Is the calendar built from the two real dates, and does each deadline cite its rule?
- Did you send equity split and vesting to `founders-agreement` instead of improvising terms?
- Does the file start with the status line, and does your reply say who must check it before anything is signed, filed or paid?

## When to bring in a specialist

| Trigger | Who | What the founder brings |
|---|---|---|
| Two or more founders, or anyone contributing work, code or a brand | lawyer or notary, before the articles are signed | list of founders with contributions, the founders' agreement draft, a 12-month plan |
| Choosing between forms on cost | accountant | the same number of invoices and the same pay for each form; ask for the monthly total including the founder's own contributions and tax |
| A founder lives in a different country from the company, or the founders live in different countries | tax adviser with cross-border experience | days spent per country, where decisions are made and contracts signed, customer list by country |
| Any exchange of shares for shares in a US company | tax adviser in each shareholder's country, and a US lawyer | cap table, articles, latest accounts, what the shares cost, the valuation, grant and loan agreements, the investor's terms |
| Moving abroad while holding shares | tax adviser, before the move | value of the stake, years of residence, the date of the move |
| The forecast shows the company unable to pay on time | lawyer, at once | cash forecast, list of creditors: directors can be personally liable for acting late |
| The founder transfers code or a brand to their own company, or lends it money | lawyer or notary at formation; accountant for the loan | what was created, when, by whom; the draft resolution and the draft contract |

Always, whatever the case: a lawyer or notary before the articles are signed, and an accountant before the first filing. The status line stays on the files until the founder names who reviewed them and when.

## Related skills

- `founders-agreement`: equity split, vesting and leaver terms. Comes before the articles.
- `corporate-compliance`: what the company owes every year after the first month, beneficial owners, annual accounts.
- `shareholders-agreement`: the contract with an investor, after the articles.
- `employment-documents`: contracts when a founder or a first employee works for pay.
- `startup-taxes-europe`: corporate tax, VAT, e-invoicing and the founder's social insurance for the chosen form.
- `ip-and-open-source`: moving code, name and designs into the company.
- `runway-and-unit-economics`: what the company costs each month once it exists.
- `cap-table-and-terms`, `yc-application`, `fundraising-strategy`: when an investor or accelerator drives the structure.
- `launch-readiness`: accounts and domains the company should own.
- `exit-or-shutdown`: closing or selling.
- `specialist-review`: finds and briefs the lawyer, notary or accountant.

## Sources

Built on five articles of the [Japonics Startup Cookbook](https://japonics.io/startups/cookbook), where the same tools run in the browser: [Sole trader or limited company](https://japonics.io/startups/cookbook/legal-form), [The first 30 days of a company](https://japonics.io/startups/cookbook/first-30-days-of-a-company), [Delaware and the flip](https://japonics.io/startups/cookbook/delaware-flip), [The UK, Estonia and the lower-tax myth](https://japonics.io/startups/cookbook/uk-estonia-taxes) and [EU Inc: where it stands](https://japonics.io/startups/cookbook/eu-inc).

Method for the US side comes from Y Combinator's deal page and FAQ and from Stripe's guides for non-US founders, in our own words and translated to Europe. European facts come from EU directives, national statutes and government portals. The full list with what each source gave is in `references/sources.md`. Japonics builds software for startups and has no commercial interest in which legal form or country a founder picks.
