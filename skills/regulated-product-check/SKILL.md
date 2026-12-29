---
name: regulated-product-check
description: Screens a startup idea or product for regulated activity before money is spent, and produces a screening memo, a one-page product description for a regulator, and a list of questions for a specialist lawyer. Use when a founder asks "do we need a licence", "is this regulated", "can we hold customers' money", "is our app a medical device", "can we sell supplements online", "does NIS2 or the Cyber Resilience Act apply to us", "can we launch this in Germany", or describes a product touching payments, e-money, lending, insurance, crypto, health, children, food, mobility, drones, legal services, recruitment, gambling, telecoms, energy, connected hardware or accessibility duties. Gives the trigger question, regime, regulator and usual routes (licence, partner, exemption, sandbox) for Poland, Germany, France, the Netherlands, Estonia and the UK. Never concludes that a product is unregulated. Not for AI Act classification, use `ai-act-check`. Not for choosing a payment provider, use `payments-europe`.
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: legal
---

# Regulated product check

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

The founder walks away knowing which rule books their product may fall under, why, which facts decide it, who the regulator is, the cheaper ways to stay lawful, and exactly what to ask a specialist. This is an early screen. It never ends with "you are fine": the strongest result it gives is "no trigger found on the facts described, and here is what would change that".

The cookbook article behind this skill has not yet been reviewed by a lawyer, and several areas below rest on our reading of the law's text alone. Say so in the memo.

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

Read `startup/brief.md`, `startup/validation/`, `startup/build/`, `startup/numbers/` and `startup/legal/` if they exist. Read the landing page and any pitch text: what the company claims is evidence of intended purpose.

Ask only what you cannot find:

1. What does the product do, step by step, for one customer from start to finish?
2. Follow the money: who pays whom, through whose account, and does the company hold funds at any moment, even for an hour?
3. What does the company say the product is for? Paste the headline and the three main claims.
4. Who are the users (consumers, businesses, children, patients, workers, public bodies), and in which countries are the company and the customers?
5. Is there hardware, something people eat or put on their body, or anything that moves, flies or connects to the grid?

## Workflow

### 1. Describe the product as facts

Write five to ten plain sentences: actor, action, object. No marketing words. Then three flows:

- **Money:** payer, each account the money touches, recipient, who can stop or reverse it.
- **Data:** which data about whom, special categories, where stored.
- **Decision or effect:** what happens to a person because of the product's output.

Regulators classify by what happens, not by what the terms call it. "We are only a technology intermediary" changes nothing (cookbook).

Done when: someone who has never seen the product could draw the flows.

### 2. Run the four gate questions, then the full screen

The cookbook's four questions catch most cases:

1. Does other people's money pass through your account?
2. Does the product say anything about a particular person's health?
3. Will someone eat it, drink it or put it on their body?
4. Does the result decide about a person's job, credit, insurance or education?

Then go through every row of the screen. Load the reference for any area where the answer is "yes" or "maybe":

| Area | Trigger question | Reference |
|---|---|---|
| Payments, e-money | Do you receive funds for someone else, hold balances, issue stored value, or initiate payments? | `references/screen-finance.md` |
| Lending, buy now pay later | Do you give or arrange credit or deferred payment for consumers? | same |
| Investment, crowdfunding | Do you take money to invest, arrange deals in securities, or run a funding platform? | same |
| Crypto-assets | Do you issue a token, exchange, hold keys, run a trading venue, or advise? | same |
| Insurance | Do you sell, compare, bundle or administer insurance, or promise to pay on an uncertain event? | same |
| Selling to financial firms | Are banks, insurers or payment firms your customers? | same |
| Medical software and devices | Does anything you say suggest diagnosing, monitoring, predicting, treating or preventing a disease? | `references/screen-health-and-people.md` |
| Healthcare, telemedicine | Do clinicians treat or advise patients through you? | same |
| Health data | Do you store anything about a person's physical or mental health? | same |
| Children | Is the product aimed at, or likely to be used by, under-18s? | same |
| Food, supplements, cosmetics | Is something eaten, drunk or applied to the body? | same |
| Recruitment, temporary work, gig platforms | Do you place workers, hire them out, or organise work through an app? | same |
| Legal, tax, accounting, medical advice | Does the product give individual advice in a reserved profession? | same |
| Gambling, prize games | Do users stake money or valuables on an uncertain outcome? | same |
| AI deciding about people | Does a model decide or score jobs, credit, insurance, education? | `ai-act-check` |
| Connected products, software sold as a product | Do you sell hardware or software with a data connection? | `references/screen-products-and-infrastructure.md` |
| Product safety, CE marking | Do you place a physical product on the market, or import one? | same |
| Cybersecurity of the company (NIS2) | (a) Whatever your size: do you provide DNS, a top-level-domain registry, domain registration, trust services, or public electronic communications? (b) From medium size: are you a cloud, data centre, managed service, marketplace, search or social platform, or in a listed sector? | same |
| Accessibility (EAA) | Do you sell to consumers: e-commerce, banking, e-books, transport ticketing, communication services, devices? | same |
| Telecoms | Do you offer calls, messaging or internet access to the public, or use numbers? | same |
| Mobility, transport | Do you carry people or goods, rent vehicles, or broker rides? | same |
| Drones | Does anything fly? | same |
| Energy | Do you sell or trade electricity or gas, aggregate flexibility, or connect devices to the grid? | same |
| Online platform, marketplace | Do you host other people's content or offers? | same |

For each row write: yes, maybe or no, with the fact that decides it. A "no" needs a reason too.

Done when: every row has an answer and a reason.

### 3. For each "yes" or "maybe", fill the six fields

First open the article that defines the activity and its start date (`references/official-sources.md`, and the links in the screens). Note page and day in the memo. From the reference:

1. **Regime:** the law and the article that defines the regulated activity.
2. **Why it may apply:** the fact from step 1 matched to the definition.
3. **What decides it:** the one or two facts on which the answer turns.
4. **Regulator:** by country, for the company's country and each customer country.
5. **Routes:** own licence or registration; working as agent or under a licensed partner; an exemption or exclusion; redesign so the activity disappears; a sandbox or innovation hub.
6. **First call:** whom to contact first and what to bring.

Give a threshold, fee, capital requirement or date of application only after opening the regulator's page or the act, with the link and the day you read it. These figures move, so the references describe the mechanism and leave them out. Otherwise write "ask the regulator or the lawyer: fee, capital, months".

### 4. Look for the redesign

Before any licence, ask whether a change of model removes the trigger without killing the idea. The usual moves:

- a licensed payment provider collects and pays out, so funds never touch the company's account;
- claims are rewritten to match what the product does: "note your mood", not "detect depression";
- the regulated step is done by a licensed partner under its own name;
- the first market is the one where the route is clearest.

Say plainly when a redesign is cosmetic: changing words while the product still does the regulated thing does not help, and misdescribing it to a regulator makes matters worse.

Translate Y Combinator's advice with care. Its partners tell biotech founders to think about regulation once the technology might work, to prepare experiments, comparable products and a proposed pathway before hiring a consultant for a defined outcome, and not to let the regulatory tail wag the business dog. That is about the US medicines regulator. In Europe the same order holds, but there are many regulators, authorisations in finance passport across the EU while health and food rules have national layers, and the UK is a separate system.

### 5. Count the cost in runway

Regulation costs time before revenue. With `runway-and-unit-economics`, add the months of waiting and the adviser's fee to the plan, and decide: redesign, partner, apply, change market, or stop. Write the decision and the reason.

### 6. Write the three documents

- The memo from `assets/screening-memo.md`.
- The one-page product description with the cookbook tool `regulated-industries`: facts, the company's own position, one question.
- The questions from `assets/questions-for-lawyer.md`, most expensive uncertainty first.

Load `references/routes-and-regulators.md` for the regulator per country and for how to approach one.

### 7. Hand over

Lead with the area that could stop the launch. Then the redesign options, the regulator, the questions, and what the founder must not do before an answer (take customers' money into the company account, publish a health claim, ship the product). End with the standing caveat: this is a screen, areas marked "no trigger found" were judged on the facts given, and a change in the product reopens the question. Append decisions to `startup/decisions.md`.

## Tools

Run from this skill's folder.

```bash
# Builder: one-page product description for a regulator or lawyer.
python3 scripts/cookbook_tool.py show regulated-industries
python3 scripts/cookbook_tool.py run regulated-industries company="..." countries="..." does="..." who="..." claims="..." touch="..." view="..." question="..."
```

Tool id used: `regulated-industries`. If Python is not available, read the tool file in `tools/` and fill the template by hand.

## Output

Write to `startup/legal/regulated/`:

- `screening-memo.md`: the facts, the three flows, the full screen with reasons, the six fields per triggered area, redesign options, decision, what was not checked.
- `regulator-brief.md`: the one-page description and question, per regulator if more than one.
- `questions-for-lawyer.md`: ordered questions, the documents to bring, and how to choose the lawyer.

## Quality bar

- Is the product described as flows of money, data and effect, in plain sentences, with the marketing claims quoted?
- Does every row of the screen have an answer and a reason, including the "no" rows?
- For each triggered area: the article that defines the activity, the deciding facts, the regulator in each relevant country, at least two routes?
- Was every article, threshold, fee and date of application the result depends on opened at the official page today, with the link and the day, or left as a question?
- Is the UK treated as a separate system?
- Does the memo avoid "you are fine", "not regulated" and "no licence needed" as conclusions?
- Is there a redesign option, and is a cosmetic one called cosmetic?
- Does it say what the founder must not do before getting an answer?
- Does it state that the source is not lawyer-reviewed and list what a lawyer must confirm?

## When to bring in a specialist

Always, for any area marked "yes" or "maybe", before launch in that area. Choose a lawyer who has taken a similar product through that particular regulator. Ask them (cookbook): how many such cases, how long they took, and what they would simplify in the product to avoid the licence.

Bring: the screening memo, the regulator brief, the landing page and terms, the flow of funds diagram, contracts with payment or other licensed partners, and the list of countries.

Immediately, without waiting: the company already holds customers' funds; a health claim is already live; a product is already on the market without the required marking or notification; a regulator has written to the company.

A lawyer must confirm: each classification; each exemption relied on, in each country; whether a partner model in fact removes the activity; passporting or notification for other countries; the UK position.

## Related skills

- `ai-act-check`: the fourth gate question, AI that decides about people.
- `payments-europe`: choosing a licensed provider so that funds stay off the company's account.
- `privacy-policy`: health and children's data under the GDPR.
- `accessibility-check`: the practical work behind the accessibility duty.
- `launch-compliance-check`: the go/no-go over the whole site, which takes your result for the regulated row.
- `launch-readiness`: security basics that NIS2 customers and the CRA will ask about.
- `runway-and-unit-economics`: adding the regulatory months to the plan.
- `mvp-scope`: cutting the regulated feature from the first version.
- `landing-page`: claims that match what the product is.
- `terms-of-service`: terms that describe the real model.
- `company-formation`: choosing the country with the regulator in mind.
- `cyber-resilience-act`: cybersecurity duties of digital products.
- `data-act-and-switching`: access to data of connected products.
- `ai-agent-liability`: liability when an AI system acts or advises.
- `specialist-review`: finds the specialist, packs the documents and records what was reviewed.

## Sources

- Japonics Startup Cookbook: [Products in regulated industries](https://japonics.io/startups/cookbook/regulated-industries), with the same tool in the browser. Not yet reviewed by a lawyer.
- Directive (EU) 2015/2366 (PSD2), Art. 3; Regulation (EU) 2023/1114 (MiCA); Directive (EU) 2023/2225 (consumer credit); Regulation (EU) 2022/2554 (DORA).
- Regulation (EU) 2017/745 (medical devices) and MDCG 2019-11 on software (take the newest revision).
- Directive (EU) 2022/2555 (NIS2); Regulation (EU) 2024/2847 (Cyber Resilience Act); Directive (EU) 2019/882 (European Accessibility Act).
- Y Combinator: "The Pre-Product Startup and the FDA" (R. Khilnani, J. Seehafer). US practice, translated in step 4.
- The full list with notes is in `references/sources.md`; the pages opened while writing are in `sources.extra.json`.
