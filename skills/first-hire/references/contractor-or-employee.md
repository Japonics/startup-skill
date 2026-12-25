# Contractor or employee: the misclassification tests

Load this in workflow step 3. The tests are stable; the powers of inspectors, fines and transition rules around them are not. Confirm the row for the founder's country at the authority's page before relying on it. **An employment lawyer in the country where the person works confirms the status before the contract is signed.**

## 1. The one question

European countries ask much the same thing: does this person work for pay under the company's direction, at a place and time the company sets? If that is their ordinary Tuesday, it is employment, even when the paper says "freelance agreement" or "B2B cooperation". The contract's title does not decide. How the work is done does.

US advice does not carry over. There a founder can end either relationship at will and the main risk is tax. In Europe a contractor found to be an employee gains leave, notice, protection from dismissal and back-dated contributions, and several authorities can each open the question for their own reason: the tax office and the social insurer for money, the labour inspectorate and the courts for rights. A good result with one does not always bind the others.

## 2. The scorecard

```bash
python3 scripts/cookbook_tool.py run contractor-or-employee answers=y,y,p,n,n,y,y,p,n,y
```

Ten statements about an ordinary week, leaving the contract wording aside: they decide when they work; they choose where; you agree on a result and the method is theirs; they can turn down an assignment without consequences; they can send a substitute and it could really happen; they use their own equipment and pay for their own tools; they have other clients or are free to; they carry risk (fix mistakes at their own cost, answer for delays); they tell you about time off instead of asking; they do not do the same job as an employee at the next desk.

Best done twice, separately, by the founder and by the other person. Where the answers differ is where the problem is. The scorecard is the cookbook's aid, not a legal test: a high score does not protect the company if the country's test says otherwise.

## 3. Side by side

| | Employment | Contractor |
|---|---|---|
| Who directs the work | The company | The contractor; you agree on a result |
| Cost | Salary plus employer contributions | An invoice |
| Leave and sickness | Paid as the law says | As the contract says |
| Ending it | Notice and the rules of employment law | As the contract says |
| Rights to what they create | In many countries, software written as part of the job belongs to the employer | A written transfer of rights is needed (`ip-and-open-source`) |
| Risk of a wrong status | Small | With the company: tax, contributions, employee rights, sometimes fines |
| Equity | Tax-favoured schemes are usually open | Often excluded from them (`employee-equity-europe.md`) |

Some countries have a category in between, such as the British "worker" or the Polish contract of mandate, with some employment rights.

## 4. The tests by country

| | The test | What happens when it is wrong | What you can do before starting |
|---|---|---|---|
| pl | Work under direction, at a place and time set by the company, is employment whatever the contract is called (Labour Code Art. 22) | Since 8 July 2026 (act of 11 March 2026, Dz.U. 2026 poz. 473) the district labour inspector can declare employment by decision if the company does not carry out an order to put the breach right (PIP Act Art. 11(1)(7a) and 11(2)). It covers sole traders and contracts that were already running. The contract of employment dates as a rule from the decision, which also has effect for tax and contributions (Art. 34(2f) and (2j)); for earlier periods the inspector or the worker can go to court. Appeal to the court within a month (Code of Civil Procedure Art. 477[7b]). Fines apply (Labour Code Art. 281). Whoever had such a contract before that day and converts it within 12 months of it is not liable for that offence (Art. 16 of the amending act): check that the period is still open | Ask the Chief Labour Inspector for an individual interpretation, for a small fee (PIP Act Art. 14b). It protects only if the real work matches the description |
| de | Civil Code section 611a: does the person follow instructions and can they freely set their working time; practice decides. A hidden job is called Scheinselbstständigkeit | Contributions can be owed for four years back, including the employee's share | Deutsche Rentenversicherung determines status on application by either party (Social Code IV section 7a), also before work starts on the basis of the contract and the intended practice (7a(4a)). If you apply within one month of the start and it finds employment, liability can begin only on the day of the decision, provided the person consents and had comparable health and pension cover (7a(5)). The advance decision and the group opinion (4a to 4c) were introduced for a limited time: check in the current text of section 7a that they are still there |
| fr | A registered self-employed person is presumed independent; the presumption falls where there is a link of subordination (lien de subordination): the company gives orders, checks the work, imposes hours, can punish | Back pay and contributions, paid leave, severance, and sometimes criminal penalties for concealed work; Urssaf can open the case | Ask the lawyer whether a ruling is available for your case |
| nl | The Tax Administration looks at how the work is carried out and, after a pause of some years, checks again whether a freelancer (zzp'er) is in fact an employee | Additional assessments, with a limit on how far back they reach unless there was deliberate error or its instructions were ignored. Fines have been phased in: check the current policy | Use the government's online assessment tool. Model agreements approved earlier can be used for a transition period if practice matches them; new ones are no longer assessed. A legal presumption of employment below a certain hourly rate has been adopted or planned: check whether it applies and at what rate (business.gov.nl, "Avoid false self-employment") |
| ee | The Labour Inspectorate names place, time and manner of work set by the company as signs of employment; wide freedom in these points to a contract for services or an authorisation agreement | Disputes go to a committee at the Inspectorate or to court | A contract for a result by a date is a different type from steady work in your hours; choose the one that matches |
| uk | Three statuses: employee, worker, self-employed; tax law and employment law judge them separately. A worker has the minimum wage, paid holiday, rest breaks and protection from discrimination, but usually no minimum notice, no unfair dismissal protection and no redundancy pay (gov.uk) | Tax and National Insurance, plus the rights of the true status | HMRC's CEST tool gives a view on tax status; HMRC says it stands by the result if the information given is accurate and stays accurate. It does not decide employment rights. Where someone works through their own company, the off-payroll rules (IR35) apply; for a small private client the contractor's company makes the determination |
| other | Search the labour inspectorate's and tax authority's sites for "false self-employment" in the local language | Note how many years back payments reach | Ask whether a binding ruling exists and whether there is a category in between; take the list to a local lawyer |

**Platform work.** The EU Platform Work Directive introduces a presumption of employment for people working through digital platforms. The deadline for national law has passed (Directive (EU) 2024/2831, Art. 29), and many countries were late. If the founder's product hands out work to people through an app, this is a product question as much as a hiring one: check each country and see `regulated-product-check`.

**Cross-border.** When the person works in a different country from the company, the tests of the place of work usually count too.

## 5. How to check before you start

1. Describe an ordinary week: hours, place, tools, who hands out tasks, who accepts the result.
2. Run the scorecard, both sides separately.
3. Use the authority's tool or procedure where one exists.
4. Match the contract to the practice, not the other way round. It should cover scope and acceptance, rights to what is created, confidentiality, personal data, notice, and handing back access. `assets/contractor-agreement.html` has these parts, as a draft for the lawyer.
5. Set a review date in six months. Arrangements drift: the made-up example in the cookbook is a developer in Tallinn who starts with her own hours, another client and a price per stage, and a year later joins a daily 9:00 meeting, asks permission for time off and takes tasks from the head of product. The contract is the same; the work has become a job.

## 6. Signs that should stop the founder

- "They asked to invoice us themselves." It does not settle anything.
- A former employee who now invoices for the same tasks at the same desk.
- A ban on working for others, combined with fixed hours.
- The contractor has a company email, a title, a line manager and attends every team meeting.
- A contract template from another country.
- The reason given for the arrangement is the saving on contributions.

If two or more apply, the honest answer is an employment contract, or a real change in how the work is done.

## 7. When the lawyer is needed

Several people working long-term on invoices; anyone hired abroad; a letter from an authority; a contractor who is to receive equity; converting contractors to employees (ask about the past period). Bring the contracts, sample invoices, the meeting calendar and a description of each person's ordinary week.
