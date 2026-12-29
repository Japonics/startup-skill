# Consumers, personal data, payments and the AI Act

Read the section that matches the action map. Open each article you use and note the day.

## Contents

1. When the agent talks to consumers
2. Personal data
3. Payments
4. AI Act duties that matter for agents
5. Regulated activities

## 1. When the agent talks to consumers

- **What the agent says, the company says.** A commercial practice is any act, statement or omission of a trader connected with a sale (Directive 2005/29/EC, Art. 2(d)). False information about price, availability, rights or the product is a misleading action (Art. 6). The directive does not ask who typed it. A German higher regional court applied this to a chatbot (OLG Hamm, I-4 UKl 3/25): `case-law.md`. UK: Digital Markets, Competition and Consumers Act 2024, s. 226.
- **"The AI can make mistakes" does not repair a false price.** Correct the source, limit what the agent may state, and give a way to a person.
- **An offer of the bot can bind.** If the agent promises a refund or a discount, plan to honour it unless the error was obvious to anyone. Whether you must is a question of national contract law.
- **Exclusions of liability.** Terms that take away the consumer's rights when the trader does not perform are on the list of terms that may be unfair (Directive 93/13/EEC, Annex 1(a), (b)). Digital services must also match the contract and what consumers may expect (Directive (EU) 2019/770, Arts 7 and 8).
- **Vulnerable users, pressure, invented urgency.** An agent that negotiates to keep a customer can commit an aggressive practice. See `honest-marketing`.
- **UK.** The Competition and Markets Authority has [guidance for businesses that use AI agents with consumers](https://www.gov.uk/government/publications/complying-with-consumer-law-when-using-ai-agents/complying-with-consumer-law-when-using-ai-agents). In short: you are responsible for the agent as for an employee, also when a supplier built it; tell people, set it up to respect consumer law, check it, and repair quickly.
- **The agent buys for a consumer.** The seller still owes the information and the button. Show them at the approval step. Do not take the withdrawal right away through your design.

## 2. Personal data

**Roles first.** Usually the business customer is the controller for its task and the startup is the processor. The startup becomes a controller for its own purposes: product improvement, security research, training. If the agent goes beyond the instructions and sets its own purpose, the processor can be treated as a controller (GDPR Art. 28(10)). Towards consumers the startup is normally the controller.

**What the Spanish authority says.** The AEPD has a [guide on agentic AI](https://www.aepd.es/en/guides/agentic-artificial-intelligence.pdf). Points that match this skill: the organisation stays responsible whatever the degree of autonomy; an agent should not combine untrusted input, access to sensitive information and automatic action without human supervision; responsibility cannot simply be moved to the user or to the person who "supervises"; decisions should be reversible, logged and, where they matter, checked by a second person. The Dutch authority has warned of security risks of agents with broad access to a computer. Both are the views of authorities, not law, but your authority reads them too.

**Automated decisions.** GDPR Art. 22: a decision based solely on automated processing that has legal effect on a person, or affects them similarly, needs a contract, a law or explicit consent, plus human intervention and a way to contest it.

- The Court of Justice held that a score is itself such a decision if the next company relies on it heavily (C-634/21). "A human clicks at the end" does not help when the human always follows.
- The person can ask for a meaningful explanation of the procedure and principles that were really applied (C-203/22, on Art. 15(1)(h)). So the agent's decision path must be explainable from the log.
- The Commission has proposed to change Art. 22 (COM(2025) 837). Before you advise, open the consolidated [GDPR](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679) and look at Art. 22. If its wording no longer matches this section, follow the article. The proposal's stage is in the [Legislative Observatory](https://oeil.europarl.europa.eu/oeil/en).

**Damages.** A person harmed by a breach can claim from controller and processor. A processor answers if it broke its own duties or the instructions (Art. 82(2)). Each involved party can be held for the whole and then settle with the others (Art. 82(4), (5)).

**Before release:** record of processing, legal basis per task, impact assessment where the agent profiles people or handles sensitive data at scale (`privacy-policy`, `data-processing-agreement`, `data-map-and-vendors`). Cut the data the agent can reach, not only the data it should use.

## 3. Payments

[Directive (EU) 2015/2366](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32015L2366) (PSD2), as national law:

- A payment is authorised only if the payer consented in the agreed form (Art. 64). If the payer denies it, the payment service provider must prove authentication, and the use of the instrument alone is not proof of consent (Art. 72).
- For an unauthorised payment the bank refunds without delay, at the latest by the end of the next business day (Art. 73). The payer's share is limited, and is nil without strong authentication unless the payer acted fraudulently (Art. 74).
- Electronic payments need strong customer authentication, linked to a specific amount and payee when made remotely (Art. 97). An agent cannot give the second factor for the person. An agent that holds the password and the code defeats the protection and may put the user in breach of the bank's terms.
- UK: Payment Services Regulations 2017, reg. 67 on consent.

**What follows.** Use the delegated method of a licensed provider: a virtual card or a mandate with its own limit. Do not store credentials. Show amount and payee before the person authenticates. Ask the provider in writing who bears a payment that the agent started by mistake with valid authentication. **Open:** whether a payment is authorised when the person approved a general mandate and the agent chose the wrong payee.

A payment services regulation and a third directive (PSR and PSD3, procedures 2023/0210(COD) and 2023/0209(COD)) are meant to replace PSD2. Open the page of PSD2 on EUR-Lex: it shows whether the directive is repealed and by what. If the regulation is published, read its article on application. Before that day cite PSD2, afterwards the regulation, and put the day into the plan.

If your company starts payments from accounts it does not hold, or keeps other people's money, stop: this can need a licence. Skills `payments-europe` and `regulated-product-check`.

## 4. AI Act duties that matter for agents

Classification and dates belong to `ai-act-check`. This is only what touches liability. Read whether a duty applies today in Art. 113 and 111 of [Regulation (EU) 2024/1689](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689), consolidated text.

| Duty | Who and where its start stands | Provision |
|---|---|---|
| No manipulation, no exploitation of vulnerability | every system; Art. 113(a) | Art. 5(1)(a), (b) |
| People know that they deal with an AI system, at the latest at the first interaction | providers of systems that talk to people; Art. 113, general date | Art. 50(1), (5) |
| Marking of generated content | providers of generative systems; Art. 113, general date, and Art. 111(4) for older systems | Art. 50(2) |
| Logs, human oversight with a stop, instructions for use | high-risk systems only; Art. 113(c)(i) for Annex III, (c)(ii) for Annex I products | Arts 12, 13, 14 |
| Deployer follows instructions, assigns competent people, monitors, keeps logs at least six months | high-risk systems only, same timetable | Art. 26 |
| A customer who relabels or changes the purpose becomes provider | high-risk systems | Art. 25(1) |

- **There is no category "agent" in the act.** The Commission's AI Act Service Desk says so in a preliminary answer: an agent is an AI system, sometimes built on a general-purpose model, and the normal rules apply.
- **Outside high risk, human oversight is not a duty of the AI Act.** It is still what a court, a buyer and an insurer will ask about. Say it like this. Do not claim that the act requires approval gates for every agent.
- **A breach helps the claimant.** Under product liability law, breaking a mandatory safety requirement can create the presumption of a defect (Directive (EU) 2024/2853, Art. 10(2)(b)). In fault law it can show carelessness.

## 5. Regulated activities

An agent that recommends investments, compares insurance, assesses credit, suggests a diagnosis or drafts legal claims may perform a regulated activity, whoever "decides". The label "for information only" does not change what the product does. Level E in the action map: `regulated-product-check` and a specialist first.
