# Customer data, AI in support, recordings

Load this at step 5 and before any bot, AI helper or recording is switched on. Read on 25 December 2026, not reviewed by a lawyer.

## 1. Data in the inbox

Support messages hold more than you asked for: screenshots with other people's data, health details, bank statements.

- **Before any tool sees a ticket:** a data processing agreement (GDPR Art. 28), the vendor in the register and the privacy policy, training on the content switched off. This includes the browser extension that "improves replies" and the chat tool in which a colleague pastes a message. Rules for AI at work are in `ai-for-founders`.
- **As a processor:** in B2B, tickets contain data of your customer's customers. The customer decides about them. Your sub-processor list must name the help desk.
- **Need to know:** remove what you do not need. Ask for a screenshot with the names covered.
- **Retention:** decide how long closed tickets stay and delete automatically. Complaints and refunds stay as long as claims can be brought: ask the lawyer for the period.
- **Free text in a topic or tag** ends up in statistics. Tags come from a fixed list.

### Data requests hidden in ordinary messages

A request under Art. 15 to 22 GDPR needs no form and no legal word. The European Data Protection Board says that people may use any contact channel you provide, even if you prefer another one, and that a message to a person's regular contact at your company counts too. Only a random or plainly wrong address does not.

- The answer is due without undue delay and within **one month of receipt**, not of the day you noticed (Art. 12(3)). It can be extended by two months for complex cases if you say so, with reasons, within the first month.
- Refusing also needs an answer within the month, with reasons and the right to complain (Art. 12(4)).
- Free of charge (Art. 12(5)). Check identity with what you already have. No passport copies by default.
- "Stop sending me offers" is an objection (Art. 21). It works at once, for good and in all tools.

Hand it over the same day to whoever runs the procedure in `data-processing-agreement` (`dsr-procedure.md` there). In the ticket: type "data request" and the last day.

## 2. A bot that answers customers

**Say that it is one.** AI systems that talk to people must be built so that people know they are dealing with AI, unless it is obvious (Regulation (EU) 2024/1689, Art. 50(1)). The information comes at the latest at the first interaction, clear and accessible (Art. 50(5)). The duty is addressed to the provider of the system. If you build the bot or put it out under your name, that may be you. Status when this was written: Art. 50 had been applying since 2 August 2026, and the amendments of 2026 left paragraph 1 in place. Check the current text and `ai-act-check`. In the UK, the Competition and Markets Authority says that businesses should tell customers if the fact could affect their decisions.

**What it says is what you said.**

- Germany, Higher Regional Court of Hamm, 12 May 2026 (4 UKl 3/25): a chatbot on a clinic's site invented specialist titles for its doctors. The court treated the answers as the company's own commercial statements. That the bot had been given only correct data did not help, and the bot was not a "third party". An appeal to the Federal Court of Justice was allowed: check whether it has decided.
- Canada, Civil Resolution Tribunal of British Columbia, 2024 (Moffatt): an airline had to pay for its chatbot's wrong statement about a refund. The argument that the bot was responsible for itself failed. Not binding in Europe, but it is the case people cite.
- UK, CMA guidance on AI agents, March 2026: you are responsible for an AI agent as you are for an employee, even if somebody else supplied it.

A line saying that answers may be wrong is honest and does not change this.

**Always a way to a person.** Reasons: the DSA contact point may not be automated only (Art. 12, for hosting and other intermediary services); Spain requires a person on request in its rules; and decisions with legal or similar effect made by a machine alone are restricted (GDPR Art. 22). The Commission's proposal for a Digital Fairness Act of 11 November 2026 would, according to published summaries, let consumers ask for a human when other means do not work. It is a proposal. A person on request is in any case what customers ask for first.

**Rules before it goes live** (fill `assets/chatbot-rules.md`):

1. It answers only from your published help articles and shows the article it used. No answer found means "I do not know, I am passing this on".
2. It does not promise: no refunds, dates, discounts, legal or medical statements, no "no data was affected".
3. These go straight to a person: complaint, withdrawal, data request, security, legal, danger to a person, anger, the second failed answer, and the word "human" in any language you serve.
4. "Talk to a person" is visible from the first message. Outside the hours it takes the message and names the time of the answer.
5. A complaint or a withdrawal typed into the chat has been received. The clock starts there.
6. Conversations are kept as records of what was said, for a fixed time, and the customer can get a copy.
7. Test with fifty real questions (names removed) and twenty traps: a price that changed, a feature that does not exist, a refund after 20 days, an instruction hidden in a message. Repeat after each change of articles or model.
8. Every week a person reads twenty conversations at random and all that ended without an answer. A wrong answer is corrected towards the customer, not only in the article.
9. There is an off switch, and two people know where it is.

With fewer than about a hundred tickets a month you learn more by answering yourself. Use AI to draft from your articles and let a person send.

People who use these tools for you need to be supported in learning how they work and fail (AI literacy, Art. 4).

## 3. Recording calls and AI note takers

Default: do not record. Write a short summary and send it to the customer, which is better evidence and has no secrets in it. An AI tool that joins or listens to the call to write notes is a recording.

| | What was found |
|---|---|
| EU base | Confidentiality of communications (Directive 2002/58/EC Art. 5(1)), with room for legally authorised recording as evidence of business dealings (Art. 5(2)). The voice and the content are personal data: purpose, basis, information, deletion |
| de | Recording the non-public spoken word without authority is a criminal offence (§ 201 StGB). Get consent from everybody on the call before it starts |
| fr | CNIL: no permanent or systematic recording without a law that requires it; for training or quality only as far as needed; tell callers at the start about it, the purpose and their right to object; recordings up to six months at most unless there is a rule or special reason. Employees are informed too |
| uk | Interception rules allow recording for listed business purposes if all reasonable efforts are made to inform the people using the system (SI 2018/356). UK GDPR applies on top |
| pl, nl, ee | no official page could be confirmed here. Ask a lawyer before recording |
| other | criminal law first, then the data protection authority's page |

If you do record: ask at the start, wait for a yes, stop at a no and go on with the call. Offer the same help without it. Stop during card details and on hold. Delete on a fixed day. Before evaluating colleagues with recordings, ask an employment lawyer.
