# Reference case: AI assistant or AI agent that acts for the user

This case is drawn from several public documents of this type and names none of them on purpose. The model wording is our own. It is not a text to publish: adapt it to the product facts and have a lawyer in the right country review it.

Complete worked example: `assets/example-terms-ai-agent.md`. For the AI Act classification itself use the `ai-act-check` skill.

## 1. What this type is

Two products share a name. An **assistant** produces text, code or images that a person then uses. An **agent** also does things: sends an email, books, buys, edits files, calls other systems, with the user's accounts. An assistant's terms are about output. An agent's terms are about **authority**: what it may do, who allowed it, who can stop it, and who answers when it does something nobody asked for.

Add the base case for the buyer: `case-b2b-saas.md` or `case-consumer-app.md`. This file covers only what AI adds.

The weakness seen most often in public terms: one sentence that makes the user "solely responsible for everything the agent does", with nothing about approval, limits, a log or a stop button. A business buyer will not sign it, and towards a consumer it is unlikely to hold. The good documents tie the user's responsibility to the controls the provider really gives.

## 2. Clause map

| Clause | Good documents | Weak documents | Why it matters | Provision |
|---|---|---|---|---|
| What the agent does | List of action types, which are on by default, which need approval | "The AI can take actions on your behalf" | The user cannot authorise what is not described | CRD Art. 6(1)(a) for consumers; national agency law |
| Instructions and authority | Acts within instructions, granted permissions and set limits; the user can narrow or withdraw them at any time | Any action is deemed authorised | Whether the user is bound by a contract the agent made is national law, so define the authority narrowly | national civil code |
| Human approval | Payments, contracts, deletion, publishing and messages to new people wait for a confirmation unless the user switches that off for a type of action | "You should supervise the agent" with no function for it | Oversight must be possible before it can be a duty | AI Act Art. 14 and Art. 26(2) for high-risk systems; good practice elsewhere |
| Responsibility for actions | User answers for instructions and approved actions; provider answers for acting outside instructions, permissions or limits, and for broken controls | Everything on the user | Fair split; survives review of standard terms | national law; UCTD Annex (b) |
| Log and stop | Every action recorded with time, instruction and result; stop control; the log can be exported | Not mentioned | Without a log neither side can prove anything | AI Act Arts 12, 26(6) for high-risk systems |
| Connected accounts | Only accounts the user may connect, minimum permissions, disconnect at any time, tokens deleted | User must hand over passwords | Third-party terms may forbid automation; secrets are a security risk | GDPR Arts 25, 32 |
| Third parties | Agent says that it is AI and for whom it acts; user may not hide this | Silent, or presented as a human feature | Statutory transparency duty | AI Act Art. 50(1), (5) |
| Output rights | User gets whatever rights the provider has; similar output can appear for others; no promise of copyright protection | "You own the output" and nothing else | Purely generated output may have no copyright | national copyright law |
| Accuracy | Concrete: output can be wrong, which kinds need checking, what the product does to reduce errors | A block of capitals disclaiming everything | A disclaimer does not replace conformity towards consumers | Directive (EU) 2019/770 Arts 7, 8 |
| Training on inputs | No training by default, or a clear separate choice; same duty passed to model providers | Buried in the content licence, on by default | Trade secrets, personal data, trust | GDPR Arts 5(1)(b), 6, 28(3)(a) |
| Model providers | Named in a list with location and role; notice before a change; provider stays responsible for them | "We use third parties and are not liable for them" | They are subcontractors and often sub-processors | GDPR Art. 28(2), (4) |
| Usage limits and credits | Unit explained, balance visible, warning before the limit, extra spending off by default, no charge for the provider's own failures | Units defined by the provider, balance final, credits used by failed runs | An unpredictable bill is the main complaint | CRD Arts 6(1)(e), 22; UCTD Annex (l), (m) |
| Forbidden use | Short list tied to real risks: prohibited practices, high-risk uses, evading technical barriers, bulk messages without a legal basis, impersonation | Ten pages copied from a model provider | You must pass on the upstream rules, in words the user understands | AI Act Arts 5, 6, 25; DSA Art. 14 |
| Change of model | May change models; tells users about changes that alter results or data location | Silent swaps | For consumers it can be a modification | Directive (EU) 2019/770 Art. 19 |

## 3. Decisions the founder must make

1. **The action table.** For each action type: allowed, allowed with approval, or never. This is a product decision, and the terms copy it.

   | Action | Suggested default |
   |---|---|
   | read connected data, draft, summarise | allowed |
   | write in the user's own workspace, reversible | allowed, logged, with undo |
   | message someone outside the organisation | approval |
   | spend money, accept a contract, publish | approval, plus a spending limit |
   | delete permanently, change access rights | approval each time |
   | decide about a person's job, credit, benefits or health | not offered without the `ai-act-check` skill and a lawyer |

2. **What you answer for.** Decide which failures are yours: action without required approval, action over a limit, a stop control that does not work, a leaked token.
3. **Who controls the approval settings.** In a company the administrator does, and every change is logged.
4. **Training.** Default off is the easiest to defend. If on, it needs its own legal basis, its own switch and its own text.
5. **Unit of charge.** Per task, per action, per seat. Avoid units that only you can measure, or show how you measure them.
6. **Retention of prompts, outputs and logs.** Separate periods, equal to those in the privacy policy.
7. **Upstream terms.** Read each model provider's agreement for permitted uses, regions, retention and what must be passed on. Record it in the vendor list (`data-map-and-vendors`).

## 4. AI Act: what reaches the terms

The duties start in stages (Art. 113, transitions in Art. 111). Read both in the consolidated text before you say which applies to this product.

- **Art. 50(1):** a system meant to interact with people is designed so that they know it is AI. The duty is on the provider of the system. The information comes at the latest at the first interaction (Art. 50(5)). The Commission's guidelines (C(2026) 7702, paragraph 31) say this covers agents that make bookings, handle correspondence, negotiate or buy, and that an agent should disclose both that it is artificial and **the person for whom it acts**, to third parties and, at key steps such as authorisation, to its own user. Guidelines are the Commission's reading, not law, but expect authorities to follow them.
- **Art. 50(2):** generated audio, image, video and text is marked in a machine-readable way. For systems already on the market, compare the launch day with the transition in Art. 111(4).
- **Art. 50(4):** the user who publishes a deep fake, or AI text on matters of public interest without human review and editorial responsibility, discloses it. Tell users that this duty is theirs.
- **Art. 5 and Annex III:** forbid prohibited practices outright, and forbid high-risk uses unless the product was built and assessed for them. A customer that puts its name on the system, or changes its purpose into a high-risk one, can become the provider (Art. 25). The high-risk rules start later than the rest: read the day in Art. 113 of the consolidated text and use the `ai-act-check` skill.
- **GDPR Art. 22:** decisions based solely on automated processing with legal or similarly significant effects on a person are restricted. An agent that rejects applicants or customers can fall here whatever the terms say.

## 5. Traps

- **"The user is responsible" does not bind third parties.** A person hurt by the agent's action can still turn to you.
- **Contracts made by an agent.** Whether and when they bind the user is decided by national law. No EU act settles it in general. Use approval for contracts, and give the user the facts before approving: other party, subject, total price, cancellation terms.
- **Consumer purchases through an agent.** The seller owes the pre-contract information and the button to the consumer. If the agent clicks through, the user may never see them. Show them at approval.
- **Payments.** Do not store card data or bank passwords in the agent. Use a payment provider's delegated method. See `payments-europe`.
- **Messages.** The user needs a legal basis to send marketing. An agent makes an unlawful campaign faster. See `consent-and-forms`.
- **Other sites' rules.** Permitted automation must not include evading login walls, technical blocks or bot checks.
- **Product liability.** Directive (EU) 2024/2853 counts software and AI systems as products. It works through national law and covers products placed on the market after the day named in Art. 2(1) (per country: `ai-agent-liability`). Liability towards an injured person cannot be excluded by contract (Art. 15).
- **Claims.** "Fully autonomous" and "never makes mistakes" become part of what a consumer may expect. See `honest-marketing`.

## 6. Model wording for the clauses specific to this type

> **What the agent may do.** The agent acts only (a) on your instructions, (b) with the accounts and permissions you gave it, and (c) within the limits in your settings. The table in annex [n] shows each type of action and whether it needs your approval. You can narrow these permissions or withdraw them at any time.

> **Approval.** Before the agent spends money, accepts a contract, publishes, deletes permanently or writes to someone outside [your organisation], it shows you what it is about to do, with whom and at what cost, and waits. An action you do not approve within [period] is dropped. You may switch approval off for the types of action that allow it. We record who did so and when.

> **Who answers for what.** You answer for your instructions, for the accounts you connect and for actions you approved or allowed in your settings. We answer, as set out in section [liability], when the agent acts outside your instructions, permissions or limits, or when the approval, limit, log or stop function does not work as described.

> **Stop and log.** You can stop the agent at any time with [control]. It starts no further step after that. Steps already completed with third parties may not be reversible. Each action is recorded with its time, the instruction, the approval and the result. You can view and export the log for [period].

> **Dealing with other people.** When the agent contacts someone, it says that it is an AI system and on whose behalf it acts. You may not remove or contradict this notice.

> **Your content and the output.** What you enter stays yours. As between you and us, the output is yours too, as far as rights in it exist. Others may receive similar output. We do not promise that output is protected by copyright or free of third-party rights.

> **Checking the output.** Output can be wrong, incomplete or out of date even when it sounds certain. Check it before you rely on it, above all for [legal, medical, financial or safety] matters.

> **Training.** We do not use your content or output to train AI models and we do not allow our model providers to do so. [If you switch on "Help improve the product", we use ... until you switch it off.]

> **Model providers.** We use the providers listed at [address], which shows their role and the place of processing. We answer for them as for our own acts. We tell you [number] days before adding or replacing one that processes your content.

> **Usage.** Your plan includes [number] [units] per [period]. One [unit] is [plain definition]. We warn you at [percentage]. At the limit the agent pauses. It continues at extra cost only if you switched that on and set a maximum. Work that failed because of an error on our side does not count.

## 7. Provisions to open

AI Act: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R1689 . Amendment: https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng . Guidelines on Art. 50: https://digital-strategy.ec.europa.eu/en/library/guidelines-transparency-obligations-providers-and-deployers-ai-systems . GDPR: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32016R0679 . Product liability: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024L2853 .
