# Who answers for what

Read this to fill the responsibility table. The texts of the national codes are linked in `contracts-made-by-agents.md`, section 4.

## Contents

1. Four roles
2. Contract: the first question
3. Fault: when there is no contract
4. Liability for helpers
5. Limits that a contract cannot remove
6. There is no AI Liability Directive
7. The split used in our documents

## 1. Four roles

| Role | Who | Usually answers for |
|---|---|---|
| Model provider | supplies the model by API | the service it promised, some claims about intellectual property; its terms put the use on you |
| Provider of the agent | the startup | what it promised, what it built, the controls, the subcontractors it chose |
| Deployer | the business customer that uses the agent | its instructions, its data, its own customers, its duties as employer or controller |
| User or outsider | consumer, applicant, supplier, passer-by | their own acts; they are protected, not responsible |

One company can hold two roles. A startup that uses its own agent in customer support is provider and deployer. A customer that puts its name on the agent can move from one role to the other: AI Act Art. 25(1), Directive (EU) 2024/2853 Art. 4(10).

Ask for each action: who chose the goal, who set the limits, who could have stopped it, who promised what to whom, who earned from it. Courts and the UNCITRAL guide ask about control and benefit in much the same way.

## 2. Contract: the first question

**Settled.** Between parties to a contract, the contract decides first, within mandatory law. If your product text says "checks every invoice", an invoice that nobody checked is a breach even if the model was "only a tool".

**Settled.** A party who performs through software performs. The debtor answers for the result or the care promised. In Dutch law there is an express rule for a thing that is unsuitable for the performance: the failure is attributed to the debtor, unless that would be unreasonable (BW 6:77).

**Likely.** Poor output inside the mandate is measured against what was promised and against the care of a professional: Polish Civil Code Art. 355 § 2, BGB § 276, French Civil Code Arts 1231-1 and following. "AI can make mistakes" helps to set expectations. It does not excuse missing tests.

## 3. Fault: when there is no contract

A person whom the agent insults, scams or sends to the wrong hospital has no contract with you.

- **Settled.** The general rules on fault apply: Polish Civil Code Art. 415, BGB § 823, French Civil Code Arts 1240 and 1241, BW 6:162, Estonian VÕS §§ 1043 and following, the tort of negligence in the UK. There must be damage, a breach of a duty of care and a causal link. Many systems protect pure financial loss less than injury or property.
- **Likely.** The duty of care of someone who releases an agent includes: tests before release, limits, supervision in proportion to the risk, reaction to reports, and protection against attacks that are known. Manipulation by hostile text is known: `controls-and-evidence.md`, section 2.
- **France, open.** The keeper of a thing answers for damage the thing causes (Art. 1242, first paragraph). Whether an AI agent is a "thing" and who keeps it is a question for a French lawyer.
- **UK.** The UK Jurisdiction Taskforce, a group led by the judiciary and the profession, published a legal statement on liability for AI harms. According to a law firm's summary: AI has no legal personality, contract is the main basis, negligence can apply to developers and deployers. The statement does not deal with the formation of contracts. It is persuasive, not binding. Read the original on the Taskforce's page at [LawtechUK](https://lawtechuk.io/ukjt/) before you cite it.

## 4. Liability for helpers

Every code has a rule for damage done by people you use: Polish Civil Code Arts 429, 430 and 474; BGB §§ 278 and 831; French Civil Code Art. 1242; BW 6:76, 6:170 and 6:171; Estonian VÕS § 1054 and TsÜS § 132; vicarious liability in the UK.

**Open.** These rules speak of people. Scholars argue about applying them to AI by analogy. The practical point is small: the one who uses the agent is responsible for their own choice, set-up and supervision anyway.

**Settled.** Your subcontractors are helpers. If the model provider fails, you answer to your customer and then try to recover from the provider, whose own terms limit what you get back. The gap stays with you. That gap is what the liability cap and the insurance are for.

A useful comparison comes from the UK Competition and Markets Authority, in its [guidance on AI agents](https://www.gov.uk/government/publications/complying-with-consumer-law-when-using-ai-agents/complying-with-consumer-law-when-using-ai-agents): a business is responsible for its agent as it would be for an employee, also when another company built the agent.

## 5. Limits that a contract cannot remove

| Country | Between businesses | Towards consumers |
|---|---|---|
| EU | product liability towards an injured person: Directive (EU) 2024/2853 Art. 15 | unfair terms: Directive 93/13/EEC, Annex 1(a) and (b); conformity of digital services: Directive (EU) 2019/770 |
| **pl** | intent: Civil Code Art. 473 § 2 | Arts 385¹ and 385³ |
| **de** | intent: BGB § 276(3); standard terms are reviewed also between businesses: §§ 307, 310(1) | § 309 no. 7: life, body, health, gross negligence |
| **fr** | a clause that empties an essential duty: Civil Code Art. 1170; significant imbalance in standard-form contracts: Art. 1171; Art. 1231-3 on gross or wilful fault | consumer code: ask the lawyer |
| **nl** | reasonableness: BW 6:248(2); intent and conscious recklessness are the classic limit | BW 6:233, 6:236, 6:237 |
| **ee** | intent: VÕS § 106(2) | VÕS §§ 42 and following |
| **uk** | death or injury through negligence cannot be excluded, other loss only if reasonable: Unfair Contract Terms Act 1977, s. 2 | Consumer Rights Act 2015, ss. 57, 62, 65 |

A sentence such as "the user is solely responsible for everything the agent does" fails twice. It does not bind outsiders, and towards consumers, often also in standard terms between businesses, it may be void.

## 6. There is no AI Liability Directive

The proposal (procedure 2022/0303(COD)) would have eased the burden of proof in fault claims about AI. The Commission withdrew it. The notice is [C/2025/5423](https://eur-lex.europa.eu/eli/C/2025/5423/oj/eng) in the Official Journal. So fault liability for AI stays national. Correct any document that announces the directive.

What remains at EU level is the product liability directive: `product-liability.md`.

## 7. The split used in our documents

The annex, `terms-of-service` (its reference case for AI agents and the worked example) and this skill use one split:

| Event | Who answers between the parties |
|---|---|
| wrong instruction, wrong facts, accounts that should not have been connected | customer |
| action that a user approved after a correct preview | customer |
| action inside the mandate that was carried out as the settings allow | customer |
| poor quality of an action or text inside the mandate | the service promise in the main agreement decides |
| action outside instructions, permissions or limits | provider |
| missing approval, or action different from the preview | provider |
| approval, limit, stop or log did not work as described | provider |
| manipulation by hostile text although the promised measures were in place | shared: agree it. The annex leaves it to the general rules |
| the same, without the promised measures | provider |
| failure of the model provider | provider, as for its own act |
| misuse by the user against the rules | customer |

This is a fair starting point that a buyer's lawyer can accept. It is a proposal for negotiation, not a statement of the law.
