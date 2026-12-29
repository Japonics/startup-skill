---
name: market-and-competitors
description: Produces a bottom-up market size for a European startup with every line marked known, assumed or unknown, a competitor and substitute table in which each claim carries a link and a date, and a tested "why now" and "why us". Use when a founder asks "how big is my market", "what is my TAM, SAM and SOM", "how many companies like this are there in Poland or Germany", "who are my competitors", "is this market too crowded", "is the market big enough", "check this competitor in the company register", "what do I put on the market or competition slide", or "why would this work now". Covers Eurostat and national statistics, counting customers by activity code, company registers in six countries, filed accounts, pricing and review evidence, and substitutes such as spreadsheets. Not for finding an idea (use `startup-ideas`), not for positioning copy (use `positioning`), not for setting a price (use `pricing`), not for designing the deck (use `pitch-deck`).
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: idea
---

# Market and competitors

The founder leaves with three files: a market size built from counted customers, a table of what those customers use today with the evidence behind every cell, and a short test of "why now" and "why us". The skill counts and looks things up. It does not quote analyst market sizes as the answer, does not guess a competitor's revenue, and does not call a market empty because a search found nothing.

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

Read `startup/brief.md`, `startup/decisions.md`, `startup/ideas/chosen-idea.md`, `startup/interviews/synthesis.md`, `startup/validation/` and `startup/market/` if they exist. The interview synthesis lists the tools people named: those are the first competitors. The chosen-idea file has the founder's "enough" figure: that is the goal the market is measured against.

Ask only what is missing, five questions at most:

1. Who pays, described so that they could be counted: kind of organisation or person, size, country?
2. Which countries first, and which later?
3. What do they pay per year, or what do you plan to charge? Where does that figure come from?
4. What do these customers use today for this, including spreadsheets, paper, an agency or nothing?
5. What is the answer for: your own decision, an investor, a grant application? What annual revenue would be enough?

If the customer cannot be described well enough to count, say so first. A market cannot be sized for "small businesses" or "people who care about health". Narrow it with the founder, or send them to `customer-interviews`.

Search rules for this skill: searches carry the category, the country and competitor names, which are public. They never carry the founder's name, the unreleased product's name, customer names or anything from interview notes.

## Workflow

### 1. Define the unit and the goal

Write one line: "One customer is (unit), in (countries), paying (amount) per year." The unit must match how a statistical office or register counts: an enterprise in an activity class and size band, a household, a person in an age group, a profession with a public register.

Write the goal: the annual revenue that makes this worthwhile, from the founder's own needs or from the funding route. For venture funding the bar is far higher than for a company the founders own: `fundraising-strategy` covers it. Do not import a venture bar into a plan that does not need it.

Done when: unit, countries, price and goal are written at the top of `startup/market/market-size.md`.

### 2. Count the customers from official statistics

Load `references/data-sources.md`. Find the activity code, then count:

```bash
python3 scripts/eurostat_enterprises.py --search dental
python3 scripts/eurostat_enterprises.py --nace Q8623 --geo PL DE --detailed
python3 scripts/eurostat_enterprises.py --nace M692 --geo PL DE FR NL EE
```

The second form gives four-digit classes. The third gives three-digit groups split by size band, which matters because a product for firms with ten or more staff has a market many times smaller than the headline count. For consumers use `--population`. For the United Kingdom, and for anything finer than Eurostat publishes (regions, legal form, exact activity), go to the national office named in the reference.

Record each figure with its source table, activity code, reference year and the date opened. Statistics run about two years behind: say so. A missing cell means not published, not zero.

Cross-check once against a second source where one exists: a professional chamber's register, a trade association, a national office. If two counts differ by more than a quarter, find out why (different unit, different year, different definition) before using either.

Done when: every segment has a count marked known, with source and year.

### 3. Narrow to the customers who can buy

Load `references/sizing-method.md`. From the count, apply filters one at a time, each a fraction with a low, a base and a high value, a status and a source:

1. **Fits the product** (size, way of working, language, technical condition).
2. **Has the problem today** (from interviews: "6 of 10" is evidence, a hunch is not).
3. **Reachable in the period** (through channels the founder can name).
4. **Buys once reached** (unknown until tested: take it from `idea-validation` if a test exists).

Fill in the model file and run it:

```bash
python3 scripts/market_size.py --template > startup/market/model.json
python3 scripts/market_size.py startup/market/model.json
```

The script multiplies down the funnel for low, base and high, compares the result with the goal, flags any plan that needs more than one in five reachable customers to buy, and lists the assumed and unknown lines. It refuses a number without a status.

Report three things, hardest first:

- Does the base case reach the goal? Does the low case?
- Which single assumption moves the result most, and what would test it?
- How many customers the goal requires, as a count. "210 practices" tells a founder more than "€150,000".

If someone needs the vocabulary of total, serviceable and obtainable market, map it at the end: all units times price, units after the fit and problem filters times price, and the reachable-and-buying result for the period. The funnel is the work. The three letters are labels.

Top-down figures from analyst reports may be quoted once as context, with source and date, and never as the base of the estimate. Check the direction: if the bottom-up total is larger than a credible top-down figure, the unit or the price is wrong.

Done when: `market-size.md` has the funnel table, three cases, the comparison with the goal and the list of weak lines.

### 4. Map what customers use today

Load `references/competitor-research.md`. List four kinds of alternative, in this order:

1. **Doing nothing, or doing it by hand**: spreadsheets, paper, email, a person whose job it is.
2. **Substitutes**: another kind of product or service that gets the same job done, such as an agency or a feature of software they already own.
3. **Direct competitors**: products sold to the same customer for the same job, in the same country and language.
4. **Entrants and neighbours**: products from other countries or adjacent categories that could move in.

Start from what interviewees named. Then search the way a customer would, in the customer's language, per country. For each competitor that matters (usually three to six), collect from public evidence only: what it offers and to whom, published prices, how long it has existed, size signals, what customers praise and complain about, and facts from the company register (step 5).

Every cell in the table carries a link and the date opened, or the word "unknown". An absent price page is recorded as "not published", not estimated.

**Parallel research.** If the agent can run subagents and there are four or more competitors or two or more countries, give each subagent one competitor or one country with the brief in `references/competitor-research.md`, and merge the results. Each returns the same table row with links. If subagents are not available, work through the list in sequence: the result is the same. Either way, verify three cells per row yourself before the table goes to the founder.

Read the table honestly:

- **No competitors found** is a warning. Either the search missed them, the problem is not worth solving, or the founder is early. Check the first two before believing the third.
- **Many competitors** means demand exists. The question becomes who is badly served.
- **The strongest competitor is usually the spreadsheet.** If people cope well enough by hand, say that.

Done when: `startup/market/competitors.md` has the four groups, a table with evidence links, and three sentences on who is badly served and why.

### 5. Check companies in the register

Load `references/company-registers.md`. For each direct competitor, and for any company the founder is about to depend on, look up the official register of its country: legal name and form, registration date, status, directors, and filed accounts where they are public. Filed accounts of small companies are often abbreviated and a year or more old. Use them for scale and trend, not for precision.

The reference lists, per country, the official site, what was free on the date checked and what costs money. Do not use scraped copies of registers, and do not run bulk lookups: one register asks users not to.

Directors are named people. Record a director's name only when it matters for the analysis, and keep it out of anything published.

Done when: each direct competitor's row shows register facts with a link, or "not found in the register" with what was searched.

### 6. Test "why now" and "why us"

Load `references/why-now-why-us.md`. Write each as one sentence, then try to break it:

- **Why now**: name the change (a law with a date, a technology that became cheap enough, a habit that shifted, a cost that moved) and give the source. Then answer: why did the last attempt at this fail, and what is different? If the answer is "nobody thought of it", the sentence fails.
- **Why us**: name what the founders have that a funded competitor could not buy in six months: years in the trade, access to customers, a working relationship, data, a technical skill. "We are passionate" fails. "We move faster" fails.

Each sentence gets a status. A "why now" that rests on a law must cite the act and its application date, checked at the source. If neither sentence survives, say so plainly: the idea may still be a good small business, and it is weak as a venture case.

Done when: `startup/market/why-now-why-us.md` holds both sentences, the evidence, the strongest counter-argument, and a verdict on each.

### 7. Say what the numbers mean and log the decision

First sentence of the summary: whether the market, counted this way, can carry the founder's goal. Then the weakest assumption and the test for it. Then who is badly served today. Append a dated entry to `startup/decisions.md` with the decision taken: go on, narrow the segment, change country, or stop.

## Tools

Run from this skill's folder. Both scripts use the Python standard library only.

| Command | Use |
|---|---|
| `python3 scripts/eurostat_enterprises.py --search TEXT` | find activity codes by English label |
| `python3 scripts/eurostat_enterprises.py --nace CODE --geo PL DE ...` | enterprises by size band for a division or group. `--years 5` prints one table per year. Add `--indicator ENT_NR EMP_NR NETTUR_MEUR` for persons employed and turnover |
| `python3 scripts/eurostat_enterprises.py --nace CODE --geo PL --detailed` | four-digit classes, no size bands |
| `python3 scripts/eurostat_enterprises.py --population --geo PL EE` | population on 1 January |
| `python3 scripts/market_size.py --template` | an empty model to fill in |
| `python3 scripts/market_size.py model.json` | the funnel for low, base and high, the check against the goal (it warns when more than one in five of the units you reach would have to buy), the weak lines. `--json` for machine output |

`eurostat_enterprises.py` makes network calls to `ec.europa.eu` only, sending activity and country codes. It writes nothing. If the network is closed, read the same tables in Eurostat's data browser and enter the figures by hand with the table code and date. `market_size.py` makes no network calls and writes nothing.

This skill has no cookbook tool.

## Output

```text
startup/market/
  market-size.md        unit, goal, counts with sources, funnel, three cases, weak lines, what would change it
  model.json            the input to market_size.py, so the estimate can be rerun
  competitors.md        four groups of alternatives, evidence table, who is badly served
  why-now-why-us.md     two sentences, evidence, counter-argument, verdict
startup/decisions.md    one dated entry
```

Outline of `market-size.md` (template in `assets/market-size.md`):

1. Verdict in two sentences
2. Unit, countries, price, goal
3. Counts: segment, figure, table and code, reference year, date opened, status
4. Funnel: each filter with low, base, high, status and source
5. Result for three cases, in customers and in euro, against the goal
6. Weak lines, and the test for the weakest
7. Cross-check against a second source or a top-down figure
8. What is not counted and why

Outline of `competitors.md` (template in `assets/competitor-table.md`): the four groups, one row per alternative with offer, customer, price, age, size signals, praise, complaints, register facts, each with link and date, then the reading.

## Quality bar

- Could a stranger recount the market from the sources given and reach the same first line?
- Does every figure carry a source, a reference year and the date opened?
- Is every filter marked known, assumed or unknown, with low, base and high values?
- Is the result stated in customers as well as euro, and compared with the founder's goal?
- Is the weakest assumption named, with a way to test it?
- Is no analyst figure used as the base of the estimate?
- Are doing nothing and spreadsheets in the competitor table?
- Does every cell in the competitor table have a link and date, or "unknown"?
- Were register facts taken from the official register?
- Did you check the United Kingdom separately from the EU tables?
- Does "why now" name a dated change with a source, and did you write the strongest argument against it?
- Did you say plainly if the market is too small for the goal?

## When to bring in a specialist

- **A lawyer in the relevant field**, when "why now" rests on a law, or when the market is regulated and entering it needs a licence. Bring the act, the date and the activity planned. `regulated-product-check` prepares this.
- **An accountant**, to read a competitor's filed accounts when a decision depends on them. Abbreviated accounts hide more than they show.
- **A patent attorney or IP lawyer**, before concluding that a competitor's patent or trade mark blocks the product, and before copying anything from a competitor. `ip-and-open-source` prepares this.
- **A paid research provider or a trade association**, when the official statistics do not reach the segment and a wrong count would be costly. Ask for the method, not only the number.
- **People in the trade**: five conversations with buyers will correct a competitor table faster than more searching. `customer-interviews`.
- **Other founders**, for the competitor table and the two sentences. A peer who has sold into the same country will spot the missing competitor. A founder group such as Japonics' [Founders Dojo](https://japonics.io/startups/founders-dojo) is one place to ask.

## Related skills

- `startup-ideas`: the "enough" figure and the idea score this skill tests
- `customer-interviews`: the problem share and the tools people use today
- `idea-validation`: the buying share, tested and not guessed
- `positioning`: turning "who is badly served" into a message
- `pricing`: the price line of the model
- `runway-and-unit-economics`: what a customer costs to win and serve
- `pitch-deck`, `yc-application`: where the market and competition findings are presented
- `fundraising-strategy`: whether the market supports venture funding at all
- `honest-marketing`: before a market figure or a comparison with a competitor goes public
- `partnerships-and-expansion`: the second country
- `regulated-product-check`: when the market needs a licence
- `first-customers`: the reachable share in practice

## Sources

This skill has no single article in the [Japonics Startup Cookbook](https://japonics.io/startups/cookbook). It supports the cookbook's articles on ideas, on [what happens if it works](https://japonics.io/startups/cookbook/what-if-it-works) and on [the first ten customers](https://japonics.io/startups/cookbook/first-10-customers).

The counting method follows Y Combinator's teaching: Michael Seibel's preference for building market size from the customer upwards, Kevin Hale's account of what makes a problem and an insight strong, and YC's advice to watch customers more than competitors, retold in our own words and adjusted for European data. Figures come from Eurostat's structural business statistics and the national statistical offices. Register facts come from the official pages of each register, opened while writing. The full list is in `references/sources.md`. Japonics builds software for startups and gains nothing from the size of any particular market.
