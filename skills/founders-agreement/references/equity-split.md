# Splitting equity: method, evidence and rules

Load at step 4. The lawyer who drafts the agreement confirms the control thresholds in section 5 or wherever this file names a provision.

## Contents

1. What equity is for
2. Y Combinator's case for an equal split
3. The evidence that practice is divided
4. Reasons that hold up and reasons that do not
5. How to use the calculator
6. Three or more founders
7. Equity is not control
8. Dilution
9. The conversation, step by step
10. Worked examples (made up)

## 1. What equity is for

Equity mostly pays for work that has not been done yet. The test for any split: in four years, with the idea changed twice, will each person still call it fair? Michael Seibel describes it as what keeps people in for the hard years (on the YC podcast in 2019 he called it golden handcuffs), as distinct from salary, which covers living costs.

## 2. Y Combinator's case for an equal split

Michael Seibel, "How to Split Equity Among Co-Founders" (YC blog, 2 December 2015). An opinion from a partner at a US accelerator, by his own description a controversial one. In our words:

- A valuable company takes seven to ten years. A head start of a few months is small against that.
- Most startups fail. A founder with more at stake works harder for longer, which raises the odds.
- Investors read the split as the chief executive's opinion of the co-founders. A tiny stake says "this person does not matter much", and the team is one of the main things investors judge.
- Companies win on execution. Unequal splits tend to reward whoever had the idea over those who built and sold.
- The fear behind most unequal splits (what if they leave) is answered by vesting, not by a smaller stake.

On the YC podcast (27 March 2019) Seibel and the coach Amy Buechler add the human side: a founder with the smaller stake often resents it quietly for years while the other believes it was settled, so an unequal split only works if both can say the reason aloud and still be comfortable with it later.

Paul Graham's older rule of thumb (2005): the split is about right when each person feels they got a slightly worse deal than they deserve. He also warns that a split, once made, tends to stay.

## 3. The evidence that practice is divided

Give this with the same weight.

- **Carta** (a share-register provider with mostly US customers): 56% of two-person founding teams split unequally, usually by a small margin. A historical figure from the cookbook article (December 2026), not current; we could not open Carta's page.
- **Hellmann and Wasserman**, "The Division of Founder Equity in New Ventures" (NBER working paper 16922): about a third of the teams studied split equally, and equal splits went with lower valuations in the first funding round. From the cookbook and its research file; the paper's page refused to load for this skill. It is a correlation. One reading: some teams split equally to avoid a hard conversation, and that avoidance, not the split, is the problem.
- Both sources describe mostly US, venture-funded companies.

**Our conclusion, from the cookbook:** an equal split is good when it comes out of a conversation. It is weak when it replaces one.

## 4. Reasons that hold up and reasons that do not

Seibel lists nine common arguments for an unequal split that he considers poor. In our words and with our comment:

| Argument | YC's view | Our comment for a European company |
|---|---|---|
| I had the idea | poor: execution decides | a few points at most, the rest for work |
| I started some months earlier | poor: small against the years ahead | settle with credit on the vesting clock |
| We already agreed it | poor: agreement today is not comfort in three years | ask each to state the reason aloud |
| I took no salary while the other did | poor as a reason for shares | record it as a debt or settle pay |
| I went full time earlier | poor | use vesting that starts or speeds up at full time |
| I am older or more experienced | poor unless the experience is what the company needs | ask what the experience will produce in year one |
| They joined after money was raised | poor | depends how long after: a late joiner with a salary is nearer an employee |
| They joined after the first version was live | poor | same |
| Someone has to break ties | poor: solve it with roles and decision rules | see point 9 in `decisions.md` |

Reasons that do hold up, in our judgement and the cookbook's:

- One person puts in substantial cash, or carries personal guarantees.
- One person will be part time for a long, defined period.
- There are already customers and revenue built by one person over years, not months.
- One person is plainly an early employee or adviser: the calculator shows more than about 70 to 30, and the cookbook tool then asks whether this is a co-founder at all.

Performance-based or "dynamic" splits that keep recalculating who contributed what: Seibel's Startup School talk on equity mistakes argues against them for early companies, because targets cannot be set well when everything changes (we could open only a third-party summary of that talk, so check the video before quoting it). Under European company law they add a second problem: every recalculation is a transfer of shares that needs the country's form, possibly a notary and possibly tax. If the founders want shares to follow time worked, do it through vesting.

## 5. How to use the calculator

Tool id `how-to-split-equity`. It computes, for each of two people: `max(0, hours a week × 4.33 × market rate − monthly pay) × months + cash × weight`, and turns the two totals into percentages.

How to run it well:

1. Each founder fills in the inputs alone, for both people.
2. Run it once per view. If the results differ by more than five points, the conversation is about the inputs (whose hours, which rate), not about the split.
3. Choose the period on purpose. Twelve months rewards whoever is full time now; 48 months flattens early differences. Show both.
4. The market rate is what it would cost to hire someone for that work in that country, not what the person earned in a different job.
5. The weight of cash (1, 2 or 4) is a decision. Early cash is risky and scarce, so many count it double. Say which weight was used.
6. Read the verdict the tool gives: 45 to 55 is "nearly equal, an equal split with vesting and a deadlock rule is simpler"; 30 to 70 is "a clear gap, check whether it will still be there in a year"; beyond that, "is this a co-founder or a first employee".

What it does not count: responsibility, contacts, who is harder to replace, earlier work, personal guarantees. Add those as words in the reason, not as hidden numbers.

Rounding: a two-point difference is not worth the resentment. Round to 50/50, 55/45, 60/40. The cookbook's research cites the entrepreneur Simon Squibb for the view that a symbolic edge such as 52/48 costs more in the relationship than it gives.

## 6. Three or more founders

The calculator takes two people. For more:

- Compute each person's contribution with the same formula by hand, or run the tool for A against B and A against C with the same inputs for A, and normalise the totals so that they add up to 100.
- Check that no pair can be outvoted on what matters to them, and who can block a change of the articles (next section).
- Odd numbers avoid a tie in simple votes. They also create two-against-one. Write the joint-decision list with that in mind.

## 7. Equity is not control

Percentages decide money on a sale and dividends. Agreements and the articles decide who decides. Two founders can hold 50% each and still write that one decides product and the other sales.

The law sets thresholds that no agreement removes. The most important is the majority for changing the articles:

| Country and form | Majority to change the articles | Who can block | Source |
|---|---|---|---|
| pl, sp. z o.o. | two thirds of votes; three quarters for a significant change of the business; consent of each shareholder whose rights are reduced or obligations increased | more than one third | commercial companies code, Art. 246 § 1 and § 3 |
| de, GmbH or UG | three quarters of votes cast, recorded by a notary; the articles may add requirements | more than 25% | GmbHG § 53(2) and (3) |
| fr, SAS | whatever the articles say; at least a majority of votes cast | depends on the articles | Service Public, SAS page |
| fr, SARL | two thirds of the shares of those present or represented | more than one third | Code de commerce; confirm the article with the lawyer |
| nl, BV | ordinary majority of the general meeting unless the articles ask for more; notarial deed | at 60/40 the larger shareholder alone, unless the articles raise the bar | Dutch Civil Code, Art. 2:231, with commentary |
| ee, OÜ | two thirds of the votes of shareholders taking part in the meeting; the articles may raise it | more than one third of those voting | Commercial Code § 175(1) |
| uk, Ltd | special resolution: at least 75% | more than 25% | Companies Act 2006, s. 283 |
| other | look up the majority for amending the articles in the companies act and whether it can be raised | ask the lawyer or the notary at formation | |

What this means for the split:

- 50/50: neither can change the articles alone anywhere. A deadlock rule is required.
- 60/40: the smaller founder can block changes in pl, de, ee, uk and a French SARL, but not by default in a Dutch BV, and in a French SAS it depends on the articles. A minority founder there should ask for a higher threshold in the articles.
- 70/30: 30% blocks in de and uk (over 25%) but not in pl or ee (needs over one third).
- 75/25 or more: check exactly; "more than 25%" and "at least 75%" meet at the boundary.

Other thresholds exist (appointing and removing directors, dissolving the company, squeezing out). Ask the lawyer for the list for the chosen form.

Can work pay for shares? Often not. In a Polish sp. z o.o. work cannot be a contribution to share capital, while in a simple joint-stock company (PSA) it can, though not through the S24 online template; in a French SAS a contribution of work or know-how is possible but does not count towards the capital (Service Public); in an Estonian OÜ a claim for pay cannot be set off against the price of a share at formation (the Polish and Estonian points are from the cookbook article). The usual route: everyone pays a small sum for their shares and vesting secures the work.

## 8. Dilution

Agree now:

- A pool for the team: size and trigger. New shares dilute everyone in proportion unless written otherwise.
- A third founder: from whose shares, or by a new issue.
- An investor: founders dilute together.

Simple arithmetic to show: new stake = old stake × (100 − new shares in per cent) ÷ 100. 50% with a 10% pool becomes 45%. For a table over several rounds use `cap-table-and-terms`.

## 9. The conversation, step by step

1. Goals and roles first (points 1 to 4 of `decisions.md`).
2. Each runs the calculator alone. Compare inputs before results.
3. Name the school each leans to and why.
4. Check the control thresholds for the country.
5. Agree, round, and write the reason in one sentence both can read aloud without flinching.
6. Add vesting. Without it a fair split becomes unfair the day someone leaves.
7. Set the review trigger: a date or an event, and what will be looked at.
8. Put every earlier promise of shares ("you will get 5%") into the term sheet or cancel it in writing. Promises in chat messages are disputes waiting to happen.

Who opens the conversation: Seibel's view is that the chief executive should. In a two-person team, whoever feels the split is unfair, and soon.

## 10. Worked examples (made up)

**Braga, two founders: the period decides.** Rita works 40 hours a week at a market rate of €45 and puts in €10,000. Tiago has a job and gives 25 hours at a market rate of €60; he plans to quit in six months. Calculator over 24 months at today's hours, cash counted double: 57 to 43 for Rita. Rerun over 48 months with Tiago's average at 38 hours a week: 45 to 55 the other way. The tool's verdict for the second run is "almost equal". They agree 50/50 with vesting, write the reason ("over four years our contributions are about equal; Rita's cash is counted double and offsets Tiago's rate"), and add a rule: if Tiago is not full time by the agreed date, his vesting pauses until he is.

**Tallinn, three founders.** Kadri (product) and Mart (engineering) are full time. Liis (sales) gives 15 hours a week for the first eight months, then 40. All three at the same market rate, no cash. By the formula over 36 months the average hours are 40, 40 and about 34, which gives 35, 35 and 30. They agree 35/35/30. Two thirds of the votes taking part changes the articles of an OÜ, so Kadri and Mart together can do it: Liis asks for the articles to require a higher majority for changes to share rights, a point for the lawyer.

**Munich, the hard one.** Felix built a product alone for two years, has 30 paying customers and €6,000 a month in revenue. Sara joins as head of sales with a salary below market. Fed with Felix's two unpaid years, the calculator gives a gap beyond 70 to 30 and asks whether Sara is a co-founder. They decide she is a very early key person: 12% vesting over four years with a one-year cliff, title of co-founder, and a written review after 18 months. The reason is on paper, so neither has to guess what the other thinks.
