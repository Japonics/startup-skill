# Product-market fit: evidence, the survey and the verdict

Load this for steps 7 to 9.

## Contents

1. What fit is, in the words of those who named it
2. What fit is not
3. The four signals
4. The survey: how to run it
5. The survey: its limits
6. Rahul Vohra's method for raising the score
7. The verdict
8. After the verdict
9. Fit in Europe
10. Three verdicts (made up)

## 1. What fit is, in the words of those who named it

- **Marc Andreessen, 2007**: being in a good market with a product that can satisfy it. He describes how each state feels. Without fit: customers do not get much value, word does not spread, usage grows slowly, reviews are lukewarm, sales take very long and many deals never close. With fit: customers buy as fast as the product can be supplied, usage grows as fast as servers can be added, money piles up in the account, and the company hires sales and support as fast as it can. He credits Andy Rachleff for the argument that the market matters more than the team or the product. An investor's essay, not research.
- **Michael Seibel, 2016**: a company has fit when users are using the product so much that the founders are forced to change what they work on, from getting users to keeping up with them. He writes that founders often claim fit too early, and that growing the team and spending before fit is a common way to fail. His advice until then: stay small, talk to users, and look for problems people need solved urgently.
- **The cookbook's working version**: customers come back, pay and bring others, without constant pushing.

Common to all three: fit is seen in what customers do. It is also felt as a change in the founder's work, from pushing to coping.

## 2. What fit is not

Seibel's and the cookbook's lists, combined:

- a funding round, a grant, an accelerator place or a prize;
- headcount;
- a waiting list or sign-ups;
- press coverage or a successful launch day;
- praise in interviews ("I would definitely use that");
- a good survey score on its own;
- one large customer;
- revenue from pilots that are not renewed;
- growth bought with advertising or discounts while customers leave;
- the founders' own conviction.

A single good month can come from one campaign. That is why the signals are read over at least three months.

## 3. The four signals

Each with what to collect and the trap.

| Signal | Collect | Trap |
|---|---|---|
| **They stay** | the cohort table; of customers who started three months ago, how many still pay or return. Does the line flatten? | annual contracts hide leaving; "still paying" without use |
| **They pay** | the share paying the full list price; how many needed a discount to stay; how many pay on time without chasing | permanent "founding customer" prices; free pilots counted as customers |
| **They bring others** | for every new customer, how they heard of the company; the count from referral, word of mouth or unprompted search | asking "would you recommend us" in place of counting who actually did |
| **Pull** | requests for more seats, more use, faster delivery; customers chasing the founder; complaints when it breaks; inbound without outreach; sales cycles shortening | mistaking the founder's own outreach volume for demand |

On the three-month figure, the cookbook's rough guide for a subscription: if more than half of those who started three months ago are still paying, that is a good sign, and what counts as good depends on the industry. The calculator applies that 50% mark, and gives no good verdict when fewer than ten customers started three months ago (`began`). It is a rule of thumb.

Two further checks:

- **Who are the retained customers?** If those who stay share a trade, size or situation, there may be fit in that segment and not in the whole customer base. That is a normal and useful finding.
- **Is the company default alive on them?** Fit with a segment too small or too costly to serve is fit without a business. See `runway-and-unit-economics`.

## 4. The survey: how to run it

The question comes from Sean Ellis, as reported by Rahul Vohra of Superhuman in First Round Review (2018): "How would you feel if you could no longer use this product?" with the answers very disappointed, somewhat disappointed, not disappointed. Ellis compared roughly a hundred startups and found that those under 40% "very disappointed" tended to struggle to grow and those over it tended to grow. This skill has not opened Ellis's original study, so the description rests on Vohra's account.

Who to ask: people who have really used the product in the last weeks. Vohra surveyed users who had used the core of the product at least twice in the previous two weeks. For a paid business product: active users at paying customers, after they have had time to get value. Never people who signed up and did not use it, and never people who left (they get a conversation instead).

The four questions Vohra used (`assets/pmf-survey.md`):

1. How would you feel if you could no longer use the product? (three answers)
2. What type of people do you think would most benefit from it?
3. What is the main benefit you receive from it?
4. How can we improve it for you?

Practical rules:

- Send it once per person. Vohra's team never surveys the same user twice.
- **Ask in the product first:** a short form after sign-in, shown to active users, or the question at the end of a call. It reaches the right people and needs no marketing message.
- **By e-mail, treat it as marketing.** A request for an opinion or a rating is advertising in Germany, even to a customer and even inside a service e-mail (§ 7 [UWG](https://www.gesetze-im-internet.de/uwg_2004/__7.html); BGH, VI ZR 225/17). In Poland, Art. 398 of the [electronic communications act](https://api.sejm.gov.pl/eli/acts/DU/2024/1221/text.html) has no exception for existing customers. So send it by e-mail only to people who agreed to such messages, or where the customer's country allows it: the table by country is in `consent-and-forms`. Open the article before sending. For people who are not customers: `first-customers`.
- Tell people what the answers are for. If answers are linked to a person, that is personal data: say so, keep them in the company's own tools, and do not paste free-text answers with names into prompts.
- Do not offer a reward that depends on the answer.
- Record the date, who was asked, how many answered, and the wording.

Then run the calculator: `python3 scripts/cookbook_tool.py run product-market-fit total=<answers> very=<very disappointed> began=<started three months ago> stayed=<still paying>`.

## 5. The survey: its limits

State these every time a survey result is quoted.

- **The sample decides the result.** The calculator gives a 95% range (Wilson method). 11 of 25 is 44%, and the true share lies somewhere between about 27% and 63%. That range contains the 40% mark, so nothing is settled. Vohra treats about forty answers as enough for a direction. The cookbook warns below twenty. For a narrow range, hundreds are needed.
- **The 40% mark is a rule of thumb** from one practitioner's comparison of startups, mostly American and mostly a decade and a half ago. It was never a scientific threshold.
- **Who answers is not random.** Fans answer surveys. People who drifted away do not. The score is of those who stayed and replied.
- **Saying is not doing.** A stated feeling about a hypothetical loss is weaker evidence than a renewed invoice. Where the survey and retention disagree, believe retention.
- **Founders ask leading versions.** Asking in person, asking friends, or rewording the question inflates the result.
- **The score moves with the audience.** Vohra notes that it tends to fall as a product reaches beyond its first enthusiasts. A falling score during growth is expected and still needs watching.
- **Business products have several people per customer.** A delighted user and an indifferent budget holder is not fit. Note who answered.
- **Small markets may never reach forty answers.** Then use the questions in conversations and report counts.

How to state a result: "11 of 25 active users answered 'very disappointed' (44%, range 27% to 63%), surveyed [from, to]." Never "we have 44%, above the PMF threshold".

## 6. Rahul Vohra's method for raising the score

Useful when the verdict is "not yet" and there are enough users to survey. In our words, from his First Round Review article:

1. **Segment.** Group the "very disappointed" answers by the kind of person (from question 2 and what you know of them). Narrow the target to the kinds of people who love the product. In his account, narrowing lifted the score from 22% to 33% without changing the product.
2. **Describe the customer who gets the most from it.** Use the words of the "very disappointed" group in question 2. He borrows Julie Supan's idea of a "high-expectation customer".
3. **Find why they love it.** Question 3, from the "very disappointed" group only.
4. **Find what holds others back.** Take the "somewhat disappointed" group and keep only those whose main benefit matches what the fans love. Their answers to question 4 are the work to do. Set aside the "somewhat disappointed" who value something else, and the "not disappointed" group altogether: building for them pulls the product away from the people it suits.
5. **Split the plan.** About half the effort on strengthening what fans love, half on removing what holds back the near-fans.
6. **Repeat and track.** Survey new users regularly and watch the score. His team reports moving from 22% to 58% over about three quarters.

Cautions: this is one company's account of its own success, told by its founder, for a consumer-style product with thousands of users. The steps are sound for a team with a few dozen answers. The percentages will not transfer. Politely ignoring a group of customers is a positioning decision: record it in `startup/decisions.md` and tell `positioning`.

## 7. The verdict

Three possible verdicts. Choose the one the evidence supports and write the evidence against it in the same document.

**Fit, in a named segment** needs all of:

- a retention line flat for at least three periods, in cohorts large enough to read as more than a few names;
- most retained customers paying the full price;
- a visible share of new customers arriving by referral or unprompted, counted;
- at least one sign of pull;
- the survey, if run, not contradicting the above.

**Not yet** when any of those is missing and there are enough customers and time to tell. Say which is missing. Describe the customers who stay, because they point to where fit may be.

**Cannot tell** when there are too few customers, or fewer than three periods of history, or the product changed so much that old cohorts say nothing about the present. Say what would make it readable: how many customers, how many months, which number to watch.

Rules for writing it:

- Counts and dates in every line.
- Known, assumed and unknown marked.
- The segment named. "Fit" for a company is nearly always fit for one kind of customer first.
- What would change the verdict, in both directions.
- A review date, a quarter away at most. Fit is not permanent: prices, competitors and the kind of customer arriving all change it.
- Signed by the founders, so that the document is a decision and not a mood.

Say "not yet" plainly. Seibel's observation that founders claim fit too early is the reason this skill leans towards the cautious verdict when the evidence is mixed.

## 8. After the verdict

**Not yet.** The cookbook's four steps:

1. Stop spending on acquisition. More customers will not fix a product people leave.
2. Find the happy minority. Who answered "very disappointed", who stayed, what do they share?
3. Talk to those who left. Call three and ask what they use now.
4. Change one thing and measure for a month.

Seibel's advice for the period before fit: keep the team and the costs small, because every change of direction is cheaper that way. Andreessen's is blunter: before fit, do whatever is needed to reach it, including changing people, product or market. An opinion, and a useful licence to change more than a feature.

After several honest attempts with nothing flattening, the question becomes whether to change the customer, the problem or the company: `idea-validation` for the pivot-or-stop decision.

**Fit.** Increase effort on one channel step by step and watch whether new cohorts retain as well as old ones (`marketing-channel`). Hire after growth. Raise the price for new customers (`pricing`). Keep the weekly review.

**Cannot tell.** More customers by hand (`first-customers`). Keep the weekly row and the cohort table. Review on the date set.

## 9. Fit in Europe

- **Fit is local.** A product can retain in the Netherlands and fail in Germany because of language, payment habits, regulation or the alternative people already use. Build the cohort table and the verdict per country, and expect to earn fit again in each large market.
- **The American picture of fit** (demand so strong that servers fall over) describes large single-language markets and consumer products. In a European niche of a few hundred companies, fit looks quieter: renewals without negotiation, introductions between customers, a trade body asking for a talk. Judge by the four signals, not by drama.
- **Slower buying.** Longer payment terms, annual budgets and procurement stretch the time before retention can be read. Three months of history may be one renewal cycle or none. Say so in the verdict.
- **Grants and public pilots.** A funded pilot with a municipality or a corporate innovation unit is not evidence that anyone will pay from an operating budget. Count it only when it converts to an ordinary contract.
- **A European example.** Legora, a Swedish legal software company, described at Y Combinator's Startup School how it paused new sales for about six months to serve its first law firms well, and how its early European pitch rested on private use and European data hosting. A founder's account of one company. It illustrates serving a narrow first segment deeply before widening.

## 10. Three verdicts (made up, dates invented)

**Fit in a segment.** "As of 2026-12-20: fit among physiotherapy clinics without a receptionist in Flanders. Of 23 such clinics that started between March and August, 19 paid every month since (known, invoices). All 19 pay the list price. 7 of the last 12 new clinics named another clinic as the source (known, asked at sign-up). Three clinics asked for a second location. Against: of 16 clinics with a receptionist, 5 remain. Survey not run. Review 2027-03-20."

**Not yet.** "As of 2026-12-20: not yet. 61 customers started since May; the May to August cohorts are still falling in month four (9 of 38 remain). 11 of 25 surveyed answered 'very disappointed' (range 27% to 63%), which settles nothing. No referrals recorded. For: 7 of the 9 who remain are bookkeepers with restaurant clients. Next: stop the advertising test, call three restaurants that left, sell to five more bookkeepers. Review 2027-01-31."

**Cannot tell.** "As of 2026-12-20: cannot tell. Six paying customers, the oldest from October. All six paid twice. This is too few and too recent to read. It becomes readable at about 20 customers with three months each. Until then: weekly conversations and the same table. Review 2027-03-01."
