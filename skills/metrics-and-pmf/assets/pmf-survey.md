# Product-market fit survey: [product]

Translate into the customers' language. Keep the first question and its three answers as they are.

## Who is asked

Active users only: [definition, for example "used (key action) at least twice in the last two weeks" or "paying customer for at least one month"].
Not asked: people who signed up and did not use it; people who left (they get a call); anyone surveyed before.
Asked: [in the product, after sign-in / on a call / by e-mail only to people who agreed to such messages: country rule read at (page, day)] · Dates: [from, to] · Sent to: [n] · Answered: [n]

## Message

In the product. By e-mail this text can be advertising, also towards customers (Germany: § 7 UWG; Poland: Art. 398 of the electronic communications act). See `consent-and-forms` first.

> Hello [name], I am [founder], and I would like four short answers about [product]. It takes two minutes. The answers go to me and are used only to decide what we build next. [If answers are linked to you: they are stored with your name in (tool) and deleted after (period).]

## Questions

1. How would you feel if you could no longer use [product]?
   - Very disappointed
   - Somewhat disappointed
   - Not disappointed
2. What type of people do you think would most benefit from [product]?
3. What is the main benefit you receive from [product]?
4. How can we improve [product] for you?

## Results

| Answer | Count |
|---|---|
| Very disappointed | |
| Somewhat disappointed | |
| Not disappointed | |
| Total | |

From `python3 scripts/cookbook_tool.py run product-market-fit total=... very=... began=... stayed=...`:
Share "very disappointed": [x%] · 95% range: [a% to b%] · Does the range contain 40%? [yes: nothing is settled / no]

State it as: "[n] of [n] active users answered 'very disappointed' ([x]%, range [a]% to [b]%), surveyed [dates]."

## Reading the answers

Who the "very disappointed" are (question 2, their words): [ ]
Why they value it (question 3, "very disappointed" only): [ ]
"Somewhat disappointed" who name the same main benefit, and what holds them back (question 4): [ ]
Set aside: "not disappointed", and "somewhat disappointed" who value something else.

## Limits to state with the result

Sample size and range · who did not answer · asked by the founder or anonymously · one person per customer or several · the 40% mark is a rule of thumb.
