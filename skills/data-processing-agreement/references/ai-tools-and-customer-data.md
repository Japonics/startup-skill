# Customer data and AI tools

Checked on 24 December 2026. Not yet reviewed by a lawyer. Vendor terms, retention periods and plan names change often, so this file gives none of them. It says what to look up; you read the current text on the vendor's own page and record the date.

## Contents

1. The rule in three sentences
2. Two different situations
3. What to check for each tool
4. How to read a vendor's pages
5. Zero data retention
6. When the startup's product sends customers' data to a model
7. Removing data before it goes in
8. Team rules
9. Where to check

## 1. The rule in three sentences

An AI tool that receives personal data is a recipient like any other supplier: if it processes on the company's behalf it needs a DPA (Art. 28), a place in the privacy policy and the vendor register, and a transfer basis if it is outside the EEA. Paying for a plan does not make it a business plan: what matters is whether the account is under commercial terms with a DPA and without training on the content. If the task works with made-up data, use made-up data.

## 2. Two different situations

| | A. Staff use an AI assistant at work | B. The product sends data to a model through an API |
|---|---|---|
| Whose data | The company's own contacts, or customers' data pasted in | Customers' end users' data, at scale and automatically |
| Company's role | Controller, or processor if the data belongs to a customer | Usually processor for its customers |
| Model vendor's role | Processor | Sub-processor |
| Documents touched | Privacy policy, vendor register, team rules | DPA Annex II (nature of processing), Annex IV or sub-processor list with notice, customers' own privacy notices |
| Extra law | | AI Act duties if the feature talks to people or generates content: see `ai-act-check` |

In situation A with a customer's data, check the DPA with that customer first: if AI tools are not on the sub-processor list, pasting its data in is a breach of that contract.

## 3. What to check for each tool

Seven questions. If two have no answer, the cookbook's advice is to hold off.

| # | Question | Good answer | Where it is usually found |
|---|---|---|---|
| 1 | Which terms govern this account? | Commercial or business terms, accepted by the company, not an individual's consumer terms | Account settings, billing page, the terms linked at sign-up |
| 2 | Is content used to train models? | No by default, and it cannot be switched on by one user for the whole workspace | Privacy centre, admin settings |
| 3 | Is there a DPA, and is it in force for this account? | Incorporated in the commercial terms or signed | Legal pages |
| 4 | How long is content kept, and can that be shortened? | A stated period; admin controls; deletion on request | Privacy centre, admin settings |
| 5 | Where is it processed and accessed from, and under which transfer tool? | Stated regions; DPF participation checked or clauses in the DPA | DPA, sub-processor list, trust centre |
| 6 | Who are the vendor's sub-processors? | A public list with a way to follow changes | Trust centre |
| 7 | What do feedback buttons and connectors do? | Feedback can be disabled by an admin; connectors limited to chosen folders | Admin settings |

## 4. How to read a vendor's pages

The pattern below held for the large model vendors whose pages we opened. The details differ and move, so open the pages of the vendor in use, answer the seven questions, and write the date next to each answer.

- **Commercial and consumer products are two different worlds.** Under commercial terms (business workspaces, the API) the vendors we read say that content is not used for training by default. Under consumer plans, paid ones included, a user setting decides. Find the sentence that names the product your account belongs to.
- **Feedback is an exception.** A thumbs up or down can send the whole conversation to the vendor, to be kept for much longer and possibly used for training. Look for an admin setting that switches feedback off.
- **"Not used for training" does not mean "not stored".** API inputs and outputs are usually kept for a stated time to detect abuse. Some features (files, threads, agents, batch jobs) store content until it is deleted. Look for the retention table per endpoint.
- **The DPA is either built into the commercial terms or has to be executed.** Find out which, and save the version.
- **A third-party platform changes the contract.** The same model bought through a cloud provider falls under that provider's terms, region and sub-processor list.

Where to start: [Anthropic Privacy Center](https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training), [OpenAI enterprise privacy](https://openai.com/enterprise-privacy/), [OpenAI data controls for the API](https://developers.openai.com/api/docs/guides/your-data). They are examples of what to look for, not recommendations; Japonics has no commercial tie to either.

For a founder in one sentence: a personal subscription is a consumer account. Customer data does not go into it, paid or not.

## 5. Zero data retention

Some vendors offer, for API use, an arrangement under which prompts and outputs are not stored after the response is returned, or only in narrow cases. Points to state plainly:

- It is usually not the default, it applies to listed endpoints or features, and it may need approval or a specific contract. The vendor's own documentation says which.
- Features that need stored state (files, threads, batch jobs, some caching) may fall outside it.
- It reduces what the vendor holds. It does not change the vendor's role, the need for a DPA or the transfer question.
- Do not write "zero retention" into a DPA annex or a security questionnaire unless the arrangement is confirmed in writing for the account and the endpoints in use.

## 6. When the startup's product sends customers' data to a model

Checklist before the feature ships:

1. **Annex II**: add the operation ("generating summaries of client notes with a third-party language model") and which data categories are sent. Send the minimum fields.
2. **Sub-processor**: add the model provider's legal entity, country, purpose and transfer basis. Give customers the notice the DPA promises before switching on.
3. **Sensitive fields**: decide which never go to the model. The strongest terms state that data from fields meant for special categories is never passed to AI functions. That is a design decision first and a sentence second.
4. **No training**: confirm the API terms, and write in the DPA that customer data is not used to train the startup's or the vendor's models. If the startup wants to learn from customer data, that is a separate controller purpose needing the customers' agreement and a legal basis for the people concerned: lawyer.
5. **Logs**: prompts and outputs in the startup's own logs and error tracker are personal data too. Set a retention period and mask where possible.
6. **Customer control**: a switch per account to turn AI features off is the cheapest way to close a deal with a cautious customer.
7. **People's notices**: customers are controllers and must tell their own clients. Give them a paragraph they can reuse.
8. **Output**: a person at the customer checks AI output before it reaches someone it affects, and the interface says the text was generated. See `ai-act-check` for the transparency duties.

## 7. Removing data before it goes in

From the cookbook article, sharpened:

- Replace, do not black out. "Customer A, a practice in a large city" keeps the meaning.
- Check file names, email footers, document properties, hidden spreadsheet columns, screenshots.
- Remove what identifies indirectly: the only orthodontist in a small town.
- Keep the key (A = the real name) outside the tool.
- As long as the company holds the key, the text is still personal data in its hands (pseudonymised, Art. 4(5)). Replacement lowers the risk. It does not take the processing outside the GDPR.

## 8. Team rules

The cookbook's half-page of rules belongs in the knowledge base. `ai-for-founders` writes it (`startup/ai/ai-use-policy.md`). This skill adds three lines to it where the company is a processor:

- Customers' data goes only into tools on the sub-processor list.
- A new AI tool for customer data starts with the vendor register and the customer notice, not with a trial account.
- Feedback buttons are disabled workspace-wide, or not used on chats holding customer data.

## 9. Where to check

- The vendor's privacy centre, commercial terms, DPA and trust centre, on the day.
- CNIL: questions and answers on using generative AI systems (in French).
- UODO (Poland): the cookbook's research mentions question lists for small companies buying AI tools. We could not open the page: look for it on uodo.gov.pl.
- EDPB: data protection guide for small business, for countries without such lists.
