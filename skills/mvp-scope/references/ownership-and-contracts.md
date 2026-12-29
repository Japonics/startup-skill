# Who owns the code and the accounts

The questions to settle before anyone outside the company writes a line of code. Load this in steps 6 and 7.

The country notes give the rule, its article and the text to open. They are **not reviewed by a lawyer**. Before a row goes into the route decision or a request for proposals, open its link, read the article in the version that applies on the day, and note page and day. If the page does not open, write "unchecked" and give the link. Treat everything here as a list of questions for a lawyer, not as the answer for one contract. The contract itself belongs to `ip-and-open-source`.

## Two different things

- **An account** is access: the repository, the cloud, the domain, the database, the payment provider, the app stores.
- **A right** is legal ownership of the code or an exclusive licence to use it.

A company needs both. Access without rights means a fund's lawyer finds the gap. Rights without access means a supplier or a departed founder can switch the product off.

## Who holds the rights with no extra agreement

| Who wrote the code | Who holds the rights by default |
|---|---|
| An employee, as part of their duties | the employer, unless the contract says otherwise |
| A founder with no employment contract | the founder |
| A freelancer or contractor | that person |
| A software house | the software house |
| A friend or student helping out | that person |

The employee rule comes from EU law: where a program is created by an employee in the execution of their duties or following the employer's instructions, the employer alone is entitled to exercise all economic rights, unless a contract provides otherwise ([Directive 2009/24/EC](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32009L0024) Art. 2(3)). Everything else follows from the principle that the author holds the rights until they give them away. Shares in the company change nothing: a founder with half the company is still the author of their own code.

**Paying an invoice does not transfer rights.** Neither does access to the repository.

## Country notes

| Country | What a transfer needs | Watch for |
|---|---|---|
| pl | A written transfer, or it is void: a handwritten or a qualified electronic signature ([Copyright Act](https://api.sejm.gov.pl/eli/acts/DU/1994/83/text/U/D19940083Lj.pdf) Art. 53; [Civil Code](https://api.sejm.gov.pl/eli/acts/DU/1964/93/text/U/D19640093Lj.pdf) Art. 78[1]). The contract covers only the fields of use it names (Art. 41(2)), and a clause covering all future works is void (Art. 41(3)). An employee's program belongs to the employer unless agreed otherwise (Art. 74(3)). | The gov.pl trusted signature is not a qualified signature. A template that says "all rights pass" without fields of use. For programs, changing the code is a right of its own (Art. 74(4) no. 2): name it. For graphics, texts and other works the right to permit adaptations stays with the author unless the contract gives it (Art. 46). |
| de | Copyright itself cannot be transferred ([UrhG § 29(1)](https://www.gesetze-im-internet.de/urhg/__29.html)). The contractor grants exclusive rights of use ([§ 31](https://www.gesetze-im-internet.de/urhg/__31.html)), ideally unlimited in time and place, with the right to modify and to pass on. For employees' programs the employer alone may exercise the economic rights ([§ 69b(1)](https://www.gesetze-im-internet.de/urhg/__69b.html)). | An English-language template with a "copyright assignment" needs reworking. § 69b does not reach a freelancer or a software house: its paragraph 2 is about service under public law, such as civil servants. They need a written grant of rights. |
| fr | An employee's program passes to the employer ([Code de la propriété intellectuelle](https://www.legifrance.gouv.fr/codes/id/LEGITEXT000006069414) Art. L113-9). A freelancer or a founder without an employment contract signs a written transfer that lists each right separately and states its extent, purpose, place and duration (Art. L131-3). A transfer of all future works is void (Art. L131-1). | "All rights pass to the client" in one sentence. |
| nl | A written contract and a deed, meaning a signed document that transfers the rights ([Auteurswet Art. 2(3)](https://wetten.overheid.nl/jci1.3:c:BWBR0001886&artikel=2)). No notary. Describe the program precisely enough to identify it, and name the uses. The employer counts as the maker of works made in employment ([Art. 7](https://wetten.overheid.nl/jci1.3:c:BWBR0001886&artikel=7)). | A promise to transfer inside a cooperation agreement, with no deed. Art. 7 does not reach a freelancer. |
| ee | A written contract with the author (Copyright Act § 49(1), at [Riigi Teataja](https://www.riigiteataja.ee/en/)). An employee who writes a program or a database keeps the copyright, and the employer has an exclusive licence by law to exercise all economic rights, unless agreed otherwise (§ 32(5)). Rights in an employee's other works pass within the scope of their duties (§ 32(1)). | An investor who asks for ownership of the code: the licence by law is not a transfer, so add one. Duties not described in the employment contract. The form of electronic signature: confirm with a lawyer. |
| uk | The author is the first owner, and the employer for work made in the course of employment ([Copyright, Designs and Patents Act 1988 s. 11](https://www.legislation.gov.uk/ukpga/1988/48/section/11)). An assignment is not effective unless it is in writing, signed by or on behalf of the person giving the rights ([s. 90(3)](https://www.legislation.gov.uk/ukpga/1988/48/section/90)). The [guidance of the UK Intellectual Property Office](https://www.gov.uk/guidance/ownership-of-copyright-works) says a commissioner does not own a commissioned work unless agreed in writing, and may be left with only an implied licence. | A paid freelancer with no written assignment. The UK is outside the EU: check it separately every time. |
| other | Ask a lawyer four things: can rights be transferred or only licensed exclusively; which signature is valid; how precisely must the uses be described; may the contract cover code that does not exist yet. | Assuming another country's template works. |

When the company and the developer are in different countries, the contract should choose one law and meet the stricter of the two forms. The safe choice is a handwritten signature on paper or a qualified electronic signature from both sides. An "I agree" email, a click in a dashboard and a signature drawn with a finger are often not enough.

## What to ask before work starts

Use these with a co-founder, a freelancer and a software house alike. Write the answers into `build-route.md`.

1. Which law governs the agreement, and what form does that law require for the rights to pass?
2. Is it a transfer or an exclusive licence? If a licence, does it survive a sale of the company?
3. When do the rights pass: on creation, delivery, acceptance or payment? What happens in a dispute over the last invoice?
4. Which uses are covered: copying, running, changing, distributing, making available over a network, having others change it?
5. Which code existed before, and on what licence does the company use it?
6. Which open-source components and AI tools are used, and under what terms? Was any code generated by AI, and with which tool?
7. Are there subcontractors, and have they transferred their rights to the supplier first?
8. What is handed over at the end: repository, credentials, documentation, data?

## Accounts from day one

An account is the company's when three things are true at once: it is registered to a company email address, a company payment method is attached, and two administrators have their own logins and a second factor.

| Account | Who must own it | Check |
|---|---|---|
| Domain and DNS | the company, as registrant | whose name is at the registrar |
| Company email | the company | who can reset passwords |
| Code repository | an organisation the company owns | suppliers are members, never owners |
| Cloud and hosting | the company | company card, billing alerts |
| Database | the company | region, backups, who can delete the project |
| Builder or no-code workspace | the company | which GitHub account it syncs to |
| Payment provider | the company | verification takes time, start early |
| App store developer accounts | the company, organisation type | apply weeks before launch |
| Design files | the company's workspace | export rights |
| Keys for AI and other services | the company | spending limits |

An agency should never be the only administrator. That includes Japonics. `launch-readiness` runs the full accounts check and `domain-and-email` covers the domain.

## Code that already exists

The most common gap is code written before the company existed, or by a founder who was never an employee.

1. List the authors from the repository history.
2. Next to each name write: agreement exists, missing, or to check.
3. Start with the people the founder is on good terms with. Asking for a signature is ordinary while the work continues.
4. Sign a transfer of the existing code, with the repositories listed and a date.
5. If someone refuses, estimate the cost of rewriting their part. Sometimes it is two days.

## AI-generated code

- A contract with a developer does not answer whether output generated by an AI tool is protected by copyright at all. That question is open in most countries. `ai-act-check` and `ip-and-open-source` cover what is known.
- Ask every supplier which AI tools they use, whether the tool's terms give the user the rights to the output, and whether any customer data or secrets go into prompts.
- Keep a record of which parts were generated. A buyer or an investor may ask.

## Personal data

If a supplier, a freelancer or a builder platform can reach customers' personal data, the company needs a contract with them that meets [GDPR](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679) Art. 28(3): processing only on documented instructions, confidentiality, security measures, rules for sub-processors, help with people's requests, deletion or return at the end, and the information needed to show compliance. Prior written authorisation is needed for sub-processors (Art. 28(2)). Prefer test data for development, so that the question arises as late as possible. `data-processing-agreement` writes and checks that contract.

## When to stop and call a lawyer

- Before signing any agreement under which someone outside the company writes code.
- When the company and the author are in different countries.
- When code already exists and its author has left or is leaving.
- When an investor, a buyer or a grant body asks for proof of rights.
- When the product is built on someone else's paid framework or on code under a copyleft licence.

Bring: the draft contract, the list of authors from the repository, one existing contract of each type, the list of accounts and who administers them.
