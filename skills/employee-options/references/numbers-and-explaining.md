# Numbers and how to explain them

## The pool

The pool is the number of units, never only a percentage. Size it from the hiring plan until the next round, person by person, plus a small reserve. `cap-table-and-terms` shows who pays for a pool that is created before a round. The YC rule of thumb and European surveys give ranges for early hires; they are linked in `first-hire`. Treat them as a start for a talk, not as a tariff.

Count as fully diluted: all issued shares, all options and virtual units granted, the free pool, and every note or promise that can become shares. Virtual units belong in it although no register shows them.

## The option book

`assets/option-book.example.json` is the format. One line for each grant. The script checks it before it calculates anything.

| Field | Meaning |
|---|---|
| `fully_diluted` | All of the above, the pool included |
| `pool.units`, `pool.shareholders_approved_on` | From the resolution |
| `plan.leaver_months` | How long vested units live after leaving. `null` means until they end |
| `plan.serious_breach_ends_vested` | Mirrors the clause in the plan |
| `strike` | Exercise price of an option, base price of a virtual unit |
| `paused_months` | Whole months in which vesting stood still. Counted at the start, because the file does not know when they were |
| `exercised`, `exercised_on` | Units already turned into shares and the day. Without the day, a look back in time counts them too early |
| `exit.debts_and_costs` | What is paid before any holder |
| `exit.shares_without_preference` | Issued shares of founders and others without a preference |
| `exit.preferences` | For each investor class: amount first, number of shares, participating or not |

**Limits of the model.** Preferences rank equally. No caps on participation, no accruing dividends, no earn-out, no new round, no tax. For options the money paid as strike is counted for all holders. For virtual units the script follows the template: a unit counts as a share once a share is worth more than its base price, and the base price is deducted from the payment only. Units below their base price take nothing.

## The example in numbers (invented)

A company has 840,000 founder shares, 240,000 investor shares with a right to EUR 1,000,000 first, and a pool of 120,000. One developer holds 12,000 options, 1% of 1,200,000, at EUR 1.50. It is sold after everything has vested, with EUR 400,000 of debts and costs.

| Sale price | "1% of the price" | What the options bring, before tax |
|---|---|---|
| 1,400,000 | 14,000 | 0 |
| 3,000,000 | 30,000 | 4,738 |
| 20,000,000 | 200,000 | 195,934 |

At a modest price the percentage misleads by a factor of six. At a high price it is nearly right. This table is the honest core of the conversation.

## How to talk to the person

1. Salary first. Equity is on top.
2. Give the number, the total and the date. Then the percentage.
3. Show at least one realistic sale in which the grant is worth zero, not only bankruptcy.
4. Say who is paid before them and how much.
5. Say what happens when they leave, in the words of the plan.
6. Say when tax comes and who confirmed it.
7. Say what you do not know: whether, when and at what price the company is sold, and how many rounds come before.
8. Give them days, the papers and permission to ask a lawyer.

Sentences to avoid: "this could be worth a million", "it is like a second salary", "everybody gets rich if we win", "do not worry about the small print". A promise like that can be quoted in a dispute.

## Once a year

Send each person one page: units vested and unvested, total number of shares, preferences, latest value, end date. People forget what they hold, and then it does not motivate anyone.
