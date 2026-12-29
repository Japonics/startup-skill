# Customer and employee data in AI tools

Load this at Step 3. The cookbook article behind it has not yet been reviewed by a lawyer. Suppliers change their data terms, so this file does not record what any of them promises today. It says what to look for and where. Open the pages before the founder decides, and write today's date in the tool list.

## Contents

- The one mix-up to clear first
- What may go where
- What to read on a supplier's pages
- Settings to switch on today
- The data processing agreement
- Where the data is processed
- Removing data so that it is really gone
- Recorders, connectors, extensions
- Employees' data
- Before buying a tool: the questions
- When something went wrong
- Country notes

## The one mix-up to clear first

A paid personal plan is not a business plan. The type of account decides how the supplier may use what is typed in, whether or not money changes hands.

| Question | Personal account, paid ones included | Business plan or API |
|---|---|---|
| Do conversations train the model? | Depends on a setting the user controls. Check it | No by default, by the supplier's commitment |
| Data processing agreement | Usually none | Part of the terms, or available to sign |
| Who controls access and history | Each person alone | A company administrator |
| If the person leaves | The history leaves with them | The company keeps the account |

So the answer to "I pay for Plus, can I paste customer emails" is no, and the reason is the missing agreement and control, not the price.

## What may go where

Run the decision tool for each kind of data and each tool:

```bash
python3 scripts/cookbook_tool.py run customer-data-in-ai answers=1,2,2,1
```

| Kind of data | Personal account | Business plan with agreement, training off | Note |
|---|---|---|---|
| Nothing about a person, nothing confidential | yes | yes | Public text, the founder's own drafts |
| Passwords, keys, tokens | never | never | A pasted secret is a leaked secret. Rotate it |
| Documents under a confidentiality agreement | no | Only if that agreement allows a processor | Read the clause; ask the other party if unsure |
| Customers' or users' personal data | no | Yes, if the task cannot be done with made-up data and customers have been told | Name the supplier in the privacy policy |
| Health data, data about children, data used to decide on a job or credit | no | Not before a specialist has looked | Health data is a special category (GDPR Art. 9); children merit specific protection (GDPR Recital 38); decisions on jobs and credit are AI Act high-risk areas |
| Staff data (reviews, pay, sickness) | no | Not before a specialist has looked | See "Employees' data" |

"Personal data" is wider than a name: an email address, a phone number, an order number, and sometimes a job title and a town. The only orthodontist in a small town is identifiable without being named.

First question always: can the task be done without the data? Most can. A reply template does not need the customer's name; a contract summary does not need the counterparty's.

## What to read on a supplier's pages

Look up each point for the exact plan the company uses. "Not stated" means the page did not say, not that the answer is no: ask the supplier. Personal and business plans of the same supplier usually have separate pages and different answers.

| Point | What to find out | The trap |
|---|---|---|
| Training on inputs | Is it off by default on this plan, by contract, or does it depend on a setting? Who can change the setting? | Reading the business page and applying it to a personal account |
| Feedback | What happens to a conversation someone rates with a thumb up or down | Feedback may be kept and used for training even when training is off |
| Retention | How long after deletion data stays in back-end storage; the longer periods for training data and for conversations flagged for abuse | Quoting the shortest of several periods |
| Data processing agreement | Is it part of the business terms, or does someone have to sign it? Which plans does it leave out? | Assuming a paid personal plan has one |
| Zero retention | Is it offered, for which product, by which arrangement, and what is still kept | Having it for the API and assuming the chat product is covered |
| Storage region | Where data rests, on which plans a European region can be chosen, and what is excluded | "EU residency" for storage only |
| Inference region | Where the model runs. A separate question from storage | The supplier's own API and the same model on a cloud platform can differ; on the platform the cloud provider is the processor |
| Sub-processors | The current list and how changes are announced | Forgetting connected apps and web search |

Where to read it:

| Supplier | Pages |
|---|---|
| Anthropic (Claude) | Training, [commercial products](https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training) and [consumer plans](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training); [agreement](https://privacy.claude.com/en/articles/7996862-how-do-i-view-and-sign-your-data-processing-addendum-dpa); API [retention](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention) and [residency](https://platform.claude.com/docs/en/manage-claude/data-residency) |
| OpenAI (ChatGPT) | [Business and API](https://openai.com/enterprise-privacy/); [personal plans](https://help.openai.com/en/articles/7730893-data-controls-faq); [residency](https://help.openai.com/en/articles/9903489-data-residency-for-the-openai-api) |
| Google Workspace with Gemini | [Privacy hub](https://knowledge.workspace.google.com/admin/gemini/generative-ai-in-google-workspace-privacy-hub). Personal Google accounts are under different terms |
| Mistral | [Training on user data](https://help.mistral.ai/en/articles/347617-do-you-use-my-user-data-to-train-your-artificial-intelligence-models). Read product by product: a supplier being European does not answer these questions by itself |
| Any other | The privacy policy, the data processing agreement, the sub-processor list and the trust page on the supplier's own domain |

## Settings to switch on today

For each tool the team keeps, do these and write the date in the tool list:

1. Move work to accounts on the company's email address. The history and instructions are company knowledge.
2. Business plan: confirm in the admin console that training on company data is off for the whole organisation, and who the administrators are.
3. Personal accounts that remain for private use: the founder may still want training switched off. Look under privacy settings or data controls for a line about improving or training the model; the supplier's help page gives the current name and place.
4. Tell everyone not to rate (thumbs up or down) any conversation that contains customer or confidential data, on any plan. Feedback is often the route by which a conversation can be passed on even when training is off.
5. Switch on two-step sign-in and use a password manager.
6. Set history retention in the admin console where the plan offers it, to the shortest period the work allows.
7. Start connectors with the narrowest access: one folder, not the drive; one label, not the mailbox.

## The data processing agreement

When a supplier processes personal data on the company's behalf, the GDPR requires a contract between them (Art. 28(3)). The company is the controller and stays responsible. The contract must set out what is processed, for how long and why, and bind the processor to:

- act only on the controller's documented instructions, including for transfers outside the EEA
- put its staff under confidentiality
- secure the data (Art. 32)
- use sub-processors only with the controller's authorisation and under the same obligations, staying liable for them (Art. 28(2) and (4))
- help with people's requests and with breaches and impact assessments
- delete or return the data at the end, at the controller's choice
- give the information needed to show compliance and allow audits

With the large AI suppliers the agreement is a standard document accepted with the business terms and is not negotiated for a small customer. The founder's job is to check it exists for the plan in use, download a copy, note the date, and record the supplier in the list of processors and in the privacy policy. For the contract side in detail use `data-processing-agreement`.

The EDPB's guide for small business puts the consequence plainly: the controller answers for its own compliance and for its choice of processor.

## Where the data is processed

Ask each supplier three things and write the answers down: where is data stored, where does the model run, and on what legal basis does data leave the EEA.

- Processing outside the EEA is allowed with a transfer mechanism under GDPR Chapter V, such as Standard Contractual Clauses in the agreement or an adequacy decision for the destination. Which mechanism a supplier relies on is in its agreement. We did not verify any supplier's current certification under the EU-US Data Privacy Framework; check the supplier's documents.
- "EU data residency" in a brochure can mean storage only, with the model running elsewhere, and usually excludes some processing. Read the exclusions.
- A business customer in a regulated sector may require EU processing in its own contract. Find out before choosing the plan. Three routes to ask about: an enterprise plan with European residency where the supplier offers one, the same models through a European region of a cloud provider, or a supplier that hosts in the EU.
- The CNIL's view for organisations: choose the deployment by the sensitivity of the data. A public consumer service is acceptable for non-confidential use with a professional address and reuse of data switched off; anything with personal or sensitive data needs a contract and, at the far end, hosting under the organisation's own control.

## Removing data so that it is really gone

1. **Replace, do not black out.** "Customer A, a practice in a large city" keeps the meaning. A black rectangle removes it, and in a PDF the text underneath often remains.
2. **Check the places people forget.** Email footers, file names, document properties, screenshots, hidden spreadsheet columns, the "to" line of a forwarded chain.
3. **Remove what points to a person indirectly.** A rare job in a small place, an order number, a date plus a location.
4. **Keep the key on the company's side.** The list that says "A is Clara Meyer" never goes into the same tool.

While the company holds a key that leads back to names, the data is still personal data for the company (pseudonymised, not anonymous). Replacing lowers the risk. It does not remove the rules.

## Recorders, connectors, extensions

- **Meeting note takers and transcription.** Tell the other person before the call, every time, and stop if they object. Recording rules and what counts as consent differ by country, and recording without telling can be a criminal matter in some: ask a lawyer before making it routine. The note taker is a separate supplier with its own agreement.
- **An assistant connected to email** sees the whole mailbox, including messages from people who never heard of it. Begin with one folder.
- **Browser extensions** can read every page the browser shows, including the bank and the CRM. Each one is a supplier. Remove those nobody can name a task for.
- **Agents** that read strangers' content (web pages, incoming email) and can also send things out must not have confidential data in reach. See the security reference in `skill-authoring`.

## Employees' data

Using AI on staff data, or to make or support decisions about candidates and employees, is a different category from summarising a customer email.

- Hiring, promotion, termination, task allocation and performance monitoring by AI are listed as high-risk uses in the AI Act (Annex III, point 4). The start of the high-risk obligations has been moved once: use `ai-act-check` for the current timetable.
- Under the GDPR employees are data subjects like anyone else, and consent is a weak basis in an employment relationship because of the imbalance between the parties.
- Member States may have their own rules on employee data (GDPR Art. 88), and in some countries employee representatives must be involved before monitoring or evaluation tools are introduced.

Rule for a small company: no staff data in AI tools until a lawyer has looked, and no AI screening of candidates.

## Before buying a tool: the questions

Answer separately for each use. If two have no answer, wait.

1. What data will go in, and why? Could the same be done without it?
2. Does the supplier offer a data processing agreement on this plan, and where is its list of sub-processors?
3. Where is data stored, where is it processed, how long is it kept, and can it be deleted on request?
4. Is training on our data off for the whole company, and does feedback override that?
5. Who checks the result, and who can switch the tool off when something goes wrong?
6. What happens to our data and history if we cancel?

Data protection authorities publish material for exactly this: the CNIL's questions and answers on generative AI (France), the question lists for small companies that the cookbook cites from Poland's UODO, and the EDPB's data protection guide for small business, which is the place to start in a country with no such list.

## When something went wrong

Someone pasted customer data, a contract or a password into the wrong tool. The policy must make reporting this safe. If personal data of customers is involved, start `incident-and-breach-response` at once: the 72 hours of GDPR Art. 33 may be running.

1. Stop. Do not continue the conversation.
2. If it was a secret (password, key, token): change it now. Deleting the chat does not un-leak it.
3. Delete the conversation in the tool and note the time. Do not rate it.
4. Write down what was pasted, whose data, which tool and plan, which settings were on, who noticed and when.
5. Decide, with the person responsible for data protection, whether this is a personal data breach. If it is likely to result in a risk to people, the controller must notify the supervisory authority without undue delay and where feasible within 72 hours of becoming aware (GDPR Art. 33(1)), and tell the people affected if the risk is high (Art. 34). Every breach is recorded, notified or not (Art. 33(5)).
6. If unsure whether to notify, ask a lawyer within the 72 hours, not after.
7. Fix the cause: the account type, the setting, the missing rule. Thank the person who reported it.

## Country notes

The GDPR applies in the same words across the EU and EEA. What differs is the regulator, its guidance, national rules on employee data and recordings, and language. The United Kingdom has its own regime and is checked separately.

| Country | Regulator | What to look up or ask |
|---|---|---|
| pl | UODO (Urząd Ochrony Danych Osobowych) | [Its site](https://uodo.gov.pl/): question lists for small companies buying AI tools, cited in the cookbook. Polish rules on recording conversations. The national AI systems act for the supervisory body |
| de | Federal and state data protection authorities; the company's state authority is competent | [Guidance of the data protection conference](https://www.datenschutzkonferenz-online.de/orientierungshilfen.html) and of the state authority; works council involvement if there is one; rules on recording calls, which are strict |
| fr | CNIL | Its [questions and answers on generative AI](https://www.cnil.fr/fr/les-questions-reponses-de-la-cnil-sur-lutilisation-dun-systeme-dia-generative) and its [AI pages](https://www.cnil.fr/fr/intelligence-artificielle); a written internal charter is what it advises |
| nl | Autoriteit Persoonsgegevens | [Its site](https://www.autoriteitpersoonsgegevens.nl/): guidance on generative AI and chatbots at work; works council rules if there is one |
| ee | Andmekaitse Inspektsioon | [Its guidance](https://www.aki.ee/en) in Estonian and English; otherwise the EDPB guide |
| uk | Information Commission (pages may still say [ICO](https://ico.org.uk/)) | UK GDPR and the Data Protection Act 2018 apply, not the EU GDPR. **Decisions by AI about a person:** the UK rule is in [Arts 22A to 22D UK GDPR](https://www.legislation.gov.uk/eur/2016/679/article/22A), not in Art. 22 as in the EU. A significant decision based only on automated processing needs safeguards: information, a chance to respond, a human on request, a way to contest (Art. 22C). It is more restricted with special categories of data (Art. 22B). **Complaints:** [s. 164A Data Protection Act 2018](https://www.legislation.gov.uk/ukpga/2018/12/section/164A): offer a way to complain about data use, for example a form, acknowledge within 30 days, answer without undue delay. Look at the notes on each page for the start. Transfers from the UK and to the UK each need their own basis. The EU AI Act does not apply in the UK as domestic law, though it reaches UK companies that place AI systems on the EU market |
| other | The national data protection authority, on the [EDPB's list](https://www.edpb.europa.eu/about-edpb/about-edpb/members_en) | Whether it has published guidance on generative AI; national rules on employee data and on recording; otherwise the EDPB guide for small business. Ask a local lawyer about recordings and staff data |

Open the regulator's site with the founder, and do not describe guidance you have not read.
