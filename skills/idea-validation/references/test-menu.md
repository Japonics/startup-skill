# Test menu

Load this in step 3. Each test below says what it can prove, what it costs, how to run it, what counts as a result, and where it misleads. Choose the cheapest one that can prove the riskiest assumption wrong.

## How to choose

| The riskiest assumption | Cheapest test that can fail | Then |
|---|---|---|
| The problem exists and hurts | five conversations about the last time (`customer-interviews`) | an offer |
| They will pay | a one-page offer with a price, to named people | a manual service |
| The result helps them | a manual service for two to five customers | a first version of the product |
| A company will buy | a paid pilot or a signed letter of intent | a contract |
| Strangers are interested at all | a landing page that asks for a call or a pre-order | named people and an offer |
| Which of two offers or features draws interest | a fair fake door | an offer with a price for the winner |
| They understand how to use it | a paper or click-through prototype | a first version |
| They come back | four weeks of manual service | a product |
| It can be done fast, cheaply and for many | only a working product answers this | build |

Three rules from SKILL.md, with the reasons:

1. **The test must be able to fail.** If the founder would read every outcome as encouraging, nothing is being tested.
2. **It must cost the customer something.** What people give up shows what the problem is worth to them.
3. **Faster wins.** The cookbook quotes Max Hodak's advice to pick the path on which you learn faster. A founder who runs a three-day test can run ten in the time one month-long test takes.

Y Combinator's standing advice points the same way: get something in front of customers quickly, do by hand what you plan to automate, and prefer a handful of customers who need it badly over many who are mildly interested. Michael Seibel's image is the customer whose hair is on fire: they will take a crude fix today. That advice was formed around software companies in the United States. The principle travels. What changes in Europe is the legal care a public offer needs, covered in `legal-tests-europe.md`.

## 1. Conversations

- **Proves:** that a specific group has the problem, works around it and bears a cost.
- **Cannot prove:** that anyone will pay.
- **Cost:** a week or two of the founder's time.
- **Result:** three strangers telling the same story with a workaround and a cost.
- **Misleads when:** the idea was pitched, or the people were friends.
- **Run with:** `customer-interviews`.

## 2. A one-page offer to named people

A single page or message: what the customer gets, the price, the date, what happens next. Sent or shown to people one at a time, starting with those from the interviews who had the problem.

- **Proves:** willingness to commit at this price for this scope.
- **Cost:** a day to write, a week or two to show.
- **Result:** a payment, a signed order, or a clear no with a reason.
- **Design:** state openly that the product is being built and say what exists today. State the refund terms. One price, not three.
- **Misleads when:** shown only to people who already like the founder. Count them separately.
- **Legal:** to a company, a short written order is enough to start. To a private person, a paid order brings consumer-law duties: read `legal-tests-europe.md` first.

## 3. A manual service (concierge)

Sell the result and produce it by hand. The customer gets what the product would deliver. The founder does the work with a phone, email and a spreadsheet.

- **Proves:** problem, price and scope at once, and after a few weeks whether customers come back.
- **Cost:** the founder's hours. That is the point: every mistake is seen with their own eyes.
- **Result:** customers who pay for a second month.
- **Design:** limit it to two to five customers. Write down every step done by hand: that list is the first product specification. Tell customers it is done by people.
- **Misleads when:** the founder's personal attention is what customers are paying for. Ask them what they would miss.
- **Background:** Paul Graham describes early founders doing by hand what software would do later, including building for one customer as a consultant would, and warns that it becomes a trap only if the customer pays by the hour and expects everything. The cookbook's example (made up): two founders run one phone number and a spreadsheet for two housing associations at €80 a month each, and learn after six weeks that the hard part is chasing contractors, not collecting requests. The first product becomes one screen, several times smaller than the app they had been quoted.

## 4. A paid pilot or letter of intent with a company

One customer, a fixed period, an agreed outcome and a price.

- **Proves:** that an organisation will go through its buying process for this.
- **Cost:** weeks, mostly waiting.
- **Result:** a signed document from the person who holds the budget, and a payment.
- **Design:** four weeks is a workable length. Agree in writing what success means and what the price is after the pilot. Do it for free only if that price is agreed in writing beforehand.
- **A letter of intent** is worth something when it names a price, a date and conditions and is signed by someone who can spend the money. Without those it is a compliment on letterhead. Whether it binds anyone depends on its wording and the country's contract law: ask a lawyer before relying on one for funding or planning.
- **Misleads when:** signed by an enthusiast with no budget, or by an innovation team whose job is to run pilots.

## 5. A landing page (smoke test)

A page that describes the result and asks for one action.

- **Proves:** that strangers from a given channel take a step. How much that proves depends on the step.
- **Cost:** a day or two, plus traffic.
- **Result, strongest first:** a pre-order or deposit, a booked call, a filled-in question about their situation, an email address.
- **Design:** one promise, one action, one question about the problem, and a plain statement of what exists today. Measure how many people saw the page and how many acted. The share who book a call is more telling than the number of addresses.
- **Follow up within days.** A list nobody writes to loses its value quickly.
- **Misleads when:** traffic is friends, a community that likes the founder, or people attracted by a give-away. And always when sign-ups are read as demand: an address takes seconds.
- **Legal:** this is the test most likely to go wrong in Europe. No payment fields for something that is not for sale, honest wording, consent for emails, consent before analytics that store anything on the visitor's device. `legal-tests-europe.md` has the checklist. `landing-page` and `waitlist` build the page.

Set the threshold on the action that costs something. If only email sign-ups are counted, the card must also state how many of them must take the next step, and the next test is that step.

## 6. A fake door

A button, menu entry or ad for something that does not exist yet. The click is counted, and the next screen says it is not available yet.

- **Proves:** that people in this place, at this moment, are curious enough to click. Good for comparing two features or two messages shown to similar people.
- **Cannot prove:** that they will pay, or that they understood what they clicked.
- **Evidence value:** low. Above a like, below an email address left after the reveal, far below a booked call or a payment. The number that counts is how many take a step after they know the truth.
- **Cost:** hours, plus traffic. Inside an existing product, almost nothing.
- **Design:** one door, one reveal screen, a sample size and an end date on the card. Count views, clicks and steps after the reveal separately. Reveal text: `assets/honest-wording.md`.
- **Misleads when:** clicks are read as demand, the label is vaguer than the product, or the same people click twice.
- **Fairness and law:** the test must not deceive anyone. The next screen tells the truth at once, no card data, no invented reviews or scarcity. With consumers, a price and a "Buy" button leave a legal risk even with a good reveal, so a label such as "Notify me" or "Join early access" is the recommended version. `legal-tests-europe.md`, section 1.

## 7. A paper or click-through prototype

Screens drawn on paper or in a design tool, shown to a person with one task and no explanation.

- **Proves:** whether people understand what to do.
- **Cannot prove:** that they want it or will pay.
- **Cost:** hours.
- **Design:** give a goal, say nothing else, ask them to think aloud, write down where they stop. Gustaf Alströmer of Y Combinator describes doing this with unbuilt screens on a phone.
- **Background:** Boom, which is developing a supersonic airliner, began with a cabin mock-up of cardboard, plywood and office chairs. If an aircraft cabin can be tested in cardboard, a form can.

## 8. Building

Build first only in three cases:

- **It takes days.** A weekend prototype for the founder's own use is a way to learn. Set the limit beforehand and keep other people's data out of it.
- **It cannot be done by hand.** Some products only exist as software. Build the core alone and show it live.
- **A customer pays for the build.** An order with a deposit is stronger evidence than any conversation.

Otherwise building is the most expensive test on the menu. Cheap AI builders have made it tempting to skip the conversations: the result is a product nobody is looking for, delivered faster.

The first real user and the public launch are different days. Stripe's founders wrote the first code in autumn 2009, had a first live customer in January 2010 and launched publicly in September 2011, adding customers to a private version throughout. Patrick Collison explains the long private period by the security and banking work payments required, so it is no general licence to launch late.

## Tests that do not count

| "Test" | Why it proves nothing |
|---|---|
| A survey asking whether people would use or buy it | hypothetical answers run high and cost nothing to give |
| Likes, followers, upvotes | attention is not a purchase |
| Feedback from friends, family, other founders | they are kind, and they are not the customer |
| An AI model asked to judge the idea or to play customers | it produces plausible answers, not evidence |
| A competition prize or a grant | a jury is not a market |
| Investor interest | investors do not use the product |

## Budget

Decide before testing how much money and time the tests may use in total, and keep cash aside for what closing would cost if it comes to that. The cookbook's rule of thumb for a build is to hold back at least a third of the budget for changes after first users arrive. It says plainly that this comes from experience and not from research.

## Sequencing example (made up)

A founder in Tallinn wants to sell a compliance checklist service to small online shops.

1. Week 1 to 2: six conversations with shop owners. Four describe the same scramble before each new rule.
2. Week 3: threshold from the calculator. One-page offer at €60 a month shown to 25 named owners. Threshold 3.
3. Week 4 to 5: four sign. Three were strangers. Manual service for those four.
4. Week 6 to 9: three renew. The founder's log shows two tasks take most of the hours.
5. Week 10: build scorecard at 81%. Hand over to `mvp-scope` for those two tasks only.

Nothing was built for nine weeks, and by then four customers had paid.
