# Honest answers that still win the deal

## Contents

1. Why a false "yes" is the most expensive answer
2. Five kinds of answer
3. "No, but": wording that works
4. Traps in the question
5. Before you send
6. When the questionnaire becomes part of the contract
7. How to cut the work down

## 1. Why a false "yes" is the most expensive answer

The customer asks because it must choose its suppliers with care and prove it. It relies on your answer.

- **Before the contract.** Somebody drawn into a contract by deceit may withdraw from it or challenge it: Poland, Civil Code Art. 86 (deceit); Germany, BGB § 123; France, Civil Code art. 1137, which includes keeping silent on purpose about something you know is decisive for the other side. In England and Wales, a false statement that led to a contract can bring damages even without fraud, unless you prove reasonable grounds to believe it (Misrepresentation Act 1967, s. 2(1)). Other countries have rules of their own: ask.
- **In the contract.** Questionnaires are often attached, or the contract says that the answers are correct and will stay so. Then each false line is a breach from the first day.
- **After an incident.** The questionnaire is the first document the customer's lawyer takes out. "MFA enforced for all: yes" beside an account without it turns a bad day into a claim. A cap on liability often does not cover intent, and the law may not let it (`contract-review`).
- **With the insurer.** The same questions stand in an application for cyber insurance, and wrong answers can cost you the cover. Read the duties in the policy.
- **For the person who signs.** Some forms ask a director to confirm the answers by signature.

So: do not write "yes" to something that is only planned, only true for some systems, only true for your hosting provider, or unknown to you. If a founder asks to "just tick yes", refuse, explain the above in two sentences, and offer the honest wording. It is usually good enough, because the customer knows that five people do not run a bank.

## 2. Five kinds of answer

| Answer | Use it when | Must contain |
|---|---|---|
| **Yes** | True today, for everything the question covers, with evidence | What exactly, since when, evidence on request |
| **Partly** | True for some systems or people | Where it is true, where not, date for the rest |
| **No, but** | Not true; something else reduces the risk | What you do in its place, and the date or the reason why not |
| **Not yet** | Decided, with an owner and a date | The date. Never a date nobody has agreed to |
| **Not applicable** | The question does not fit | The reason: "We run no servers of our own" |

"I do not know" is an internal answer. Find out, or say: "We are checking and will answer by [date]."

## 3. "No, but": wording that works

Patterns, to be made true for the company. Answers for each topic are in `assets/answer-bank.json` (`wording_if_no`).

| Question | Weak or false | Honest and useful |
|---|---|---|
| ISO 27001? | "Yes, our cloud is certified" | "No. We hold no certificate. Our hosting provider does, for its own services. Our own controls are described in the attached overview, with evidence on request" |
| Yearly penetration test? | "Yes" (somebody ran a free scanner) | "Not yet. We run automated checks on every change. The first independent test is planned for March. You may test your own instance after we agree on a date" |
| 24/7 security team? | "Yes, always monitored" | "No. Automatic alerts reach two people. Outside working hours we react as soon as we can, without a guaranteed time" |
| Notice of incidents within 4 hours? | "Yes" | "Within 48 hours after we become aware, sooner when we can. A team of four cannot keep four hours at night, and we do not want to promise it" |
| Disaster recovery test? | "Yes, documented" | "Partly. We restored the database from backup on 14 November in two hours. A test of the whole service follows by June" |
| Background checks? | "Yes" | "We check identity and references. We do not ask for criminal records, because national law limits this" |
| No AI at all? | "We use no AI" | "The product has none. The team uses [tool] for its own code, with training switched off and without customer data" |

Tone: short, factual, no apology, no advertising. Do not write "military-grade", "fully secure", "100%" or "bank-level".

A gap that matters to the customer is a commitment to negotiate: "We will have this in place before your production data goes in." Write it down only if the founder agrees to the date.

## 4. Traps in the question

- **All, always, every, at least yearly.** One exception makes "yes" false.
- **"Industry standard", "appropriate", "best practice".** Say what you do, not that it meets a standard nobody named.
- **Two questions in one.** "Do you encrypt data at rest and in transit and rotate keys every year?" Answer the parts.
- **Reversed questions.** "Do you store data outside the EEA?" "Have there been incidents?" Check which way round "yes" goes.
- **Your company or your provider?** Data centre controls belong to the provider. Say whose control it is. In cloud hosting the responsibility is shared: the provider secures its infrastructure, you secure your configuration, accounts and code.
- **Evidence requests.** Do not send the full test report, network plans or a list of open weaknesses. Offer a summary, or show it on a call. Never send credentials, other customers' names or personal data of staff.
- **Promises for the future** hidden as questions: "Supplier will implement customer's policy X: yes/no". That is a contract term. Take it to `contract-review`.

## 5. Before you send

1. A person who knows the systems reads every line, also those the script filled in.
2. A second person asks for the evidence of five random "yes" answers. If one fails, check them all.
3. The founder approves the version. Name and date go into the log.
4. Save exactly what was sent, with date and recipient: `startup/security/<customer>/sent-<date>.csv`.
5. If something changes later so that an important answer is no longer true, tell the customer. Set a reminder for the yearly review.

If you find out that an answer already sent is wrong: correct it in writing, soon, with the date from which the right state applies. When the wrong answer touches an incident, a breach or a signed contract, call a lawyer first, on the same day.

## 6. When the questionnaire becomes part of the contract

Ask for this sentence, or put it above the answers: "These answers describe our measures on [date]. We may develop them further, as long as the level of protection does not fall. They are not a guarantee and do not change the liability agreed in the contract." A lawyer adapts it. It does not protect a false answer.

If the customer needs firm commitments, choose a few you can keep: second factor, encryption, backups, notice of incidents. Put them into the security annex and refuse the rest.

## 7. How to cut the work down

- Offer your own overview first: `assets/information-security-overview.html` as PDF, and the trust page. Some customers skip their form for a small purchase.
- Ask which questions are mandatory for your risk class and data. "We hold names and work emails of 40 people. Is there a short version?"
- Offer the self-assessment of the Cloud Security Alliance (CAIQ) if the customer accepts it.
- Answer once, keep it in the bank, reuse it. The second questionnaire takes a third of the time (rule of thumb).
- Weigh the effort. 300 questions for a contract of 50 euro a month (example) is a reason to say: "At this plan we provide our overview. For a full assessment we offer the plan [x]."
