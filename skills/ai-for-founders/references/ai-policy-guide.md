# Writing the one-page AI use policy

Load this at Step 5. The template is `assets/ai-use-policy.md`. This file says what each point is for, what to decide, and what to leave out.

## Contents

- What the page is for
- Point by point
- The AI literacy duty (EU AI Act, Art. 4)
- Transparency towards customers
- If there are employees
- Introducing it
- What to leave out
- Country notes

## What the page is for

Half a page to a page that a new person reads in five minutes and can follow without asking. It exists so that nobody has to guess what is allowed, and so that the first mistake is reported and not hidden. The CNIL advises organisations to adopt exactly this kind of internal charter: permitted and prohibited uses, the kinds of data that must not be entered depending on the tool, and training before access.

It is not a legal document and not a substitute for the privacy policy or the contracts with suppliers. A sole founder needs it too: it is the list they will hand to the first hire, and it settles questions once.

## Point by point

| Point | Decide | Guidance |
|---|---|---|
| 1. Approved tools | Which tools, on which plan, for what | Name them. "Company accounts only" is the rule that does most of the work. Say how to ask for a new tool and who answers within a week |
| 2. Never goes in | The absolute list | Passwords, keys and tokens; identity documents; health data; documents under confidentiality; payment card and bank details. No exceptions, so no judgment needed |
| 3. Customer data | When it may go in | Only into tools marked for it on the tool list, only when the task cannot be done with made-up data, and never rated with thumbs. Say how to replace names |
| 4. Recording and transcription | Whether, and how people are told | The other person is told before the call and may refuse. Name the tool. Where the founder is unsure about the law on recording in their country, the rule is "no recording" until a lawyer has answered |
| 5. Checking | Who reads what before it leaves | A person checks anything that reaches a customer, an authority or a contract. Point to the answer check card. Name the second reader for level 3 |
| 6. What AI never does alone | The keep list in one line | Sending, paying, deleting, publishing, changing permissions; prices and discounts; decisions about people |
| 7. Telling customers | Where AI talks to or writes for customers | Point to `ai-act-check` and state the company's rule in one sentence |
| 8. Agents and skills | What may be installed | Only skills and extensions on the register, reviewed as in `skill-authoring`. Approvals stay switched on |
| 9. Reporting a mistake | To whom, how fast | A name and a channel. "At once" and "nobody is punished for reporting". This sentence decides whether the company finds out |
| 10. Learning | How people get competent and how it is recorded | See the next section |
| 11. Review | When the page is reread | Every three months and at every change of tool or plan. Version and date at the top |

Keep each point to one or two sentences in the team's own words. A rule people cannot remember is not a rule.

## The AI literacy duty (EU AI Act, Art. 4)

A paragraph for the founder, then one line in the policy.

Open Article 4 in the current consolidated version of [Regulation (EU) 2024/1689](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689), because its wording has been amended (Regulation (EU) 2026/1744, the "Digital Omnibus on AI"). As amended, providers and deployers of AI systems "shall take measures to support the development of AI literacy of their staff", and the text adds that this does not require any specific level of AI literacy of any individual. A company that uses an AI assistant at work is a deployer. According to the European Commission's [questions and answers](https://digital-strategy.ec.europa.eu/en/faqs/ai-literacy-questions-answers): the duty also reaches other people who operate or use AI systems on the company's behalf, such as contractors; no particular training format and no certificate is required; simply pointing staff to the instructions for use is often not enough; an internal record of what was done may be kept; and supervision is by national market surveillance authorities.

What that means for a company of three, as a reasonable reading and not as legal advice:

1. Walk every person through this page and the answer check card when they start. Twenty minutes.
2. Show one real case of a wrong answer and how it was caught.
3. Make sure each person knows what the tools they use can and cannot do, and which data may go in.
4. Write the date and the name on the policy's sign-off line. That is the record.
5. Repeat when a tool or the rules change.

No course needs to be bought for this. Be wary of anyone selling an "AI Act certificate" as mandatory. The full picture, including what changes if the company builds AI into its product or uses it in a high-risk area, is in `ai-act-check`.

Line for the policy: "Everyone who uses AI at work here has been shown these rules, the tools on the list and how to check an answer. We note the date. We repeat it when the tools change. (EU AI Act, Art. 4.)"

## Transparency towards customers

When an AI system talks to people directly, the AI Act requires that they are informed they are interacting with one unless that is obvious (Art. 50). Read the start of each paragraph in Art. 113 and Art. 111. Generated or manipulated content has its own labelling rules. Whether and how this applies to the founder's chatbot, emails or published texts is `ai-act-check`'s job. The policy only needs the company's own rule, for example: "A customer always knows when a reply was written by a bot, and can always reach a person."

Separately, under the GDPR customers are told who receives their data. If an AI supplier processes customer data, it belongs in the privacy policy's list of recipients: use `privacy-policy`.

## If there are employees

- The policy applies to contractors and interns as well. Say so.
- Do not use AI to monitor, rate or screen people. See the employees section of `references/data-rules.md`.
- Private use of company AI accounts: allow or forbid, in one sentence. Private accounts for work: forbid.
- In some countries employee representatives have rights to be informed or to agree before tools that can monitor work are introduced. If the company has a works council or staff representatives, involve them before the policy takes effect and ask a lawyer how.
- A policy is a set of instructions from the employer. Whether a breach can have employment consequences depends on national labour law and on how the policy was introduced. Ask a lawyer before using it that way.

## Introducing it

1. The founder and one other person read the draft aloud and cut anything neither can explain.
2. Put it where the handbook lives. One link, not an attachment.
3. Go through it with each person. Ask them to name one thing they did last week that the page changes.
4. Each person signs the line with the date.
5. The first reported mistake is thanked in front of the others. Founders who punish the first report do not get a second.

## What to leave out

- A list of every AI tool that exists. Name the approved ones; everything else is "ask first".
- Promises the company cannot keep ("we never use AI").
- Legal wording copied from a large company's policy. It was written for other risks.
- Model names and prices. They belong in the tool list, which changes more often.
- Anything about a named person.

## Country notes

The AI Act and the GDPR apply directly across the EU. Differences are in labour law, recording rules, language and the supervising body.

| Country | Check |
|---|---|
| pl | Policy in Polish for staff. The national act on AI systems ([Dz.U. 2026 poz. 1003](https://api.sejm.gov.pl/eli/acts/DU/2026/1003/text.pdf)) sets up the supervisory commission. Labour code rules on monitoring employees |
| de | Policy in German. Works council involvement where one exists. Recording of calls is tightly restricted |
| fr | Policy in French. The CNIL's questions and answers recommend a charter and training. Staff representative consultation where a committee exists |
| nl | Works council rules for companies that have one. Policy in Dutch or English as the team reads |
| ee | Policy in Estonian or English as the team reads. Regulator guidance may be limited; use the EDPB guide |
| uk | The EU AI Act's Article 4 does not apply to a UK company's purely domestic use. UK data protection law does. A UK company serving EU customers with an AI system can fall under the AI Act: `ai-act-check` |
| other | Language of the workplace; whether staff representatives must be involved; national rules on recording and monitoring; which authority supervises the AI Act in that country |

The labour law points in this table are prompts for what to ask, not findings. Open the labour code or ask the authority before you state one (`official-sources.md`). Do not present them to the founder as answers.
