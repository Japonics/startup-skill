# Testing "why now" and "why us"

Load this in step 6. Both sentences are claims, and a claim can be checked. This page gives the forms a sound answer takes, the tests to run against it, and what to write when it fails.

## Why these two questions

A good problem that many people have has usually been noticed before. So either something changed that makes a solution possible or wanted now, or the founders know something others do not. If neither is true, the likeliest explanation for the gap is that the idea was tried and did not work.

Kevin Hale of Y Combinator calls this the insight: the reason this particular solution will grow, which he looks for in the founders, the market, the product, the way customers are acquired, or a position that strengthens as the company grows. Jared Friedman's four-part score for an idea includes the same two things under other names: how well the founders fit the market, and whether they hold an insight that is new. Investors ask both questions because the answers predict whether the company can stay ahead once others notice.

For a founder who is not raising money the questions still matter, at lower stakes: "why now" tells you whether customers are ready, and "why us" tells you whether the first competitor with a budget ends the business.

## Why now

### Forms a sound answer takes

| Kind of change | Example of the form | Evidence that counts |
|---|---|---|
| A law or rule with a date | a duty that starts to apply on a given day creates demand that did not exist | the act, the article and the application date, read at the official source |
| A technology became good or cheap enough | something that needed a specialist team can now be done by one person | a measured before and after, from a primary source |
| A habit shifted | customers now accept something they refused five years ago | statistics over several years, or the customers' own behaviour in interviews |
| A cost or price moved | an input became expensive enough that waste now hurts | published prices or indices |
| An incumbent changed | a dominant product was withdrawn, repriced or sold | the announcement, and customers' reaction in reviews and forums |
| A channel opened | a new way to reach this customer cheaply | the founder's own results through it |

### European examples of dated changes

Two illustrations of the form, not recommendations. Read the current dates at the source before using either:

- **The European Accessibility Act**, [Directive (EU) 2019/882](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32019L0882). Products and services in its scope, including e-commerce services, must meet accessibility requirements, with national laws setting the detail. The start is in Art. 31(2) and the national act, transitional periods in Art. 32. Microenterprises that provide services are exempt (Art. 4(5)), which can remove most of the customers a founder has in mind. `accessibility-check` covers it.
- **VAT in the Digital Age.** [Directive (EU) 2025/516](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32025L0516) applies in stages, among them rules for platforms and digital reporting for cross-border business transactions. The timetable is on the Commission's page: https://taxation-customs.ec.europa.eu/taxation/vat/vat-digital-age-vida_en. `startup-taxes-europe` covers it.

A regulatory "why now" has three traps:

1. **Dates move.** Application dates are postponed, and national transposition runs late. Read the act and the national law on the day, and cite both.
2. **Scope is narrower than the headline.** Exemptions for small firms can remove most of the market. Run the count again with the exemption applied.
3. **Everyone can read the Official Journal.** A date known years ahead attracts incumbents, who add a module. The law explains why customers will buy. It does not explain why they will buy from a newcomer.

Y Combinator publishes a list of areas it would like to fund (its Requests for Startups). It is a view of where one investor sees change, formed in the United States. Use it as a prompt and not as proof that a European customer is ready.

### Tests

Write the sentence: "This works now because (change), which happened or happens on (date), according to (source)."

1. **Is the change real and dated?** Open the source. A trend "everyone knows" with no figure is assumed.
2. **Does it reach this customer in this country?** A change in the United States or in large companies may be years from a three-person firm in Tallinn.
3. **Who tried before, and what happened?** Search for earlier attempts: dead companies in the register, old launch posts, archived sites. If one failed, name the cause and say whether the change removes it.
4. **Why not three years ago, and why not three years from now?** If the sentence would have been equally true in either, it is not a "why now".
5. **Who else benefits?** If the change helps the incumbent more than the newcomer, say so.

Verdict per sentence: **holds** (dated, sourced, reaches the customer, explains the earlier failure), **partly** (real change, unproven effect on this customer), or **fails**.

A failed "why now" is not fatal. Some good businesses exist because the founders were willing to do tedious work that others avoided: Paul Graham's term for the tendency to look away from such work is schlep blindness, and his example is payments before Stripe. In that case the honest sentence is "nothing changed: the work is unpleasant and we will do it", and the burden moves to "why us".

## Why us

### Forms a sound answer takes

| Advantage | Sound when | Evidence |
|---|---|---|
| Years inside the trade | the founder did the job and knows how the work is really done | their history, and details in interviews that outsiders would not know |
| Access to customers | they can get twenty conversations in a week where a stranger gets two | names, an association role, a warm list |
| A working relationship | a first customer or partner is already committed | a signed document or payment |
| Technical ability | the product needs something few can build | prior work that can be shown |
| Data or content others lack | lawfully held, and hard to recreate | the rights to it, in writing |
| Language and local knowledge | the market is local and incumbents are foreign | the incumbents' missing localisation, from the competitor table |
| Cost structure | they can serve a segment profitably that others cannot | the arithmetic |

### Answers that fail

- "We are passionate about this." Passion is cheap and common.
- "We will move faster." Every startup says so, and a funded competitor can hire.
- "Nobody else is doing it." Covered in the competitor table, and seldom true.
- "We have a better product." Unproven until customers switch for it.
- "We have AI." So does everyone, at the same price.
- "First-mover advantage." Being first matters only if something accumulates: data, a network, switching cost.

### Tests

Write the sentence: "We can do this and others cannot easily, because (advantage), shown by (evidence)."

1. **The six-month test.** Could a competitor with €1 million acquire this advantage in six months? If yes, it is a head start. Say how long the head start is and what it will be turned into.
2. **The evidence test.** Is there a fact a stranger could verify?
3. **The gap test.** What does the team lack for this business (selling, building, the trade, the language), and who fills it? An honest "why us" names its hole. `cofounder-search` and `first-hire` follow from it.
4. **The durability test.** Does the advantage grow as the company grows (data, reputation in a trade, integrations customers depend on), or shrink?

Dalton Caldwell's observation from YC's pivot lecture is relevant here: companies that changed direction successfully often moved towards an idea that fitted the founders far better than the one they left. A weak "why us" is a reason to look at ideas closer to what the founders know, which is `startup-ideas`.

Verdict: **holds**, **head start only** (state its length and the plan to use it), or **fails**.

## Writing it up

In `startup/market/why-now-why-us.md` (template in `assets/why-now-why-us.md`):

```text
Why now:   one sentence.
Evidence:  source, date, link. Status: known / assumed / unknown.
Earlier attempts: who, when, what happened, source.
Strongest argument against: one sentence, written as a sceptic would.
Verdict: holds / partly / fails.

Why us:    one sentence.
Evidence:  facts a stranger could verify.
What we lack: 
Six-month test: 
Verdict: holds / head start only / fails.

What this means: one paragraph. 
```

The last paragraph says the uncomfortable thing first. Examples of honest conclusions:

- "The law is real and dated. Two incumbents already advertise a module for it. Our opening is practices too small for their minimum contract, and that segment is 60% of the count."
- "Nothing has changed in this market for ten years and we found two failed attempts. This is a business built on doing dull work well. It can pay two founders. It is not a venture case."
- "Neither sentence holds. The market is real, and we have no reason to win it. Look for a problem closer to what we know."

## When a specialist is needed

A "why now" that depends on a legal duty should be read by a lawyer in the field before money is spent on it: scope, exemptions, national transposition and enforcement decide whether customers must act. Bring the act, the article, the customer's size and sector, and the country.
