# First real value: what it is and how to see it

Load this at step 1 and step 2. It defines the moment, turns it into an event, and says how far the numbers can be trusted. Retention cohorts over months belong to `metrics-and-pmf`.

## 1. Find the moment

First value is the first time the customer gets the thing they paid for, not the first time they use the product. Ask: if you sat next to them, when would they lean back and say "good, that is done"?

| Product (made-up examples) | Looks like value, is not | First value |
|---|---|---|
| Invoicing for tradespeople | account created, logo uploaded | an invoice the customer's customer has paid |
| Booking calendar for clinics | calendar connected | a patient booked without a phone call |
| AI meeting notes | first recording | notes sent to somebody else |
| API for address checks | key generated | first successful call from the production system |
| Sensor with an app | device paired | the first alert that made somebody act |

Four tests. The definition must pass all:

1. **The customer would name it.** Take it from what they said when they bought, in their words.
2. **It can be seen.** An event, a record in the database, or a tick in a sheet after a call.
3. **It can happen early.** If the real result takes three months (a closed tax year), choose the earliest point after which the result is likely, and write that it is a stand-in.
4. **It is an outcome or a completed action, not a visit.** Logins, page views and "profile 100% complete" fail.

For a business customer write two moments: value for the **user** who does the work, and value for the **buyer** who signs the renewal ("the weekly report landed in my inbox without me asking"). Many contracts end because only the first one happened.

With fewer than ten customers, do not search the data for the moment. Ask each: "When did you first think this was worth it?" and "What had to happen before that?" Two or three answers in the same words are enough to start.

## 2. Write it down so two people count the same

> A [user / account] is activated when [event] has happened at least [n] times within [w] days of [sign-up / contract start].

Choose the window from the rhythm of the job: a daily tool a few days, a weekly job two weeks, a monthly job five or six weeks. Fix all three before looking at results. Moving the window until the rate looks good is the usual way to fool yourself.

Then list the steps on the way, at most five, each something the customer does. For each: what do they need in hand (a file, a password, a colleague's approval), and what can you do for them?

## 3. See it in the data

One row per event: `user, event, time`, and `account` for B2B. Internal ids, no names, no e-mail addresses. Five to eight events are enough: sign-up, each step, first value, the action that shows continued use, cancellation.

Under about thirty customers a sheet filled in by hand is better than an event pipeline: one row per customer, the date of each step, who helped, what got stuck.

```bash
python3 scripts/activation.py events.csv --key report_sent --steps data_imported,report_sent --window 7 --until 2027-03-01
```

How to read the result:

- **Rate and range.** Eight of twenty is 40%, and the true rate could be anywhere from roughly 22% to 61%. Report the count with the range.
- **Time to value** covers only those who reached it. If it falls because fewer slow customers arrive at all, nothing improved. Look at both numbers.
- **Steps.** The largest loss between two steps is the first thing to work on. Watch three people do that step before changing it.
- **Two groups.** If activated customers stay and others do not, you have found a good marker. You have not shown that pushing people to the event makes them stay: people with a real need do both. Pushing a click for its own sake moves the marker and leaves retention where it was.
- **If both groups stay equally**, the definition is wrong. Go back to section 1.
- **If activated customers leave too**, the value was real once and is not needed again. That is a product or segment question for `metrics-and-pmf` and `positioning`.

## 4. Tracking needs a lawful basis

Load this part before adding any event. Not reviewed by a lawyer.

| What you do | Rule | Practical result |
|---|---|---|
| Records the product needs anyway (an invoice was sent, a payment arrived) | GDPR only | Using them for onboarding is a purpose of its own. Name it and its basis in the privacy policy. Legitimate interests (Art. 6(1)(f)) is the usual candidate: write the balancing down |
| A script, SDK, cookie or local storage that stores or reads something on the user's device | ePrivacy Directive Art. 5(3): consent, unless strictly necessary for the service the user asked for | Product analytics is not necessary for the service in the ordinary case. Ask, or count on the server from records you already have. National exemptions for audience measurement are narrow: `cookie-consent`, `web-analytics` |
| Recording of sessions or screens | the same, and in France the CNIL's recommendation on session replay asks for prior consent, sees no exemption, and wants content masked: read it at [cnil.fr](https://www.cnil.fr/fr) | Avoid it. Ask the person to share their screen for ten minutes instead |
| Open-tracking pixels in e-mails | treated like cookies. The CNIL's recommendation on tracking pixels asks for consent, with a narrow exemption for deliverability in messages the person asked for | Switch opens off for onboarding e-mails. Measure what people do in the product |

Say it honestly in the privacy policy: which actions you record, tied to the person or not, for what (help new customers start, spot those who are stuck), how long, which vendor. "We may collect usage data to improve our services" is not enough. An objection under Art. 21(1) must work: decide who takes the person out of the list and how.

**Business customers' employees.** Their employer is the controller for most of what they do in the product, and you are the processor. Two consequences: using their activity for your own purposes needs a place in the contract and in the data map (`data-processing-agreement`, `data-map-and-vendors`), and a report to their manager shows totals for the account, not who logged in. Per-person activity handed to an employer is employee monitoring, with works council and labour law questions the customer must solve first.
