# When the company cannot pay: directors' duties

Load this in workflow step 2 whenever the debts check shows a shortfall, something is overdue, or the founder is unsure. Country codes: `pl de fr nl ee uk other`.

**Read this first.** These duties are serious, personal and different in every country. This file exists so that an agent recognises the situation and sends the founder to an insolvency lawyer in the company's country within days, with the right papers. It does not determine whether a company is insolvent, when a period started, or what a director must do. The filing periods stand in the acts named. Insolvency law is reformed often (section 4), so open the provision and confirm the period in the current text before you state it. If it cannot be opened, say so and send the founder to the lawyer without a number: the advice is the same.

## 1. The rule in one paragraph

Once a company can no longer pay debts that are due, the ordinary calendar stops applying. In many countries the people who run it must then file for insolvency within a few weeks. If they are late they may be liable with their own assets, and in some countries it is a criminal offence. The periods usually run from a fact (the day the company could not pay), not from the day the founder noticed.

## 2. What to do in the first week

1. **Write down the date** the company first failed to pay something due, and what it was.
2. **Make the two lists**: what the company owns at sale value, and what it owes with due dates. Run `scripts/liabilities_check.py`.
3. **See an insolvency or restructuring lawyer in the company's country this week.** Take the papers in section 6.
4. **Do not pay selected creditors**, above all yourself, family, shareholders or a friendly supplier, before that conversation.
5. **Do not take on new debts** the company cannot repay: no new orders on credit, no customer prepayments.
6. **Keep paying nothing in secret and hiding nothing.** Keep records of every decision from now on, with reasons.
7. **Do not resign to escape.** It usually does not remove liability for what arose earlier.
8. **Ask about restructuring.** In several countries there are procedures that start before insolvency and are closed afterwards.

Why the order matters: the things founders do by instinct (pay the people they know, take one more deposit, wait for the round) are the things insolvency law penalises.

## 3. By country

| | Trigger and period | Who is liable and how | Source |
|---|---|---|---|
| pl | File within 30 days of the day the ground arose ([Insolvency Law](https://api.sejm.gov.pl/eli/acts/DU/2003/535/text/U/D20030535Lj.pdf) Art. 21(1)). Two grounds: the company has lost the ability to pay debts that are due, presumed when payment is more than three months late (Art. 11(1) and (1a)); or a company's money debts have exceeded its assets for more than 24 months, with loans from shareholders and some others left out (Art. 11(2) to (4)) | Everyone entitled to run and represent the company must file, and answers for damage caused by not filing in time (Art. 21(2), (3)). Board members of a sp. z o.o. are jointly liable for its debts if enforcement against it fails, unless they filed or a restructuring was opened in time, were not at fault, or the creditor lost nothing (KSH Art. 299) | [Prawo upadłościowe](https://api.sejm.gov.pl/eli/acts/DU/2003/535/text/U/D20030535Lj.pdf) and [Kodeks spółek handlowych](https://api.sejm.gov.pl/eli/acts/DU/2000/1037/text/U/D20001037Lj.pdf), consolidated texts |
| de | File without culpable delay, at the latest 3 weeks after inability to pay (Zahlungsunfähigkeit) and 6 weeks after over-indebtedness (Überschuldung): Insolvenzordnung § 15a(1). If a GmbH has no managing director, every shareholder who knows must file (§ 15a(3)) | Late, missing or incorrect filing: up to 3 years' imprisonment or a fine; negligent: up to 1 year or a fine (§ 15a(4), (5)). After insolvency arises, managers may make only payments consistent with a prudent manager's care and must repay others (§ 15b(1), (4)); once the period has passed without a filing, payments are as a rule not consistent with that care (§ 15b(3)). Claims lapse after five years (§ 15b(7)) | [InsO § 15a](https://www.gesetze-im-internet.de/inso/__15a.html) and [§ 15b](https://www.gesetze-im-internet.de/inso/__15b.html) |
| fr | Declare the cessation of payments within 45 days of the date it occurred. Cessation of payments means available assets (cash and credit lines) cannot cover debts that are due | A court may ban a director from managing a company for up to 15 years where the delay was knowing; it is not automatic. The court fixes the date of cessation, and acts in a "suspect period" of up to 18 months before can be annulled. Conciliation is available if payments stopped less than 45 days ago | Service Public Entreprendre, [sheet F22352](https://entreprendre.service-public.gouv.fr/vosdroits/F22352) |
| nl | When a bv cannot pay its taxes, it must report this (melding van betalingsonmacht) to the tax office within 2 weeks after the date the tax was due on the return; for an additional assessment, within 2 weeks after its final payment date. Covers payroll taxes, VAT and others. If the company belongs to a sector pension fund, report there too | A late or incomplete report is not valid, and the tax office can then hold the director liable for the unpaid tax. A report is not a request for deferral | Belastingdienst, "Melding van betalingsonmacht": search for it on [belastingdienst.nl](https://www.belastingdienst.nl/) |
| ee | The board of an OÜ files promptly, at the latest 20 days after the day the insolvency became evident, if the insolvency is not temporary because of the company's economic situation (Commercial Code § 180) | After that day the board may make only payments that fit the care expected of it; board members jointly compensate the company for others (§ 180) | [Äriseadustik (Commercial Code), English text](https://www.riigiteataja.ee/public-api/api/v1/en/akt/527022024004/blob-html) |
| uk | The Act names no number of days. Once a director knew or ought to have concluded that there was no reasonable prospect of avoiding insolvent liquidation or administration, they must take every step to minimise the potential loss to creditors (Insolvency Act 1986, s 214(2), (3)) | If the company then goes into insolvent liquidation, the court may order the director to contribute to its assets (s 214(1)). The standard is a reasonably diligent person with both the knowledge expected of someone in that role and the director's own (s 214(4)). Shadow directors are included (s 214(7)). Director disqualification is a separate risk | [Insolvency Act 1986 s 214](https://www.legislation.gov.uk/ukpga/1986/45/section/214) |
| other | Ask a lawyer: how many days there are to file and what starts the clock; who must file; when directors are liable with their own assets or criminally; which payments are forbidden meanwhile; whether a pre-insolvency restructuring procedure exists | | |

Notes on the table:

- "Inability to pay" and "over-indebtedness" are legal terms with tests and case law. A shortfall in `liabilities_check.py` is a reason to see a lawyer, not a finding.
- The Dutch duty concerns tax debts and personal liability for them; Dutch insolvency law has more to it. Ask a lawyer.
- In Poland and Germany the periods are short enough that "after the holidays" can be too late.

## 4. EU background

- **[Directive (EU) 2019/1023](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32019L1023)** on preventive restructuring. Art. 19: where there is a likelihood of insolvency, directors must have due regard at least to (a) the interests of creditors, equity holders and other stakeholders, (b) the need to take steps to avoid insolvency, and (c) the need to avoid deliberately or grossly negligent conduct that threatens the viability of the business. Art. 20 and 21: an insolvent entrepreneur must have access to at least one procedure leading to a full discharge of debt within no more than three years. What it means for a founder: national law has early-warning tools and restructuring procedures, and a personally liable sole trader has a route to a fresh start. The national rules decide the detail.
- **[Directive (EU) 2026/799](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:L_202600799)** harmonising certain aspects of insolvency law. Art. 40: directors must request insolvency proceedings within three months of the day they knew, or could reasonably be expected to have known, that the company is insolvent under national law. It binds the founder only through the national act: look for that act in the transposition list on EUR-Lex. Three months is an outer limit for national law; a founder follows the national period in force on the day, which in several countries is much shorter.
- The United Kingdom is outside both.

## 5. Things that are challenged afterwards

Across countries, a liquidator or administrator looks back at the months before insolvency. Typical targets, to raise with the lawyer:

- Repaying loans from founders, shareholders or family ahead of others.
- Paying one supplier in full while others wait.
- Selling assets cheaply, especially to someone connected.
- Granting new security for old debts.
- Dividends or bonuses when the company could not afford them.
- Taking customer prepayments for something the company could no longer deliver.

France shows the mechanism: the court sets the date payments ceased, and acts in the period before it can be annulled.

## 6. What to take to the lawyer

- The debts list with due dates and the output of `scripts/liabilities_check.py`.
- The assets list at sale value.
- Bank statements for six months.
- Articles of association, the register extract, who the directors were and when.
- Loan, lease and guarantee contracts, with any personal guarantees marked.
- The latest accounts and management accounts.
- Employment contracts (count and notice periods, not personal details in the first email).
- The date and facts written down in section 2 step 1.

Ask: Is the company insolvent under our law, and since when? What is my filing deadline? Is restructuring possible? Which payments may I still make? What is my personal exposure, and what reduces it from today? What happens to employees and to me?

Template: `assets/lawyer-brief-template.md`.

## 7. Sole traders and partnerships

A sole trader has no separate company: business debts are personal debts, and deregistering does not cancel them. Partners in a general partnership are usually liable personally. The discharge procedures under Directive 2019/1023 exist for this case. Ask a lawyer or a public debt-advice service in the country.

## 8. The founder

Insolvency is frightening and common. It is a legal state of a company, not a verdict on a person. Founders in this position often stop sleeping and stop opening post, which makes everything worse. Say this plainly, keep the next step small (the two lists, the appointment), and point to `founder-wellbeing`. If the founder mentions thoughts of self-harm, stop the work and follow that skill at once.
