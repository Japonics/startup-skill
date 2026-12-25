# PR without an agency, and a plan for sudden attention

Knowledge checked on 2026-12-24. Load this in workflow steps 8 and 9.

## 1. First question: is there a story

Founding a company is not news. Neither is a new version, a funding round with no consequence for readers, or an "innovative platform". A journalist looks for a change that affects the people who read that outlet. Run this test before writing anything. If no row applies, tell the founder there is no story yet, say which row is closest and what would make it true, and stop.

| A story exists when you have | Example (made up) | What must be on file |
|---|---|---|
| Data nobody else has | "Small clinics in three cities lose one visit in nine to late cancellations" | The method, the sample size, the period, permission to publish |
| A person something happened to | A clinic owner who won back 40 hours a month, and agreed to talk | Their written consent and a way to reach them |
| A local angle on a national subject | The country debates waiting lists; a town's clinics tried something | The link to the national debate and the local numbers |
| Something to see | A before and after, a place, an object | Photos with the author named and cleared for publication |
| A change with a date | A rule takes effect next month and you can show who is affected | The source of the rule and one affected person |

Kat Mañalac of Y Combinator leaves press out of her list of early launches and warns against paying for placements early on. That fits here: press is a possible addition to a channel, rarely the channel itself. Simon Squibb's own comparison points the same way: a trade magazine piece brought him nothing because competitors read it, while a broadcast feature brought people. Both are single experiences.

## 2. The media list, built honestly

The list starts with customers, not with famous titles.

1. Ask five customers what they read, watched or listened to last week for their work. That is the outlet list. A title that would impress friends but that customers never see is skipped.
2. For each outlet find one person who has written about this subject. Read their last three pieces. If they cover something else, keep looking.
3. Record the address the outlet publishes for story ideas, or the journalist's published work address. Never a private address, never a guessed one.
4. Write one line of reason per person: which of their pieces makes this story fit.

Use `assets/media-list.csv`. Ten rows with reasons beat two hundred without.

Do not buy or scrape a list of journalists. A press note promotes the company, so sending it in bulk to addresses nobody gave for that purpose can fall under the national rules on unsolicited commercial email (Directive 2002/58/EC Art. 13 and its national versions), and the journalists' names and addresses are personal data. It also does not work: the same text sent to a hundred newsrooms is binned by all of them.

## 3. The press note

Build it with the tool, so the structure is the one a journalist can lift from:

```bash
python3 scripts/cookbook_tool.py run pr-without-an-agency headline="..." why="..." facts="..." person="..." quote="..." media="..." contact="..."
```

Rules for the fields:

- **Headline:** what happened, in one sentence, with the fact and not the company name first.
- **Why it matters:** to this outlet's readers. Rewrite it per outlet.
- **Facts:** three, each with a number and where the number comes from.
- **Person:** someone besides the founder who agreed to talk.
- **Quote:** one or two sentences that a named person really approved. An invented customer quote, once found out, ends the relationship with that newsroom.
- **Photos:** a link, the author, cleared for publication.
- **Contact:** a name, a phone number, and the hours someone answers today.

The tool's template ends with a line saying the company has an interest in the story and is willing to name critics. Keep it. It is true, and journalists trust a source that says so.

One page. No attachment of twenty pages. No superlatives; an adjective is not a fact.

## 4. Sending it

1. One person at a time. Subject line: the fact, not the company.
2. Five sentences in the body: the fact, why their readers care, who can talk, what you can send (photos, data), when you are reachable. The note goes below or as a link.
3. Offer first use if you mean it: "I am not sending this to anyone else until Friday." Keep your word. Break it once and that journalist will not open the next message.
4. One follow-up after three working days. Then move to the next person on the list.
5. Log each contact in the media list: date, answer, next step.

## 5. Quotes: agree before the interview

Do not assume you will see the text before it is published. The rule differs by country and often by newsroom.

| Country | What to know | Source |
|---|---|---|
| pl | The press law gives the person interviewed a right to authorise quotes, with short deadlines: 6 hours for a daily and 24 hours for a magazine, and silence means consent | Prawo prasowe Art. 14a, as cited in the cookbook article (consolidated text of the Sejm Chancellery) |
| de, fr, nl, ee, uk, other | We found no statutory right of this kind in the sources we opened. Treat it as an agreement with the journalist, and ask before the interview begins. Check the press law or the press council's code in that country if it matters | To check: national press council or journalists' code |

Ask to check quotes for numbers and names, promise a reply within two hours, and do not ask for the whole article. Check facts and leave the tone alone. Approving a quote is not a chance to add new claims.

Talk as if everything could be published. "Just between us" is not a protection.

## 6. Paid coverage is advertising

An article the company paid for, in money or in kind, must be recognisable as advertising. Using editorial content to promote a product where the trader paid and that is not made clear is on the EU list of practices that are always unfair (Directive 2005/29/EC Annex I point 11). It works like an advert, costs like one, and should be judged as one in the channel calculator. See `eu-marketing-rules.md`.

## 7. The plan for sudden attention

Peter Steinberger, in a Y Combinator talk, describes how hundreds of messages and press calls after his project took off almost made him delete it. Good news can overwhelm a two-person company as much as a crisis. The plan takes one afternoon; fill in `assets/attention-plan.md`.

| Line | Good-news version | Bad-news version (outage, breach, angry thread, factual error in the press) |
|---|---|---|
| Who talks | One named person gives interviews | One named person; nobody else comments, including on private profiles |
| Who replies | A second person answers messages. Solo founders ask someone trusted for two days of help | Same, with a list of what may and may not be said yet |
| Ready answer | "Thank you, we will reply by Friday. The most common questions are answered here: <link>" | "We know about <fact>. Here is what we know, what we do not know yet, and when we will update: <link, time>" |
| A page that holds up | A plain page with the main facts, no login, static if possible, plus a contact form with separate consent to messages | A status page or a dated post that is updated at the promised times |
| The brake | You know how to pause sign-ups and how to cap spending on pay-per-use services (hosting, AI APIs, SMS) | You know how to switch off the affected feature and who decides |
| Security contact | An address for vulnerability reports; attention attracts people looking for holes | If personal data is affected: who assesses it and the 72-hour clock for telling the data protection authority (GDPR Art. 33). See `launch-readiness` and get a lawyer |
| Quiet hours | When nobody replies. The internet can wait until morning | Same, with one person on call |
| Afterwards | Add every enquiry to the CRM with "how we met" | Write down what happened, what was said, and what changes |

Rules for the bad day:

- Correct a factual error once, calmly, with a link to the source. Do not argue in the comments.
- Say what you know, what you do not know and when you will say more. Then meet that time, even if only to say "no change".
- Never state a cause before you know it. A wrong first statement is quoted longer than the right second one.
- If a publication is wrong on a fact that harms the company, ask the journalist for a correction with the evidence attached. If that fails, the next step is a press lawyer in that country, not a public fight.

Before the note goes out, check that the name does not infringe someone else's trade mark (`ip-and-open-source`). Changing the name in the week of publicity wastes all of it. And run the security basics first (`launch-readiness`).

## 8. Common mistakes

- **Pitching the outlet the founder admires** instead of the one customers read.
- **Sending the note on the day of the event.** Journalists plan; give them days, not hours.
- **A quote that sounds like an advert.** Nobody talks that way and no editor prints it.
- **Disappearing after sending.** The contact line said "today until 8 pm"; someone must answer.
- **No plan for success.** The site falls over, sign-ups pile up unanswered, and the cost of a pay-per-use service runs through the night.
