# The trial project: plan, written terms, ownership and liability

Load at steps 4 and 6. The legal points here are general information that no lawyer has reviewed for the founder's case. Open the article behind each point you use, in the version that applies on the day, and note the page and the day.

## Contents

1. Why a trial, and what makes one worth running
2. The 30-day plan
3. The written terms, clause by clause
4. Who owns the work
5. How to sign
6. The accidental partnership
7. Review grid for day 30
8. If it ends badly

## 1. Why a trial

Y Combinator's matching team advises matched pairs to do a time-boxed project with clear expectations and goals before committing (YC blog, 2021). It gives no structure. The plan below is ours, from the cookbook.

A trial is worth running only if it contains pressure. Choose a goal that can fail in public: a customer who can say no, a deadline someone else is waiting on. A month of pleasant planning tells nothing.

## 2. The 30-day plan

| When | What | What to watch |
|---|---|---|
| Day 1 | Sign the terms. Open shared accounts with two administrators | does anyone resist writing things down |
| Week 1 | Ten customer conversations, five each. Compare notes | does the technical person talk to customers without being pushed; does the business person report what was said, not what they hoped |
| Weeks 2 and 3 | One thing to show: a mock-up, a service run by hand, an offer with a price | who proposes the smaller scope; how the first missed date is handled |
| Week 4 | Ask three people to pay or to sign an order | who makes the ask; what each does after a refusal |
| Day 30 | Two sheets of paper: what worked, what did not, do I want to go on. Written separately, then swapped | whether the two accounts describe the same month |

Hours: agree a number a week and a fixed weekly slot together. For candidates with a job, eight to twelve hours a week over six weeks tests the same things as a full-time fortnight.

## 3. The written terms, clause by clause

Template: `assets/trial-agreement.html`, filled and exported with `scripts/document.py`. Two to three pages. Plain language. Both sign.

| Clause | What it must say | Why |
|---|---|---|
| Parties and purpose | who, and that this is a trial of working together, not a company and not a promise of shares | limits what either can later claim was agreed |
| Goal and dates | one goal, start, end, the decision date | a trial without an end drifts into an unwritten partnership |
| Time | hours a week each, the weekly slot | the most common later grievance |
| Money | who pays which costs, a ceiling per person, that neither pays the other (or the sum, if one does) | an unpaid invoice is how personal liability shows up |
| No dealings in a joint name | nobody signs contracts, takes money or borrows for "the project" without the other's written yes; any customer payment goes to one named person or an existing company, on the record | reduces the risk of being treated as partners (section 6) |
| Ownership of the work | everything made in the trial (code, designs, texts, customer notes, the name, the domain) belongs to a named person or company; the other transfers their rights in the form the law requires; fields of use listed where national law wants them | section 4 |
| If we stop | who keeps what, what is deleted, what is handed over and by when; whether the leaver may use what they wrote | the moment of parting is the worst time to negotiate this |
| Accounts | repository, domain, hosting, design tools: named owner, two administrators from day one | one person holding every password is a stop sign later |
| Confidentiality | customer names and notes stay inside; duration | customers spoke in confidence |
| Other work | each may keep their job; neither works on a directly competing project during the trial | narrow and time-limited so it holds |
| No equity | nothing here gives a right to shares; shares are discussed only after the review | prevents "you promised me 30%" |
| Law and signatures | governing law, date, signatures in the required form | section 5 |

Keep customers' personal data out of the terms themselves.

## 4. Who owns the work

What the law says, at EU level:

- The author of a computer program is the natural person or group of people who created it (Directive 2009/24/EC, Art. 2(1)).
- A program created jointly by several people is owned jointly (Art. 2(2)).
- The employer holds the economic rights only when an employee wrote the program as part of their duties or on the employer's instructions, unless a contract says otherwise (Art. 2(3)).

The directive is silent on contractors and co-founders. So for a trial: the person who wrote the code owns it, and code written together is jointly owned, until a contract transfers it. How a transfer must be made is national law. Three examples that change the wording of the terms:

- **Poland.** A transfer needs written form to be valid ([copyright act](https://api.sejm.gov.pl/eli/acts/DU/1994/83/text/U/D19940083Lj.pdf), Art. 53) and covers only the fields of use it names (Art. 41(2)). A contract is void in the part that covers all works, or all works of one kind, that the author will ever make (Art. 41(3)). So name the project, and sign a list of the works at the end.
- **France.** A blanket transfer of future works is void, and each transferred right is named with its extent, purpose, place and duration (Code de la propriété intellectuelle, Art. L131-1 and L131-3: search [Légifrance](https://www.legifrance.gouv.fr/)). The same list solves it.
- **Germany.** Copyright cannot be transferred ([UrhG § 29](https://www.gesetze-im-internet.de/urhg/__29.html)). The author grants exclusive rights of use (§ 31).

The template carries all three: set `law`. Use `ip-and-open-source` for the country detail and ask a lawyer when the code matters.

Three practical rules:

1. Decide before the first commit who the owner is. Options: the founder personally, an existing company, or "jointly until day 30, then as the review decides". The third is the weakest: joint ownership means neither can use the work freely without the other.
2. Check the candidate's employment contract and any tools or code they bring from elsewhere. An employer's rights or a restrictive licence can attach to the product.
3. Designs, texts and the name are works too. The domain is not copyright at all: it belongs to whoever registered it. Register it to the agreed owner.

## 5. How to sign

- An electronic signature cannot be refused legal effect just because it is electronic (Regulation (EU) No 910/2014, eIDAS, Art. 25(1)).
- Only a qualified electronic signature has the same legal effect as a handwritten one (Art. 25(2)), and one issued in any member state is recognised in all (Art. 25(3)).
- eIDAS does not change national rules on which contracts need a particular form (Art. 2(3)).

Put together: where national law demands written form for a transfer of rights, a typed name or a click in a signing tool may not meet it. A handwritten signature on paper or a qualified electronic signature does. When in doubt, print, sign by hand, scan, and keep the originals. The United Kingdom is outside the EU and has its own version of these rules: check them on [legislation.gov.uk](https://www.legislation.gov.uk/).

## 6. The accidental partnership

In several legal systems a partnership needs no document. It exists when people act as partners.

| Country | The rule and where to read it | Consequence |
|---|---|---|
| de | A civil-law partnership (GbR) is formed by the partners agreeing to pursue a common purpose; the section sets no written form ([BGB § 705(1)](https://www.gesetze-im-internet.de/bgb/__705.html)). Partners are personally liable to creditors as joint and several debtors for the partnership's debts, and an agreement between them to the contrary has no effect against third parties ([BGB § 721](https://www.gesetze-im-internet.de/bgb/__721.html)) | two people selling together under a joint name can each be liable for all the debts |
| uk | A partnership is the relation between persons carrying on a business in common with a view of profit ([Partnership Act 1890, s. 1(1)](https://www.legislation.gov.uk/ukpga/Vict/53-54/39/section/1)); the definition requires no writing | the same question arises once there is trading for profit. Check the liability rules in the Act with a solicitor |
| pl | In a civil partnership (spółka cywilna) the partners undertake to pursue a common economic goal in an agreed way. The agreement "should" be confirmed in writing, but the code does not make it void without it ([civil code](https://api.sejm.gov.pl/eli/acts/DU/1964/93/text/U/D19640093Lj.pdf), Art. 860). Partners are jointly and severally liable for its debts (Art. 864) | the same risk: ask the lawyer whether the trial has a common economic goal in this sense |
| nl | A vof is a partnership that runs a business under a common name (Commercial Code, [WvK Art. 16](https://wetten.overheid.nl/jci1.3:c:BWBR0001838&artikel=16)). Each partner is jointly and severally liable (Art. 18) | no common name, no joint trading |
| ee | In a contract of partnership (seltsing) two or more persons undertake to act for a common goal and to help reach it (Law of Obligations Act § 580: [Riigi Teataja](https://www.riigiteataja.ee/en/)) | the partners are presumed to be jointly and severally liable for its debts (§ 595) |
| fr, other | Look up the partnership that arises without registration. In France the words to search are "société créée de fait" and "société en participation" in the Code civil on [Légifrance](https://www.legifrance.gouv.fr/) | ask a lawyer: "does what we are doing count as a partnership here, who pays its debts, and how do we avoid that during a trial?" |

How to lower the risk in any country:

- No joint name, joint bank account or joint invoices during the trial.
- Any customer money goes through one named person or an existing company, and the terms say so.
- Neither borrows or signs for "the project".
- The terms say in plain words that this is a trial and that no partnership or company is intended. That sentence helps between the two people. It may not bind third parties, as the German rule shows.
- If the trial succeeds and money starts to flow, form the company before trading further (use `company-formation`).

## 7. Review grid for day 30

Each person fills this in alone, with one example per row.

| Area | Question | Example required |
|---|---|---|
| Delivery | Was there something to look at every week? | what, on which dates |
| Scope | Who made the work smaller, and when? | one instance |
| Bad news | Did I hear about each delay before the deadline? | one instance, either way |
| Customers | Did each of us talk to customers? What did each learn? | names of conversations (initials) |
| Disagreement | Did we disagree, talk and then decide? | the topic and who decided |
| Pressure | What did the other person do at the worst moment of the month? | one moment |
| Access | Do both of us hold every account? | list |
| Energy | Do I want another four years of this? | yes or no, with the reason |

Outcomes:

- **Go on:** every row has an example, there was at least one hard moment, both wrote yes. For a technical trial, the scorecard is at 80% or more and the outside developer found no serious problem.
- **Extend by a month:** two named points to fix, a harder goal.
- **Part:** any stop sign from `hard-questions.md`, or one person's account of the month contradicts the other's on facts.

The 80% line is the cookbook scorecard's own threshold, not a research finding.

## 8. If it ends badly

The same week: carry out the "if we stop" clause, transfer or delete code as agreed, remove access after the other administrator has confirmed theirs works, pay shared costs, thank the person. Write two lines in `startup/decisions.md` on what was learned about the profile. Then return to the search plan.
