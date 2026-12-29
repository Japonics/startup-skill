---
name: idea-validation
description: Produces a ranked list of the assumptions an idea rests on, a test card with go, change and stop thresholds written before the test, a lawful plan for the cheapest test that can prove the riskiest assumption wrong, an honest reading of the result and a dated verdict of go, change one thing or stop. Use when a founder says "how do I validate my idea", "will anyone pay for this", "should I build it yet", "how many sign-ups or pre-orders are enough", "can I do a fake door or smoke test", "can I take pre-orders or deposits", "my test got 2 payments out of 40, is that good", "should I pivot or give up", or "is it time to build an MVP". Covers kill thresholds, concierge tests, pre-sales, fair fake doors and smoke tests in the EU and UK, small samples, and pivot or stop. Not for writing interview questions (use `customer-interviews`), not for building the page itself (use `landing-page` and `waitlist`), not for scoping the product (use `mvp-scope`), not for closing a company (use `exit-or-shutdown`).
license: MIT
metadata:
  author: Japonics
  version: "1.1.0"
  knowledge-date: "2026-12-25"
  stage: idea
---

# Idea validation

<!-- review:start -->
> **Review required.** This skill makes a base to work from, not a document ready to use, and it does not replace a lawyer. Never call a result final, safe, compliant or ready to sign. Keep the draft status line at the top of each document until the founder names who reviewed it and when.
>
> **End every reply that has a legal, tax or accounting side with this note**, in the founder's language, also when you only answer a question and write no file. Fill in the brackets:
>
> - English: "This is a starting point, not legal or tax advice and not a document ready to use. Confirm it with a lawyer in [country] before you publish, sign, file or pay. Ask first about: [the points that matter most here]."
> - Polish: "To baza do dalszej pracy, a nie porada prawna ani podatkowa i nie dokument gotowy do użycia. Potwierdź to z prawnikiem ([kraj]), zanim coś opublikujesz, podpiszesz, złożysz lub zapłacisz. Zapytaj najpierw o: [najważniejsze punkty]."
>
> **Check the law on the day.** This skill gives rules, article numbers and places, not the state of the law today. Before you rely on a rule, open its text through `references/official-sources.md`, see whether it applies and since when, and write the page and the day into the result.
<!-- review:end -->

The founder leaves with a threshold written down before the test, a test that costs days and not months, and a verdict they agreed to in advance: go, change one thing, or stop. This skill does not declare an idea validated, does not move a threshold after the result is in, and does not take money or card data for something that is not for sale. Fake-door tests are welcome when they are fair: they measure interest, and the next screen tells the visitor the truth.

## Ground rules

1. **Work in the founder's language.** Reply in the language they write in. Write documents in the language of the market they are for.
2. **Europe first.** Ask which country the company and its customers are in before anything that depends on law, tax or money. Amounts in euro unless the country section says otherwise. Never present US practice as the default.
3. **Known, assumed, unknown.** Mark every important statement as one of the three. An assumption is never written as a fact.
4. **Say the uncomfortable thing.** If the evidence says stop, wait or start over, say so first and plainly, then show the evidence.
5. **Nothing invented.** No made-up numbers, quotes, customers, statistics, legal provisions or links. If you cannot support it, say what to check and where.
6. **Nothing stale.** Laws, rates, fees, deadlines, prices, programme terms and platform rules change, so this skill gives the rule and the place to read it, not today's state. Before you say that a rule applies now, or name a current figure, open the official page and say where and when you read it. If you cannot open it, give the link and say the point is unchecked.
7. **A base, not a finished document.** Everything here is general information and working material, not legal, tax, financial or medical advice, and never ready to use as it is. Whenever an answer has a legal, tax or accounting side, a short answer in chat included, end it with a note in the founder's language: this is a starting point, a lawyer, tax adviser or accountant in the right country must confirm it before they publish, sign, file or pay, and these are the points to ask about.
8. **Protect people's data.** Do not put customers' or employees' personal data, secrets or credentials into prompts, searches or files you publish.
9. **Do the work.** Ask at most five questions, then produce the result. Prefer a finished draft with marked gaps over a list of things the founder could do.

## Before you start

Read `startup/brief.md`, `startup/decisions.md`, `startup/ideas/chosen-idea.md`, `startup/interviews/synthesis.md` and everything in `startup/validation/` if they exist. The interview synthesis tells you what is already known. Earlier test cards tell you which thresholds are already fixed: never rewrite one.

Find where the founder is:

| Situation | Start at |
|---|---|
| An idea, no test yet | step 1 |
| A test is planned | step 3, check the card and the legal side |
| A result is in | step 6 |
| "Should I pivot or stop?" | step 7 |
| "Should I build now?" | step 8 |
| The company cannot pay its bills | step 7, the cash question first. Nothing else until then |

Ask only what is missing, five questions at most:

1. Who is the customer and in which country: private people, sole traders or companies?
2. What monthly revenue would make this worth doing, and what would you charge one customer per month?
3. How many people in this group can you realistically reach in a year, and how many in the next two weeks?
4. How much money and how many weeks can you spend on testing before you must decide?
5. What evidence do you already have: conversations, anyone who paid or gave time, a manual service?

## Workflow

### 1. List the assumptions and find the one that can kill the idea

Load `references/hypotheses-and-thresholds.md`. Write the idea as a belief: "(who) has (problem), copes by (workaround), and will pay (how much) for (what), and we can reach them through (channel)." Split it into five assumptions: customer, problem, solution, price, channel. For each, write the evidence so far and mark it known, assumed or unknown.

Rank by two questions: if this is false, is the idea dead? How little evidence is there? The assumption that scores highest on both is tested first. It is usually "they will pay", and rarely "we can build it".

If the problem itself is still assumed, with fewer than three matching stories from strangers, the cheapest test is conversations. Say so and hand over to `customer-interviews`. Do not design a payment test for a problem nobody has confirmed.

Done when: `startup/validation/assumptions.md` (copy `assets/assumptions.md`) has five rows and one marked "test first".

### 2. Work out the threshold from the founder's own plan

Run the threshold calculator with the founder's numbers (see Tools). It turns the revenue goal, the price and the reach into the share of people who must buy, then into the number who must pay in a test of a given size, and shows how often a sound idea would score zero in a test that small.

Read the output before going on:

- **More than one in five must buy.** The plan does not work on paper. Change the price, the group or the goal now. Do not test a plan that needs a miracle.
- **A sound idea scores zero more than 30% of the time.** The test is too small. Use `python3 scripts/read_result.py --plan --needed <rate>` to pick a size.
- Otherwise note the threshold.

Benchmarks from other companies do not belong here. The threshold comes from what this founder needs.

Then write three lines, before anything is shown to anyone:

- **Go** if at least (threshold) people (pay / sign / commit) by (date).
- **Change one thing** if fewer do, and conversations with those who said no point to another group, price or solution.
- **Stop** if fewer do and those conversations show no other group and no other problem, or if (a second, lower number) is not reached in a test of (larger size).

Done when: the three lines and an end date are on the test card.

### 3. Pick the cheapest test that could prove the assumption wrong

Load `references/test-menu.md`. Choose by three rules:

1. The test must be able to fail. If every outcome would be read as encouraging, it is not a test.
2. It must cost the customer something: money, a signature, an hour, an introduction. Compliments and email addresses are weak.
3. Between two tests that answer the same question, take the faster one. A test that takes three days teaches more per month than one that takes a month.

Typical choices: a manual service sold and delivered by hand, a one-page offer with a price and a pre-order or deposit, a paid pilot or letter of intent with one company, a landing page that measures a request for a call. A fake door (a button or menu entry for something not built yet) is the fastest way to compare interest in two offers or features, and the weakest evidence on this list that anyone will pay: use it to choose what to test next, and set the threshold on the step after the click. Building software is on the menu only when nothing else can answer the question, the build takes days, or a customer pays for it.

Fill in the test card (copy `assets/test-card.md` to `startup/validation/test-card-01.md`): belief, test, how many people, dates, the three thresholds, the biggest distortion expected, and the name of one outside person who gets the card before the test and is told the result the day after it ends.

Done when: the card is complete and sent to that person.

### 4. Make the test lawful before it runs

Load `references/legal-tests-europe.md`. This step is not optional for any test that shows a price, takes money or collects email addresses. Check, for the customers' country:

- **A fake door is allowed, deceiving people is not.** Say this to the founder openly whenever a fake door is planned. See "A fair fake door" below.
- **Never charge money or collect card data for something that is not for sale.** This is the one version you do not draft, whatever the disclosure says.
- **Honest wording.** What exists today, what is planned, the expected date, and that the date may slip. `assets/honest-wording.md` has text to adapt.
- **Taking money from consumers** brings the full set of distance-selling duties: who the seller is, the total price, the delivery date, a 14-day right to withdraw, a working withdrawal function on the site (Directive 2011/83/EU, Art. 11a, through the national act) and a refund within 14 days. If the founder cannot meet them yet, test with a waitlist plus a booked call, or sell to businesses first.
- **Email addresses** need a stated purpose and, for marketing email, consent that is separate and not pre-ticked. Tell people what they will receive.
- **Claims.** Scarcity, testimonials and "free" must be true.
- **Regulated products** (health, finance, insurance, legal services, anything for children): no money and no sign-ups until `regulated-product-check` or a lawyer has looked.

**A fair fake door.** All of these hold, or it is not fair:

1. The door is a button, menu entry or ad that measures interest. No price reduction, no "in stock", no launch date the founder does not have.
2. The very next screen says, first and in plain words, that the product or feature is not available yet, why the person is seeing this, and what they can do: leave an email for a named purpose with proper consent, or leave. Nothing sits between the click and that screen: no form, no loading trick, no plan to pick.
3. No card or payment fields, no order confirmation, no invented reviews, user numbers or scarcity.
4. The click is counted without storing anything on the device, or after consent.
5. The test ends when the sample on the card is reached. Then the door comes down or becomes a plain waitlist.

Which version to draft:

- **Recommended:** a label that is true before the click: "Notify me", "Join early access", or "Coming soon" next to the planned price. It measures nearly the same interest and leaves little to argue about.
- **The founder prefers a normal label, or "Buy" next to a price:** draft it, always with the reveal screen from `assets/honest-wording.md`. For consumers, first state the risk that remains: with a price and a "Buy" button the page may count as an invitation to purchase, and telling people afterwards does not certainly cure a misleading first impression (Directive 2005/29/EC, Art. 5 to 7 and Annex I nos. 5 and 6). Record who decided in `startup/decisions.md` and put the page on the list for the lawyer. Do not call this version lawful, and do not call it illegal.

A feature door inside an existing product follows the same five rules, and the reveal must not suggest that a paid plan already includes the feature.

Reviews, numbers, scarcity and comparisons on the test page go through `honest-marketing`. Forms and consent wording go through `consent-and-forms`.

Before you hand the text over, open the articles it depends on for the customers' country, through the links in the reference or `references/official-sources.md`, and write the page and the day on the test card.

Done when: the page or offer text passes the checklist in the reference, each legal point has its source and day, and open legal questions are listed for a lawyer.

### 5. Run it and log raw numbers

The agent does not run the test. Help the founder prepare, then record as the test goes:

- how many people saw the offer, and through which channel,
- for a fake door: views, clicks, and how many took the step after the reveal, as three separate numbers,
- how many of those were friends or family,
- how many paid, signed or committed, and what exactly they committed,
- who said no, and who agreed to say why.

No changes to price, page or audience during the test. A change starts a new test with a new card.

### 6. Read the result

Load `references/reading-results.md`. Run both tools with the real numbers (see Tools): the calculator with `paid=` filled in and `done=1`, and `read_result.py` for the range of rates that fit and the result without friends.

State the reading in the first sentence, using the thresholds on the card and nothing else:

- At or above "go": go on to the next, larger commitment. Not "validated".
- Below, and the test was small: talk to those who said no, then a larger test. The threshold stays.
- Below in a test large enough to tell: change one thing or stop, as the card says.
- Reached only with friends: not reached.
- The signal was weaker than money (sign-ups, fake-door clicks): say what share must convert to payment and test that next.

Before any new test, the founder talks to at least three people who said no. Their reasons decide what changes.

Write `startup/validation/result-01.md` (copy `assets/result-and-verdict.md`) and append the verdict to `startup/decisions.md`.

### 7. If the verdict is "change" or "stop": the decision tree

Load `references/go-change-stop.md`. Run the pivot-or-stop tree with the founder's answers (see Tools). Its first question is about cash, and it comes first for a reason: a company that cannot pay what it owes has statutory duties and short deadlines in many countries. If the answer is no, stop the validation work, say that an insolvency or restructuring lawyer is needed this week, and point to `exit-or-shutdown`. The tree sorts the situation; the lawyer decides it.

Otherwise:

- Find which of four things failed: the problem, the group, the solution, the price. Change one, never two.
- Write the thesis in one sentence without the product's name. If the founder still believes it and has evidence, the solution changes and the thesis stays.
- A third change in six months without new customer conversations is avoidance. Say so.
- The last test has a date, a threshold, a budget that leaves money for closing, and an outside witness. If it misses, the founder stops. Stopping is a legitimate result.

### 8. If the verdict is "go": check the evidence to build

Run the build scorecard (see Tools). Answer "yes" only where there is proof: a name, a transfer, a note. Under 50% it is too early. From 50% to 79%, each "no" becomes a task of a week or two, starting with money and first users. At 80% or more, build one path for five named people and hand over to `mvp-scope`.

Whatever the score, the question that justifies building is the one a manual version cannot answer: can this be done fast, cheaply and for many people?

## Tools

Run every command from this skill's folder. If Python is unavailable, read `tools/<id>.json` and follow it by hand.

| Command | Use |
|---|---|
| `python3 scripts/cookbook_tool.py run honest-validation target=2500 price=50 reach=1000 test=40 paid=0` | before the test: customers needed, share who must buy, the threshold for this test size, the chance a sound idea scores zero. After the test: the same with `paid=` set to the result and `done=1`, so that zero payments read as a miss and not as a plan |
| `python3 scripts/read_result.py --plan --needed 5` | test sizes for a needed rate, in percent |
| `python3 scripts/read_result.py --shown 40 --paid 3 --needed 5 --friends-shown 10 --friends-paid 2` | the range of true rates that fit the result, how surprising it is, and the result without friends. `--signal "email sign-ups"` when the count is not money |
| `python3 scripts/cookbook_tool.py run pivot-or-stop answers=1,1,2` | decision tree: cash, problem, return, will. Run with fewer answers to see the next question |
| `python3 scripts/cookbook_tool.py run time-to-build-mvp answers=y,y,n,p,y,y,n,p` | scorecard: eight pieces of evidence to have before building (`y` yes, `p` partly, `n` no) |

`read_result.py` uses the standard library only, makes no network calls and writes nothing. Always pass the founder's own numbers and say which inputs were defaults. The calculator's "chance of zero" assumes the people in the test are typical of the whole group. Friends are not.

## Output

```text
startup/validation/
  assumptions.md        five assumptions, evidence, status, which is tested first
  test-card-01.md       belief, test, size, dates, go / change / stop thresholds, distortion, witness
  result-01.md          raw numbers, tool outputs, reading, what those who said no told us, verdict
  (test-card-02.md ...  one card per test. A card is never edited after the test starts)
startup/decisions.md    one dated entry per verdict
```

Outline of `result-01.md`:

1. The card's thresholds, copied unchanged
2. Raw numbers: shown, by channel, friends, committed, what they committed
3. Calculator and `read_result.py` output
4. Reading in one sentence, by the card
5. What at least three people who said no told us
6. What distorted the result
7. Verdict: go, change one thing (which), or stop. Date. Who decided. Who witnessed
8. Next step with a date: larger test, new card, build scorecard, or closing steps

## Quality bar

- Was the threshold written, dated and sent to an outside person before anyone saw the offer?
- Does the threshold come from the founder's revenue goal, price and reach, and not from a benchmark?
- Can the chosen test fail, and does it cost the customer something?
- Did you ask the customers' country and whether they are consumers before advising on pre-orders, deposits or sign-ups?
- If there is a fake door: does the very next screen say the product is not available yet, are there no card fields, and did you tell the founder openly that users must not be deceived and which risk remains?
- For every other test: does the page say what exists today before the click?
- Did you open the articles the page depends on for the customers' country, and note the page and the day?
- Did you say in your reply that a lawyer has to check the page before it goes live?
- Were both tools run with the real numbers, and are friends counted separately?
- Is the reading in the first sentence and taken from the card?
- Does the word "validated" appear nowhere as a conclusion?
- Did the founder talk to people who said no before changing anything?
- If cash is short, did you send the founder to a lawyer before anything else?
- Is there a decision entry with a date and the next step?

## When to bring in a specialist

- **An insolvency or restructuring lawyer, this week**, when the company cannot pay its bills on time or will not be able to within three months. In Germany the managers of a company must file without culpable delay and at the latest three weeks after it becomes unable to pay, six weeks after over-indebtedness ([§ 15a(1) InsO](https://www.gesetze-im-internet.de/inso/__15a.html)). Other countries have their own deadlines and personal liability rules: `exit-or-shutdown` lists them. Bring a list of debts with due dates, assets, six months of bank statements and the latest accounts.
- **A lawyer who knows consumer and e-commerce law**, before taking pre-orders or deposits from private people, before running paid ads to a page with a price, before a fake door that shows consumers a price and a "Buy" button, and before any test in a regulated field. Bring the page text, the countries, the price, the delivery date, the refund terms and how money will be held.
- **An accountant or tax adviser**, before the first payment arrives: whether the founder may take money without a registered business, how to invoice, and whether VAT applies to a deposit. `company-formation` and `startup-taxes-europe` prepare this.
- **A data protection lawyer**, when the test collects more than an email address and a first name, or uses tracking on visitors.
- **Other founders**, for the stop decision. An outsider who has closed a project before sees what the founder cannot. A peer group such as Japonics' [Founders Dojo](https://japonics.io/startups/founders-dojo), or any founder circle, is the right place to bring the test card and the result.

## Related skills

- `customer-interviews`: when the problem is still assumed, and for the conversations with people who said no
- `startup-ideas`: when the verdict is "look for another problem"
- `landing-page`, `waitlist`: building the page the test uses
- `honest-marketing`: reviews, numbers, scarcity and claims on the test page
- `consent-and-forms`: the email form after the reveal, its consent wording and proof
- `payments-europe`: taking a deposit or pre-order properly
- `pricing`: choosing the price the test shows
- `cookie-consent`, `web-analytics`: measuring visits without breaking the consent rules
- `terms-of-service`, `privacy-policy`: the documents a page that takes money or emails needs
- `mvp-scope`: after "go" and a build scorecard of 80% or more
- `runway-and-unit-economics`: how much cash the remaining tests may use
- `exit-or-shutdown`: when the verdict is stop, or cash is short
- `founder-wellbeing`: stopping is hard, and delay has a cost

## Sources

Built on three articles of the [Japonics Startup Cookbook](https://japonics.io/startups/cookbook), where the same tools run in the browser: [Validation without fooling yourself](https://japonics.io/startups/cookbook/honest-validation), [Is it time to build an MVP](https://japonics.io/startups/cookbook/time-to-build-mvp) and [Pivot or stop](https://japonics.io/startups/cookbook/pivot-or-stop).

The method draws on research into founders trained to test hypotheses (Camuffo and colleagues), on Y Combinator's teaching about launching early, doing things by hand and pivoting (Michael Seibel, Dalton Caldwell, Paul Graham, YC's essential advice), retold in our own words and adjusted for Europe, and on the EU's consumer and e-privacy law as published on EUR-Lex. The full list with what each source gave is in `references/sources.md`. Japonics builds software for startups, so it earns when founders build. This skill tells founders not to build until the evidence is there.
