# The contract's key points, onboarding, feedback and parting

Load this in workflow steps 6 to 8. Notice and appeal periods in section 4 are written into the acts named: confirm them in the current text. **An employment lawyer checks the reason, the form and the date before anything is said or handed over.** Never use this file to write a dismissal letter; use it to prepare the questions for the lawyer.

## 1. IP and confidentiality: the term list for the lawyer

This section lists what the contract must settle, so the lawyer's hour is spent on answers. The employment contract itself is drafted with `employment-documents`.

| Point | Employee | Contractor |
|---|---|---|
| Who owns what the person creates | In many countries software written as part of the job belongs to the employer by law, unless the contract says otherwise (in Poland: Copyright Act Art. 74(3)). Other works (texts, designs, graphics) and inventions follow different rules per country. Ask the lawyer what is automatic and what needs a clause | Nothing passes automatically. A written transfer or licence is needed. In Poland the transfer must be in writing (a qualified electronic signature counts; a click or an email does not), must name the fields of use, and cannot cover "all future works" ([Copyright Act](https://api.sejm.gov.pl/eli/acts/DU/1994/83/text/U/D19940083Lj.pdf) Arts. 41 and 53) |
| Work done before the contract | List it and transfer it, or state that there is none | Same |
| Open source and AI tools | Which licences may be brought into the product; which AI tools may be used with company code and data | Same, plus a warranty that the work is their own |
| Confidentiality | What is confidential, for how long after leaving. Trade secrets are protected by law only if the company takes reasonable steps to keep them secret, so the clause and the access controls both matter | Same |
| Personal data | A duty of confidentiality and the rules for customer data | If they access personal data as a separate business: a data processing agreement (`data-processing-agreement`) |
| Second job | Cannot be forbidden outside working hours except on objective grounds (Directive (EU) 2019/1152 Art. 9) | Must stay free to work for others, or it looks like employment |
| Non-compete after leaving | Validity and whether it must be paid differ by country: ask | Same |
| Handing back | Accounts, equipment, documents, on the last day | Same |

Detail on ownership is in `ip-and-open-source`.

## 2. The first 30 days

| When | What | Done when |
|---|---|---|
| Before day one | Contract signed; registrations done (`hiring-law-by-country.md`); accounts created on company-owned services with the least access needed; equipment ready; the first-week task chosen | The person can log in on the first morning |
| Day one | The how-we-work page, the decision rights and spending limit, who to ask about what (`company-operating-system`); the written terms the law requires | They know what they may decide alone |
| Week one | One small task they can finish | Something of theirs is in use |
| After one week, two weeks, one month | A conversation each time: what is getting in the way, what is unclear, what would you change | Notes kept; one thing fixed after each |
| Month one to three | The result on the role sheet, checked against the date | Both sides would judge it the same way |
| Before the trial period ends | A decision made on purpose, not by the calendar | Said to the person at least two weeks before the last day |

Every question the new person asks twice becomes a page in the knowledge base.

## 3. Feedback

Raise a problem in the week it happens. Putting it off hurts both sides, because the person does not know there is a problem. The hardest cases are people who almost manage; Simon Squibb's advice, as one founder's view, is to ask how you can help, try a different role, and if that fails part fairly and help them find work.

Prepare with the tool and send its output as the summary the same day:

```bash
python3 scripts/cookbook_tool.py run feedback-and-letting-go name="..." fact="..." effect="..." expect="..." help="..." date="..."
```

The conversation:

1. Meet in private and say beforehand what it is about.
2. Describe one fact: a date and an event, without "always" or "never".
3. Say what it caused, for the customer, the team or the money.
4. Ask, then wait. The cause may be missing access, an unclear goal or trouble at home.
5. Agree a change and a date that both would judge the same way.
6. Send the summary the same day and invite corrections.

| Helps | Hurts |
|---|---|
| "On 12 January a customer waited two days for an answer and cancelled" | "You have a bad attitude" |
| "From Monday, a first answer within 4 hours" | "Try harder" |
| "What do you need to make this work?" | "Everyone says that about you" |

Be as specific and as prompt about good work. Kevin Hale's Y Combinator talk on working together gives the same structure for any hard conversation: an observation that could be filmed, the effect, the need, a specific request. The feedback folder holds personal data about an employee: keep it where only the founders can open it, and do not paste notes about a named person into an AI assistant.

## 4. Before deciding to part: five questions, by country

Rules for parting differ between countries more than rules for hiring. Across the EU a dismissal may not rest on sex, racial or ethnic origin, religion or belief, age, disability or sexual orientation; people who are pregnant or on maternity or parental leave are strongly protected; dismissing someone for raising a complaint is prohibited ([Your Europe](https://europa.eu/youreurope/business/human-resources/employment-contracts/redundancies/index_en.htm)). Answer these five for the country where the person works:

1. Do you need a reason, and perhaps the consent of an authority or a court?
2. What is the notice period for this length of service?
3. What form does the letter take, and what must it say?
4. Is this person specially protected?
5. How much are severance and unused leave?

| | Reason and consent | Notice | Form | Deadline for the employee to contest | Other |
|---|---|---|---|---|---|
| pl | A specific reason in the letter, except in a trial contract. Pregnancy, leave and sick leave, among others, block ordinary notice | 2 weeks under 6 months of service, 1 month from 6 months, 3 months from 3 years ([Labour Code](https://api.sejm.gov.pl/eli/acts/DU/1974/141/text/U/D19740141Lj.pdf) Art. 36); shorter in a trial contract (Art. 34) | Written, with the reason and information on the right to go to the labour court (Art. 30) | 21 days from receiving the letter (Art. 264) | Every employer has to prevent bullying (Labour Code Art. 94[3]). From 10 employees the company needs written rules and procedures (Labour Code Art. 94[3a]); see `employment-documents` |
| de | After 6 months, in a company with more than 10 people, a reason is needed: the person, their conduct or the business ([KSchG section 1](https://www.gesetze-im-internet.de/kschg/__1.html), [23](https://www.gesetze-im-internet.de/kschg/__23.html)) | 2 weeks in the trial period; then 4 weeks to the 15th or the end of a month; longer from 2 years ([BGB section 622](https://www.gesetze-im-internet.de/bgb/__622.html)) | On paper and signed; an email is invalid ([BGB section 623](https://www.gesetze-im-internet.de/bgb/__623.html)) | 3 weeks from receiving the letter ([KSchG section 4](https://www.gesetze-im-internet.de/kschg/__4.html)), also in small companies | |
| fr | A real reason, stated in the letter | 1 month from 6 months of service, 2 months from 2 years (Code du travail L1234-1), or longer under a collective agreement | Invitation to a meeting by letter, at least 5 working days' wait before the meeting, then the letter with the reason, sent no earlier than 2 working days after the meeting ([Service Public](https://www.service-public.gouv.fr/particuliers/vosdroits/F2839)) | 12 months | Severance from a minimum length of service, by a formula in the code or a better one in the collective agreement. Parting by agreement (rupture conventionnelle): 15 days to withdraw, then official approval ([Service Public](https://entreprendre.service-public.gouv.fr/vosdroits/F19030)) |
| nl | Without the employee's consent: approval from the agency UWV (economic reasons, long illness) or the court (for example performance) | 1 month under 5 years of service, a month more for each further 5 years, to the end of a calendar month ([business.gov.nl](https://business.gov.nl/regulations/notice-period/)) | As the procedure requires | 2 months | Transition payment from the first day: a third of a month's pay per year of service, up to a maximum set each year ([business.gov.nl](https://business.gov.nl/regulations/transition-payment/)). With a settlement agreement the employee has 14 days to change their mind. A trial period makes it simpler |
| ee | A good reason, stated. A breach first calls for a warning; where skills are missing, other suitable work must be offered | 15 days under a year, 30 days up to 5 years, 60 up to 10, 90 beyond; 15 days in the trial period ([Employment Contracts Act](https://www.riigiteataja.ee/en/) ss. 96 and 97) | An email is enough | 30 days | |
| uk | A fair reason and a fair procedure: a conversation, a chance to improve, a way to appeal | Statutory: 1 week from a month to 2 years of service, then a week per year up to 12 | Written reasons can be requested | A strict limit counted in months. It depends on the kind of claim and on when the problem happened: read it at [Acas](https://www.acas.org.uk/employment-tribunal-time-limits) the same day | Protection from ordinary unfair dismissal starts after a qualifying period. Its length, and whether compensation has a cap, depend on the date the employment ends: read both at [Acas](https://www.acas.org.uk/dismissals/unfair-dismissal) for that date. Some dismissals are unfair from day one. Northern Ireland has its own rules. Successive fixed terms of four years or more can make the contract permanent ([SI 2002/2034 reg. 8](https://www.legislation.gov.uk/uksi/2002/2034/regulation/8)) |
| other | Start at the labour inspectorate or the business portal; check the five questions and any collective agreement | | | | When someone works in a different country from the company, the rules of the workplace usually count |

Also:

- **Several dismissals at once** can be a collective redundancy with consultation and notification duties. The EU thresholds start at 10 people in 30 days in a company of more than 20; some countries set lower ones (Your Europe).
- **A contractor's agreement** ends according to its terms. First check that it was not a job in practice (`contractor-or-employee.md`).
- **A worker who asks why** they were dismissed for using their rights under the transparent working conditions rules must get reasons in writing ([Directive (EU) 2019/1152](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32019L1152) Art. 18).

## 5. The day you part

Only after the lawyer has seen the reason and the letter where one is needed. The conversation takes a quarter of an hour. From the cookbook, to adapt: "I have difficult news. We are ending our work together, and your contract will end on 31 March. The reason is the delays we discussed on 15 January and 16 February. The decision is final. Here is the letter, with the reason and how to appeal. I would like to agree with you how to hand over your tasks and what we tell the team. If you like, I will write a reference about what you do well."

- Do not go back over the list of mistakes.
- Remove access using the list of accounts, at a time the person knows about.
- Tell the team who takes over the tasks; keep the reasons between the two of you.
- Pay what is owed on time: notice, unused leave, severance.
- A reference must be true and fair.
- Afterwards ask whether the role needs filling in the same way. If it does, return to step 1.

## 6. Call the lawyer first when

The person is pregnant, on parental or sick leave, or otherwise protected; they have reported wrongdoing or harassment; you want to end the contract without notice; the reason is performance in a country that demands a procedure first; more than one person is affected; the person works in another country. Bring the contract, the notes and summaries from your conversations, and a draft of the reason. A mistake can cost compensation and, in some countries, reinstatement.

## 7. Common mistakes

- **Notes written afterwards.** A summary sent the same day is fairer and worth more in a dispute.
- **Criticism in front of others.** It humiliates, teaches nothing, and repeated it can count as harassment.
- **Pressure to part by agreement.** A good route when both want it. Give time; in the Netherlands and France the law gives a period to withdraw.
- **Letting the trial period run out without deciding.**
- **Leaving the judgment to AI.** A tool may summarise notes that the founder then checks. A person decides about a person's job.
- **A US habit.** "At-will" dismissal does not exist in these countries.
