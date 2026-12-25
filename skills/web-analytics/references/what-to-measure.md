# What to measure

Load this in workflow step 2 and step 7. Knowledge checked 2026-12-24.

## The rule

A number earns its place when a different value would make the founder do something different next week. Everything else is decoration. Start from the question, then the decision, then the event.

| Founder's question | Decision it feeds | Events that answer it |
|---|---|---|
| Does anyone get here at all? | work on reach or on the site | visits, by source |
| Which channel brings enquiries? | where next week's hours go | visits by source, form sent by source |
| Is the promise clear? | rewrite the headline or leave it | click on the main button, as a share of visits |
| Why do people start the form and not finish? | shorten the form, add proof or a price | form started, form sent |
| Does the waitlist page work? | keep the page or change the offer | sign-up, by source |
| Where do new users stop in the app? | fix one step of onboarding | signed up, first core action, second session |
| Do people come back? | build more or fix the core | core action per user per week (hand over to `metrics-and-pmf`) |

## The cookbook's four numbers (marketing site)

Visits, sources, clicks on the main button, forms sent. Read them top to bottom. The first weak number shows where to work: weak visits mean reach, weak clicks mean the headline and button, weak forms mean the form, proof or price. Source: the Japonics cookbook article on analytics.

## The Y Combinator funnel (app with users)

Startup School teaches two things that fit here. Both are one school's view, drawn from companies that survived.

- **One primary number, a few supporting ones.** Adora Cheung's lecture on goals: choose the single number you would stake the company on, ideally revenue, and keep three to five supporting numbers at most. A number such as email sign-ups is a leading sign, not the result.
- **Three stages, one event each to begin with.** Ilya Volodarsky's lecture on analytics: describe the business as getting people in, having them use the product, and getting paid. Track the sign-up, the one action that is the reason the product exists, and the payment. Add a little context to each event (where the sign-up came from, the amount paid) and look at weekly sign-ups by source, cohorts of returning users, and new revenue per week.

What changes in Europe:

- The lecture lists six or more tools side by side (web analytics, product analytics, a data warehouse, recordings, chat, email). Each one is a processor of personal data under GDPR, needs a contract under Art. 28, an entry in the privacy policy, and in several cases consent before it loads. One tool, then a second when a question demands it.
- Session recording is presented as a routine usability aid. Here it captures what people type and see, so it starts switched off until masking is checked, and it needs consent.
- A shared screen with dashboards assumes a team in one office. A solo founder needs fifteen minutes on Monday and a spreadsheet row.
- The lecture quotes weekly growth rates of early YC companies. They come from a selected group in a large single-language market. Do not use them as a target for a product sold in one European country: compare with your own previous weeks.

Source: Y Combinator blog, Startup School week 2 recap (opened 2026-12-24).

## Event table rules

1. **Five events or fewer** at the start. Each new event must replace a question, not add a chart.
2. **Name by what the person did**, in the past tense, in one consistent pattern: `Signup Completed`, `Demo Requested`, `Price Viewed`. Avoid names that describe the interface (`btn_click_3`). The name must make sense to someone reading the dashboard in a year.
3. **At most three properties per event**, each one something you will filter by: `source`, `plan`, `form_name`.
4. **No personal data in events or properties.** No email, name, phone, free text typed by the user, full URL with a token. GDPR Art. 5(1)(c) asks for data limited to what is necessary, and personal data inside analytics makes every later answer harder (access requests, deletion, transfers).
5. **Say where each event fires and how to test it.** "Fires when the thank-you state is shown, not on button press. Test: send the form with a test address, see the event within a minute."
6. **Count the outcome, not the attempt.** A click on "Send" is not a form sent if validation failed.

### Worked example (made up)

A two-person company in Poznań sells appointment software to physiotherapy practices in Poland and Germany. About 300 visits a week. Question: "People click 'Book a demo' and then nothing arrives. Is it the form?"

| Event | Fires when | Properties | Decision it informs |
|---|---|---|---|
| Pageview | page loads (built into the tool) | source (automatic) | reach |
| Demo Clicked | main button pressed, any page | page | is the promise clear |
| Demo Form Started | first field receives input | | is the form the barrier |
| Demo Requested | thank-you state shown | source | which channel brings enquiries |

First week: 300 visits, 24 clicks, 20 starts, 2 requests. Eight percent click, so the page is understood. Twenty start and two finish: the form is the problem. Two fields are removed. Next week: 7 requests. With numbers this small that is a hint. Three similar weeks would be evidence.

## Small numbers

- Below about 100 events of a kind per week, week-to-week changes are mostly chance. This is our rule of thumb, not a statistical threshold. Write "hint" in the review, not "result".
- Do not run an A/B test on a hundred visits. Five conversations tell more. Hand over to `customer-interviews`.
- Your own visits distort a small chart. Exclude the team before reading anything (see `tools-and-setup.md`).
- A thousand visits from a random article can be worth less than ten from an industry group. Read sources next to forms sent, never visits alone.

## The weekly review

Fifteen minutes, same slot each week, one owner.

1. Write the events' numbers for the week in one row.
2. Find the first weak number reading top to bottom.
3. Write one change to make this week and what number should move.
4. Next week, write whether it moved.
5. Once a month, ask whether the question at the top of the plan is still the right one. When it changes, change the events.

If the review produces no change for four weeks, the plan measures the wrong thing or the traffic is too low to learn from. Say so, and move the founder's time to conversations and reach.

## Common mistakes

- Installing a tool before writing the question.
- Five tools, five different visit counts, a slower site.
- Tracking every click "in case it is useful later".
- Counting button presses as conversions.
- Pride in page views.
- Personal data in addresses: an email in the link after a form is sent ends up in every tool on the page.
- Reading a single good week as proof.
- Session recordings switched on with default settings.
