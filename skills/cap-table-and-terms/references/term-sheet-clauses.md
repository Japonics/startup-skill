# The term sheet, clause by clause

Load this in workflow step 6. The cookbook article behind it has not been reviewed by a lawyer yet. This file explains clauses and gives questions; it does not tell a founder to sign or refuse.

## How to use this file

For each clause in the founder's document: quote the clause in a few words, say what it means in plain language, mark it as usual, unusual or missing against the reference points below, put a number on it where a tool can, and write a question for the investor or the lawyer.

**What "usual" rests on.** There is no single European standard. The reference points used here are public documents opened while writing this skill or described in the cookbook. Check the publisher's page for a newer version:

- Y Combinator, "A standard and clean Series A term sheet" (Jason Kwon, 2019): a US view of what is clean for founders.
- Startup Poland's term sheet template (2021, prepared with Kulczyk Investments, English with Polish comments).
- The German Standards Setting Institute (GESSI) term sheet set with a list of matters needing consent and a cap table.
- Startup Estonia's model documents, Capital Waters' Dutch documents, UK Private Capital's model documents (written for a first large round, not for seed), and the Galion Project's French documents as the cookbook describes them.

Where they agree, this file says "the public templates start from". Where only one says it, the source is named. A template is a starting point drafted by investors and lawyers together; amounts, consents and leaving terms remain to be agreed.

## What a term sheet is

A few pages setting the terms on which the investor joins. The investment agreement, the shareholders' agreement and new articles follow. Most points are usually not legally binding. Those that usually are: confidentiality, exclusivity, costs, governing law and court. The Startup Poland template lists confidentiality, costs and governing law as binding and its notes add that a time-limited exclusivity clause can also found a damages claim. The document must say which points bind. In practice what is written here stays to the end, so the time for questions is now.

## Read these five first

1. Valuation and pool
2. Liquidation preference
3. Investor consents and the board
4. Founder vesting and leaver terms
5. Anti-dilution

## Economics

### Valuation, amount, pool

- Means: the price, and who is diluted by the option pool.
- Reference: the Startup Poland template states a pre-money valuation "fully diluted". The pool question is in `cap-table-basics.md` section 3.
- Number: `python3 scripts/cap_table.py` with the term sheet's figures, once with the pool inside the pre-money and once after.
- Ask: Is this pre-money or post-money? What is counted in "fully diluted": convertibles, the existing pool, the new pool? How was the pool size reached?
- Push back on: a pool sized by a round number with no hiring plan; tranches tied to milestones the investor judges alone.

### Liquidation preference

- Means: on a sale or winding-up the investor is paid before everyone else. It applies to an ordinary sale, not only to failure.
- Variants: **non-participating**: the investor chooses their money back or their percentage. **Participating**: their money back and their percentage of the rest. **Multiple**: 1x, 1.5x, 2x of the money paid. Some add interest per year.
- Reference: Y Combinator calls 1x non-participating standard and tells founders to avoid participation, multiples above 1x and cumulative dividends that grow the preference each year. The Startup Poland template gives the investor, on a change of control, the higher of one times the price paid or their pro rata share, which is the non-participating form, with an optional annual interest in liquidation. The cookbook reports that the Galion Project's French model shares out 10 to 15% of the sale price to everyone before the preference applies.
- Number: the cookbook calculator for one investor; `scripts/cap_table.py --exit <price>` for the whole table.

```bash
python3 scripts/cookbook_tool.py run term-sheet price=3000000 inv=1000000 share=20 mult=1
```

  Cookbook example: €1 million for 20%, sale at €3 million. Non-participating: investor €1 million, everyone else €2 million. Participating: investor €1.4 million, everyone else €1.6 million. Above €5 million the 1x non-participating preference stops mattering.
- Ask: How is the price split if we sell for half of today's valuation? Is there interest on the preference? Do converted loans or SAFEs carry a preference for the money paid or for the value at conversion?
- Push back on: participation, a multiple above 1x, annual interest on the preference. If participation stays, ask for a cap on the total the investor can take.

### Anti-dilution

- Means: if a later round is priced lower, the investor's position is corrected.
- Variants: **broad-based weighted average**: a mild correction that takes the size of the cheaper round into account and counts all shares. **Full ratchet**: the investor is repriced as if they had paid the new lower price, whatever the size of the new round.
- Reference: the Startup Poland template uses a broad-based weighted average.
- Ask: Which formula, and does "broad-based" count options and the pool? How is the correction delivered (new shares at nominal value, a transfer from founders)? In some legal forms the delivery mechanism is the hard part.
- Push back on: full ratchet. Ask for weighted average, and for the protection to lapse if the investor does not take part in the cheaper round.

### Pro rata (pre-emption) rights

- Means: the right to buy enough in the next round to keep their percentage.
- Reference: the Startup Poland template gives every shareholder a pro rata right in future issues. Y Combinator keeps pro rata in a side letter, separate from the SAFE.
- Ask: Does it cover keeping the percentage only, or more ("super pro rata")? Will there be room for a new lead?
- Push back on: rights to take more than their share, which can scare off the next lead.

### Dividends, warrants, redemption

- Y Combinator: avoid cumulative dividends and warrant coverage (extra shares the investor did not pay for at the agreed price).
- Ask about any right to have the company buy the shares back at a date. In a young company it works like debt.

## Control

### Board and bodies

- Means: who sits on the board or supervisory or advisory body, and who appoints them. The body differs by country and legal form.
- Reference: Y Combinator's clean example after a first large round is two founders and one investor; it warns against a structure in which investors and an "independent" can outvote founders. The Startup Poland template uses a three-member advisory board with one or two investor appointees and one jointly nominated by the founders, and notes that a supervisory board can take over some shareholder decisions.
- At pre-seed and seed: many angels take no seat; an observer seat or information rights are common asks. This is a judgement, not a statistic.
- Ask: Who appoints each member? What decisions go to this body? Is there a casting vote?

### Consent matters (vetoes, protective provisions)

- Means: decisions that need the investor's consent.
- Reference: Y Combinator treats a veto over new financing and over a sale of the company as standard and warns against vetoes on operations such as budgets, hiring and firing executives, or changes of direction through the investor's board member. The Startup Poland template lists changes to equity and the articles, changes to the management board, mergers and acquisitions, and liquidation. GESSI attaches a list of transactions requiring consent to its term sheet.
- Sort the list into three piles:

| Usual | Negotiate thresholds | Push back |
|---|---|---|
| New shares, new share classes, changes to the articles, sale or merger, liquidation, dividends | Debt above an amount, spending outside the budget above an amount, senior hires above a salary, related-party deals | Every purchase above a small sum, the annual budget line by line, hiring and firing in general, changes of product direction |

- Ask: Who gives consent, how fast, and what happens if there is no answer in ten working days?

### Drag along and tag along

- **Tag along**: if someone sells, the others may sell on the same terms. **Drag along**: a majority can force the rest to sell.
- Reference: the Startup Poland template drags when holders of more than 50% including the investor want to accept an offer from an unrelated buyer for more than half the company; its tag gives the investor the right to sell alongside.
- Ask: Does tag along work for founders too? Who must be in the dragging majority: is founder consent needed? Is there a minimum price below which nobody can be dragged? Are the terms the same for all, or after the preference?
- Push back on: a drag the investor can trigger alone at any price.

### Right of first refusal, lock-up

- Other shareholders may buy shares offered to an outsider first. Founders may not sell for a period without consent (the Startup Poland template: until a listing or sale, except between founders).
- Ask: Can a founder sell a small part after some years, for example to pay tax or buy a home? Is transfer to a personal holding company allowed?

## Founders

### Vesting

- Means: part of the founders' shares becomes conditional and is earned over time.
- Reference: the Startup Poland template provides reverse vesting over a number of years with an initial cliff and then quarterly, and notes that under Polish law it can be built as a conditional offer to sell shares.
- Ask: When does the clock start? Does time already worked count? What accelerates vesting on a sale (single or double trigger)?
- Push back on: vesting from zero in the third year of work.

### Leaver terms

- Means: what happens to shares when a founder leaves. **Good leaver** (illness, death, dismissal without fault): keeps vested shares, often at fair value. **Bad leaver** (serious breach, leaving to compete): sells at a low price.
- Ask: Is the list of bad-leaver events closed and specific? Who decides? What price applies to unvested and vested shares in each case, and who may buy?
- Push back on: every departure counted as bad; removal by the investor's vote counted as bad; vested shares bought at nominal value from a good leaver.
- Detail and wording belong to `founders-agreement`.

### Warranties and personal liability

- Means: statements about the state of the company, and who pays if they are untrue.
- Reference: the Startup Poland template has founders give title warranties and the company or founders business warranties, and its notes stress disclosing known problems.
- Ask for: a cap on the amount (for founders, a fraction of the investment or of what they earn from the company), a time limit, liability only for what they knew, and a disclosure letter.
- Push back on: unlimited personal liability; founders guaranteeing the company's forecasts.

### Intellectual property, non-compete, full time

- Founders assign all rights to the company; key people sign confidentiality and invention terms. Have this done before the term sheet: `ip-and-open-source`.
- Non-compete after leaving: enforceability and required compensation differ by country. Ask the lawyer.

## Process

### Information rights

- Reference: the Startup Poland template lists monthly management accounts and indicators, quarterly forecasts, annual accounts and budget, and inspection rights.
- Ask: Can one monthly update serve all investors? Is the format left to the company?

### Exclusivity (no-shop)

- Means: the founders stop talking to other investors for a period.
- Reference: the Startup Poland template sets 60 days from signing. Paul Graham's point: an investor can fairly ask you to stop only once they have committed in writing.
- Ask: How many days? What ends it early (no draft documents within a set time, a change in terms)?
- Push back on: exclusivity without a date, and exclusivity on a verbal offer.

### Costs

- Reference: the Startup Poland template offers two options: each side pays its own, or the company pays the investor's reasonable legal fees up to a stated amount.
- Ask for an upper limit, and for no payment if the investor walks away.

### Conditions, confidentiality, law

- Conditions to closing: satisfactory due diligence and final documents. Ask what could make diligence "unsatisfactory".
- Governing law and court: the company's country is the natural choice. With an investor abroad, ask a lawyer on each side.
- Documents in English with a local-language version: ask which prevails.

## Red flags at early stage

From the cookbook research and the sources above: a veto on everyday matters, full ratchet, a preference multiple above 1x or participation without a cap, personal guarantees by founders, vesting restarted from zero, exclusivity without an end, legal costs without a ceiling, hurry.

Ask for a week. A serious investor expects a lawyer to read it.

## Five questions for the investor before signing

The cookbook's list:

1. Which points in this document are legally binding?
2. How is the price split if we sell the company for half of today's valuation?
3. Which decisions need your consent, and who gives it?
4. What happens to my shares if I leave after a year, and what if I am removed?
5. Which founders from your portfolio can we talk to?
