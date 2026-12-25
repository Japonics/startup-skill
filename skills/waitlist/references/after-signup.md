# After the sign-up: numbers, the first 20, the end

Checked on 24 December 2026. Examples are made up unless a source is named.

## Contents

1. The numbers worth reading
2. Reading them without fooling yourself
3. Talk to the first 20
4. Reading the answers
5. Keeping the list warm, lawfully
6. The end date
7. At launch
8. A worked example

## 1. The numbers worth reading

| Number | How to get it | What it tells you | What it does not |
|---|---|---|---|
| Confirmation rate: confirmed sign-ups divided by all sign-ups | The handler's counts, or the tool's | Whether real people with working mailboxes sign up, and whether the confirmation email arrives | Nothing about demand |
| Share who answered the question | Confirmed entries with an answer | Whether the question is easy and the problem is on their mind | |
| Source mix | Sign-ups, and later conversations, by source | Where the people who talk to you come from. Judge sources by conversations, not by sign-ups | |
| Reply rate to the personal email | Replies divided by personal emails sent | Whether the problem is real enough to spend two minutes on | |
| Conversations booked | Count | Urgency | |
| Pre-payments or signed orders | Count | Demand | |
| Unsubscribes and complaints after each email | Count | Whether what you send matches what you promised | |

The cookbook's calculator turns four of them into the ratios that matter:

```bash
python3 scripts/cookbook_tool.py run waitlist visits=400 signups=48 talks=9 paid=2
```

It reports sign-ups willing to talk, visitors who signed up, sign-ups who paid and visits needed for one conversation, with a verdict. Its thresholds (20 sign-ups, 10%) are the cookbook's rule of thumb and say so; they do not come from research.

Visits: take them from the hosting provider's request statistics or a cookieless analytics tool (`web-analytics`). If there is no count, leave the field at zero and say that the visit-based ratios are unknown. Do not add a tracking script to fill in one number.

Read the numbers once a week, on the same day, and write them into `log.md` with the date. Daily checking changes nothing except the founder's mood.

## 2. Reading them without fooling yourself

- **Subtract friends, family and fellow founders** before any percentage.
- **Small numbers swing.** With 15 sign-ups, one person is seven percentage points. State the count next to every percentage and avoid conclusions below about 20 confirmed sign-ups.
- **A low confirmation rate has two causes.** Either the email lands in spam (test with three mailbox providers, check SPF, DKIM and DMARC) or the sign-ups are bots and mistypes. Fix the first, do not worry about the second: that is double opt-in working.
- **A high sign-up rate from one post is about the post.** Look at whether those people reply.
- **Paid traffic and prize draws inflate the top of the table and nothing below it.**
- **Silence is a result.** Forty sign-ups and no replies to a personal email means the topic interests people and the problem does not hurt. Say so to the founder first, then show the numbers.
- **The list is not the market.** It is the people one message reached.

What to conclude, and what not:

| You see | It may mean | Next step |
|---|---|---|
| Few visits | Nobody has seen the page | A distribution problem, not a verdict on the idea. Post where the readers are; write to people directly |
| Visits, few sign-ups | The promise is unclear or not wanted | Rewrite the headline (`landing-page`), test on five people |
| Sign-ups, few confirmations | Delivery problem or junk sign-ups | Check delivery first |
| Confirmations, few replies | Interesting, not painful | Ask a different question; talk to the few who replied; consider a narrower reader |
| Replies, few conversations | The ask is too big, or the timing is wrong | Offer a written exchange; ask one question at a time |
| Conversations describing the same problem | A real pattern | Compare with what you planned to build |
| Conversations describing a different problem than yours | The list changed your product | Follow it |
| Someone pays or signs | Demand, from one person | Find out exactly why, and look for people like them |

## 3. Talk to the first 20

The purpose of the list is the conversations. Write to every person, by hand, within a few days of their confirmation. After a month of silence hardly anyone remembers what they signed up for.

**The email.** Use the personal follow-up in `assets/texts.md`. Quote a part of their own answer, ask for 15 minutes with two concrete times, and offer the alternative of one sentence in reply. The consent they gave covers this message because the form said it would come.

**Why by hand.** Paul Graham's point about the earliest users: they are recruited one at a time, and the attention they get is something a larger company cannot match. A waitlist of forty is small enough to treat every person as an individual. An automated drip sequence to forty people throws that away.

**The conversation.** Fifteen minutes, their problem, their past. The five questions Eric Migicovsky gives in his Startup School talk are a good skeleton:

1. What is the hardest part about [the thing]?
2. Tell me about the last time that happened.
3. Why was that hard?
4. What, if anything, have you done to solve it?
5. What do you not love about the solutions you have tried?

Do not pitch. Do not ask whether they would use or pay for the product. Take notes in their words. His advice for choosing whom to serve first: get numbers on what the problem costs them today, how often it happens, and whether they have the budget and the authority to fix it. The `customer-interviews` skill covers the method in full.

**Where notes go.** In the interview files or the CRM, linked to the person, not in the waitlist table. Tell the person you are taking notes. Notes about a named person are personal data: keep them where access is limited and delete them with the rest when they ask.

**After twenty.** Stop and read all the notes in one sitting. Count how many described the same problem in their own words. That count, not the size of the list, goes to `idea-validation`.

**When there are only six.** Talk to all six. Then find the next people directly, in the places the six came from, instead of waiting for the form.

**Talking to other founders.** Whether to build on a thin signal is a judgement call that is easier with people who have made it before. If the founder has no such circle, a peer group of founders is a reasonable next step; Japonics runs one, Founders Dojo (https://japonics.io/startups/founders-dojo), small online circles of founders from across Europe without direct competitors. Japonics has an interest in mentioning it.

## 4. Reading the answers

Put all answers to the form's question in one document, without names, and read them together:

- **Their nouns.** The words they use for the problem and for today's solution. These go into the headline and the problem section of the page.
- **Today's solution.** Spreadsheet, paper, a competitor, a person, nothing. "Nothing" from most people often means the problem is not felt.
- **Clusters.** Do they describe one problem or five? One is a product. Five is a topic.
- **Who answers at length.** Usually the people with the problem. Note what they have in common.

Do not paste answers with names or email addresses into an AI tool or a shared document. Strip the identifiers first.

## 5. Keeping the list warm, lawfully

Between sign-up and launch the consent covers what the form said: news of the launch and the request for a conversation. Within that:

- A short progress note when something real happened ("the pilot starts with three practices on 3 March") is defensible as launch news if it is rare and about the product. A monthly letter with tips and links is a newsletter and needs the newsletter consent.
- Every message carries the sender's details and the way to leave.
- If the plan changes materially, such as a different product or a much later date, tell people and let them choose again. The EDPB's view is that consent does not stretch to processing that has changed considerably (Guidelines 05/2020, para 110).
- A reply from a person starts an ordinary correspondence. Answer it as such.

## 6. The end date

Set when the list was designed (`design.md`, section 2). On that date, write in `startup/decisions.md`: the numbers, what the conversations said, and one of three decisions.

- **Build.** The result named in advance was reached: conversations describing the same problem, or pre-payments.
- **Change.** People have a problem, but a different one, or a different kind of customer answered. Rewrite the page and run a second, shorter round.
- **Stop.** Few replies and no pattern after real effort to reach the right people. Tell the list honestly that the product will not be built, and delete it.

Extending the date once is reasonable if distribution was the problem. Extending it twice is avoiding the decision. Say so.

If the list ends without a product: one last email saying so, then delete the entries. The proof of consent stays for its retention period.

## 7. At launch

1. Send the launch email (`assets/texts.md`) to confirmed entries with waitlist consent. In batches if the list is in the thousands; see `domain-and-email` on bulk sending.
2. Honour whatever was promised: the early price, the pilot place. Match by the confirmed email address.
3. The waitlist purpose is now finished. Delete entries without newsletter consent, or let the retention job do it. People with newsletter consent stay on the newsletter only.
4. An account created by a person from the list is a new relationship with its own basis (the contract) and its own privacy information.
5. Update the privacy policy: the waitlist section goes, or is marked as closed.

## 8. A worked example

Made up. Two founders, software for dance schools, a six-week list ending 28 February. Named in advance: "build" means at least eight conversations and one pre-payment.

- Week 6: 400 visits (host statistics), 61 sign-ups, 48 confirmed (79%), 31 with an answer, 3 friends subtracted.
- Personal emails to 45 people within three days of each confirmation. 17 replies (38%). 9 conversations.
- Seven of nine describe the same thing: keeping track of classes made up after an absence. Nobody mentions the timetable, which the product was meant to be about.
- Two schools pay upfront for three months of a make-up tracking module, with a written delivery date and refund terms.
- Source mix of the nine conversations: six from one Facebook group for studio owners, two from a newsletter, one direct. The paid ad brought 14 sign-ups and no conversation.
- Decision on 28 February: build, but the tracking module, not the timetable. The page is rewritten in the schools' words. The ad is stopped.

The list changed the product. The number 61 had nothing to do with it.
