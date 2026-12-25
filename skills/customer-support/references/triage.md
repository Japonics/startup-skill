# Triage: what first, who decides, when to hand over

Load this at step 3. The filled-in table for the team is `assets/triage-table.md`.

## 1. Two questions, one minute

1. **What is it?** Pick one type: question, bug, outage, complaint, withdrawal or refund, billing, data request, data complaint, security report, content notice, legal letter, abuse, person in danger, feature wish, other.
2. **How bad is it if nobody acts today?** That is the severity. The loudness of the message is not.

A message can have two types. "Delete my account and give me my money back, the export has been broken for a week" is a data request, a withdrawal or complaint, and a bug. Record all three. The strictest clock wins.

## 2. Severity

| Level | Means | Examples | First answer (example, set your own) |
|---|---|---|---|
| S0 | somebody may be harmed, or data is exposed | threat to life, leaked data, account taken over | drop everything |
| S1 | the core function is down for many, or money is taken wrongly | nobody can sign in, double charges | within an hour in your hours |
| S2 | one customer cannot work, or a clock is running | failed import before payday, a complaint, a withdrawal, a data request | same working day |
| S3 | a nuisance with a way round it | wrong date format | within your general promise |
| S4 | wish, praise, curiosity | feature wish | within the week |

A legal clock lifts a message to S2 even if it is polite and unimportant to you.

## 3. Signals that a message is more than it looks

People do not use the legal words. Read for these:

| They write | It may be | Goes to |
|---|---|---|
| "I changed my mind", "please undo this", within about 14 days | withdrawal | `returns-and-refunds` |
| "This does not work, I want my money back" | complaint about a fault | `returns-and-refunds` |
| "What do you have on me?", "delete everything", "where did you get my address?", "stop writing to me" | GDPR request, one month | `data-processing-agreement` |
| "I got somebody else's invoice", "I can see another company's data" | personal data breach | `incident-and-breach-response`, at once |
| "I found a hole in your site", often from a stranger, sometimes with a wish for money | security report | `incident-and-breach-response` |
| "This picture is of me and I did not agree", "that is stolen" | notice of illegal content, if you host for others | DSA Art. 16, platform duties in `terms-of-service`, a lawyer |
| "My lawyer", "I will report you", a consumer association, a court, an authority | legal | the founder, then a lawyer |
| "Your AI told me that ..." | your company's statement | section 2 of `references/data-ai-and-recordings.md` |
| "I am blind and cannot press the button" | accessibility barrier, S2 | `accessibility-check` |
| "I cannot go on", "there is no point any more" | a person in danger | section 5 |

## 4. When support stops and somebody else decides

| Case | Support does | Support does not |
|---|---|---|
| Possible data breach | records time and facts, tells the incident lead within minutes, keeps the message | write "no data was affected", ask the customer to delete evidence, wait for Monday. The 72 hours to the authority run from awareness (GDPR Art. 33(1)); as a processor you inform the customer without undue delay (Art. 33(2)) |
| Security report | thanks, confirms receipt, passes it on, promises a next date | argue, threaten, or pay for silence |
| Letter from a lawyer, authority or court | notes the day of receipt and the deadline, sends it to the founder the same day, confirms receipt only | admit, deny, explain, apologise for facts that are not established |
| Police or authority asks for a customer's data | takes the request in writing, passes it on | hand over data on the phone |
| Journalist | takes name, medium, deadline | answer the question |
| Injury or damage by the product or an AI agent | asks whether everybody is safe, stops the function, keeps logs, tells the founder | discuss blame or money |
| Refund above the agreed limit | proposes, the founder decides | promise |

Agree on three limits so that support can finish most cases alone: the amount that may be refunded without asking, the working time for a goodwill fix, and who can pause a function.

## 5. A person in danger

A support inbox is not a crisis service, and the person who reads it is not a therapist. But the message must not be met with a ticket number.

1. Take it seriously. Answer at once, from a person, by name. Switch off automatic replies and the bot in this conversation.
2. In immediate danger: ask them to call the emergency number now. 112 works across the EU. In the UK 999 or 112.
3. Give the crisis line of **their** country, looked up at that moment. The International Association for Suicide Prevention keeps a list of crisis centres. Do not write a number from memory.
4. Say plainly that you cannot help with this yourself and who can. Do not argue, diagnose, promise secrecy or discuss the account.
5. If you know where they are and believe that life is at risk, call the emergency services. Disclosing data needed to save a life is a case data protection law foresees (vital interests, GDPR Art. 6(1)(d)). Note what you did and why.
6. Tell the founder the same hour. Whoever answered gets a break and a talk.
7. Afterwards: access to the ticket for as few people as possible, and nothing of it in examples, statistics or AI tools.

If your product is about health, money problems, relationships or young people, this will happen. Prepare the text for each country before launch, and let a professional read it.

## 6. The daily quarter of an hour

Morning: new messages typed and given a level. Everything with a clock gets its last day in the ticket. Midday: S1 and S2 done or moved with a message to the customer. End of the day: no S0 to S2 without an owner. Friday: run `scripts/support_stats.py` for deadlines that fall into the weekend and next week.
