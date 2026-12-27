# The cap table: rules and arithmetic

Load this in workflow steps 1 to 3. Every example is made up.

## 1. One table, one truth

A cap table (capitalisation table) says who owns how much of the company. A spreadsheet is enough in the first years if there is only one, it has a date, and it agrees with the signed documents and the official record.

| Column | What to enter | Why |
|---|---|---|
| Holder | Person or fund | |
| What they hold | Shares, options, a SAFE, a convertible loan, a promise | Promises convert too, usually at the worst moment |
| Number and percentage | Today, and fully diluted | The investor reads the second |
| Price and date | What was paid and when | Tax basis, and the story of the company's value |
| Vesting | Total months, months earned, what is lost on leaving | A departed founder with a full stake is the most common finding in diligence |
| Document | Link to the signed agreement | No document, no row: clear it up or write it down as a dispute |
| Matches the register | Yes or no | The spreadsheet is not the register |

Template: `assets/cap-table-register.csv`.

**Fully diluted** means counted as if every option, pool share and convertible had already become shares. Ask which definition the other side uses: some count the unallocated pool, some only granted options, and convertibles may be counted at the cap.

**The official record** differs by country: a share register kept by the company, a shareholder list filed with the court or commercial register, a register kept by a notary or a regulated registrar. The spreadsheet must match it. If it does not, the register wins until it is corrected. Which record applies to the founder's legal form is in `company-formation`.

## 2. Pre-money and post-money

- **Pre-money** valuation: what the company is taken to be worth before the investor's money.
- **Post-money**: pre-money plus the new money.
- Investor's share = new money / post-money.

| €1,000,000 invested at | Post-money | Investor's share |
|---|---|---|
| €4,000,000 pre-money | €5,000,000 | 20% (1 / 5) |
| €4,000,000 post-money | €4,000,000 | 25% (1 / 4) |

When someone says "valuation", ask which. One word is five percentage points here.

In shares: price per share = pre-money / shares counted before the round. New shares = money / price. Which shares are "counted before the round" is the whole negotiation: see the pool below and convertibles in `convertibles.md`.

## 3. The option pool and who pays for it

Investors usually want a pool of options for future hires, and usually want it created before they come in. Then it sits inside the pre-money valuation and only the existing holders are diluted by it. Nivi named this the option pool shuffle (Venture Hacks, 2007): the headline pre-money includes shares that do not belong to anyone yet, so the price per share the founders have in mind is higher than the price actually paid.

Formulas, with the pool as a share q of the company after the round and the investor's share i:

- Existing holders after the round = 1 - i - q.
- Effective pre-money (what the existing shares are valued at) = pre-money - q x post-money.

Cookbook example: you own 50%, €1 million at €4 million pre-money, 10% pool after the round, created before. Investor 20%, pool 10%, existing holders 70%, you 35%. In shares: 1,000,000 before, 1,428,571 after; the investor holds 285,714 and pays €3.50 each; the existing shares are valued at €3.5 million, not 4. Check with either tool:

```bash
python3 scripts/cookbook_tool.py run cap-table mine=50 pre=4000000 inv=1000000 pool=10 nextsold=0 nextpool=0
python3 scripts/cap_table.py startup/funding/cap-table.json
```

What to negotiate, in this order:

1. **Size from a hiring plan.** List the people to be hired before the next round and the grant each needs. Nivi's point: a pool sized from the plan is usually smaller than the round number an investor proposes, and the argument uses the investor's own logic. Do this before valuation is discussed.
2. **Where it sits.** A pool created after the round dilutes the new investor too. Most investors resist; knowing the difference in euros is what matters. Set `"pool_in_pre": false` in the script input to see it.
3. **Unused pool.** Ask what happens to unallocated options at a sale. If they simply lapse, everyone benefits in proportion; write that down.

How options are granted and taxed in each country is outside this skill: see `employee-options`.

## 4. Dilution across rounds

Each round multiplies your share by (1 - share sold - new pool). Two rounds at 20% plus pools of 10% and 5% take 50% to about 26%:

50% x (1 - 0.20 - 0.10) = 35%; 35% x (1 - 0.20 - 0.05) = 26.25%.

The cookbook calculator does exactly this for one founder; `scripts/cap_table.py` does it for the whole table with convertibles.

Rules of thumb, all from US practice and none of them a norm:

- Paul Graham ("How to Raise Money"): sell under about 15% in the first small phase and no more than about 25% in the next; more than about 40% sold in total before the first large round makes that round hard, because the new investor worries the founders hold too little to stay motivated.
- Geoff Ralston (Y Combinator seed guide, 2016): about 10% is excellent, most seed rounds dilute up to 20%, avoid more than 25%.
- Jason Kwon (Y Combinator, 2019): a lead investor in a first large round generally wants about 20%.

Europe: there is no confirmed benchmark in this skill. Early European rounds are often smaller in money for a similar share, and some public or accelerator programmes take a fixed percentage. Do not tell a founder that a percentage is "standard in Europe". Show what remains after two more rounds and let that decide.

### Is the trade worth it

Graham's equity equation: giving up a share n is worth it if what you get makes the company worth more than 1 / (1 - n) times what it was. For example, selling 20% must make the company more than 1.25 times as valuable; selling 5%, about 1.05 times. It is a way to think, not a valuation method. It applies equally to an adviser's 1% and to an accelerator's share.

A smaller percentage of a larger company can be worth more. Whether working for years on what is left still makes sense for the founder is a real question; ask it.

## 5. What an investor's lawyer checks in the table

| Finding | Why it matters | Fix |
|---|---|---|
| A spoken "you will get 5%" | It returns at the first investment as a claim | Put it in the table with a document or settle it now |
| A founder who left with all their shares | Dead equity; the next investor prices it in | `founders-agreement`, `cofounder-conflict` |
| Several SAFEs or loans with different caps | Their shares add up and nobody added them | Enter every one in the script input |
| Table and register disagree | Ownership is unclear | Correct the register before the round |
| No vesting on founder shares | Investor will impose it from zero | Agree it first, with time served counted |
| Shares held by a former contractor who wrote code | Often paired with missing IP assignment | `ip-and-open-source` |
| A grant, loan or accelerator agreement with rights over shares | Consent may be needed | Read the agreement; ask early |

## 6. Limits of the model

- National law may require whole shares with a minimum nominal value, issue at nominal value plus a premium, and statutory pre-emption rights for existing shareholders. The script allows fractions and ignores nominal value.
- "Shares" here means whatever unit the legal form uses (udziały, Geschäftsanteile, actions, aandelen, osa, shares).
- A share in a company with different classes is not one thing. The percentages say who owns how much, not who gets how much at a sale: that is the liquidation preference, in `term-sheet-clauses.md`.
- Tax follows the documents, not the spreadsheet. A tax adviser must see the instrument.
