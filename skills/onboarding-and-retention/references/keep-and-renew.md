# Keeping customers: signals, weekly round, renewals, payments, and when to part

Load this at step 7 and step 9. How to build and read a retention table is in `metrics-and-pmf`.

## 1. Signals that somebody is drifting

Pick three or four that you can see today. Each has a first move, otherwise it is only a worry.

| Signal | Often means | First move |
|---|---|---|
| Not at first value when the window ends | set-up is stuck | offer to do the blocking step together this week |
| Used weekly, now two weeks of nothing | season, holiday, new person, another tool | one short personal question |
| Only one user left of several | the team went back to the old way | ask the user lead what the others do instead |
| Your contact left the company | you must sell again | write to the buyer within days, offer a new start for the successor |
| Same problem reported three times | trust is going | the founder calls, with a date for the fix or an honest no |
| Export of all data, questions about notice periods | they are leaving or being careful | answer fully and fast, then ask |
| Payment failed twice, no answer | card, cash or silent exit | see section 4 |
| Very quiet, pays every month | not asleep but forgotten | tell them. A customer who finds out later that they paid for nothing feels cheated |

Signals are guesses. Check them against the customers who really left: how many showed the signal, and how many who showed it stayed? With under thirty customers do not compute a "health score". Know them.

Writing to somebody because the system noticed they stopped coming: say what you want, not what you watched. "Is the weekly report still useful?" and not "I see you have not logged in since 3 March".

A quiet consumer is a marketing case in the strict countries. Personal check-ins by e-mail are for customers with a running contract and about that contract.

## 2. The weekly round, 30 minutes

Use `assets/weekly-customer-round.md`. Same day each week, all founders, no presentation.

1. Every new customer until first value: where they are, what is next, who does it.
2. Signals since last week: a name in the room, a move, an owner. In the file, an internal id.
3. Renewals and notice dates in the next 90 days.
4. Who left: the reason in their words.
5. One thing to change in the product because of points 1 to 4.
6. One customer who is happy: what do they do that others do not? Ask for permission before using their story (`honest-marketing`).

From about fifty customers, look one by one only at new, large, renewing and drifting ones.

## 3. Renewal calendar

A row per contract: customer id, start, term, renewal date, **last day to give notice**, reminder to be sent on, promised price, named result, contact on their side, status.

- **Business contracts:** 90 days before the last notice day, ask yourself whether they got the result they signed for. 60 days before, send a one-page review: result against the kickoff sentence, what comes next, the terms of the renewal in plain figures. An open "no" at day 60 is better than a dispute after a silent renewal. (Periods are rules of thumb: move them to fit the notice period.)
- **Do not rely on the customer forgetting.** Money from forgotten renewals comes back as refund demands, card disputes and bad reviews.
- **Price changes** go out before the last notice day, with the old price, the new one, the date and the way out. Whether you may change the price at all is in the contract and the law: `pricing`, `terms-of-service`.
- **Consumers:** several countries prescribe the reminder and its timing. The table is in `references/cancellation-and-win-back.md`.

## 4. Failed payments

Most failed payments are expired cards and empty accounts, not decisions. The mechanics (retries, authentication, direct debit) are in `payments-europe`. The customer's side:

1. Tell them at once what failed, the amount, until when access continues, and one link that works on a phone. No blame, no legal language.
2. Second message a few days later, from a person, with the way to end the contract as visible as the way to pay.
3. Restrict before you delete: read-only and export stay open for a stated period. Write that period into the terms.
4. Then end it according to the contract, confirm in writing, and say what happens to the data.
5. Do not start the subscription again by charging a new card later.

Collecting an unpaid debt from a consumer, default interest and reminder fees follow national law. Ask a lawyer before you add any fee. For business invoices see `b2b-contracts`.

## 5. When to stop serving a customer

Reasons that hold: they abuse people in the team; they want a different product and pay for this one; serving them costs more than they pay, month after month, after you have said so; they use the product unlawfully.

Before you decide: have you told them plainly what has to change, and by when? Is it the customer, or is it a promise you made and did not keep?

How to part:

1. **Read the contract:** term, notice, reasons for ending it. A fixed-term contract normally runs to its end unless both agree or there is a serious reason.
2. **Consumers:** a term that lets you end an open-ended contract without reasonable notice, except for serious grounds, can be unfair (Directive 93/13/EEC, Annex point 1(g)). Give notice, return what is prepaid for the time after, and on request hand over the content they created (Directive (EU) 2019/770, Art. 16(3) and (4), applies when the customer ends the contract for a fault; do the same when you end it).
3. **Platforms with business sellers:** reasons on a durable medium at least 30 days before you end the whole service ([Regulation (EU) 2019/1150](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32019R1150), Art. 4(2), with exceptions in 4(4)). Look on that page whether it is marked "in force": if not, ask the lawyer what replaced it.
4. **You host content and act because of that content:** a clear statement of reasons is owed (Digital Services Act, Regulation (EU) 2022/2065, Art. 17). See `customer-support`.
5. **Not because of who they are.** Refusing or ending a service because of sex, ethnic origin, disability, religion or a similar ground is discrimination under national law. Write down the real reason at the time.
6. Tell them in one message: that it ends, when, why in one sentence, how to take their data, what they get back, who else might suit them. Then do exactly that.

A lawyer reads the message first if the contract has a fixed term, the customer depends on you for their business, or they have threatened to sue.
