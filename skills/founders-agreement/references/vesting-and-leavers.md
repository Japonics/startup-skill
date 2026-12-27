# Vesting and leaver terms: what to decide

Load at step 5. This file covers the decisions. How they are made to work in law is in `country-implementation.md`. A lawyer in the company's country turns the decisions into clauses that hold there; a tax adviser checks the buyback price.

## Contents

1. What vesting is and why founders need it
2. The US model and why it does not transplant
3. The eight terms to decide
4. Good, neutral and bad leaver
5. Price
6. Who buys, with what money, by when
7. Three legal routes to get shares back
8. Using the calculator and the schedule script
9. Mistakes
10. A worked example (made up)

## 1. What vesting is and why founders need it

Vesting means a founder earns their stake by time worked. Someone who leaves early keeps the earned part and gives back the rest. Without it a co-founder who leaves after four months keeps the whole stake, the others work for years partly for that person, and an investor asks why a large share of the company belongs to someone who is not in it.

Paul Graham wrote in 2006 that about one in five of the startups Y Combinator had funded by then had a founder leave, and that YC therefore advised founders to vest. Treat departures as likely enough to plan for, whatever the founders feel today.

## 2. The US model and why it does not transplant

The model founders read about (Seibel; Stripe's guide): four years, one-year cliff, a quarter earned at twelve months, then one forty-eighth each month. In a US corporation the company can take unearned stock back at the price paid, which is close to nothing, and the paperwork is a standard form.

In most European limited companies:

- The founder holds the shares from formation. Nothing "returns" by itself. Someone must buy the unearned part back, or the company must cancel it.
- A transfer of shares needs a form set by statute, in several countries a notary. In some the promise to transfer needs the same form.
- The company often cannot simply buy its own shares, or only within capital rules.
- Statute or courts may set a floor under the price, and courts review clauses that let shareholders push a co-shareholder out.
- A buyback below market value can create tax for the buyer or the seller.

So the word "vesting" in an agreement does nothing by itself. The founders decide the terms below; the lawyer chooses the mechanism.

## 3. The eight terms to decide

| Term | Question | Usual starting point | Notes |
|---|---|---|---|
| Period | over how long is the stake earned | 48 months (the tool also offers 36 and 60) | investors expect something close to market terms |
| Cliff | before which month does a leaver keep nothing | 12 months (the tool also offers 6 or none) | the cliff is the trial period for the partnership. Fix problems before it, not after |
| Start date | when does the clock start | the date of the agreement or of formation | write the date, not "from the beginning" |
| Credit | does earlier work count | months already worked, in whole or part | Stripe's guide notes founders who built before incorporating often negotiate credit. A full credit past the cliff means part of the stake is earned on day one |
| Steps | monthly or quarterly | monthly after the cliff | every step may be a matter for the register in some set-ups; the mechanism usually avoids actual transfers until someone leaves |
| Part time | what if someone is not full time | vesting at a proportion, or paused until the full-time date | ties to point 3 of `decisions.md` |
| Sale of the company | are unearned shares earned at once | "double trigger": earned in full only if the company is sold and the founder is then dismissed without cause or the role is removed within about 12 months | "single trigger" (everything earned on the sale itself) is less common because buyers want founders to stay. Definitions from Stripe's guide |
| New investors | does the clock restart | decide now what is acceptable | investors often ask founders to re-vest part of their stake at a round |

Arithmetic the cookbook tool uses: earned share = 0 before the cliff, otherwise months worked ÷ period, capped at 100%. On the cliff date the earned part appears at once.

## 4. Good, neutral and bad leaver

The category decides the price and sometimes whether the earned part is kept.

| Event | Starting point for discussion |
|---|---|
| Death, serious illness, caring for a close relative | good |
| A joint decision to part | good |
| Removal without fault | good |
| Resigning by choice after the cliff | neutral: keeps what was earned |
| Resigning by choice before the cliff | the cliff applies: nothing earned. Decide whether illness and joint decisions are exceptions |
| Theft or fraud against the company | bad |
| Working for a competitor in breach of the agreement | bad |
| Serious breach of the agreement not cured within a set time after written notice | bad |
| Criminal conviction that harms the company | discuss |
| Not reaching the agreed full-time date | discuss: pause, slower vesting, or neutral leaver |

Rules for the list:

- **Closed.** Every event named. "Acting to the company's detriment" with no examples is an argument about words.
- **Not everything is bad.** Treating every exit as bad damages trust and is harder to defend in court.
- **Who decides** that a bad-leaver event happened, and how the leaver can contest it (for example an independent person, or the court).
- **Before and after the cliff** may be treated differently.

## 5. Price

| Shares | Good leaver | Neutral | Bad leaver |
|---|---|---|---|
| Unearned | given back at what was paid (nominal value) | same | same |
| Earned | kept, or bought at fair value if the others want them | kept, or bought at fair value | a discount to fair value, or what was paid: only as far as the law allows |

Points to settle:

- **Fair value: how.** A formula (for example the price of the last funding round, or a multiple of revenue), or an independent valuer chosen by a named method, and who pays for it.
- **The bad-leaver discount.** "Everything back for one euro" is the clause most likely to fail. In some countries statute sets a minimum price for compulsory redemption, and courts can reduce a penalty that is grossly excessive or strike a clause as contrary to good morals. See `country-implementation.md` and ask the lawyer what price will stand.
- **Tax.** A purchase below market value can be taxed. Ask the tax adviser before fixing the formula.

## 6. Who buys, with what money, by when

- **Who.** The remaining founders in proportion, a person they name, or the company where the law allows it. Name the order.
- **Money.** Founders rarely have cash for a fair-value purchase. Allow instalments (for example over 12 to 36 months), and decide what secures them.
- **Deadline to use the right.** For example 90 days from the leaving date. A right with no deadline can lapse or become unenforceable, and a right that expires too soon gets missed. In Poland a preliminary agreement with no deadline for the final contract lapses if no deadline is set within a year (civil code, Art. 389): with four-year vesting that is a trap, so the deadline must outlast the whole period. For a promise that depends on a condition the Supreme Court counted the year from the day the condition is met (I CSK 161/15, see `exit-clause-by-country.md`). Write an end date anyway.
- **Votes of a leaver who keeps shares.** A voting commitment or proxy on a sale of the company, and tag and drag rights, so that a stake held outside does not block decisions.
- **The question to put to the lawyer in these words:** what happens when the leaver stops answering the phone?

## 7. Three legal routes to get shares back

The cookbook describes three. Each has weak points. The lawyer chooses; the founders should understand the choice.

| Route | How it works | Weak point |
|---|---|---|
| Irrevocable offer or call option | each founder makes, in advance and in the required form, an offer to sell the unearned shares; the others accept it when a defined event happens | needs the form the transfer itself needs, a clear deadline and a price; acceptance may also need a form |
| Preliminary agreement or promise to sell | a promise to conclude the sale later; in the right form, a court can often enforce it | without the form, usually only damages; deadlines may lapse |
| Redemption or cancellation by the company | the company cancels the shares | usually only if the articles provided for it before the founder acquired the shares; statutory minimum price; capital rules |

Variants a lawyer may raise, which we name only so the founders recognise them: a power of attorney to sign the transfer for the leaver, shares held through a vehicle, a separate class of shares that converts, or a legal form in which transfers are simpler. None of these is recommended here. The draft agreement contains the first as an option (`attorney`). What each route needs in each country is in `exit-clause-by-country.md`.

## 8. Using the calculator and the schedule script

Cookbook tool `vesting`, one person at a time:

```bash
python3 scripts/cookbook_tool.py run vesting stake=40 worked=14 period=48 cliff=12 exit=2000000
```

It shows the earned part, what the person keeps as a share of the company, what goes to buyback, and the value of the kept part at an assumed sale price against the value without vesting. Run it at three dates for each founder: before the cliff, at 18 months, at 36 months. The sale price is an assumption to show scale: say so.

For all founders at once, with credit for earlier months and a leaver scenario:

```bash
python3 scripts/vesting_schedule.py --founder Ana:55 --founder Ben:45:6 --period 48 --cliff 12 --start 2027-02-01 --leave Ben:2028-04-01
```

It prints a table of earned stakes at each checkpoint and, for the leaver, what is kept, what is bought back and what the stakes look like if the remaining founders buy in proportion. It uses the same formula as the cookbook tool. It knows nothing about tax, price or law.

## 9. Mistakes

- A US template with no way to buy back.
- "A bad leaver gives everything back for one euro", presented as safe.
- Every exit treated as bad.
- No start date, or an argument about whether the year before the agreement counts.
- Nothing on a sale of the company mid-vesting.
- A deadline that lapses before the vesting period ends, or no deadline.
- A buyback right that needs the leaver to turn up at a notary.
- Vesting for one founder only. If investors or one side insist, say plainly that it is one-sided and what it signals.
- Forgetting the leaver's other roles: board seat, signing rights, guarantees. See `cofounder-conflict`.

## 10. A worked example (made up)

Katrin in Tallinn holds 40%, vesting over 48 months with a 12-month cliff, no credit. She leaves after 14 months for a job, by her own choice: neutral leaver. Earned: 14 ÷ 48 of her stake, so she keeps about 11.7% of the company and 28.3% goes to buyback at what she paid. At an assumed sale price of €2 million her kept part would be worth about €233,000, against €800,000 without vesting. The agreement gives the others 90 days to use the right and lets them pay in instalments. Katrin's 11.7% carries a commitment to vote with the majority on a sale above a set price.

The numbers are the cookbook tool's output for these inputs. The mechanism in an Estonian OÜ is in `country-implementation.md`.
