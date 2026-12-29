# Y Combinator: how it works, without the figures that move

This file holds what has stayed the same about Y Combinator (YC) and where to read what changes. It gives no amounts, percentages, dates, batch names or statistics. YC sets new dates for every batch and has changed its deal several times, so a figure copied here would be wrong within months and would still look checked.

## Contents

1. Read these before you say a number
2. The deal as a mechanism
3. What the deal does to the cap table
4. Where the company must be registered
5. How the process runs
6. The form and the video
7. Who gets in
8. Things that are easy to get wrong

## 1. Read these before you say a number

Open the page on the day you work with the founder. Give the figure with the link and the day you read it. If the page does not open, give the link and no figure. If a page contradicts this file, the page wins.

| What you need | Official page | What to write down |
|---|---|---|
| Batch open now, on-time deadline, decision date, when interviews are held | [ycombinator.com/apply](https://www.ycombinator.com/apply) | Date, hour and time zone of the deadline; the promised decision date; the months of the batch |
| Money and equity | [ycombinator.com/deal](https://www.ycombinator.com/deal) | Both sums, the fixed percentage, the instruments, the accepted countries, what the pro rata right covers |
| Eligibility, late applications, feedback, YC's own statistics | [ycombinator.com/faq](https://www.ycombinator.com/faq) | Only what the founder's question needs |
| What happens in the programme | [ycombinator.com/about](https://www.ycombinator.com/about) | Length, in person or not, how partners work with companies |
| Applying for a later batch | [ycombinator.com/early-decision](https://www.ycombinator.com/early-decision) | Which batch can be chosen |
| Founder video | [ycombinator.com/video](https://www.ycombinator.com/video) | Length and rules |
| The SAFE itself | [ycombinator.com/documents](https://www.ycombinator.com/documents) | Current version, the countries it is written for |

Put what you read at the top of `startup/funding/yc/decision.md`, one line per item with the link and the day.

## 2. The deal as a mechanism

YC offers every accepted company the same standard deal. It has two parts signed at the same time, plus a third document.

| Part | How it works | What the founder should understand |
|---|---|---|
| Fixed part | A smaller sum on a post-money SAFE for a stated percentage of the company | The percentage is known on the day of signing. It is counted after the other SAFEs and convertibles have turned into shares, and it includes an option pool that already exists |
| Second part | A larger sum on an uncapped SAFE with a most-favoured-nation clause (MFN) | It has no price yet. It takes the best terms, usually the lowest valuation cap, that the company gives another SAFE investor between the start of the batch and the priced round |
| YC Agreement | YC's own rules and a right to buy shares in later rounds so that it can keep its percentage (pro rata) | Room in the next round is partly spoken for. The deal page describes the right in general terms: ask for the document before signing |

Terms in plain words:

- **SAFE.** An agreement that becomes shares at the next priced round. Until then YC is not in the shareholder register, but the share is already promised.
- **Post-money.** The percentage or cap counts all SAFE money, so the founders can see at once how much they have sold.
- **Priced round.** The first round in which investors buy shares at an agreed price. All SAFEs convert in it.

What has been true of the deal for years, to confirm on the page: no fee for taking part, no milestones, and money that starts moving on acceptance and does not wait for the batch. YC itself advises founders to subtract other programmes' fees when they compare offers.

## 3. What the deal does to the cap table

```text
second part %   = second-part money / lowest cap agreed before the priced round x 100
total for YC %  = fixed % + second part %
founders before the round % = 100 - total for YC % - all other SAFEs and holders
```

Then the priced round and any new or larger option pool dilute everyone together, YC included. If YC uses its pro rata right it buys part of the new round.

Two consequences to say aloud:

- **The headline percentage is the minimum.** The real total depends on the founders' next cap. A low cap makes the second part expensive, and European first-round valuations are often lower than the figures in US examples.
- **One cheap SAFE sets the price for the large one.** A small cheque from a friend at a low cap, signed after the MFN start date, passes that cap to YC's second part too.

Example with invented terms, to show the arithmetic only: a programme pays 100 for a fixed 6% and 300 on an uncapped MFN SAFE. If the lowest later cap is 6,000, the second part is 300 / 6,000 = 5% and the total is 11%. If the cap is 12,000, the total is 8.5%.

Run it with the terms you read on the deal page. Every value is an input, nothing is built in:

```bash
python3 scripts/yc_check.py deal --fixed-cash <sum> --fixed-pct <percent> --mfn-cash <sum> --cap <low>,<middle>,<high> --sold <percent>
```

Use three caps the team could really get and say which are assumptions. For a full table with other holders and a pool, use `cap-table-and-terms`.

## 4. Where the company must be registered

YC invests in companies from a short list of countries, which the deal page names. Look there for the country of the founder's company. If it is not on the list, and European countries have not been, a yes means a new parent company in a listed country, usually the United States.

- A company registered elsewhere, including a UK limited company, needs a parent company in one of the listed countries. The existing company usually becomes its subsidiary and goes on working at home. This is the "flip".
- The rights to code and brand can sit in the parent or in the subsidiary: YC leaves the choice to the company.
- YC introduces lawyers and warns that the founders will have to put in real effort.
- A team with no company does not need one to apply. YC helps to set it up after acceptance.

What the flip means for a European founder in tax and paperwork is in `apply-from-europe.md`.

## 5. How the process runs

1. One written application per company per batch, with a short founder video. Each founder also fills in a profile; co-founders get their own link by email.
2. Partners read. Each reads alone.
3. Some teams are invited to an interview, mostly by video call.
4. The decision comes by email, soon after the interview.
5. On a yes: documents, company set-up or flip, money, visas, travel.
6. The programme: about three months, in person in San Francisco, with a kick-off, a small group of companies and a partner who works with the company. Near the end the companies meet investors.
7. Afterwards the team can live anywhere.

| Topic | Rule to rely on | Check on the page |
|---|---|---|
| Frequency | Several batches a year | The one open now |
| Feedback | None after a rejected written application. An explanation after an interview | FAQ |
| Late applications | Read when partners have time, with no promised date. Companies are funded from them | FAQ |
| Later batch | Early Decision: apply now, join later. Made for students who will finish first | Early Decision page |
| After sending | No free editing. Material changes, such as a founder joining or leaving, go through an update form | FAQ |
| Proof of sending | A confirmation email with a copy. No email means the application was probably not sent | FAQ |
| Interview length | Short. Talks and founders' accounts from past years speak of about ten minutes | The invitation |

## 6. The form and the video

The questions change between batches and belong to YC. Do not paste them into a file as a list. Open the live form, which can be started free of charge and saved, and work through it with the founder. `writing-the-application.md` describes each part.

The video rules have been stable: about a minute, all founders and only the founders, who they are and what they are building, spoken from bullet points and not read, no demo and no promotional film. Founders in different cities record a video call. Confirm on the video page and watch the examples it links to.

The FAQ may mention optional extras, such as reports from other YC tools. Read the entry with the founder and decide. Optional means the application is judged without it.

## 7. Who gets in

In kind, not in numbers. YC publishes some shares in its FAQ: quote them only from the page, with the day. They are YC's statements about itself and nobody outside can verify them. If the page gives no acceptance rate, do not quote one from elsewhere.

- Teams with only an idea are funded, and so are companies with revenue.
- Many accepted companies had applied before. Progress since the last application counts for them.
- Solo founders are accepted. YC says it is harder and advises a co-founder.
- The team should be able to build its product itself. For most businesses that means a technical founder.
- Students and employees may apply. Accepted founders work full time during and after the batch.
- Companies that did another accelerator may apply, and YC then expects more progress.
- Companies that already raised money, even at a higher price, may apply. YC says it can probably help any startup that has not had a Series A.

## 8. Things that are easy to get wrong

| Belief | What holds |
|---|---|
| "We need a Delaware company to apply." | No company and no visa are needed to apply |
| "We are too early." | Idea-stage teams are funded |
| "We need an introduction." | YC says all applications are considered equally |
| "Two ideas, two applications." | One application per batch. Pick one and name the others inside it |
| "We can stay in Europe and join online." | The programme is in person. Confirm on the FAQ |
| "A warm-up accelerator helps." | Sam Altman wrote in 2016 that it raises the bar ([Getting into Y Combinator](https://www.ycombinator.com/blog/getting-into-y-combinator/)). The FAQ says the same in milder words |
| "The deadline is that evening." | Deadlines are given in Pacific time. An evening in California is the next morning in Europe. Convert with `scripts/yc_check.py deadline` |
| "The percentage on the page is all we give." | The second part adds to it, at a price the next round sets |
