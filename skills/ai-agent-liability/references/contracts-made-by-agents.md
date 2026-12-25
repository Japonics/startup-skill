# When an agent orders, accepts or promises

Read this when the agent can place orders, accept terms, cancel, negotiate or make promises. Checked 2026-12-25. Each point is marked **settled**, **likely** or **open**.

## Contents

1. What is settled
2. What is likely
3. What is open
4. Rules of the six countries
5. Texts that are not law but show the direction
6. What to build because of this

## 1. Settled

- **An AI system is not a party.** It has no legal personality in EU law or in the national codes read for this skill. A person or a company stands behind each declaration.
- **A contract may be made by electronic means.** Directive 2000/31/EC, Art. 9(1). The article removes obstacles. It does not say when an automated system binds the one who uses it.
- **An online seller owes information and an acknowledgement.** Directive 2000/31/EC, Arts 10 and 11: the steps to the contract, a way to correct input errors, an acknowledgement of the order. Businesses may agree otherwise, consumers may not. The articles have exceptions for contracts made only by email. A seller whose customers arrive through agents still owes all of it.
- **The person who uses the system makes the declaration, not the system.** In German law the Federal Court of Justice said so for an automated booking system: judgment of 16 October 2012, X ZR 37/12. The content is found by asking how a human addressee may understand the declaration, not how the system would process it. The case concerned rule-based software, not an AI agent.

## 2. Likely

- **An order inside the user's instructions, permissions and limits binds the user.** The agent then works as a tool for a declaration the user wanted in general, even if not in each detail. The national codes below, the UNCITRAL model law (Art. 7) and the model rules of the European Law Institute point the same way.
- **An unexpected result alone is no way out.** UNCITRAL Model Law on Automated Contracting, Art. 7(3): an action is not denied attribution to a person only because its result was unexpected. A mistake in the motive is usually the user's risk under national law too.
- **A partner who knew or had to know that the agent had gone wrong is less protected.** The model law offers states an optional rule on this (Art. 8). A Singapore court looked at what the programmers knew when it judged trades between algorithms at absurd prices: see `case-law.md`. The rules on mistake in the national codes lead to similar questions.

## 3. Open

- **An order outside the mandate.** The agent buys the wrong thing, ten times the quantity or above the limit. Is the user bound because they put the agent into circulation, or free as if an agent without authority had acted? The rules on authority were written for people. Whether courts apply them to software, directly or by analogy, is not settled. No decision on an AI agent was found in the six countries.
- **Who is liable when nobody is bound.** A human agent without authority may be liable to the third party. An AI system cannot be. Whether the user or the provider takes its place is open.
- **Two agents negotiating.** What counts as knowledge, offer and acceptance when no person reads the messages.
- **Agents of consumers.** Whether a consumer is bound by a purchase the agent made beyond the instruction. The proposal in section 5 does not settle it either.

Say this to the founder in these words. Do not present the likely reading as the law.

## 4. Rules of the six countries

Starting points for the lawyer. The articles say how declarations, mistakes and authority work among people. How far they fit an agent is the open question.

| Country | Declaration and interpretation | Mistake | Acting without authority | Read in |
|---|---|---|---|---|
| **pl** | Civil Code Art. 60 (will shown by any conduct, also electronic), 61 § 2, 65 | Art. 84: towards another person, a mistake counts only if that person caused it, knew of it or could easily have noticed it | Arts 95, 103: a contract waits for confirmation | consolidated text of 2025 |
| **de** | BGB §§ 133, 157; duties of the online trader § 312i | §§ 119, 120 (also wrong transmission), 121, 122: rescission costs damages for the other side's reliance | §§ 164, 177, 179 | English translation of the ministry, current |
| **fr** | Civil Code Arts 1113 and following; online contracts Arts 1125 to 1127-4 | Art. 1132 | Art. 1156: no effect on the principal unless the third party legitimately believed in the authority; Arts 1157, 1158 | English translation of the 2016 reform. The official site refused access: read the current text on Légifrance |
| **nl** | BW 3:33 and 3:35 (reasonable reliance), 6:227b, 6:227c for online contracts | BW 6:228 | BW 3:61(2) (appearance of authority), 3:66, 3:69, 3:70 | official text in force 2026 |
| **ee** | TsÜS §§ 68, 69, 75; VÕS §§ 9, 37, 42 and following | TsÜS § 92 | TsÜS §§ 115, 118(2), 128 to 131 | English translations of older versions: check the current text in Riigi Teataja |
| **uk** | common law; Electronic Commerce Regulations 2002, reg. 11 for online orders | common law | common law of agency, including apparent authority | Statute read. The case law was not: ask an English, Scottish or Northern Irish lawyer |
| **other** | the national civil code | | | find: declaration of intent, mistake, agency without authority, online contracts |

## 5. Not law, but useful

- **UNCITRAL Model Law on Automated Contracting (2024).** Covers the whole life of a contract. Art. 7: first the procedure the parties agreed, otherwise the person who uses the system for that purpose. The guide names what matters when it is unclear who that is: who deploys the system, who controls its settings, who benefits. A model law binds nobody until a state adopts it. Look at the UNCITRAL status page for adoptions.
- **European Law Institute, guiding principles and model rules on digital assistants for consumer contracts (approved 2025).** The interim report of the project starts from attribution to the person who uses the assistant. The final text was not read for this skill.
- **Proposal for a Digital Fairness Act, COM(2026) 1100 of 11 November 2026.** Not law. Its Art. 26 would oblige a trader who offers consumers an automated contracting system to let them set and change its parameters, to ask at first use whether every contract, only some types within limits, or none needs confirmation, and to disclose paid placement and conflicts of interest. Art. 25 deals with human contact. Check the stage of the procedure before you mention it to anyone, and build the setting anyway: it is good practice whatever happens to the text.

The first bullet has one direct use. **Agree the procedure.** Where you have a contract with the other side, or a platform does, write down which messages of an agent bind, up to what amount, and how a person confirms the rest.

## 6. What to build because of this

1. A mandate in writing that the user can see and narrow: action table, limits, recipients.
2. Approval that shows other party, subject, total price, term and cancellation before anything binding.
3. A line to the third party: this message comes from an AI system acting for X; orders above Y need written confirmation. A partner who has read this can hardly claim to have relied on more.
4. The contract documents kept with the log, so that the user can read what they agreed to.
5. For consumers: the information and the order button reach the person, not only the agent. Withdrawal: skill `returns-and-refunds`.
6. No click on "I have read the terms" by an agent without an instruction that covers it. Whether such a click binds is open, and the statement is false if nobody read anything.
