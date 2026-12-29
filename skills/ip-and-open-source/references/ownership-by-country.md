# Who owns the work, country by country

Statutes are cited by article. For each country in the ownership table open the linked act, read the article in the version that applies on the day, and write page and day next to the row. A page that does not open leaves the row "unchecked". **Nothing here replaces a lawyer of the author's country drafting the transfer: nobody signs before that lawyer has checked it.**

## Contents

1. The principle
2. Summary table
3. Poland
4. Germany
5. France
6. The Netherlands
7. Estonia
8. United Kingdom
9. Any other country, and cross-border contracts
10. Work before incorporation
11. Work done while employed elsewhere, at a university or under a grant
12. AI-generated code and design
13. Outside contributors to the company's repository
14. What Y Combinator says, and what changes in Europe

## 1. The principle

Copyright arises with the author, a natural person. A company gets rights in one of two ways: by a statutory rule (employees) or by contract (everyone else). EU law harmonises only the first for software: where a computer program is created by an employee in the execution of their duties or following the employer's instructions, the employer alone is entitled to exercise all economic rights in it, unless the contract provides otherwise ([Directive 2009/24/EC](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32009L0024), Art. 2(3)). Graphics, text, logos and documentation are not covered by that rule and follow each country's general copyright law.

Paying for work transfers nothing. Holding shares transfers nothing. Having the repository transfers nothing.

## 2. Summary table

| Code | Employee's code | Employee's other works | Contractor, founder without employment contract, agency | Form needed for the transfer | Trap |
|---|---|---|---|---|---|
| pl | Employer, unless agreed otherwise ([Copyright Act](https://api.sejm.gov.pl/eli/acts/DU/1994/83/text/U/D19940083Lj.pdf) Art. 74(3)) | Employer acquires on acceptance, within the purpose of the employment contract (Art. 12) | Author keeps the rights | Written form or the transfer is void (Art. 53): handwritten or qualified electronic signature | Fields of use must be named (Art. 41(2)); "all future works" is void (Art. 41(3)); right to permit adaptations needs its own clause (Art. 46) |
| de | Employer alone exercises all economic rights ([§ 69b(1) UrhG](https://www.gesetze-im-internet.de/urhg/__69b.html)) | Rules on rights of use apply subject to the employment relationship (§ 43) | Author keeps the rights | Copyright cannot be transferred (§ 29). Grant exclusive rights of use (§ 31). Written form for unknown types of use (§ 31a) and for future works not specified (§ 40) | A "copyright assignment" template does not fit. Unnamed uses are limited by the contract's purpose (§ 31(5)) |
| fr | Employer ([Code de la propriété intellectuelle](https://www.legifrance.gouv.fr/codes/id/LEGITEXT000006069414) Art. L113-9) | Stay with the employee unless assigned | Author keeps the rights | Written assignment listing each right separately with its extent, purpose, place and duration (Art. L131-3) | "All rights pass to the client" does not work. Global assignment of future works is void (Art. L131-1) |
| nl | Employer is deemed the maker of works made in employment ([Auteurswet Art. 7](https://wetten.overheid.nl/jci1.3:c:BWBR0001886&artikel=7)) | Same rule | Author keeps the rights | A written contract and a deed: a signed document that transfers the rights ([Art. 2(3)](https://wetten.overheid.nl/jci1.3:c:BWBR0001886&artikel=2)). No notary | A promise to transfer in a co-operation agreement is not the transfer. Describe the work precisely |
| ee | The employee keeps the copyright and the employer has an exclusive licence by law to exercise all economic rights, unless agreed otherwise (Copyright Act § 32(5), at [Riigi Teataja](https://www.riigiteataja.ee/en/)). The same for databases | Economic rights pass to the employer for the purpose and to the extent of the direct duties, unless agreed otherwise (§ 32(1)) | Author keeps the rights | Author's contract in writing; a non-exclusive licence may be in a form reproducible in writing (§ 49(1)) | A licence by law is not ownership: an investor who asks for a transfer of code needs a written contract. For other works the scope is tied to "direct duties": describe them |
| uk | Employer is first owner of works made in the course of employment, subject to agreement to the contrary ([CDPA 1988 s. 11(2)](https://www.legislation.gov.uk/ukpga/1988/48/section/11)) | Same rule | Author keeps the rights; the client may have only an implied licence | Assignment in writing signed by or on behalf of the assignor (s. 90(3)) | "In the course of employment" is narrower than "while employed" |
| other | Probably the employer for code (EU and EEA: Directive 2009/24) | Varies | Author keeps the rights | Ask (section 9) | |

## 3. Poland (pl)

[Act on Copyright and Related Rights](https://api.sejm.gov.pl/eli/acts/DU/1994/83/text/U/D19940083Lj.pdf) and [Civil Code](https://api.sejm.gov.pl/eli/acts/DU/1964/93/text/U/D19640093Lj.pdf), current unified texts of the Sejm.

- **Employees.** A program created by an employee in the performance of duties belongs to the employer unless the contract says otherwise (Art. 74(3)). For other works the employer acquires the economic rights when it accepts the work, within the limits of the purpose of the employment contract and the parties' common intention (Art. 12).
- **Everyone else** (B2B contractors, mandate and specific-work contracts, founders without an employment contract): a transfer agreement is needed.
- **Form.** Written form on pain of nullity (Art. 53). The electronic equivalent is a qualified electronic signature (Civil Code Art. 78(1)). An email saying "I agree", a click on a platform, a scanned signature or the gov.pl trusted profile are not enough.
- **Content.** The contract covers only the fields of use expressly named (Art. 41(2)). A transfer of all future works, or of all works of a kind, is void (Art. 41(3)): describe the project and the works. Without a separate clause the author keeps the right to permit adaptations (Art. 46), and may claim separate pay for each field of use unless the fee is stated to cover them all (Art. 45).
- **Author on the board.** In a contract with a board member an sp. z o.o. is represented by the supervisory board or by a proxy appointed by a shareholders' resolution, not by another board member ([commercial companies code](https://api.sejm.gov.pl/eli/acts/DU/2000/1037/text/U/D20001037Lj.pdf) Art. 210 § 1).
- **Programs differ from other works.** Art. 77 switches off for programs, among others, the rules on fair pay (Art. 43, 44), yearly information on income (Art. 47[1]) and the author's consent to changes (Art. 49(2)). They apply to designs and texts.
- **Items for the contract:** definition of the works, moment of transfer, fields of use for code, derivative rights, remuneration, pre-existing code, open source, AI tools, repository, onward transfer, subcontractors.

## 4. Germany (de)

Urheberrechtsgesetz (UrhG), [German text](https://www.gesetze-im-internet.de/urhg/) and [English translation](https://www.gesetze-im-internet.de/englisch_urhg/englisch_urhg.html), which may be older.

- **No transfer of copyright.** § 29: copyright is not transferable except by inheritance. What is granted are rights of use (§ 31): exclusive or non-exclusive, and limitable by place, time and content.
- **Employees, code.** § 69b(1): where an employee creates a program in the execution of duties or following the employer's instructions, the employer alone is entitled to exercise all economic rights, unless otherwise agreed. § 69b(2) applies the same to service relationships under public law (Dienstverhältnisse, such as civil servants). A freelancer is not covered.
- **Employees, other works.** § 43: the general rules apply unless the terms or nature of the employment provide otherwise. Put an express grant in the employment contract.
- **Freelancers and agencies.** Grant exclusive rights of use (ausschließliche Nutzungsrechte), unlimited in time, place and content, including the rights to modify (§ 69c no. 2 for programs), to sub-license and to transfer.
- **Purpose rule.** § 31(5): where the types of use are not named one by one, the scope is determined by the purpose of the contract. Name the uses: reproduce, modify, distribute, make available online, run as a service.
- **Form.** Written form is required for unknown types of use (§ 31a) and for contracts on future works that are not specified or only identified by type (§ 40), which either party may terminate after five years. In practice all grants are made in writing.
- **Onward transfer.** A right of use may be transferred only with the author's consent, except with a sale of the whole business or part of it (§ 34). Get the consent in the contract so that a sale of the company is not held up.

## 5. France (fr)

[Code de la propriété intellectuelle](https://www.legifrance.gouv.fr/codes/id/LEGITEXT000006069414) (CPI) at Légifrance. Read each article there in the version in force before you rely on it: the site blocks some automated readers, so the founder may have to open it.

- **Employees, code.** Economic rights in software created by employees in the exercise of their functions or on the employer's instructions pass to the employer (Art. L113-9).
- **Not covered.** Freelancers, founders without an employment contract (many founders are corporate officers, not employees), interns in some situations. And works other than software.
- **Assignment.** In writing, with each right assigned mentioned separately and the field of exploitation delimited as to extent, purpose, place and duration (Art. L131-3). A general sentence does not work.
- **Future works.** A global assignment of future works is void (Art. L131-1). Assign per project or per delivery.
- **Moral rights** stay with the author and cannot be waived. For software they are narrow, but for design and text they matter: the contract should deal with adaptation and attribution.

## 6. The Netherlands (nl)

[Auteurswet](https://wetten.overheid.nl/jci1.3:c:BWBR0001886&artikel=2), Wettenbank.

- **Employees.** Where the work consists in making certain works, the employer is deemed the maker unless agreed otherwise (Art. 7). Applies to code and to other works.
- **Everyone else.** Transfer requires a deed (akte): a signed document intended to transfer the rights (Art. 2(3), which refers to Art. 3:95 of the Civil Code). A transfer by the maker covers only the powers the contract names or that follow necessarily from its nature and purpose, so name the uses. No notary. A contract that only promises a future transfer is not enough.
- **Exclusive licence.** An exclusive licence must be in writing too, and is best signed as a deed (Art. 2(3)). An exclusive licence by email is not enough.
- **Precision.** Describe the program so that it can be identified: repository, version, date. Too general a deed can be challenged.
- **Founders.** A director working under a management agreement through a personal holding company is usually not an employee: assignment needed, from the person and through the holding company.

## 7. Estonia (ee)

Copyright Act (Autoriõiguse seadus), at [Riigi Teataja](https://www.riigiteataja.ee/en/): search "Copyright Act" and take the version valid on the day.

- **Employees, programs and databases.** § 32(5): the author who creates a program or a database in the execution of duties or on the employer's instructions keeps the copyright, and the employer has the exclusive licence to exercise all economic rights unless the contract says otherwise. The company can use, change and sell the product. It does not own the copyright. If a buyer or an investor wants ownership, add a written transfer (§ 49(1)).
- **Employees, other works.** § 32(1): the author of a work created under an employment contract in the execution of direct duties holds the copyright, but the economic rights to use the work for the purpose and to the extent prescribed by the duties pass to the employer unless the contract says otherwise. § 32(3): the author may use the work for other purposes unless the contract forbids it. So the scope of the duties in the employment contract decides what the company gets.
- **Everyone else.** An author's contract transferring economic rights or granting a licence (§ 48). § 46(3): it may be limited by right, purpose, term, territory and manner of use, so say that it is not.
- **Form.** § 49(1): in writing. A non-exclusive licence may be in a form that can be reproduced in writing.
- **Electronic signatures.** Estonia uses qualified digital signatures widely. Confirm with a lawyer which signature the other party must use, especially when the author is abroad.
- **Founders.** A management board member is not an employee: assignment needed.

## 8. United Kingdom (uk)

[Copyright, Designs and Patents Act 1988](https://www.legislation.gov.uk/ukpga/1988/48).

- **Employees.** s. 11(2): the employer is the first owner of a literary, dramatic, musical or artistic work made by an employee in the course of employment, subject to any agreement to the contrary. Software is a literary work.
- **Everyone else.** s. 11(1): the author is first owner. A freelancer usually keeps the copyright even when paid; the client may be left with an implied licence of uncertain scope (GOV.UK guidance).
- **Form.** s. 90(3): an assignment is not effective unless in writing signed by or on behalf of the assignor.
- **Directors and founders** are not automatically employees. Assign.
- The UK is outside the EU. Check UK law separately.

## 9. Any other country, and cross-border contracts

Ask a local lawyer four things: can rights be transferred or only licensed exclusively; which signature is valid; how precisely must the ways of use be described; may the contract cover future code.

When the company and the author are in different countries:

- choose one governing law in the contract;
- meet the stricter of the two form requirements. The safe choice is a handwritten signature on paper, or a qualified electronic signature under the eIDAS Regulation, on both sides;
- some protective rules of the author's country may apply whatever the contract says. That is the lawyer's question;
- do not send a US "work made for hire" template to a European freelancer. The concept does not exist in these laws and, in Germany, an "assignment of copyright" is not possible at all.

## 10. Work before incorporation

Nothing created before the company existed belongs to it. Each founder and helper who worked then is an author holding rights.

- On incorporation, or as soon as it is noticed, each signs a transfer (or in Germany an exclusive grant) of the existing work to the company, listing repositories, a cut-off date and commit, design files, the name, the domain and accounts.
- Consideration and tax: transferring an asset to a company can have tax and capital consequences (contribution in kind, sale at value). Ask the tax adviser before choosing the route. `company-formation` and `startup-taxes-europe` cover the surrounding questions.
- A founder who leaves before signing still holds their part. A made-up case shows the cost: a fund waits while the departed founder realises what the signature is worth.

## 11. Work done while employed elsewhere, at a university or under a grant

- **Day job.** If a founder built the product while employed by someone else, that employer may own it where the work falls within the duties or was made on its instructions, and some employment contracts claim more. Read the contract. If there is any overlap in field, get a written waiver or release from the employer before raising money.
- **University.** Staff inventions and software are often claimed by the institution under its regulations; student work usually is not, unless made with staff or under a project. Ask the technology transfer office in writing.
- **Grants.** Some grant agreements regulate ownership or require open publication. Read the IP clause.

## 12. AI-generated code and design

- A contract with the author answers who gets the author's rights. It does not answer whether output with little human contribution is protected at all: see `ai-act-check`, reference on ownership of AI output.
- The transfer should cover "whatever rights exist" and should not make payment depend on copyright arising.
- Ask each contractor to state which tools they used, on which plan, and to confirm that no third-party code was pasted in without checking its licence.
- Keep a record of human decisions for work that matters (logo, core algorithms).

## 13. Outside contributors to the company's repository

If the product is open source and outsiders send changes, they keep copyright in their contributions and license them under the project's licence. That is fine until the company wants to relicense or sell a commercial licence. Then it needs either a contributor licence agreement giving it broader rights, or the Developer Certificate of Origin plus a permissive inbound licence. Decide before the first outside contribution. Lawyer for the wording.

## 14. What Y Combinator says, and what changes in Europe

Y Combinator's legal guidance for founders, as widely summarised, puts IP assignment among the first things to get right: every founder, employee and contractor assigns to the company, including work done before incorporation, because otherwise there is nothing for an investor to fund. This is a common summary, not a quotation from YC.

What changes in Europe:

- There is no single form like the US invention assignment agreement. Each country sets its own form and wording rules, and a document valid in one is void in another.
- "Work for hire" does not carry over. Use transfers where the law allows them and exclusive grants where it does not.
- Clauses assigning everything a person will ever create are void or terminable in several countries. Assign per project and repeat.
- Employees' code is the easy part. Founders are often not employees at all.
