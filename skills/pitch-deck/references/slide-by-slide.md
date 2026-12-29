# Ten slides, one by one

Load this in workflow steps 2 and 3. Examples marked "made up" are invented. Nothing goes on a slide that the founder cannot show a document for.

## The job of the deck

A deck gets a conversation. It does not close a round. Aaron Harris, introducing Y Combinator's seed deck template (2018), puts the principle in two words: clarity and concision. A seed-stage company has little meaningful detail, and pretending otherwise muddles the story.

Two decks, two jobs:

| | Sent deck | Stage deck |
|---|---|---|
| Read | Alone, on a phone, between meetings | In a room, while you talk |
| Text | Enough to stand without your voice | Very little; you say the rest |
| Length | Ten slides | Fewer; Kevin Hale suggests five to seven ideas for a two-and-a-half-minute Demo Day talk |

Start with the one you send. Write ten headings before opening any slide software.

## The ten slides

| # | Slide | The question it answers | What goes on it | Evidence you need | Typical mistake |
|---|---|---|---|---|---|
| 1 | Title | What do you do and for whom? | Company name, the one sentence, one line of proof | The one-liner, tested | A logo and a slogan |
| 2 | Problem | Who does it hurt and how much? | One real case with a number: who, what happens, what it costs | Interviews, your own records | A problem in general terms |
| 3 | Solution | What changes for the customer? | Before and after in the customer's terms | A customer result | A list of features |
| 4 | Product | What does it look like? | One screenshot or photo with a caption, or three steps | The live product | Artwork instead of the product |
| 5 | Progress | What already works? | A chart or three numbers: metric, value, month and year | Bank or billing export | Numbers without a date |
| 6 | Market | How many such customers are there? | Customers you can count times price; the next step | A register or statistics with a date | A per cent of a huge market |
| 7 | Model | Who pays, how much, how often? | One model, the price, the billing period | Invoices | Five revenue streams at once |
| 8 | Competition | What do customers use today? | Two or three alternatives, a spreadsheet and doing nothing included | Customer conversations | "We have no competition" |
| 9 | Team | Why you? | Each founder: role and one reason they fit this problem | Verifiable facts | Job titles only |
| 10 | Ask | How much, for what, for how long? | Amount, months, what it pays for, the result | Round plan, cap table model | No amount |

### How this differs from the US templates

- **Y Combinator's seed template** (Harris): title, problem, solution, traction, unique insight, business model, market, team, the ask. It has no competition slide and no product slide of its own, and gives "what makes you special" a slide. Each slide is the first of a possible set; more than three slides per topic is too many for a seed deck.
- **Sequoia Capital's outline**: company purpose, problem, solution, why now, market potential, competition and alternatives, business model, team, financials, vision.
- **Geoff Ralston's seed guide** lists about twelve sections, including a summary slide of three to five takeaways and a market slide he wants above a billion dollars.

The cookbook's ten combine these. Two choices to make with the founder:

1. **Why now.** If something changed (a law, a price, a technology, a habit), it deserves a line on slide 2 or a slide of its own after the solution. Paul Graham's test: what changed that makes this work today, and why has nobody else noticed?
2. **Insight.** If the founders know something others do not, say it on slide 3 or give it a slide. Michael Seibel's definition: what you know about the problem from customers, from studying existing products or from your own experience, stated specifically and in plain language. Passion is not an insight.

One extra slide hurts nobody. Thirteen do.

## Headings that carry the story

Write a conclusion, not a label. Someone who reads only the ten headings should understand the whole. Hale's rule is the same: state the takeaway on the slide so nobody has to study a chart to find it.

| Not this | This (made up) |
|---|---|
| Problem | A clinic loses 6 visits a week to late cancellations |
| Traction | 4 clinics pay, none has left in 12 months to March (example) |
| Market | 6,000 clinics in France book by phone: €3.6 million a year at our price |
| Team | Ines ran a reception desk for five years; Jonas built booking systems |
| Funding | We are raising €120,000 to reach 60 clinics in 12 months |

`scripts/deck_check.py` fails any heading that is a label and prints the headings in order so you can read the story.

## Slide by slide

### 2. Problem: a real example

Name a kind of customer and what happens to them in a week. A number from the founder's own records or interviews beats a statistic from a report. If the only source is a report, give its name and year. If the founder has not spoken to customers, stop: the deck is early. Hand over to `customer-interviews`.

### 3 and 4. Solution shown, not described

- Say what the customer can now do, then show it.
- Hale's warning about screenshots on stage: small text, several functions, slow to grasp. His alternative is the simplest version: two points or three steps. In a sent deck one clean screenshot with a caption works; crop it to the one thing that matters.
- Never present a mock-up as a working product. Label it "design, not yet built".

### 5. Progress: honest charts

Rules, drawn from Ralston's Demo Day guide and Hale's design piece, plus what honesty requires:

- Plot the metric per period, not the cumulative total. Ralston warns that cumulative charts always go up and make investors suspicious.
- Name the metric exactly: revenue received, paying customers, weekly active users. "Users" and "signups" are different things; say which.
- Put the date range on the chart and the last value in the heading.
- Start the vertical axis at zero. Do not cut the bad month out.
- Money received is revenue. Signed contracts, pilots and letters of intent are named as what they are.
- Small numbers are fine. Seibel's point: what impresses is how much was done in the time and with the people you had. Say how long and how many.
- Paul Graham: a few specific numbers of your own, four or five at most.
- No progress yet: say so, and show what you learned (conversations held, a manual pilot, a deposit). Do not fill the slide with plans.

### 6. Market counted from the bottom

Start with customers you can name, then multiply by the price. Seibel and Ralston both prefer this to a share of a large total.

Cookbook example (made up): 6,000 clinics in public registers take bookings by phone; €600 a year each; €3.6 million a year for the whole home market at this price.

Then be honest about what the sum says:

- For a fund it is small, so show the next step: other specialities, a second country. In Europe the second market usually means another language and other rules. Say which country comes first and why.
- Sometimes the sum shows that the company needs a different source of money than a fund. That is a finding, not a failure: go back to `fundraising-strategy`.
- Give the source and year of every count. If a count is an estimate, show the steps.
- Hand the detailed sizing to `market-and-competitors` if it has not been done.

### 7. Model

One way of making money, with the price the customers pay today. Seibel warns against listing options. If the price is untested, say so. Graham's advice is to keep this short: early models are usually wrong, and investors know.

### 8. Competition

What customers do today is the competition, including a spreadsheet, a phone and nothing. Say where the alternative is better than you. A founder who knows this reads as someone who knows the market. Do not use a grid in which only your column has every tick.

### 9. Team

One reason each. Harris: this slide is about founders, and nobody cares about advisers. Seibel's list of what investors want to know: how many founders, whether one is technical, how long they have known each other, whether all work full time, how the equity is split. Leave out credentials that have nothing to do with the problem. If something is missing (no technical founder, one person part time), say it in the notes and say what you are doing about it.

### 10. The ask

Amount, period, result: "€120,000 for 12 months: a salesperson, integration with two booking tools and 60 paying clinics." Harris: say how much you need and what it gets you; showing where you will be in a year is powerful. Graham advises having plans for several amounts and starting with the lower one. Take the numbers from `startup/funding/round-plan.md`; do not invent a use of funds for the slide.

Do not put the valuation on the slide unless a lead has set it. Do not write "closing soon" unless it is.

## Two more for a seed round

A fund that prices a round will ask for these. Before that, keep them in the appendix.

- **Go-to-market.** Who finds the next hundred customers, step by step, with what each step gave so far. "We will use social media" is not a step. Show the channel that already worked and the one you test next.
- **Financials.** The last period from the books, then two years as a forecast, in one table: customers, revenue, costs, result. Under it three or four assumptions a reader can attack. The numbers come from the model in `financial-model`; the ask must cover the losses in the months it names, with a reserve. Say what happens in the low case.

## What to leave out

- A five-year forecast to the euro. Show assumptions instead: customers, price, cost of winning one.
- Customer names, contracts and personal data, unless the customer agreed in writing. Decks travel.
- Logos of companies you only talked to.
- Awards and press unless they are evidence of demand.
- An exit strategy slide at pre-seed.
- Anything you would not defend in a meeting.

## Appendix slides

Keep ready, do not send by default: monthly numbers table, cohort retention, the pipeline, cap table summary, product plan for 12 months, anonymised key contract terms, regulatory status.
