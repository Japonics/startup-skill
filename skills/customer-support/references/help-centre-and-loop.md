# Help centre, feedback into the product, numbers

Load this at step 7 and step 8.

## 1. The first ten articles

They come from real questions, not from the menu of your product.

1. Take the last 50 to 100 messages (or your sales calls and test sessions if there are none yet). One line each, no personal data: "what did they want to do?"
2. Group them. Count. The largest ten are candidates.
3. Strike out those that a change on the screen would answer. An article is second best.
4. Add what people need before trouble starts, even if nobody asked: how to cancel, how to get data out, how to reach you, how payment and refunds work.
5. Write them, let one person who had the question try, correct.

A usual first ten, to compare with your own list: first step to the first result; import; invite and remove a colleague; sign-in problems; invoices and payment details; change plan; cancel and refund; export and delete data; what to do if it is down; how to contact us and when.

**One article:** the title is the question in the customer's words. The first sentence is the answer. Then the steps, each with the name of the button exactly as on the screen. What you should see at the end. What to do if not. Date of the last check. Text before pictures: screenshots age, are invisible to screen readers and need an alternative text.

Findable from the product at the place where the question comes up, without signing in, in every language you sell in. A page that nobody can keep up to date is deleted. Each release has the line "which articles change?".

What the help centre says is part of what a customer may expect. It must agree with the terms and the price page: `legal-docs-audit`.

## 2. Back into the product

Every closed ticket gets a topic from a list of ten to fifteen, and one mark: *should not have been necessary*. In 20 minutes a week, in the customer round of `onboarding-and-retention`:

1. The three topics with most tickets, and one real sentence for each.
2. For the first: fix, change the text on the screen, write an article, or accept. One owner, one date.
3. Tell the customers who reported it when it is done. It costs one sentence each and is what they remember.
4. Mistakes in replies or by the bot: what was wrong, was the customer told?

Weigh by harm and by fit, not by count alone. Five reports from customers you want to have more of count for more than twenty wishes from people who will leave anyway. A wish list for the product is material for `mvp-scope` and `customer-interviews`: the ticket says what, a talk says why.

## 3. Few numbers

```bash
python3 scripts/support_stats.py tickets.csv --since 2027-01-01 --now 2027-02-01 --target-hours 24
```

| Number | Good for | How it deceives |
|---|---|---|
| First reply: median, nine of ten, slowest | is the promise kept? | falls if automatic receipts count. The slowest one is the customer who tells others |
| Open by age | what has been forgotten | closing to tidy up |
| Topics | where the product costs work | too many tags, free text |
| Same customer, same topic again within 14 days | was it really solved? | people who give up do not write again |
| Tickets per 100 active customers | does support grow slower than the company? | hidden contact page |
| Deadlines met | the law | wrong or missing type |

Leave out until you need it: satisfaction scores, tickets per person per day, average handling time. The last two reward short, bad answers and are monitoring of employees. Asking for a rating by e-mail counts as advertising in Germany: `onboarding-and-retention` has the reason. With under twenty tickets in a period read each of them.

Do not reward the team for few tickets. A sudden fall can mean that the form is broken: send yourself a test every week.

## 4. First hire for support

When founders spend more than about a day a week each on it for two months (a rule of thumb), and the answers are written down well enough to hand over. Start with a part-time person who writes well and is curious about the product. They get the triage table, the limits, and an hour a week with a founder. See `first-hire`. An outside service needs a data processing agreement, your templates and a founder who reads a sample each week.
