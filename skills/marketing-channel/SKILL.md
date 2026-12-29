---
name: marketing-channel
description: Produces a 90-day marketing bet for an early-stage European startup, written before it starts, with a channel shortlist built from where customers already look, one small test per candidate, the single channel chosen, a weekly rhythm, thresholds for day 30, 60 and 90 with a stop rule, then a verdict with the full cost per customer. Also writes a one-page press note with an honest journalist list, a plan for sudden attention, and a split between company brand and founder brand. Use when a founder says "which marketing channel should I pick", "should I do LinkedIn or ads", "our marketing is not working", "write a press release", "how do I get press", "we went viral, what now", "should I post as myself or as the company", or asks whether a comparison, a green claim or a sponsored post is allowed in the EU. Not for the first ten customers by hand, use `first-customers`. Not for search content, use `seo-and-ai-search`. Not for the offer or the message, use `positioning`.
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: customers
---

# Marketing channel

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

The founder leaves with one channel chosen on evidence, a written bet with numbers that decide, a weekly log, and at day 90 a verdict that counts their own hours. Where press or a personal profile is part of the plan, they also get a press note a journalist can use, a plan for the day everyone writes at once, and a rule for what belongs to the company and what to the person. This skill refuses to run five channels at once, to judge by likes, and to write claims the company cannot prove.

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

Read, if they exist: `startup/brief.md`, `startup/decisions.md`, `startup/positioning/` (who the customer is and the one-sentence offer), `startup/sales/` (how the first customers were found), `startup/metrics/` (retention), `startup/pricing/` (what a customer leaves per month) and anything already in `startup/marketing/`.

You need these facts. Ask only for what the files do not hold, five questions at most:

1. Where are the company and its customers (country or countries), and do you sell to companies or to private people?
2. How did your last five to ten customers find you, in their words?
3. Do customers stay? After a month or two, how many of the early ones still pay or still use it?
4. How many hours a week and how much money can you put into marketing for 13 weeks, without touching the runway plan?
5. What does one customer leave per month after the cost of serving them?

Two gates decide whether this skill should run at all. Check them before the workflow.

- **Fewer than about ten paying customers, or none.** A channel cannot be tested yet, because there is nothing repeatable to pour people into. Say so and hand over to `first-customers`. Y Combinator's advice here is to recruit users by hand first; a channel comes after.
- **Customers leave.** If most customers from two or three months ago are gone, more enquiries only speed up the leak. Gustaf Alströmer of Y Combinator puts retention before any growth work. Say so plainly, hand over to `metrics-and-pmf`, and offer only the small tests from step 2, sized as learning, not as growth.

## Workflow

1. **Decide which job the founder brought.** Channel choice (steps 2 to 7), press (step 8), sudden attention (step 9), brand split (step 10), or a legal check of a planned claim or post (step 11). Most founders need 2 to 7 first. Done when you have told the founder in one sentence which parts you will do and why.

2. **Build the shortlist from evidence.** Load `references/channel-selection.md`. List where existing customers looked for help before they found the company, then add up to five candidate channels. Strike any channel the law closes in the target country (cold email to consumers anywhere in the EU, and to companies in several countries: see the email table in `references/eu-marketing-rules.md`). Score each candidate on the three questions in the reference and keep the top three. Done when each of the three has a named source of evidence ("4 of 9 customers came through the physiotherapists' association") or is marked as an assumption.

3. **Design one small test per candidate.** One to two weeks, a fixed budget in hours and euros, one number to read, and a result that would rule the channel out. The test designs per channel are in `references/channel-selection.md`. If the founder already has data for a channel, use it and skip its test. Done when each test fits on three lines and the founder has agreed the dates.

4. **Write the bet before it starts.** Copy `assets/channel-bet.md` to `startup/marketing/channel-bet.md` and fill it in with the founder: the channel, why this one, the weekly commitment, the budget, the thresholds for day 30, 60 and 90, the stop rule and the date of the verdict. Load `references/ninety-day-run.md` for how to set thresholds from the founder's own numbers. Thresholds are counted in enquiries from the right people and in paying customers, never in views or followers, because those do not pay the hosting bill. Done when the file has no empty threshold and the founder has confirmed it. Append the decision to `startup/decisions.md`.

5. **Set the weekly rhythm and the log.** Copy `assets/weekly-log.csv` to `startup/marketing/weekly-log.csv`. Agree the weekly slot, the four attempts of the first month, and the one question that attributes a customer to a channel ("how did you find us?"). Add the answer to the CRM in a "how we met" column. Done when week 1 has dated tasks.

6. **Check progress against the bet.** When the founder comes back during the run, read the log with `scripts/channel_log.py` (see Tools). At day 30 and day 60 apply the rules in `references/ninety-day-run.md`: continue, adjust inside the channel, or stop. Silence in the first three weeks is normal and is not a reason to switch; customers who simply are not in the channel is.

7. **Give the verdict at day 90.** Run the cookbook calculator with the founder's real quarter (see Tools). Say which inputs were defaults. State the verdict first: keep and hand over hours, keep and fix one thing, or stop and test the runner-up. Then show cost per customer with time included, and months to pay back. Write `startup/marketing/verdict-<date>.md` and append to `startup/decisions.md`. A second channel is added only when the first runs without daily attention.

8. **Press without an agency.** Load `references/pr-playbook.md`. First test whether there is a story at all; if there is not, say so and stop. Otherwise build the media list from what customers actually read (copy `assets/media-list.csv`), draft the press note with the tool, write the five-sentence pitch, and agree the quote rule before any interview. Never buy or scrape a journalist list. Done when `startup/marketing/press/` holds the note, the list with a reason per person, and the pitch.

9. **A plan for sudden attention.** Copy `assets/attention-plan.md` to `startup/marketing/attention-plan.md` and fill it in: who talks, who replies, the ready answer, the page that holds up, the brake on sign-ups and spending, the security contact, quiet hours, and the version for bad news. The reference explains each line. Done when every line has a name or a link, not a plan to decide later.

10. **Company brand and founder brand.** Load `references/company-and-founder-brand.md`. Run the scorecard (see Tools) on what is true today. Then write the split: what the founder publishes, what the company publishes, where every valuable asset lives (domain, mailing list with consents, reviews, materials), and what happens if the posting founder leaves. Done when `startup/marketing/brand-split.md` exists and each weak scorecard point has an owner and a date.

11. **Check every public claim against EU rules.** Load `references/eu-marketing-rules.md` before anything is published: posts about the founder's own product from a private profile, anything received in return for a post, comparisons with a named competitor, environmental words, reviews and testimonials, urgency. Mark each planned claim as fine, needs evidence on file, needs a label, or do not publish. For the United Kingdom check separately. Before you mark a row, open the act or authority page linked for that country (more places in `references/official-sources.md`), see whether the rule applies there today, and note page and day in the row. Done when the claims table in the bet or the press folder has no unmarked row and no row without a page and a day.

## Tools

Run from this skill's folder. Pass the founder's own numbers and say which inputs were left at their defaults.

```bash
# What a customer from this channel costs, time included (calculator)
python3 scripts/cookbook_tool.py show one-marketing-channel
python3 scripts/cookbook_tool.py run one-marketing-channel money=500 hours=5 rate=30 enquiries=24 customers=6 margin=70

# One-page press note (text builder)
python3 scripts/cookbook_tool.py show pr-without-an-agency
python3 scripts/cookbook_tool.py run pr-without-an-agency headline="..." why="..." facts="..." person="..." quote="..." media="..." contact="..."

# Would the company brand survive a month without the founder (scorecard, 8 answers: y, p, n)
python3 scripts/cookbook_tool.py run company-and-founder-brand answers=y,p,n,y,n,p,y,n

# Read the weekly log against the thresholds of the bet (own script, reads a local CSV, sends nothing anywhere)
python3 scripts/channel_log.py --help
python3 scripts/channel_log.py startup/marketing/weekly-log.csv --day30 3 --day60 8 --day90 15 --rate 30 --margin 70
```

Tool ids used: `one-marketing-channel`, `pr-without-an-agency`, `company-and-founder-brand`. The calculator's verdict limits (pay back within a year, at least five customers) are the cookbook's rough guides, not research; say so. If Python is not available, read `tools/<id>.json` and follow it by hand.

## Output

All files go to `startup/marketing/`.

| File | Outline |
|---|---|
| `channel-shortlist.md` | Evidence of where customers look; up to five candidates with scores and the reason for each score; the three small tests and their results; channels closed by law in this country |
| `channel-bet.md` | The channel; why; weekly commitment; budget; thresholds for day 30, 60, 90; stop rule; verdict date; claims table (from `assets/channel-bet.md`) |
| `weekly-log.csv` | One row per week: hours, money, attempts, enquiries from the right people, customers, note |
| `verdict-<date>.md` | Verdict first; calculator output with the inputs marked given or default; what was learned; next step |
| `press/press-note.md`, `press/media-list.csv`, `press/pitch.md` | The note from the tool; one row per journalist with the reason and the address they publish for story ideas; the five-sentence pitch and the quote rule |
| `attention-plan.md` | Good-news and bad-news versions (from `assets/attention-plan.md`) |
| `brand-split.md` | Scorecard result; who publishes what and where; where assets live; what happens when the posting founder leaves |

Append to `startup/decisions.md`: the channel chosen, the thresholds, and later the verdict, each with its date and evidence.

## Quality bar

- Is exactly one channel chosen, with the runner-up named?
- Does every shortlisted channel rest on something a customer said or did, or carry the word "assumed"?
- Were the thresholds and the stop rule written before the first week, in enquiries and customers?
- Does the cost per customer include the founder's hours at a stated rate?
- Is every figure the founder's own, with defaults marked?
- Has every public claim been marked against the EU rules, with the United Kingdom checked separately if it is a market?
- Does each legal mark in the claims table name the page and the day it was read, or say "unchecked"?
- Does the press note contain only facts that can be checked, a quote someone really approved, and the line saying the company has an interest in the story?
- Does the media list give a reason for each journalist and no address taken from a bought or scraped list?
- If the evidence said "no story", "customers leave" or "too early", was that said first?

## When to bring in a specialist

- **Lawyer (advertising and competition law in the target country):** before a comparison that names a competitor, before any environmental claim beyond a plain measured fact, before a campaign with influencers under contract, before a prize draw or contest, and when a competitor or an authority sends a letter. Bring the exact wording, the evidence file for each claim, and the countries where it will run.
- **Lawyer (press law):** when a publication contains a factual error that harms the company and a calm correction request failed. Bring the text, the facts with sources, and your correspondence.
- **Data protection adviser:** before a newsletter or contact form collects consents in a new country, or before a list gathered on a private profile is moved to the company.
- **Accountant:** when products are given in return for posts or coverage. Payment in kind usually has a tax value on both sides.

## Related skills

- `go-to-market`: a launch on Hacker News, Reddit, Product Hunt or in directories, before one channel is chosen.
- `first-customers`: the first ten customers by hand, and the rules on cold email in six countries.
- `metrics-and-pmf`: retention and the signals of product-market fit, which come before any channel.
- `positioning`: the one sentence a channel has to carry.
- `honest-marketing`: the claims register, reviews, price reductions and urgency in ads and on the page they lead to.
- `seo-and-ai-search`: when the chosen channel is content and search.
- `partnerships-and-expansion`: when the chosen channel is a partner with the same customers.
- `launch-readiness`: security, backups and accounts before publicity.
- `ip-and-open-source`: check the name against trade marks before the press note goes out.
- `company-operating-system`: who may speak for the company and who owns which account.

## Sources

Built on these Japonics Startup Cookbook articles, where the founder can read the human version and use the same tools in the browser:

- [One marketing channel for 90 days](https://japonics.io/startups/cookbook/one-marketing-channel)
- [PR without an agency, and a plan for sudden attention](https://japonics.io/startups/cookbook/pr-without-an-agency)
- [Company brand and founder brand](https://japonics.io/startups/cookbook/company-and-founder-brand)

Method, in our own words: Y Combinator's Startup School talks by Kat Mañalac on launching repeatedly and by Gustaf Alströmer on growth, and Paul Graham's essay "Do Things that Don't Scale". Their examples are US consumer companies with venture money; `references/channel-selection.md` says what changes in Europe. Law: Directive 2005/29/EC on unfair commercial practices, Directive 2006/114/EC on comparative advertising, Directive (EU) 2024/825 on environmental claims, Directive 2002/58/EC Article 13 on email marketing, and national regulators. The full list with what each source contributed is in `references/sources.md`.

Japonics builds software for startups and runs Founders Dojo, a peer group for founders. Nothing in this skill requires either.
