# Scoping method

How to get from "a validated problem" to one page that somebody can build. Load this for steps 2 to 5 of the workflow.

Written in December 2026.

## What Y Combinator teaches, in our words

These are views of people who run a US accelerator. They are useful as method and they are survivor stories: the companies they name are the ones that made it.

**Michael Seibel, "How to plan an MVP" (YC Startup School, 2019).**

- An MVP is the first thing you can give to the first few users to see whether you deliver any value at all. It is a starting point to change, and nothing more.
- Order of work before launch: release something quickly, get any users at all, talk to them, change the product. Keep the customer and the problem fixed and treat the solution as the part that moves.
- Most companies should build a lean version in weeks. Regulated fields, hard technology and biotech need a "heavy" version, and even those can start with a simple page that explains what is coming.
- Three habits: set the time box first (his example is three weeks) and keep only what fits; write the list down, so that you notice when you change it; cut the list again a week in, starting with what is clearly unimportant and, if needed, moving on to what seemed important.
- Users describe problems. Features are the builder's job. When a conversation slides into a wish list, bring it back to how often the problem occurs, how much it hurts and whether they would pay.
- A launch is the day anybody uses it. Press can wait.

**Michael Seibel, "How to build an MVP" (YC, 2023).**

- Real learning starts when a product is in front of a user. More surveys and more interviews past that point are a way of hiding.
- The first users worth having are the ones in so much pain that they will accept something rough. People who walk away from a rough first version were never going to be early users.
- Before cutting, ask of each item whether a desperate customer needs it to start.
- The well-known first versions were narrow: an early Airbnb had no payments and no map, and the first Stripe set accounts up by hand. He names two weeks, a month or a month and a half as sensible deadlines.
- One hundred people who love it beat one hundred thousand who think it is fine.

**Paul Graham, "Do Things that Don't Scale" (2013).**

- Recruit the first users one by one and serve them far better than a large company could.
- Start in a deliberately narrow market.
- For business software, pick one customer and build for them the way a consultant would, as long as you are not being paid by the hour.
- Do by hand what software will do later. You launch sooner and you learn what is worth automating.
- A big launch and a big partnership rarely start growth.

**YC's essential startup advice (2020).** Look for the version that gives most of the value for a fraction of the work, and prefer ten customers with a burning problem to a thousand with a passing annoyance.

## What changes in Europe

Present these as adjustments, with the reason. They are this skill's reading, not statistics.

- **"Launch something bad" stops at personal data and at regulated activity.** A rough interface is fine. Showing one customer's data to another is a breach under the GDPR, and the duty to keep data secure (Art. 32) applies from the first real user. So the cut happens in features, never in access control. Health, payment, insurance, legal and children's products may need permission or a partner before any user: check with `regulated-product-check`.
- **Consumer law applies to version one.** If consumers pay, the withdrawal right, the pre-contract information and the price display rules apply to a prototype as much as to a finished shop. Selling to businesses first is often the lighter start. See `terms-of-service` and `payments-europe`.
- **The first market is smaller and speaks one language.** A narrow start in Poland, Estonia or the Netherlands is a few thousand potential customers, not a few hundred thousand. That argues for an even narrower first version and for a manual service, because ten customers reached by hand are a larger share of the market.
- **Money for a second attempt is harder to raise.** Pre-seed rounds are smaller and slower in most of Europe than in the US examples. A scope that spends the whole budget on the first version leaves no way to use what the first users teach.
- **Doing it by hand involves real people's data.** A spreadsheet of customers is still processing personal data. Keep it in the company's account, tell people what you do with it, and delete it when the test ends.
- **A time box of weeks still holds.** Nothing in European law makes a three-week first version impossible for an ordinary business tool.

## Step 2: from assumptions to one question

1. List what must be true for the business to work. Typical groups: the problem exists and recurs; this person decides or pays; they will switch from what they do today; they will pay this much; we can reach them; we can deliver the result; it is legal for us to do it.
2. Mark each as known (with the evidence), assumed or unknown.
3. Choose the one that is both least proven and most damaging if false. Ties go to whichever is cheapest to test.
4. Write the question with four parts:

| Part | Weak | Usable |
|---|---|---|
| Customer | small companies | owners of dental practices with 2 to 5 chairs in Silesia |
| Behaviour | are interested | pay, come back in the second week, hand over their data, bring a colleague |
| Threshold | many | 3 of 5, 10 a week, half of those who start |
| Date | soon | by 31 March |

5. Check it with one test: if the answer is "no", does the founder change the plan? If not, it is the wrong question.

Behaviours in rising order of strength: says it is a problem, gives time, gives data or access, signs a letter of intent, pays a deposit, pays the full price, comes back unprompted, refers someone. Aim for the strongest one the stage allows.

## Demo, test or product

| | Demo | Test | Product |
|---|---|---|---|
| Purpose | show an idea to a customer or investor | learn the answer to the question | deliver value when you are not watching |
| Data | made up | real, few people, handled with care | real |
| May break | yes | yes, with a person standing by | no |
| Needs before use | nothing | consent and basic care with data, the two-account test | the `launch-readiness` check |
| Typical route | AI builder, slides, a clickable mock-up | by hand, no-code, AI builder with review | experienced developers |

Founders most often ask for a product when the question needs a test. Say which one the scope describes, in its first line. The gap is real: Waymo's Dmitri Dolgov has said their demo took about 18 months and the product about 15 years. A booking tool is not a self-driving car, but the distance between a showing and daily use exists for everyone.

## Step 3: the path

Write it as numbered steps, each with who acts and what they see. Seven at most. Test it with three questions:

- Does it start where the user really starts (an email, a phone call, a link from a colleague), not at "opens the app"?
- Does it end with the result the user wanted, not with "data saved"?
- Could the founder walk a real person through it on a call next week, with whatever tools exist today?

If the path needs two kinds of user (a marketplace, a tool with a client and an end customer), scope one side as software and serve the other by hand. Paul Graham's examples and most marketplace histories start this way.

## Step 4: the cutting tests

Ask in this order and stop at the first "yes".

1. **Can the user reach the result without it?** Then it is not in this version.
2. **Can a person do it for the first ten users?** Then do it by hand. Candidates: creating accounts, importing data, sending invoices, sending reminders, matching two sides, moderation, reports, customer support, password resets.
3. **Does something that exists already do it?** A hosted payment page, a scheduling tool, a form, a shared spreadsheet, an email tool. Use it, even if it looks plain.
4. **Would a desperate customer refuse to start without it?** If not, later.
5. Whatever is left is built.

Things that are almost never in a first version: a second user role, a second language, a native mobile app next to the web one, an admin panel, settings, notifications beyond one email, social sign-in, a dashboard of statistics, integrations beyond the one the path depends on, your own billing logic.

Things that are never cut: who can see whose data, a way for a user to contact a person, a way to delete someone's data on request, and honesty about what is done by hand.

### Doing it by hand, honestly

- The customer must get what they were promised and pay only what they agreed.
- Do not claim that software or AI produced a result that a person produced, where that would mislead the customer about the product. "We prepare your report within a day" is true whether a script or a person does it.
- If a person makes decisions about individuals behind the screen, say that a person is involved.
- Keep a log of every manual step and how long it took. That log is the specification for the next version: automate what repeats and hurts, drop what nobody missed.

## Step 5: time box and estimate

Set the box, then fit the scope.

1. Choose the box: two to six weeks for a test built with software. A manual service can start this week.
2. Ask whoever will build it for a count, not a promise: how many screens, how many kinds of data, how many outside services, how many roles. Each of these multiplies work: sign-in and password recovery, payments, more than one role, several companies' data side by side, each integration, file uploads, email or text delivery, a native app, anything that must be correct by law.
3. If the count does not fit the box, cut items. Do not stretch the box: Seibel's point is that unwritten, growing lists are how three weeks become three months.
4. Add what is not building: a week for the first users' corrections, time for the security check before real data, the founder's own hours for decisions and testing.
5. Keep money back. The cookbook's test is budget and time for at least two rounds of changes after launch. As a working rule from this skill, plan to spend no more than half of what is available on the first version. That is a rule of thumb, not a statistic.

This skill gives no price ranges for freelancers or agencies, because rates differ by country and year and we hold no dated source. The honest way to learn the price is the same one-page description sent to three suppliers on the same day (see `references/software-house-selection.md`).

## Worked example (made up)

A founder in Valencia wants to cut cancelled visits at physiotherapy practices. Her plan: an app with a calendar, online payments and a chat. Evidence: seven conversations with practice owners she did not know, five named late cancellations as a weekly loss, none has paid.

- Riskiest assumption: owners will pay for fewer cancellations, as opposed to agreeing it is annoying.
- Question: will three of five practices pay €40 for a month of reminders by 28 February?
- Thing: a test.
- Path: owner sends tomorrow's list by email at 17:00; founder sends reminders by text; patient replies; founder marks the list; freed slots are offered to the waiting list by phone; owner gets a summary at 08:00.
- Build: nothing. By hand: all of it, from a spreadsheet and a phone. Exists already: a text-message tool. Not in this version: calendar, payments, chat, patient accounts, an app, a dashboard, integration with practice software.
- Time box: four weeks from 1 February. Success: three of five pay for March.
- If yes: scope reminders and a waiting list as the first software version. If no: go back to the two owners who declined and ask what they would pay for.

Two practices keep paying. Both already have a calendar. The first software version has two features instead of eight.

## Common mistakes

- Scoping the product from the pitch deck instead of from the interview notes.
- A first version for two kinds of user at once.
- "We need sign-in" before anyone has used the path once.
- A list of features with no list of exclusions.
- A success measure that cannot fail ("get feedback").
- Stretching the deadline in place of cutting.
- Polishing the design before a customer has tried the path.
- Counting sign-ups as proof. A sign-up says someone was curious. Paying and coming back say it was worth it.
- Spending the full budget on version one.
