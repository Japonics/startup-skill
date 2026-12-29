# Roles and classification under the AI Act

Based on [Regulation (EU) 2024/1689](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689) in its consolidated text. Not reviewed by a lawyer. Summaries are in our words: open the article itself, in the current consolidated version, before you rely on a reading. Start dates are in Art. 113 and 111: see `duties-and-dates.md`.

## Contents

1. Scope and roles
2. Prohibited practices (Art. 5)
3. High-risk through a product (Art. 6(1), Annex I)
4. High-risk by area (Art. 6(2), Annex III)
5. The Art. 6(3) exception
6. Transparency duties (Art. 50)
7. General-purpose models
8. Typical startup cases
9. Worked example (made up)

## 1. Scope and roles

**Where it applies** (Art. 2). To providers placing AI systems on the EU market or putting them into service there, wherever they are established; to deployers established or located in the EU; and to providers and deployers elsewhere when the output is used in the EU. A UK or US company selling to EU customers is covered.

**Outside scope**, among others: purely personal, non-professional use; research and development before a system is placed on the market; military use.

| Term | Art. 3 | Meaning in our words |
|---|---|---|
| AI system | (1) | Machine-based, works with some autonomy, infers from its inputs how to produce predictions, content, recommendations or decisions |
| Provider | (3) | Develops a system or model, or has it developed, and places it on the market or puts it into service under its own name or trademark, paid or free |
| Deployer | (4) | Uses a system under its authority, except for personal non-professional activity |
| Placing on the market | (9) | First making available on the EU market |
| Putting into service | (11) | Supply for first use to a deployer, or for own use, for the intended purpose |
| Intended purpose | (12) | The use the provider specifies, including in instructions, promotional and sales material and statements |
| Substantial modification | (23) | A change after launch, not foreseen in the original assessment, that affects compliance or changes the intended purpose |
| General-purpose AI model | (63) | A model of significant generality that can perform a wide range of tasks and be integrated into many systems |
| Deep fake | (60) | Generated or manipulated image, audio or video that resembles real people, objects, places or events and would falsely appear authentic |

**Role tests for a startup.**

| Situation | Role | Why |
|---|---|---|
| The team uses a chat assistant, a coding assistant, a transcription tool | Deployer | Uses someone else's system at work |
| The product has a feature built on a model reached through an API, offered under the startup's brand | Provider of that AI system. The model's maker stays provider of the model | The system with the startup's name on it is the startup's system |
| The startup resells another company's AI product under that company's brand | Distributor | Lighter duties, but see the next row |
| The startup puts its own brand on someone else's high-risk system, changes it substantially, or points a non-high-risk system at a high-risk purpose | Provider of a high-risk system | Art. 25(1)(a), (b), (c) |
| The startup uses its own AI feature internally | Provider and deployer | Putting into service for own use counts |

"Intended purpose" includes marketing. A general assistant advertised as "screens your applicants" has that purpose.

When a startup becomes a provider under Art. 25, the original provider must co-operate and supply the information and technical access needed (Art. 25(2)), unless it clearly stated that its system must not be turned into a high-risk one. Many model providers' usage policies say exactly that: read them before building in a high-risk area.

## 2. Prohibited practices (Art. 5)

They apply whatever the company's size. Read the start in Art. 113, third paragraph, point (a): points (ba) and (bb) have a date of their own there. The fines are the highest in the Act: read the ceiling in Art. 99(3). For small and medium-sized companies the lower of the two figures counts (Art. 99(6)).

| Point | Practice, in summary | Startup features that come close |
|---|---|---|
| (a) | Subliminal, manipulative or deceptive techniques that materially distort behaviour and cause or are likely to cause significant harm | Persuasion engines tuned on psychological weak spots; dark-pattern optimisers |
| (b) | Exploiting vulnerabilities due to age, disability or social or economic situation, with likely significant harm | Products for children, older people, people in debt |
| (c) | Social scoring leading to unfavourable treatment in unrelated contexts or out of proportion | "Trust scores" built from behaviour across unrelated services |
| (d) | Predicting that a person will commit a crime based solely on profiling or personality traits | |
| (e) | Building facial recognition databases by untargeted scraping of the internet or CCTV | Scraping profile photos to train or match faces |
| (f) | Inferring emotions in workplaces and education, except for medical or safety reasons | Sentiment or "engagement" detection of employees on calls, of students in class, of candidates in video interviews |
| (g) | Biometric categorisation that deduces race, political opinions, union membership, religion, sex life or sexual orientation | |
| (h) | Real-time remote biometric identification in public spaces for law enforcement, with narrow exceptions | |
| (ba) | Generating or manipulating realistic intimate images or video of an identifiable person without their explicit consent | Image and video generators without safeguards |
| (bb) | Generating child sexual abuse material | Same |

For (ba) and (bb), Art. 5(1a) sets the limits: the ban covers systems whose intended purpose is such generation, and systems whose design makes it a foreseeable and reproducible outcome while they lack reasonable and adequate safeguards. A deployer who uses a system to generate such material is caught too. A startup offering image or video generation needs documented safeguards: lawyer.

Point (f) is the one small companies walk into. Analysing the emotions of customers on support calls is not the workplace ban, but it is an emotion recognition system with duties under Art. 50(3) and a high-risk listing in Annex III point 1(c). Analysing the agents' emotions is prohibited.

## 3. High-risk through a product (Art. 6(1), Annex I)

Two conditions together: the AI system is a safety component of a product, or is the product, covered by the EU laws in Annex I (medical devices, in vitro diagnostics, machinery, toys, lifts, radio equipment, vehicles and others); and that product must undergo third-party conformity assessment.

Art. 6(1a) to (1c) narrow this: a system used only for non-safety purposes such as user assistance, performance optimisation or convenience is not a safety component, unless its failure would endanger health or safety; and a product needing third-party assessment only for non-safety risks does not meet the second condition.

This stage has its own date, separate from Annex III: read it in Art. 113(c)(ii). For software that is a medical device, see `regulated-product-check`: the medical device rules apply today whatever the AI Act date.

## 4. High-risk by area (Art. 6(2), Annex III)

Read the start in Art. 113(c)(i). Compare the intended purpose with each point.

| Area | Points, in summary |
|---|---|
| 1. Biometrics | (a) remote biometric identification, not one-to-one verification; (b) categorisation by sensitive traits; (c) emotion recognition |
| 2. Critical infrastructure | Safety components in digital infrastructure, road traffic, water, gas, heating, electricity |
| 3. Education and vocational training | (a) admission or assignment; (b) evaluating learning outcomes, including where they steer learning; (c) assessing the level of education someone will get; (d) monitoring prohibited behaviour during tests |
| 4. Employment, workers' management, access to self-employment | (a) recruitment and selection: targeted job ads, filtering applications, evaluating candidates; (b) decisions on terms, promotion, termination, task allocation based on behaviour or traits, monitoring and evaluating performance |
| 5. Essential private and public services | (a) eligibility for public benefits and services; (b) creditworthiness and credit scoring of people, except fraud detection; (c) risk assessment and pricing in life and health insurance; (d) classifying emergency calls and dispatch, patient triage |
| 6. Law enforcement | Risk of becoming a victim, polygraphs, reliability of evidence, risk of offending, profiling |
| 7. Migration, asylum, border control | Polygraphs, risk assessments, examining applications, identification |
| 8. Justice and democratic processes | (a) assisting courts and dispute resolution bodies in researching and applying the law; (b) influencing elections or voting behaviour |

For a startup, points 3, 4 and 5(b) and 5(c) cover most cases: applicant tracking with ranking, gig-work allocation, employee performance scoring, proctoring, grading, loan and insurance scoring.

What a provider of a high-risk system must do (Chapter III, Sections 2 and 3): risk management, data governance, technical documentation, logging, instructions for use, human oversight, accuracy and cybersecurity, a quality management system, conformity assessment, registration, post-market monitoring. This is a project of months with specialist help. The skill does not attempt it.

## 5. The Art. 6(3) exception

An Annex III system is not high-risk if it does not pose a significant risk of harm to health, safety or fundamental rights, including by not materially influencing the outcome of decision-making. That is the case where one of these holds:

- (a) it performs a narrow procedural task;
- (b) it improves the result of a human activity already completed;
- (c) it detects decision patterns or deviations from them and is not meant to replace or influence the human assessment without proper human review;
- (d) it performs a task preparatory to an assessment relevant to the Annex III use cases.

Limits:

- A system that profiles natural persons is always high-risk. Ranking candidates by predicted fit is profiling.
- The provider documents the assessment before placing the system on the market, registers (Art. 6(4), Art. 49(2)) and hands the documentation to authorities on request.
- Art. 6(5) tells the Commission to publish guidelines with examples. Look for them at the [Service Desk](https://ai-act-service-desk.ec.europa.eu/en) before relying on any reading. If there are none, say so in the result.

Examples of our own, marked as assumptions: converting uploaded CVs into a common format is likely a narrow procedural task. Scoring them is not.

## 6. Transparency duties (Art. 50)

They attach to the function, not the size of the company. They start on the general date (Art. 113, second paragraph).

| Para | Who | Duty | Exceptions |
|---|---|---|---|
| 1 | Provider of a system that interacts directly with people | Design it so that people are informed they are interacting with AI | Where obvious to a reasonably well-informed, observant and circumspect person in the context; authorised law enforcement uses |
| 2 | Provider of a system generating synthetic audio, image, video or text | Outputs marked in a machine-readable format and detectable as artificially generated or manipulated; the technical solution effective, interoperable, resilient and reliable as far as technically feasible (our paraphrase of the four qualities the article lists) | Assistive functions for standard editing; no substantial alteration of the input. For a system on the market before the general date, read Art. 111(4) |
| 3 | Deployer of emotion recognition or biometric categorisation | Inform the people exposed; process data lawfully under the GDPR | Authorised law enforcement uses |
| 4 | Deployer publishing a deep fake | Disclose that content is artificially generated or manipulated | For evidently artistic, satirical or fictional work: disclose in a way that does not spoil the work |
| 4 | Deployer publishing AI-generated text to inform the public on matters of public interest | Disclose that it is AI-generated | Where the text was reviewed by a human or is under editorial control and someone holds editorial responsibility |
| 5 | All of the above | Information clear and distinguishable, at the latest at the first interaction or exposure, meeting accessibility requirements | |

Reading for a startup:

- A chatbot in the product: the startup is the provider of that system. One sentence at the start of the conversation meets paragraph 1. Do not rely on "obvious".
- A product that generates images, audio, video or text for users: the startup must mark outputs in a machine-readable way (paragraph 2). If the feature passes through a model provider's output unchanged, check what marking that provider applies and whether it survives the startup's processing. This is a technical point to settle with the developer and confirm with a lawyer.
- The startup's own marketing: a realistic AI image of a real person or event is a deep fake and is disclosed (paragraph 4). Blog posts on matters of public interest written by AI and published without human review are disclosed.
- The Commission supports codes of practice on detection and labelling (Art. 50(7)). Check the Service Desk for the current code.

Breaching Art. 50 can be fined: read the ceiling in Art. 99(4). For small and medium-sized companies the lower of the two figures counts.

## 7. General-purpose models

Chapter V binds providers of general-purpose AI models. Its start is in Art. 113(b); for models placed on the market before that, read Art. 111(3). A startup that calls a model through an API is not a model provider. It may become one if it trains a model of general capability, or modifies one substantially, and makes it available to others.

Duties of model providers, in outline (Art. 53): technical documentation, information for downstream system providers, a policy to respect EU copyright law, and a public summary of training content. Extra duties for models with systemic risk (Art. 55).

When fine-tuning turns a startup into a model provider is set out in Commission guidelines on general-purpose models. If the company fine-tunes and distributes models, find them at the Service Desk, compare the company's own training effort with their test, and see a lawyer.

For a startup downstream: ask the model provider for the documentation it owes downstream providers. It is the basis for the startup's own classification.

## 8. Typical startup cases

"Usual view" is a first reading to test, not a ruling.

| Case | Role | Usual view | Note |
|---|---|---|---|
| Team drafts texts with a chat assistant | Deployer | No specific duty beyond literacy | Data rules apply |
| Support chatbot on the site | Provider | Art. 50(1) notice | Plus a route to a human, as good practice |
| AI writes product descriptions for the user to edit | Provider | Art. 50(2) marking; exception for assistive editing is narrow | Lawyer to confirm for the specific feature |
| Meeting transcription and summary | Provider or deployer | No AI Act tier by itself | Recording rules and GDPR apply |
| Sentiment analysis of employees | Either | Prohibited, Art. 5(1)(f), outside medical and safety uses | Stop |
| CV screening or candidate ranking | Provider if sold; deployer if bought | High-risk, Annex III 4(a) | Obligations start with the Annex III stage; decide now |
| Shift allocation by an algorithm using workers' behaviour | Either | High-risk, Annex III 4(b) | |
| Automated grading or proctoring | Either | High-risk, Annex III 3 | |
| Credit scoring of consumers | Either | High-risk, Annex III 5(b) | Financial regulation too |
| Fraud detection | Either | Excluded from 5(b) | Other rules apply |
| Symptom checker | Provider | Probably a medical device, so Art. 6(1) | Medical device law applies whatever the AI Act stage |
| Face login (one-to-one verification) | Provider | Not Annex III 1(a) | Biometric data under GDPR Art. 9 |
| Recommender for products | Provider | No specific tier | Platform and consumer law may apply |
| Avatar or voice clone of a real person | Provider and deployer | Art. 50(2) and (4); Art. 5(1)(ba) safeguards if imagery can be intimate | Lawyer |

## 9. Worked example (made up)

A two-person company in Ghent sells a booking app to beauty salons.

| Use | Role | Tier | Article | Reason |
|---|---|---|---|---|
| Founders use a chat assistant for emails | Deployer | Minimal | Art. 4 | Tool at work, no decisions about people |
| Booking assistant chats with salon clients | Provider | Transparency | Art. 50(1) | Interacts directly with people under the app's brand |
| Planned: rate employees by speed and reviews | Provider; salons would be deployers | High-risk | Annex III 4(b) | Monitors and evaluates workers' performance; profiling, so Art. 6(3) is out |

Decision: the rating feature is put on hold and taken to a lawyer; the chatbot gets a first-message notice. Every name in this example is invented.
