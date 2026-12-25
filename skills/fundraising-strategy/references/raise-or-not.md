# Raise or not: the decision before the round

Load this in workflow steps 1 and 2. It holds the tests that decide whether outside money is the answer, and which kind.

Sources are named in each section and listed in `sources.md` and `../sources.extra.json`.

## 1. The sentence test

Ask the founder to finish one sentence: "With this money we will ..., and by the end of it we will have ...".

| What the founder says | What it means | What you do |
|---|---|---|
| A purchase and a result with a number and a date ("six months of a salesperson, 20 more contracts") | There is a plan to price | Go on to section 2 |
| An amount with no purchase ("we need half a million") | The amount came first | Stop. Build the three plans in `running-the-process.md` section 2 before anything else |
| A purchase with no result ("build version 2") | Money buys work, not proof | Ask what will be true afterwards that an outsider can check |
| "To survive" | A runway problem | Run `scripts/default_alive.py` and go to section 3 |

## 2. Three shortages that look the same

The cookbook separates three situations. Run the decision tool (`do-you-need-funding`) with the founder's own answers and compare it with this table.

| Shortage | Evidence that it is this one | What outside money does | First move |
|---|---|---|---|
| Sales | A product exists, nobody has paid; or a few paid and nobody new in three months | Buys time, not a reason to pay | Sell by hand to three people; ask for a deposit. Hand over to `first-customers` |
| Capacity | Paying customers, a queue, founders out of hours | Buys something you can name: a person, stock, a certificate | Price the purchase; compare sources in section 4 |
| Living costs | The company moves, the founder's household does not | Rarely the right tool: an investor pays for growth, not rent | Household runway with `runway-and-unit-economics`; part-time work or services |
| Research before anything can be sold | Hardware, lab work, a certificate, a clinical step | Often grant-shaped money | `grants-and-programmes`; check advance payment and own contribution |

A deposit counts as payment. A letter of intent, a "we would buy this" and a waitlist do not.

## 3. Default alive or default dead

Paul Graham's question: if costs stay flat and revenue keeps growing as it has, does the company reach profit before the cash runs out? If yes he calls it default alive, if no default dead. He adds that about half the founders he asks do not know which they are, and that the dangerous case is a company that is default dead, growing slowly and short of time to fix it. (Paul Graham, "Default Alive or Default Dead?".)

Work it out with the founder's real numbers:

```bash
python3 scripts/default_alive.py --cash 60000 --costs 16000 --revenue 6000 --growth 1500 --table
```

Use revenue that has reached the bank, costs that include what the founders need to live on, and growth measured over the last three to six months, not the best month.

| Result | What it means for fundraising | What you write in the decision |
|---|---|---|
| Default alive with more than about six months of costs to spare | The founder can raise from strength or not at all | "Raising is optional. Reasons for and against." |
| Default alive with a thin margin | One slow month changes the answer | A plan B with a date, then decide |
| Default dead, more than nine months of cash | Time to change the trajectory first | What changes growth or costs, then raise on the new numbers |
| Default dead, under six months of cash | Fundraising from need. Slow in Europe (see `money-in-europe.md` section 6) | Say plainly that a round may not close in time. Cut costs now, raise in parallel, and read `exit-or-shutdown` if insolvency is near |

Graham also separates raising to grow faster from raising because you must: the second is much harder, because need shows. He advises a written plan B with the exact trigger for switching to it. Both are his view, drawn from US venture-backed companies; the arithmetic holds anywhere.

## 4. What each source asks in return

| Source | You give | It fits when | It does not fit when | Hidden cost |
|---|---|---|---|---|
| Customer money: deposit, annual plan paid upfront, paid pilot | The product or service | From the first day | The work is unrelated to the product | Side jobs that eat a year |
| Own savings | The household reserve | First tests | There is no limit set in advance | Set an amount and a date before starting; stop and decide again at either |
| Family and friends | Often a loan or shares, and the relationship | Small sums, people who can lose it | Anyone who needs it back | Say in writing that all of it may be lost |
| Bank loan, also with a public guarantee | Instalments, interest, often a personal guarantee | Steady income already | Pre-revenue | A personal guarantee removes limited liability for that debt |
| Grant | Time, a fixed project, reporting | Research, implementation, export | The plan will change | Often you spend first and are refunded later |
| Business angel | Shares | First proof, small team, sector knowledge wanted | The company will stay small | The wrong person among the owners for ten years |
| Venture capital fund | Shares and some control | The market allows growth many times over and you want that | A good living for a few people is the aim | The fund must sell its shares one day, so you must too |
| Crowdfunding | Shares, interest or early product | A community already exists | Nobody knows you yet | A public campaign that falls short is public |
| Accelerator | Shares, three months | You want the network and the deadline | The terms cost more than the help | See `accelerator-selection` |
| Cloud credits | Nothing, but a habit | You already chose the cloud | Counting them as cash | See `help-and-credits.md` |

Compare three of them on the same project with the cookbook calculator (`money-map`): cash needed up front with a grant, the monthly loan payment and total interest, and what an investor's share is worth at a sale price you assume.

### The fund test

A venture fund pays for its failures with a few very large successes, so it looks for a company that could grow many times over and be sold. Paul Graham puts it as a power law: investors ask whether there is a real chance of a very large outcome, and price matters far less than that. ("How to Convince Investors".) Ask the founder three things:

1. If everything goes well, how large is the company in seven years, counted from customers times price (see the `pitch-deck` skill for the bottom-up count)?
2. Do you want to sell the company or list it one day?
3. Are you willing to have an owner whose consent you need for major decisions?

Three clear yes answers: a fund is a candidate. Any no: look at customers, loans, grants and angels who are content with dividends or a modest sale. A company that gives two people a good living is a success and a poor fit for a fund. Say so without softening it.

## 5. When the answer is "do not raise now"

Say this first and plainly when any of these holds:

- Nobody has paid and nothing stops the founder from selling by hand.
- The founder cannot say what the money buys.
- The company is default alive and the founder does not want an owner with a veto.
- A grant agreement or a loan covenant restricts a change of owners (check the agreement before any talks).
- A co-founder dispute, missing intellectual property assignments or no vesting: an investor's lawyer will find it. Fix it first with `founders-agreement` and `ip-and-open-source`.
- The founder is three weeks from being unable to pay debts. That is an insolvency question first: `exit-or-shutdown`.

Then give the alternative: the next proof to collect, the cheaper source, and the date to look at the question again. Record it in `startup/decisions.md`.

## 6. What the canon says about timing

- Raise when the story is convincing, not when a deadline arrives. Graham: founders should first work out for themselves why the company is a good bet; if they cannot, the fix is in the company, not the pitch.
- Geoff Ralston's seed guide for Y Combinator (2016) lists what makes the story convincing: a defined customer, a product that meets the need, visible adoption. He treats 10% weekly growth held for several weeks as impressive. That benchmark comes from US consumer software; a company selling to hospitals in two countries will not show it and does not need to.
- One person raises while the others keep the company growing, because growth between meetings is the strongest argument and flat numbers cool investors. (Graham, "How to Raise Money".)

What changes in Europe is in `money-in-europe.md`.
