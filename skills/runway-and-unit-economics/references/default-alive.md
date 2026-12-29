# Default alive or default dead

Method from Paul Graham's essay of October 2015 and Kirsty Nathoo's Startup School talk (2019), in our own words. Both write from Y Combinator, about companies that mostly raised money in the United States: what changes in Europe is set out below.

## The test

Hold costs as they are. Let revenue keep growing at the rate of the last several months. Does the company reach profit on the money it has? If yes, it is default alive. If no, default dead.

It is a projection of today's trajectory, not a plan. Its use is to separate what is happening from what the founder hopes will happen.

## What Graham says follows from it

- **Ask early.** The question means little in the first months and becomes urgent later. He suggests most founders ask too late, and that asking too early costs nothing. He places the point at which it starts to matter at around eight or nine months in.
- **Say the answer out loud.** A company that is default dead and counting on investors should say exactly that to itself.
- **Fundraising is plan A at most.** Investors' interest follows growth and is unreliable. Write plan B and the point at which it starts.
- **The fatal pinch.** Default dead, slow growth and too little time left to fix either. Founders arrive there by not looking.
- **Do not hire to fix growth.** He names hiring too fast as the biggest killer of startups that raise money. Slow growth usually means the product is not yet good enough, and more people do not fix that.
- **Growth and spending are loosely linked.** Fast growth mostly means the product meets a real need.

Nathoo's talk adds the practical side: profitability is freedom, because a company that does not need to raise negotiates from strength; and it helps to know the one expense that could be cut to reach profit if it had to be.

## How to run it

`python3 scripts/default_alive.py --cash .. --owed .. --costs .. --history m1,m2,m3,m4`

1. **Cash** as in `runway-method.md`: bank balance minus what is owed.
2. **Costs** including founders' pay with its tax and contributions, unlike `costs` in the runway calculator, which leaves the take-home pay in its own field. Keep them flat unless a cost increase is already signed (use `--cost-growth` or rerun with the new figure). With cost growth the script runs the whole horizon: a company in profit today is not alive if its costs overtake its revenue later.
3. **Growth** from revenue actually received in recent months. The script computes the compounded monthly rate. Anu Hariharan of Y Combinator lists averaging monthly growth rates among the common ways founders flatter their numbers (Startup School, recap of 18 September 2019): compounded growth is the honest figure.
4. **Margin.** If costs given are only fixed costs, pass `--margin` as the share of revenue left after serving customers.
5. **Short history.** With fewer than four months the rate is an assumption. Run it again at half the rate and show both. One large customer joining is not a growth rate.

Reading the output:

| Verdict | Say |
|---|---|
| Alive, with a comfortable low point | the month profit arrives, and that the answer holds only while growth holds: recheck monthly |
| Alive, with less than two months of costs at the low point | treat as dead; one late payment breaks it |
| Dead | the month the money ends, then the two levers the script prints (growth needed, cost cut needed), then plan B |
| Not alive within the horizon | the company survives but never reaches profit at this rate, or is in profit and loses it again because costs grow faster than revenue: a slower version of dead |

For scale, Graham's "Startup = Growth" (September 2012) calls 5% to 7% a week a good rate during a Y Combinator batch and 1% a week a sign that the founders have not yet worked out what they are doing. Those are weekly figures for companies in an accelerator, measured on revenue or active users. Do not hold a bootstrapped European company selling to businesses with a three-month sales cycle to them. Use them only to show how much compounding matters: 2% a week is 2.8 times in a year, 5% a week is 12.6 times.

## Before first revenue

There is no growth rate, so the test cannot be run and the company is default dead by definition. That is normal. The useful questions are then: what does one experiment that could produce a first customer cost, how many of them does the runway buy, and what is the date after which the answer is plan B. Max Hodak's advice, reported in the cookbook, is to price the experiment that gives an answer and raise enough for it with a margin; it comes from a laboratory company and is one founder's view.

## What changes in Europe

- **Cash that is not the company's.** VAT and employer contributions sit in the account for weeks. Subtract them before the test.
- **Fixed personal contributions.** In several countries a founder owes social contributions in a month with no revenue. They are a cost that cannot be cut to zero.
- **Costs that cannot be cut next month.** Notice periods and annual contracts mean a cost cut decided today lands later. When the script prints "costs of at most X", ask how many months it takes to get there.
- **Grants.** Public money often arrives after the spending. It does not make a company alive until it is paid.
- **Raising.** Graham and Nathoo describe a market with many investors. A founder in a smaller market should assume fewer conversations and should ask local founders how long their last round took before using a three-month figure.
- **Directors' duties.** Running to an empty account is not a neutral outcome for a director in Europe: see `runway-method.md`.
- **Profit is a respectable goal.** A company that covers its founders' living costs has, in Graham's phrase, reached ramen profitability. He warns of one danger: drifting into consulting, which pays and does not scale. For a European founder without easy access to capital, some consulting income is often the bridge; the sheet should show it as a separate line so that product revenue is not confused with it.
