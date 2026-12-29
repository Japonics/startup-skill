# Vendors: role, entity, contract, transfer

Load in step 5. One row in the register per legal entity and job. A vendor with two jobs (payments and fraud scoring; hosting and analytics) gets two rows when the roles differ.

## 1. Settle the role from what happens, not from the label

| Question | Points to |
|---|---|
| Does the vendor use the data only to do your job, on your instructions? | processor (Art. 4(8), 28) |
| Does it decide itself why it uses the data: its own fraud models, its own account with the person, its own legal duties, improving its own products? | controller for that part |
| Do you and it decide together, each gaining from the same processing? | joint controllers for that part (Art. 26) |
| Does it only fix software and see data by accident? | usually not a processor; cover with confidentiality and access limits (EDPB 07/2020 example of the IT consultant) |

The EDPB's Guidelines 07/2020 reserve the essential decisions to the controller: which data, how long, who has access, whose data (paragraph 40). A processor may offer a ready-made service; you still decide to use it as it is (paragraph 84).

| Kind of vendor | Usual result | Look closer when |
|---|---|---|
| Hosting, database, storage, email sending | processor, even if the data is encrypted | the terms allow use for "product improvement" |
| Payments | mixed: processor for part, controller for fraud prevention and legal duties. Stripe's data processing agreement states both roles | the provider sells in its own name (merchant of record): then it is the seller |
| Bank, law firm, auditor, courier, travel company | own controller | a joint platform is run together |
| Payroll office, bookkeeper | usually processor; in some countries a regulated accountant is treated as controller | ask the accountant |
| Analytics | processor if it only counts for you | the data also feeds the vendor's own or advertising uses |
| Advertising pixel, social plug-in | joint controllers for collection and sending | always |
| Sign-in button | the provider is controller for its account; you are for what you receive | you also load its script on every page |
| Maps, video | often own controller. Google's controller-to-controller terms list services where both sides act independently | the vendor offers a processor contract for the paid version |
| Bot check | differs by vendor and changes. Google's [reCAPTCHA FAQ](https://docs.cloud.google.com/recaptcha/docs/faq) describes Google as processor for the site; Cloudflare's Turnstile addendum describes both roles | read the page and the contract, note page and day. A processor role does not settle the cookie: that is `cookie-consent` |
| AI model through a business API | processor | a consumer account is used, or inputs may be used to improve the model |
| AI observability, vector store | processor holding full text | nobody listed it |
| Integration the customer connects with its own account | not your vendor: the customer's | you hold the account |

## 2. Social plug-ins and pixels: the Fashion ID rule

In case C-40/17 the Court of Justice held that a site operator who embeds a social network's button is a controller, jointly with the network, for the collection of the visitor's data and its transmission to the network, and not for what the network does later. The transmission happened on every visit, whether or not the visitor was a member or clicked. Consequences for the operator:

- consent, where needed, must be obtained by the site before the data is collected and sent;
- the site must tell visitors about that collection and transmission;
- where legitimate interest is used, each of the two needs its own.

So: do not load the plug-in before a choice, keep the arrangement under Art. 26, name the network in the policy as a joint controller for this step. In case C-210/16 the Court treated the administrator of a fan page on a social network as a joint controller for the processing of its visitors' data; a company page belongs in the register too.

## 3. Find the legal entity and country

1. Open the vendor's terms and its data processing agreement for your country. European customers often contract with a different company than the one in the footer.
2. Compare with the invoice.
3. Write: full legal name, country, link and date read.
4. Note the region of storage from the account's settings, not from the sales page.
5. Open the list of sub-processors. Note the ones outside the EEA and how you are told about new ones.
6. Look for who can get access from where: support staff outside the EEA who can open the data are part of a transfer, even if the server is in Frankfurt.

If a page does not load or does not say, write `[GAP]` and the question to send to the vendor. Never fill in from memory.

## 4. Contract in place?

A processor needs a contract with the content of Art. 28(3). Accepting terms that contain it is enough if you can show which version and when. Status values: `accepted [date], version, link`; `available, not accepted`; `none offered`; `not needed (own controller)`; `joint arrangement`. "None offered" for a processor means: do not send personal data, or change the vendor. Reviewing the text is `data-processing-agreement`.

## 5. Leaving the EEA

A transfer needs one of the grounds of chapter V, also for onward transfers (Art. 44):

| Mechanism | Write in the register | Check |
|---|---|---|
| Adequacy decision (Art. 45) | country, date checked | on the Commission's list |
| EU-US Data Privacy Framework (Art. 45, certified companies only) | exact entity, type of data covered, date checked | on the official participant list, not on the vendor's page |
| Standard contractual clauses (Art. 46(2)(c)) | module, where they are in the contract | that your entity is party to them, and an assessment of the destination |
| Binding corporate rules (Art. 46(2)(b)) | group, approving authority | for processors, the processor version |

Details and wording: the `privacy-policy` skill, its reference on international transfers. UK law has its own versions.

## 6. Order of work

Start with vendors that hold content or special category data, then those contacted by every visitor, then the rest. For each decide: keep, configure, replace, remove. A vendor nobody can explain is switched off in a test environment first; if nothing breaks, it goes.
