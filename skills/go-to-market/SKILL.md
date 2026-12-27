---
name: go-to-market
description: Produces a short go-to-market plan for a new app or SaaS, centred on where its first users can be found online. Picks from checked places (Hacker News and Show HN, Reddit and r/SideProject, Product Hunt, BetaList, AlternativeTo, SaaSHub, Quora, Uneed, StartupBase, Launching Next, European Alternatives, DevHunt), says which fit this product and which waste time, then gives an order, a listing kit, a brief for each post, tagged links and a results log. Use when a founder says "go to market", "GTM", "where do I find users for my app", "where should I launch", "how do I launch on Product Hunt", "write a Show HN", "can I post this on Reddit", "which startup directories are worth it" or "I launched and nobody came". Not for selling by hand to named companies, use `first-customers`. Not for one repeatable channel over 90 days or press, use `marketing-channel`. Not for app store listings, use `app-store-launch`.
license: MIT
metadata:
  author: Japonics
  version: "1.0.0"
  knowledge-date: "2026-12-26"
  stage: customers
---

# Go to market

<!-- review:start -->
> **Review required.** The result is a working draft, not legal, tax or accounting advice. Before the founder publishes, signs, files or pays anything based on it, a lawyer qualified in the right country must check it. Say this in your reply every time, and keep the draft status line at the top of each document until the founder names who reviewed it and when.
<!-- review:end -->

The founder leaves with a one-page plan: who the product is for, the two or three places worth a real effort, the few listings worth an afternoon, and a way to see which of them brought users who stayed. This skill does not promise traffic, does not organise votes and does not write posts for communities that ban generated text.

## Ground rules

1. **Work in the founder's language.** Reply in the language they write in. Write documents in the language of the market they are for.
2. **Europe first.** Ask which country the company and its customers are in before anything that depends on law, tax or money. Amounts in euro unless the country section says otherwise. Never present US practice as the default.
3. **Known, assumed, unknown.** Mark every important statement as one of the three. An assumption is never written as a fact.
4. **Say the uncomfortable thing.** If the evidence says stop, wait or start over, say so first and plainly, then show the evidence.
5. **Nothing invented.** No made-up numbers, quotes, customers, statistics, legal provisions or links. If you cannot support it, say what to check and where.
6. **No stale figures.** Programme amounts, deadlines, prices, tax rates and fees change, so this skill leaves them out or marks them as historical. Before you state a current figure, open the official page and say where and when you read it. If you cannot open it, give the link and no number.
7. **A specialist must check it.** This is general information, not legal, tax, financial or medical advice. When the result has legal, tax or accounting effect, tell the founder plainly that a lawyer, tax adviser or accountant in the right country must review it before they publish, sign, file or pay, and say what to bring.
8. **Protect people's data.** Do not put customers' or employees' personal data, secrets or credentials into prompts, searches or files you publish.
9. **Do the work.** Ask at most five questions, then produce the result. Prefer a finished draft with marked gaps over a list of things the founder could do.

## Before you start

Read, if they exist: `startup/brief.md`, `startup/positioning/`, `startup/sales/`, `startup/metrics/`, `startup/website/`, `startup/legal/claims-register.md` and anything in `startup/gtm/`.

Ask only for what is missing:

1. What is the product, and who would miss it if it disappeared? One sentence, one kind of person.
2. Can a stranger use it today? Without an account, with an account, or not yet?
3. Where do those people already talk or search, and what did the last few users say about how they found you?
4. In which of these places is the founder already a member who takes part?
5. Which day can the founder keep free to answer people?

Three findings change the plan. Say them first:

- **The customers are local or offline** (clinics in one region, craftsmen, schools). Almost none of them read the sites in this skill. Say so, use section 4 of `references/venues.md` for national and trade places, and hand the main work to `first-customers`.
- **Nothing can be tried yet.** Hacker News, SaaSHub and AlternativeTo turn away waiting lists. Use `waitlist` and `customer-interviews` now and plan the launch for later.
- **People came before and left.** A second launch brings a second leak. Hand over to `onboarding-and-retention` first.

## Workflow

1. **Write the core of the plan.** Copy `assets/gtm-plan.md` to `startup/gtm/plan.md`. Fill in one customer, one problem, one sentence of offer, the price page and the action a new user should take. Take them from `positioning` and `pricing` if those exist. Done when a stranger could repeat the sentence.

2. **Match places to the product.** Run `scripts/launch_plan.py fit` with honest answers (see Tools), then read `references/venues.md` for the places it returns. Add places the customers named themselves: those come before anything on our list. Done when every place has a role (main, practice, background) or a reason to skip it.

3. **Open the current rules of each chosen place.** They change often, and some sites refuse automated reading. If you cannot open a page, ask the founder to open it and paste the rules. Record the date in the plan. Done when no chosen place has "rules not read".

4. **Choose two or three main places and an order.** Load `references/order-and-measurement.md`. Practise in a small place, fix what breaks, then go to the bigger one. Never put all of them on one day: nobody can answer everywhere, and you could not tell what worked. Done when each main place has a date, a person and free hours.

5. **Prepare one listing kit.** Copy `assets/listing-kit.md` to `startup/gtm/listing-kit.md`: name, one plain sentence, short and long description, categories, competitors it replaces, screenshots, links. Directories take it with small changes. Every claim in it must be true and provable: use `honest-marketing`. Done when no field holds an unproven number, a made-up user or a borrowed logo.

6. **Prepare the posts.** Load `references/posting-rules.md`. For Hacker News give the founder questions and a structure, and let them write every word, because the guidelines ban generated and AI-edited text. For Reddit and Quora give notes and check the founder's own text against the rules. For Product Hunt and directories you may draft. Done when each post says who made the product and leads to something people can use.

7. **Check the landing point.** The page works on a phone, says what the product does in the first line, shows the price, and sign-up works in a clean browser. Run `launch-readiness` before a main place. `launch-compliance-check` covers the privacy policy, terms and consent. Done when someone outside the team has signed up without help.

8. **Make tagged links and the log.** Run `launch_plan.py links`, copy `assets/launch-log.csv` to `startup/gtm/launch-log.csv`. Ask new users one question: "Where did you hear about us?" Measurement that uses cookies needs consent: `web-analytics`. Done when a test visit shows up under the right name.

9. **Launch and answer.** The founder publishes with their own account. The agent never posts, votes, comments or creates accounts. On the day: answer questions, note every complaint, fix what blocks sign-up. Done when every question has an answer and the complaints are in one list.

10. **Judge it after two and after four weeks.** Run `launch_plan.py report`. Count people who used the product again and people who paid, not visits or votes. Write the verdict in the plan and in `startup/decisions.md`: repeat, change the message, or drop the place. When one place brings users more than once, move it to `marketing-channel` as a 90-day bet.

## Tools

Run from this skill's folder. The scripts read local files and send nothing.

```bash
# Which places fit this product
python3 scripts/launch_plan.py fit --buyers software-buyers,technical --have live,own_domain,software,english,eu_company
python3 scripts/launch_plan.py fit --help

# One tagged link per place
python3 scripts/launch_plan.py links https://example.com/ --campaign launch --places product-hunt,saashub

# What each place brought
python3 scripts/launch_plan.py report startup/gtm/launch-log.csv --rate 30
```

The cookbook tools cover the work around the launch: `python3 scripts/cookbook_tool.py list`. Without Python, read `assets/venues.json` and compare its `needs` with the product by hand.

## Output

| File | Outline |
|---|---|
| `startup/gtm/plan.md` | Customer, offer, chosen places with role, date and person, places skipped with the reason, rules read on which date, targets, verdict |
| `startup/gtm/listing-kit.md` | Texts and pictures for directories, each claim with its proof |
| `startup/gtm/posts/<place>.md` | Brief or draft for each post, with the likely hard questions and honest answers |
| `startup/gtm/launch-log.csv` | One row per place: date, hours, money, visits, sign-ups, active, paying, note |

## Quality bar

- Are there at most three main places, each with a free day and a named person?
- Did places named by real users come before places from our list?
- Were the current rules opened, with the date written down, or marked as not read?
- Does the plan say plainly which places are full of other founders and not of customers?
- Is there no request for votes, no second account, no post by a "happy user" who is the founder?
- Did the founder write the Hacker News text?
- Does every post say who made the product?
- Are targets counted in active and paying users, and marked as the founder's own guesses?

## When to bring in a specialist

- **Lawyer:** before the kit names a competitor, claims a certificate, compares prices or promises a result, before a giveaway or a contest, and when a platform or a competitor sends a complaint. Bring the exact text, the proof and the countries. `honest-marketing` prepares this.
- **Accountant:** when a paid listing is invoiced from outside the EU (reverse charge) and when free access is given in return for a review or a post.

## Related skills

- `positioning` and `landing-page`: the sentence and the page every post leads to.
- `waitlist`: when there is nothing to try yet.
- `first-customers`: named people contacted by hand. For most B2B products this brings the first ten, not a launch.
- `marketing-channel`: one channel for 90 days, press, and a plan for sudden attention.
- `seo-and-ai-search`: pages that compare you with alternatives, and why links from directories are not a strategy.
- `app-store-launch`: mobile apps in the stores.
- `honest-marketing`: claims, reviews and testimonials.
- `community-and-support`: places where the founder looks for help, not for users.

## Sources

Rules of the places come from their own pages, opened on 2026-12-26. Where a site refused automated reading, `references/venues.md` says so. Method: Y Combinator on launching more than once, and Paul Graham's "Do Things that Don't Scale". Cookbook articles: [The first 10 customers](https://japonics.io/startups/cookbook/first-10-customers) and [One marketing channel for 90 days](https://japonics.io/startups/cookbook/one-marketing-channel). Full list: `references/sources.md`.
