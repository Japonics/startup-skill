---
name: startup-taxes-europe
description: Produces a sourced tax orientation sheet for a European startup and a question list for its accountant, covering corporate tax and dividends, VAT registration, which invoice goes to which customer (reverse charge, OSS for digital sales to consumers, the EU small-business scheme), e-invoicing duties (KSeF in Poland, Germany, France) and the founder's own social insurance. Use when a founder asks "how much tax will my company pay", "salary or dividend", "do I need to register for VAT", "do I charge VAT to a customer in Germany", "what is OSS", "is KSeF mandatory for us", "how much ZUS will I pay", "am I insured if I take no salary" or "what do I ask my accountant". Covers pl, de, fr, nl, ee, uk and a method for other countries. Orientation only, never tax advice; it never prepares or files a return. Not for choosing the legal form or country (use `company-formation`), payment providers (use `payments-europe`) or cash planning (use `runway-and-unit-economics`).
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: founders
---

# Startup taxes in Europe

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

The founder leaves knowing which taxes and contributions touch their company this year, how each is worked out, which decisions have a deadline, and what to ask an accountant, with every figure read at the authority's page on the day. This is orientation. The skill does not compute anyone's tax liability, does not choose a tax scheme for the founder, and does not prepare, check or file a return: before anything is filed or any scheme is chosen, the founder sees an accountant or tax adviser. The skill's own files explain mechanisms and carry no current rates, because a rate learnt from a file is a rate nobody checked.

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

1. Read `startup/brief.md`, `startup/decisions.md` and, if present, `startup/company/formation-decision.md` (form and country), `startup/numbers/` (revenue and profit forecast) and `startup/payments/` (who collects the money). Do not ask for what is there.
2. Before any rate, threshold, contribution or date goes on the sheet, open the official page named in the reference, read the figure for the founder's tax year, and write down the page and today's date. If the page does not open, write "not confirmed", give the link and no number. `references/official-sources.md` lists the authority for each country and how to find the text in force.
3. Ask only what is missing, at most five questions in one message:
   - Where is the company registered, in which legal form, and where does each founder live and work?
   - What do you sell (software subscription, digital files, human services, goods), and who buys: businesses or private people, in which countries?
   - Sales so far this year and last year, and what you expect in the next 12 months. A rough split by country and by business or private customer is enough.
   - How do the founders get paid today (job elsewhere, salary from the company, nothing), and who holds what share?
   - Do you already have an accountant, a VAT number, an invoicing tool? Has anything been filed?

If the founder is asking which country or form to choose for tax reasons, stop and hand over to `company-formation`: tax follows where the business is run and where the founder lives, and that skill tests the idea. Return here once the form is fixed or to compare two forms on the same numbers.

## Workflow

### 1. Fix the frame

Write three lines at the top of the sheet: country and form, who buys and where, how founders are paid. Everything below depends on them. If the founders live in different countries, or a founder lives in a different country from the company, flag "cross-border" now: steps 2 and 5 then end in a question for a tax adviser, not in a number.

State the status in the first lines of the sheet: draft, general information, figures read on the dates shown, not reviewed by an accountant, nothing to be filed, paid or chosen before that review.

### 2. Two taxes on one profit

Load `references/corporate-tax-by-country.md` for the founder's country only. A company pays tax on its profit, and the shareholder usually pays a second tax when profit is paid out, so the company rate alone says little. Open the pages in the last line of the country's section and read today's company rate, its conditions and the dividend rate. Then run the calculator with those two rates and the founder's own forecast:

```bash
python3 scripts/cookbook_tool.py show company-taxes
python3 scripts/cookbook_tool.py run company-taxes citrate=<rate read today> divrate=<rate read today> profit=60000 share=50 owners=2
```

Report company tax, dividend tax, the total and the share of profit taken, and name every default you left in. Read out the tool's note on what it leaves out: reliefs, allowances, social contributions, church tax, higher dividend bands. The tool knows no rate and refuses to run without `citrate` and `divrate`. A lower rate goes into `citlow` with its limit in `citband`, a second dividend band into `divband` and `divhigh`, and `onpayout=1` is for Estonia. The reference shows what to pass for each country, German trade tax and UK marginal relief included.

Then walk through the three decisions in the reference, without making them for the founder:

- **Salary or dividend.** Pay lowers the company's profit but usually carries contributions; a dividend usually gives no insurance. It cannot be judged without step 5.
- **Pay out or keep.** Profit left in the company postpones the second tax and adds to runway.
- **Whether the lower rate applies.** List the conditions for the founder's country and mark each known or unknown. An investor that is a fund or a company can end some schemes.

Add research and development reliefs only as a flag with their precondition (for example an application before the work starts, or time records from day one). Done when the sheet shows the two taxes on the founder's own forecast and the conditions the result depends on.

### 3. VAT: register or not, and which invoice

Load `references/vat-cross-border.md`. Two separate questions.

**Whether to register.** Find the country's row, open the page it names for today's limit, and check the exclusions (in Poland consulting and legal services cannot use the exemption). Set out the trade-off from the reference: exemption helps when buyers are private people and costs carry little VAT; registration helps when buyers are businesses and the company buys equipment, advertising or subcontracting. Then say the thing founders miss: an exempt company that buys advertising, hosting or software from a supplier abroad usually still has to account for VAT on that purchase, often after a separate registration. That question goes to the accountant before the first foreign invoice arrives.

**Which invoice for which customer.** Run the decision tree once for each kind of customer the founder actually has, and record each route:

```bash
python3 scripts/cookbook_tool.py run vat-and-oss answers=1,2        # business in another EU country
python3 scripts/cookbook_tool.py run vat-and-oss answers=2,2,1,1    # consumer in another EU country, digital product, under the threshold
```

The tree is built for a company in an EU country selling services and digital products. For a UK seller, for goods, and for property, events and transport, read the reference and send the classification to an adviser.

If the founder sells digital products to consumers in other EU countries, one EU-wide threshold decides where VAT is due, and the sale that crosses it is already taxed in the customer's country. Read the amount in Art. 59c(1)(c) of the VAT Directive, and the limit of the EU small-business scheme in Art. 284(2)(a), in the current consolidated text on EUR-Lex. Do not estimate a running total by eye. If they can export their sales, run:

```bash
python3 scripts/oss_threshold.py sales.csv --home PL --year 2031 --threshold <amount in Art. 59c(1)(c)> --scheme-limit <amount in Art. 284(2)(a)>
```

It reads a CSV (`date,customer_country,customer_type,kind,net_eur`), adds up cross-border consumer sales of digital services and shipped goods for the year and the year before, shows the date the threshold was crossed, lists per country and quarter the sales taxed abroad from that sale on, and compares both years with the small-business scheme's limit. Without the two amounts it still adds up and marks the comparison "unchecked". It reads only the columns it needs. Tell the founder not to include customer names or emails in the file.

For every sale the founder must be able to show where the customer is. Write down which evidence their checkout or invoicing tool stores: two items that agree, or for a small seller one item from a third party such as the payment provider (Implementing Regulation (EU) No 282/2011, Art. 24b and 24f). If a merchant of record sells for them, the VAT position changes: hand to `payments-europe` and note it.

Done when each customer type has a route, the registration question has a recommendation marked "to confirm with the accountant", and the evidence is named.

### 4. E-invoicing: what applies to this company, and when

Load `references/e-invoicing-by-country.md` for the founder's country. An e-invoice is a structured data file a program can read; a PDF is not one. Each country has its own timetable, and in several the duty to receive comes before the duty to issue. Open the timetable page and give the founder: whether they must be able to receive today, whether they must issue today, the next date that touches them, whether an exempt or tiny company is covered, and the four readiness steps (check receiving, choose software that supports the national format and network, give the accountant their own access, issue one real invoice and confirm it arrived).

For Poland treat this as urgent: business invoices go through KSeF, VAT-exempt sellers included. The relief for sellers with small monthly totals (ustawa o VAT, art. 145m) holds only for the period written in that article, and the monthly limit is counted with VAT: read both. If the founder is Polish and has not set up access, say so first. Penalties (art. 106ni) can start later than the duty; that does not postpone the duty.

If the page does not open, say that a duty exists or is planned, name the page, and leave the date as "not confirmed".

### 5. How the founder is insured

Load `references/founder-social-insurance.md`. Contributions follow the founder's role and the legal form, not how fast the company grows. Place each founder in one of three roles (self-employed, paid director of their own company, shareholder without pay) and compare the roles:

```bash
python3 scripts/cookbook_tool.py run founder-social-insurance income=2500 rate=<founder's rate read today> crate=<company's rate read today> floor=<minimum base> flat=<fixed monthly amount>
```

Run it once per role with the base, rate and minimum you read at the institution today. The tool knows no rate and refuses to run without `rate` and `crate`; enter 0 where a role carries none. In Poland check first whether the founder is the only shareholder: that brings full contributions and a separate fixed health contribution, and the reference has the articles and the Supreme Court's view on a two-person company. A result of zero is a warning, not good news: no contributions usually means no health cover, no sick pay and no pension years. Ask what covers the founder instead (a job, a partner's insurance, residence-based cover, voluntary insurance) and write the answer down as known or unknown.

Go through the five things to settle before leaving a job: health from day one, sickness benefit and its waiting days, pension years, start-up relief and how to claim it, and the date the relief ends with the size of the jump. Put that date in the calendar section of the sheet.

A founder who works in one country for a company registered in another: inside the EU a person belongs to one country's system at a time, usually where they work, and where the company is registered does not change it. That is a specialist question with form A1 at the centre. Do not pick the country for them.

### 6. Dates and decisions with a deadline

Collect on one list: tax-scheme choices that only work from the start of a tax year, the VAT registration trigger, the e-invoicing dates, the end of a social-insurance relief, advance tax payments, and the start of the next tax and contribution year, when every figure on the sheet has to be read again. Each line gets a date, an owner and "confirmed with the accountant: yes or no".

### 7. Prepare the accountant meeting

Fill `assets/accountant-questions.md` with this founder's facts: what to bring, then questions in four blocks (company tax and payouts, VAT and cross-border sales, e-invoices, the founder's insurance), each tied to something marked assumed or unknown on the sheet. Cut every question the founder can already answer from a written source. Add the three questions about the working relationship (document day, cost of a quiet month, responsibility for a missed deadline). If no accountant exists yet, add the selection questions from the asset.

### 8. Write, log, check

Before you write, open the articles and pages the result depends on once more through the links in the references or `references/official-sources.md`: the registration limit, the two rates, the e-invoicing timetable, the contribution base. Note the page and the day next to each. What does not open stays on the sheet as "not confirmed" with the link.

Write the files in "Output". Append to `startup/decisions.md` only what the founder actually decided ("register for VAT voluntarily from March, to be confirmed by the accountant on the 12th"). An intention awaiting the accountant is logged as open. Read the sheet against "Quality bar".

## Tools

Run every command from this skill's folder. If Python is unavailable, read `tools/<id>.json` and follow it by hand.

| Command | Use |
|---|---|
| `python3 scripts/cookbook_tool.py run company-taxes citrate=20 divrate=20 profit=80000 share=40 owners=2` | company tax and dividend tax on a year's profit (the rates here are invented). `citlow=`, `citband=`, `divband=`, `divhigh=` for bands, `onpayout=1` when only paid-out profit is taxed |
| `python3 scripts/cookbook_tool.py run vat-and-oss answers=2,2,1,2` | decision tree: which invoice and which VAT for one kind of customer |
| `python3 scripts/cookbook_tool.py run founder-social-insurance income=3000 rate=20 crate=20` | contributions a month for one role (the rates here are invented). `floor=`, `ceiling=`, `free=`, `cfree=`, `flat=` for bases, exempt amounts and fixed sums |
| `python3 scripts/oss_threshold.py sales.csv --home DE --year 2031 --threshold <Art. 59c(1)(c)> --scheme-limit <Art. 284(2)(a)>` | running total against the cross-border consumer threshold, the crossing date, sales taxed abroad per country and quarter, two years against the small-business scheme's limit; `--opted` when the seller chose taxation abroad; `--help` describes the CSV |

The script uses the standard library only, makes no network calls and writes nothing unless `--out` is given. Always pass the founder's own numbers and say which inputs were defaults.

## Output

Write to `startup/taxes/`:

- `tax-orientation.md` from `assets/tax-orientation.md`: status line; the frame; two taxes on the founder's forecast with assumptions; the three decisions and the conditions for a lower rate; VAT registration recommendation and a route per customer type with the evidence kept; e-invoicing dates; each founder's role, contributions and what covers them; the dated list; every figure with its official page and the day it was read; known, assumed, unknown.
- `accountant-questions.md` from `assets/accountant-questions.md`: what to bring and the questions, filled in.

In the reply: the three things that need a decision or an action soonest, with dates, then where the files are, then plainly: this is a draft for orientation, an accountant or tax adviser in <country> must check it before you choose a scheme, issue the first cross-border invoice, pay or file, and `accountant-questions.md` is what to bring.

## Quality bar

- Does the sheet start with the status line, and does your reply say that an accountant or tax adviser must check it before anything is chosen, paid or filed?
- Was every rate, threshold and date on the sheet read on an official page today, with the page named? Is everything you could not open marked "not confirmed" with no number?
- Did you open every article and page the result depends on, and does each have its link and day on the sheet?
- Were the amounts passed to the calculators and the script read today, and is an amount you could not read marked "unchecked"?
- Did you run the calculators with the founder's numbers and list every default left in?
- Is there one VAT route per real customer type, and none for customers the founder does not have?
- Did you raise purchases from foreign suppliers for a VAT-exempt company?
- Is a zero-contribution result presented as missing cover, with what covers the founder instead?
- For a cross-border founder: did you stop at the question and name the adviser, without choosing a country or scheme?
- Did you avoid telling the founder which scheme to choose, and instead set out conditions and trade-offs?
- Are the legal claims tied to an article of a directive or act, or to the regulator's page?
- Is every question for the accountant tied to an unknown on the sheet?

## When to bring in a specialist

Always: an accountant before the first invoice, before choosing a tax scheme, and before anything is filed. Beyond that:

| Trigger | Who | What the founder brings |
|---|---|---|
| Before the first dividend or any payout other than salary | accountant | approved accounts or a profit forecast, shareholder list, payout plan |
| An investor that is a company or fund is about to join | tax adviser | cap table before and after, the schemes the company uses |
| A founder lives in a different country from the company, or works in two countries | tax adviser with cross-border experience; the social insurance institution for form A1 | where each person works and for how many days, employment and service contracts, a one-year pay plan |
| Digital sales to consumers in several countries, or approaching the threshold in Art. 59c | accountant | product description, sales by country, the evidence stored per sale |
| Buying services from abroad while VAT exempt | accountant, before the first purchase | list of foreign tools and suppliers |
| Selling goods, events, property-related or transport services | tax adviser | what is sold, where it is performed or shipped from |
| One shareholder holds a majority and wants to change how they are insured | accountant or the insurance institution | articles of association, every contract with the company |
| R&D relief, IP box or a research allowance | tax adviser, before the work starts | description of the development work, who does it, time records |
| A letter from the tax office or a missed deadline | accountant, the same day | the letter |

## Related skills

- `company-formation`: legal form, country, the first-month deadlines, the foreign-company and Delaware questions.
- `runway-and-unit-economics`: VAT and tax owed are not the company's cash; use net amounts throughout.
- `payments-europe`: payment providers and merchant of record, which changes who owes the VAT.
- `first-hire`: payroll, contractor or employee, stock options.
- `pricing`: prices shown to consumers include VAT.
- `exit-or-shutdown`: tax on selling or closing.
- `specialist-review`: finds and briefs the accountant or tax adviser.

## Sources

Built on three articles of the [Japonics Startup Cookbook](https://japonics.io/startups/cookbook), where the same calculators run in the browser: [Company taxes](https://japonics.io/startups/cookbook/company-taxes), [VAT, OSS and e-invoicing](https://japonics.io/startups/cookbook/vat-and-oss) and [Social insurance for founders](https://japonics.io/startups/cookbook/founder-social-insurance).

Primary sources: the EU VAT Directive 2006/112/EC and the Commission's and Your Europe's VAT pages, the VAT in the Digital Age package, national tax authorities and government portals. The full list with what each gave is in `references/sources.md`. Japonics builds software for startups; it does not sell accounting or tax services.
