# The Art. 13 and Art. 14 checklist, item by item

Based on the GDPR text and WP260 rev.01 (the Article 29 Working Party's transparency guidelines, endorsed by the EDPB). Open the article before you rely on an item. Not reviewed by a lawyer.

Art. 13 applies when data comes from the person. Art. 14 applies when it comes from somewhere else: an employer who invites a user, a customer who uploads a contact list, a registry, a sign-in provider, a referral. Most products need both. Use this file twice: to build the outline in write mode, and as the completeness test in review mode. Each item must be findable in the document, true, and specific.

## Art. 13: data collected from the person

| # | Provision | What must be there | What "specific" means | Fails when |
|---|---|---|---|---|
| 1 | 13(1)(a) | identity and contact details of the controller, and of its representative if it has one | full legal name with legal form, registered address, register number, a contact address that is read | only a brand name; a web form as the only contact; a parent company named instead of the contracting entity |
| 2 | 13(1)(b) | contact details of the data protection officer, where one exists | an address for the DPO. If none is appointed, say nothing or say there is none; do not invent a "privacy team" title that sounds like a DPO | a DPO is mandatory (Art. 37(1)) and missing; a DPO is named who was never appointed |
| 3 | 13(1)(c) | purposes and the legal basis for each | one basis per purpose, with the letter of Art. 6(1), and Art. 9(2) where relevant | a list of purposes and a separate list of bases with no link between them |
| 4 | 13(1)(d) | the legitimate interest pursued, where the basis is Art. 6(1)(f) | the interest named in the same sentence as the basis | "our legitimate interests" with nothing after |
| 5 | 13(1)(e) | recipients or categories of recipients | names. WP260: named recipients are the most meaningful; if only categories are given, they must be as specific as possible (type, sector, location). Processors count as recipients | "trusted partners", "service providers" |
| 6 | 13(1)(f) | transfers outside the EEA: the fact, whether an adequacy decision exists, otherwise the safeguards and how to get a copy | per vendor, the country and the mechanism | "data may be transferred abroad" |
| 7 | 13(2)(a) | storage period, or the criteria for it | a period per situation; the criterion only where a number is impossible | "as long as necessary" |
| 8 | 13(2)(b) | the rights: access, rectification, erasure, restriction, objection, portability | each right named, how to use it, and where it is limited (portability only for consent and contract data processed by automated means) | a bare list with no way to exercise them |
| 9 | 13(2)(c) | the right to withdraw consent at any time, where consent is a basis, without affecting earlier processing | the actual ways to withdraw: link in every message, settings page, email | consent used but withdrawal not mentioned, or harder than giving it |
| 10 | 13(2)(d) | the right to complain to a supervisory authority | the authority's name, address and website for the country of establishment | "the competent authority" |
| 11 | 13(2)(e) | whether giving the data is required by law or contract or needed to enter a contract, and what happens without it | per form: which fields are needed and the consequence | missing entirely, which is the most often forgotten item |
| 12 | 13(2)(f) | automated decision-making, profiling included, under Art. 22: the logic, the significance and the consequences | either a clear "we do not", or a description | silence; a denial that the product contradicts |
| 13 | 13(3) | a new purpose is told to people before the data is used for it | a change procedure | "we may use your data for other purposes" |

Timing: when the data is obtained. For a form, that means a short notice at the form with a link to the full policy, not a link in the footer alone.

Exception: Art. 13(4), where the person already has the information.

## Art. 14: data not obtained from the person

Everything in Art. 13 except item 11, plus:

| # | Provision | What must be there | Typical startup cases |
|---|---|---|---|
| 14 | 14(1)(d) | the categories of personal data concerned | "name, work email and role, given by your employer" |
| 15 | 14(2)(f) | the source, and whether it is publicly accessible | the customer who invited the user; a public business registry; a sign-in provider; a payment provider's fraud signal; the friend who referred them |
| 16 | 14(3) | timing: within a reasonable period, at the latest one month; if the data is used to contact the person, at the latest at the first message; if it is passed on, at the latest at first disclosure | an invitation email that links to the policy; a first sales email that says where the address came from |

Exceptions, Art. 14(5): the person already has the information; giving it is impossible or would take disproportionate effort (a high bar, and the information must then be made public); the law requires the obtaining or disclosure; professional secrecy. Relying on "disproportionate effort" is a lawyer question.

Where the company is only a processor (data that a business customer enters about its own clients), the duty to inform lies with the customer as controller. The policy says exactly that and tells the person whom to ask.

## Form: Art. 12

| # | Requirement | Test |
|---|---|---|
| 17 | concise, transparent, intelligible, easily accessible, in clear and plain language (12(1)) | a customer can find what happens to their email address in under a minute |
| 18 | particular care when addressing children (12(1)) | if children use the product: wording a child understands, and a lawyer |
| 19 | answers to requests without undue delay and within one month, extendable by two months with notice (12(3)) | the policy states the month |
| 20 | free of charge, save for manifestly unfounded or excessive requests (12(5)) | no fee announced for access requests |
| 21 | the right to object is brought to attention clearly and separately from other information, at the latest at the first communication (21(4)) | objection has its own sentence or heading, not a word in a list |

From WP260 rev.01:

- A link to the policy on every page under an obvious name; in an app, available before download and never more than two taps away (para 11).
- Avoid "may", "might", "some", "often", "possible". If one is unavoidable, be ready to explain why (para 13).
- Layered presentation is recommended online: a short first layer with the controller, the purposes, the rights and anything surprising, then detail (paras 35 to 36).
- Tell people about changes through a channel meant for it, not by asking them to check the page now and then; substantial changes well in advance (paras 29 to 31).

## Items the GDPR does not list and a good policy still has

| # | Item | Why |
|---|---|---|
| 22 | date of last update and, better, a version and change log | proves what was said when |
| 23 | the controller and processor split, where a business customer's data is involved | people otherwise ask the wrong company |
| 24 | consent mechanics: what is recorded as proof, double opt-in, what happens to unconfirmed signups | Art. 7(1) in practice |
| 25 | deletion described per role, with backup cycles | makes the erasure promise true |
| 26 | AI features: which providers, what is sent, that it is not used for training if that is contractually so | the question customers now ask first |
| 27 | mobile: permissions, push tokens, what stays on the device | app stores ask for it too |
| 28 | pointer to the cookie information | cookies follow e-privacy law and have their own list |
| 29 | children: the minimum age for an account and what happens below it | Art. 8 and national ages |
| 30 | security, in a few honest lines | Art. 32 is not an Art. 13 item, but silence looks careless and detail helps attackers: name measures, not configurations |
| 31 | how to complain to the company first (required in the UK) | see `references/country-layer.md` |

## Questions that decide whether more is needed

- **DPO (Art. 37(1)):** mandatory for public bodies, for core activities that require regular and systematic monitoring of people on a large scale, and for core activities processing special category or criminal data on a large scale. Germany has an additional national threshold: ask the lawyer. If the answer may be yes, stop and get advice.
- **EU representative (Art. 27):** needed by a company with no EU establishment that offers goods or services to people in the EU or monitors them, unless the processing is occasional, involves no large-scale special category data and is unlikely to create risk. A UK or Swiss startup selling into the EU usually needs one. The mirror duty exists under the UK GDPR.
- **Record of processing (Art. 30):** the exemption for organisations below the headcount in Art. 30(5) does not apply when processing is not occasional (Art. 30(5)). Customer accounts are not occasional. The inventory made in this skill is most of the record.

## Sources

- GDPR Art. 13: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679#art_13 ; Art. 14: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679#art_14 ; Art. 12: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679#art_12
- WP260 rev.01: https://www.edpb.europa.eu/system/files/documents/2023-09/wp260rev01_en.pdf
- EDPB guide for small business, section on individuals' rights: https://www.edpb.europa.eu/sme-data-protection-guide/respect-individuals-rights_en
- CJEU C-154/21, RW v Österreichische Post (on an access request the person is entitled to the actual identity of recipients): https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62021CJ0154
