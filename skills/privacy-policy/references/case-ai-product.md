# Reference case: AI product and AI agents

Anonymous. Put together in our own words from reading several public policies of AI companies serving Europe: assistants, writing and translation tools, meeting note-takers, app builders, model providers. No company is named, linked or hinted at, and no text is taken from any of them. Periods are examples to test against your own system and your vendor's contract. Not reviewed by a lawyer.

## The product in this case

An assistant that answers and drafts. It runs on models of outside providers. A person can upload files and, if they choose, connect a mailbox, calendar, drive or ticket system, and let an agent act there. The product is sold to individuals and to companies.

## What decides the quality of this policy

Readers ask seven questions. A policy that does not answer each in one plain sentence is unfinished:

1. What exactly is sent to a model, and what is never sent?
2. Which companies run the models, and where?
3. Is my content used to train anyone's model? Theirs, yours, by default or by choice?
4. How long are prompts, outputs, files and logs kept, by you and by the model provider?
5. Can a human at your company or the vendor's read it, when and why?
6. If I connect my mailbox or files, what can the agent read, keep and do?
7. What about people who appear in my content and never agreed to anything?

## Roles

| Who uses it | Content (prompts, files, outputs) | Account, billing, security |
|---|---|---|
| A private person | the company is controller for running the service; Art. 6(1)(b) | controller |
| A company's workspace | the company customer is controller; we are processor; the model provider is our sub-processor | controller |

One product often has both. The policy says how a reader can tell which applies: "if your employer gave you the account".

The model provider changes role with the contract: under business terms it processes on instructions; under consumer terms, or for its own abuse monitoring or training, it may be a controller. Take the role from the signed terms, not from its marketing page.

## Processing situations

| Situation | Data | Purpose | Legal basis | Retention logic | Recipients |
|---|---|---|---|---|---|
| Asking for something | prompt, chosen context, output, model used, time | produce the answer | Art. 6(1)(b); processor for company workspaces | until the person deletes the conversation or the account; an automatic limit is better | hosting, model provider |
| Uploading a file | the file, extracted text, embeddings | answer from its content | as above | with the conversation or the project; derived data (embeddings, index, cache) goes at the same time | hosting, model provider |
| Connecting a mailbox, calendar or drive | access token, the scopes granted, messages, events or files read for a task, a record of actions taken | carry out the task the person gives | Art. 6(1)(b); processor for company workspaces | token: until disconnected, then revoked; content: only for the task unless an index is built, and then say so | hosting, model provider, the connected service |
| The agent acts (sends, edits, books) | action, target, time, approval | do it and be able to show what was done | Art. 6(1)(b); Art. 6(1)(f) for the record | action log [n] months | the recipient of the action |
| Memory or personalisation | facts kept about the person across sessions | more relevant answers | Art. 6(1)(b) if it is the feature asked for, otherwise consent or Art. 6(1)(f) with an off switch; memory can hold special categories: Art. 9 | until cleared; visible and editable | hosting, model provider |
| Recording and transcribing a meeting | voices and words of everybody present, calendar entry, transcript, summary | notes | needs its own analysis per country: recording rules and the other participants | audio: deleted after transcription if the product really does that; transcript: until deleted | speech model, hosting |
| Abuse and safety checks | prompts and outputs flagged, account id | prevent misuse | Art. 6(1)(f); provider's own duty where it is a controller | our period and the provider's period, both stated | model provider, reviewers |
| Quality logs | trace of a request, latency, tokens, error | find faults, control cost | Art. 6(1)(f) | short, in days; without content by default | tracing tool, error tracking |
| Rating an answer | rating and the conversation it belongs to | improve answers | Art. 6(1)(f), or consent if it feeds training | [n] months; say whether the whole conversation is attached | maybe the model provider |
| Training our own models | selected content | develop models | separate purpose. Art. 6(1)(f) needs a documented three-step test and a real, easy objection; consent is the safer claim for private content. For company workspaces: only with the customer's agreement | data sets have their own period; say that a trained model cannot simply forget | training infrastructure |
| Account, billing, support | as in `case-saas-b2b.md` | | | | |

Two points of law to keep in view. The EDPB's Opinion 28/2024 says that a model trained on personal data is not automatically anonymous and that this must be assessed case by case, so "the model contains no personal data" is a claim that needs evidence. And it treats people's reasonable expectations as part of the legitimate-interest test, in development and in use, so a surprise in the settings page counts against the company.

## What good policies do

- Keep "used to give you the answer", "kept as a log", "read by a person" and "used for training" as four separate statements.
- Name the model providers with legal entity and country and link a dated list, because models change more often than policies.
- State two retention periods: ours and the provider's. Say what an exception such as a zero-retention arrangement covers, and claim it only with written confirmation for that account and endpoint.
- Say what is removed before a prompt leaves: account id, home address, fields for special categories.
- Describe scopes in human terms: "reads subject, sender and text of messages you select; does not read the rest", and say that write access exists and what needs approval.
- Say that deletion covers indexes, embeddings and caches, and when.
- Tell people that content about others needs a reason, and give business customers a paragraph for their own notice.
- State automated decisions honestly: none, or which, and how to reach a person (Art. 22).

## What weak policies do

- "We do not train on your personal data" next to "we use de-identified data to improve our models". The second sentence takes back the first unless it explains how content is de-identified and how to refuse.
- Training switched on by default and mentioned only under "improving our services".
- "Our AI providers do not train on your data" with no contract behind it, or true only for one plan.
- An opt-out that covers the future and does not say that existing data sets stay.
- "We may share data with AI providers" with no names.
- A period for conversations and silence about logs, traces and the vendor's abuse store.
- A connected mailbox described as "enhancing your experience".
- Calling data anonymous when a user id or the text itself identifies the person.
- Leaving the AI Act's transparency duties to the privacy policy. They need a line in the interface: see `ai-act-check`.

## Model wording

> **What goes to a model.** When you send a request, we pass your message, [the last n messages] and [files you attached] to [provider, legal entity (country)]. We do not pass [your name, email address, account id, fields marked as sensitive]. The answer comes back to us and is saved in your conversation.

> **No training.** We do not use your requests, files or answers to train models. Our contract with [provider] forbids it to do so as well. [If a switch exists: You can allow us to use your conversations for improvement under (path). It is off until you turn it on, and you can turn it off again; what was already used in a data set stays there / is removed within n days.]

> **How long.** Conversations stay until you delete them [or n months after last use]. Technical logs without the text of your request are kept for [n] days. [Provider] may keep requests and answers for up to [period in the contract] to detect misuse, and then deletes them.

> **Who can read them.** Our staff open a conversation only when you ask for help or when we investigate misuse. Access is recorded.

> **If you connect your mailbox.** You choose the account and the permission. The agent reads [what] when you give it a task, and [does / does not] keep a copy. It can [draft / send / move], and asks you before it [sends]. You see its actions under [path]. Disconnect under [path] or in your [mail provider] account: we then delete the access token and [the index] within [n] days.

> **Other people in your content.** Messages and files often contain data about others. We use it only to carry out your request. We do not contact these people or build profiles of them. Leave out [health data, identity numbers, ...] that the task does not need.

## Questions the inventory must answer for this type

1. Print one real request as it leaves the server (with invented data). What is in it that the policy does not mention?
2. Which logs, traces, queues, caches and vector stores hold prompt text, and for how long?
3. Which terms cover the model account, and who accepted them?
4. Which scopes does each connector request, and is any of them unused?
5. What can the agent do without a person approving it?
6. Is there a fallback to a second model provider that nobody listed?
