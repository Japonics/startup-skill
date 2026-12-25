# Designing the waitlist: what to learn, what to promise

Checked on 24 December 2026. Examples with companies are made up unless a source is named.

## Contents

1. What a sign-up is worth
2. Decide what to learn, before building
3. The honest promise
4. The one question
5. Five elements and not one more
6. The price question
7. Where the sign-up came from, without a consent banner
8. Keeping bots out without tracking people
9. What Y Combinator's advice adds, and what Europe changes
10. Mistakes seen often

## 1. What a sign-up is worth

Leaving an email address costs nothing, so it proves little. The evidence grows with the effort the person makes:

| What the person did | What it tells you |
|---|---|
| Visited the page | The post or ad works |
| Signed up | The topic is interesting |
| Confirmed the address | It is a real person who reads that mailbox |
| Answered the question | They have something to say about the problem |
| Replied to your email | The problem is real for them |
| Came to a conversation | The problem is urgent |
| Paid upfront, or signed an order | There is demand |

A waitlist is a way to find people to talk to. It is not validation, and a large number on it is not a reason to build. Say this to the founder at the start, because the number is pleasant and the temptation to read it as demand is strong.

## 2. Decide what to learn, before building

Write three things into `plan.md` before any form exists. Decided afterwards, they bend to fit the result.

1. **The question the list should answer.** One of: do people with this problem exist where I can reach them; which words do they use for it; which kind of customer cares most; will anyone commit time or money.
2. **The end date.** For example six weeks from going live. A list without an end becomes a reason not to decide.
3. **The result that means "we build", "we change" or "we stop".** In conversations booked and pre-payments, not in sign-ups. The cookbook's rule of thumb, which is its own and not from research: fewer than 20 sign-ups say almost nothing either way, and about one in ten sign-ups agreeing to talk is a sign worth following.

Also decide who is not counted: friends, family, other founders being kind. Subtract them before working out any percentage.

## 3. The honest promise

The page says what the person gets for their address and when. Each promise is also the scope of the consent, so it has to be exact.

| Works | Why | Does not | Why |
|---|---|---|---|
| "I will write once when it opens, and once this week to ask for a 15-minute call." | Says what arrives and how often | "Stay in the loop" | Could mean anything |
| "We are taking five practices in March. If you are one of them I will call you." | True limit, from the team's time | "Only 50 spots left" on a counter | Invented scarcity; towards consumers a false time or quantity limit is an unfair practice |
| "It is not built yet." | Sets the expectation | A screenshot of a product that does not exist, with no label | The person signs up for something that is not there |
| "Early sign-ups pay 10% less for the first year." | A concrete benefit you can honour | "Exclusive rewards" | Nothing behind it |

A benefit for people on the list is a promise the company must keep: note its exact terms in `plan.md` and hand them to `terms-of-service`.

Never write "Join 2,000 people waiting" when there are 40.

## 4. The one question

One question, open, about the past. Optional to answer.

| Ask | Because |
|---|---|
| "How do you handle this today?" | Shows the current solution and its words |
| "When did this last cost you time or money? What happened?" | A real event, not an opinion |
| "What have you tried so far?" | Shows effort already spent, the best sign of a real problem |

| Do not ask | Because |
|---|---|
| "Would you use a tool that...?" | Hypothetical; people say yes to be kind |
| "How much would you pay?" | Guesses, not behaviour. Use a price page instead (section 6) |
| "Which features do you want?" | Collects wishes, not problems |
| Name, company, phone, size, role, country, all at once | Each field loses sign-ups and collects data you have no purpose for |

This follows the rules for customer conversations that Y Combinator teaches (Eric Migicovsky's Startup School talk): ask about specific past events, not about a hypothetical future, and do not pitch. The form is the first sentence of a conversation, not a survey.

Data minimisation is also law: collect what is needed for the purpose and no more (GDPR Art. 5(1)(c)). If one more field is truly needed to qualify people, such as "practice or hospital?", make it a choice between two or three options and say why you ask. Do not ask anything that reveals health, beliefs or other special categories: a question like "which condition do you have?" turns the list into a file of health data and needs a lawyer.

## 5. Five elements and not one more

1. **One sentence of promise.** The headline; `landing-page` writes it.
2. **An email field.**
3. **One question.**
4. **What happens next.** "I will write this week and ask for a 15-minute call."
5. **Who is asking.** A name, the company's details, and the short line about the data with a link to the privacy policy.

Plus the consent box, which is part of element 2. The newsletter box is optional and only if there is a newsletter today. A newsletter that may exist one day needs no consent now.

## 6. The price question

Joel Gascoigne's account of starting Buffer (2011) is the classic case. His first version was two pages: what the product would do, and a form to leave an email address. People signed up and he talked to them by email. Then he put a third page in between, with plans and prices. Signing up now took one more click, and the plan a person clicked showed whether they were thinking of paying. Some chose paid plans, and only then did he build. He reports the first paying customer four days after launch. It is one founder's story, told by the founder.

To do the same honestly:

- Show the plans and prices you actually intend.
- When someone clicks a plan, say plainly that the product is still being built and that they are joining a list, and record which plan they clicked.
- Take no money without a clear delivery date and refund rules, and the legal documents for a sale. Pre-payment is strong evidence and a real contract.

## 7. Where the sign-up came from, without a consent banner

Knowing which post or community brought the people who later talk to you is worth having. It can be had without storing anything on the visitor's device, which is what would trigger the consent rule for cookies and similar storage.

| Signal | How it reaches the server | Stored on the device |
|---|---|---|
| Campaign parameters (`utm_source`, `utm_medium`, `utm_campaign`) | They are in the address of the page. The server that renders the page copies them into hidden form fields, or the handler reads them from the address the form was sent from | Nothing |
| Referring site | The browser's `Referer` header on the request. Keep only the host name; the full address can contain private details | Nothing |
| The page and button the sign-up came from | A hidden field with the path | Nothing |

Rules:

- Use your own links with parameters in every post, so that the source does not depend on the referrer, which browsers often shorten or drop.
- Store the source with the sign-up, delete it with the sign-up, and say so in the privacy policy. The usual basis is the company's legitimate interest in knowing which channels work; have the lawyer confirm it.
- Remembering the source across visits (so that a person who came from a post on Monday and signed up on Thursday is still counted to the post) needs storage in the browser, and that needs consent first. Without that consent, use only what the current visit shows. A less complete picture is the price of not asking.
- A script that copies the parameters from the address into the form in the browser stores nothing either, but check with `cookie-consent` before adding any script.

## 8. Keeping bots out without tracking people

A sign-up form attracts bots that enter other people's addresses. Each fake sign-up makes the company send an email to someone who did not ask, which harms that person and the sending domain. Layers, cheapest first:

| Layer | What it does | Privacy cost |
|---|---|---|
| Double opt-in | A fake sign-up produces one bare email and is deleted after a week | None |
| A trap field | A field hidden from people; bots fill it. The handler answers as if it worked and stores nothing | None |
| Rate limits | A few attempts per IP address per hour; one confirmation email per address per ten minutes | The IP address is used briefly |
| Same answer every time | The form never says whether an address is already on the list, so it cannot be used to test addresses | None |
| A minimum time | A form sent a second after the page loaded was not typed by a person. Needs the server to stamp the page | None |
| A proof-of-work or privacy-focused challenge | The browser solves a small puzzle; no profile of the visitor | Depends on the provider: read its terms, where it runs and whether it sets anything on the device |
| A captcha from an advertising company | Scores the visitor using data about them | Third-party data transfer and possibly storage on the device: needs the consent and privacy work it was meant to avoid |

Start with the first four; the reference handlers implement them. Add a challenge only when abuse actually happens, and then choose one that states that it sets no cookie and builds no profile, list it in the privacy policy, and make sure the form still works with a keyboard and a screen reader. The trap field must be hidden from assistive technology and skipped by the keyboard, or it catches blind users.

## 9. What Y Combinator's advice adds, and what Europe changes

From YC, as method:

- **A waitlist is one of many launches.** Kat Mañalac lists the "request access" launch among several ways to launch and argues for launching repeatedly, each time learning whether the description reaches the right people. Her examples of lists that grew through queue-jumping and referrals (she calls one of them an extreme case) show what virality can do for attention.
- **Build your own list of people.** She also tells of a founder who added everyone he spoke to about the company to an update list, by asking each one, and could later call on it. Asking each person is the same thing as consent.
- **Recruit the first users by hand.** Paul Graham: early users are won one at a time, and a big launch rarely decides anything ("Do Things that Don't Scale", 2013).
- **Ask about the past.** Migicovsky's rules, section 4.

These are views from people who have seen many startups, mostly in the United States. They are not measurements.

What changes in Europe:

- **Referral queues and "skip the line by sharing" are a poor fit.** They measure the wish to win, not need (the cookbook's point), and they push people to hand over friends' addresses or to post on your behalf, which brings marketing and unfair-practice rules with it. Attention gained that way is also not evidence.
- **Adding people to a list is not a favour you can do for them.** Each person consents themselves, per purpose, and you keep proof.
- **The first email cannot be a pitch.** The confirmation email goes to an unconfirmed address.
- **The market is smaller and split by language.** Forty confirmed sign-ups from Dutch physiotherapy practices can be a strong signal. Judge the number against the size of the reachable market, not against stories of forty thousand in a weekend.
- **Replies are in the person's language.** Write the follow-up in it.

## 10. Mistakes seen often

- **Bought traffic and prize draws.** Prize hunters sign up. The number grows, the knowledge does not.
- **Friends on the list.** Subtract them.
- **No end date.**
- **A month of silence.** A list cools quickly. Write within days.
- **Everyone added to the newsletter.** A different purpose needs its own consent.
- **A form tool chosen for its look, with single opt-in and servers nobody checked.**
- **A phone number field "for later".** No purpose now, more risk now.
- **Reading the list as a market size.**
