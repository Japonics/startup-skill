# Reading the result

Load this in step 6. The card decided what the result means before the test ran. This page is about applying it without bending it, and about what a small number can and cannot say.

## Order of work

1. Copy the thresholds from the card into the result file, unchanged.
2. Write the raw numbers: shown, by channel, how many were friends, how many committed, to what.
3. Run the calculator with `paid=` set.
4. Run `read_result.py` with the needed rate from the calculator.
5. Write the reading in one sentence, by the card.
6. Talk to at least three people who said no. Add what they said.
7. Write the verdict and the next step.

Steps 5 and 6 are in that order on purpose: the reading is fixed by the numbers, and the conversations decide what happens next, not whether the threshold was met.

## The two tools

```bash
python3 scripts/cookbook_tool.py run honest-validation target=2500 price=50 reach=1000 test=40 paid=2 done=1
python3 scripts/read_result.py --shown 40 --paid 2 --needed 5 --friends-shown 8 --friends-paid 1
```

The calculator gives the verdict against the threshold. `read_result.py` adds:

- **The range of true rates that fit the result.** For 2 of 40 it is about 1.4% to 17%. The plan needed 5%. So the result is compatible with a plan that works and with one that falls well short.
- **How surprising the result is.** For a result below the threshold: how often a sound idea would do this badly. For a result at or above it: how often an idea half as good would do this well. For 2 of 40 the second figure is 26%, which is why "threshold reached" at this size means "go on to a larger step" and not "proven".
- **The result without friends.**

## Reading table

| Result | What it means | What to do |
|---|---|---|
| The whole range is above the needed rate | strong for a small test | go on. Every payment is a commitment: deliver or refund |
| At or above the threshold, range includes lower rates | encouraging, not proof | go on to the next, larger commitment: more people, a second month, a bigger group |
| Below the threshold, range still includes the needed rate | the test cannot tell | do not move the threshold. Talk to those who said no. Run a larger test or change one thing |
| Zero in a small test | a sound idea does this sometimes: the tool says how often | enlarge the test before changing anything |
| Zero or far below in a test large enough that the whole range is under the needed rate | a no for this offer, group and price | change one thing or stop, as the card says |
| Threshold reached only with friends | not reached | repeat with strangers |
| The count is sign-ups, clicks or replies | interest, not purchase | state how many must convert, and test that |
| Somebody paid, below the threshold | real, and not enough | talk to the ones who paid and the ones who did not. What separates them is the next group to test |

"Large enough" has a meaning here: the 95% range shown by the script lies entirely below the needed rate. For a needed rate of 5%, zero payments from about 75 typical people does it, and so do 3 from 300.

## Why small tests are stubborn

With a threshold of 2 in 40, one person moves the result from fail to pass. No arithmetic removes that. What it implies:

- Do not celebrate a pass by one. Do not mourn a miss by one.
- Decide the size of the next test from the range, not from the mood.
- Several small tests of the same offer with the same kind of people may be added together. Tests of different offers may not.

## What distorts a result

Write down which of these applied. If one did, say how the reading changes.

| Distortion | Effect | Correction |
|---|---|---|
| Friends, family, colleagues in the sample | they pay out of kindness | count them separately. Read the result without them |
| People from the interviews | they already said the problem matters | fine as first customers, weak as a sample. Add strangers next |
| The founder sold in person, the plan is to sell online | personal effort inflates the rate | the next test uses the planned channel |
| A discount, a give-away or "founding member" price | measures the deal | test at the real price |
| The offer changed mid-test | two half-tests | start again with a new card |
| A holiday week, a deadline in the customers' trade | fewer replies | note it. Extending the date is allowed only if the card said so in advance |
| Counting page views as people | inflates "shown" | count individuals reached, or unique visitors, and say which |
| Money taken without clear terms | refunds later, or a dispute | terms first: see `legal-tests-europe.md` |

## Talking to the people who said no

This is where the next test comes from. Ask, in the manner of `customer-interviews`, about what they did and not about what they think of the offer:

- What did you do about (the problem) since we spoke?
- What made this not worth it right now?
- What are you paying for today that does part of this?
- Who in your organisation would have had to agree?

Sort the answers:

| They say | What failed | What to change |
|---|---|---|
| "It is not really a problem for us" | the problem, or the group | another group, or back to looking for a problem |
| "We already use (something)" | the solution's edge | what the existing thing does badly, or another group without it |
| "Not at that price" | price or payer | another way of charging, a smaller scope, or the person who holds the budget |
| "I would need to ask (someone)" | the wrong person | test with the decision-maker |
| "Maybe later" | urgency | find who has it now, or accept that it does not hurt enough |
| Silence | unknown | one polite follow-up, then count as no |

"Maybe later" is a no for the purposes of the card.

## Mistakes to refuse

- **Moving the threshold.** "Two is close to three" is how the card stops working. A new threshold needs a new test.
- **Changing the meaning of yes.** If the card said payments, sign-ups do not count.
- **Explaining away.** "Bad timing", "wrong crowd", "they did not understand": each may be true and each is a reason for a new test, not a reason to count this one as passed.
- **The word "validated".** A small test shows a result worth a larger step. Write what happened: "3 of 25 strangers paid €60".
- **Averaging in hope.** Twelve interested replies and no payments is zero payments.

## Worked example (made up)

Card: go if at least 3 of 25 named shop owners sign and pay €60 by 14 March. Needed rate 10%.

Result: 25 shown, 4 paid. Of the 25, 6 were acquaintances, and 1 of those paid.

- Calculator: threshold 3, reached.
- `read_result.py --shown 25 --paid 4 --needed 10 --friends-shown 6 --friends-paid 1`: range about 6% to 35%. An idea half as good would do this well about 3% of the time. Without acquaintances: 3 of 19, threshold 2, reached.
- Reading: "Go, by the card, and it holds without acquaintances. The range still includes rates below 10%, so the next step is a larger group, not a product."
- Those who said no (5 spoken to): three already pay an agency that includes this, two said the price was fine and the timing was not.
- Next: manual service for the four, and the same offer to 40 owners who do not use an agency, by 30 April.
