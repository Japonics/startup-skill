# Form, signature and who may sign

Contents: 1. When a contract exists. 2. Electronic signatures. 3. When a click is not enough. 4. Who may sign, and how to check it. 5. The signing routine.

## 1. When a contract exists

In all six countries most business contracts need no special form. An email "yes, we order" can bind both companies. The signature is for proof, for the customer's own rules, and for the cases in section 3.

| Law | General rule | Parties may choose a form |
|---|---|---|
| pl | free form. Where the law asks for written form only as proof, that rule does not apply between businesses ([Civil Code](https://api.sejm.gov.pl/eli/acts/DU/1964/93/text/U/D19640093Lj.pdf) Art. 74 § 4) | yes (Art. 76); a written form agreed without saying what happens otherwise is in doubt only for proof. A change needs the same form as the contract (Art. 77 § 1). A "document form", such as an email from an identifiable person, exists (Arts 77[2], 77[3]) |
| de | free form. A form agreed by contract is in doubt also met by telecommunication, such as email (§ 127(2) BGB) | yes. An individual agreement beats a standard clause on form (§ 305b BGB) |
| fr | free form. An electronic document can stand for a required written one (Civil Code Art. 1174) | yes |
| nl | free form (BW 3:37), contract by offer and acceptance (BW 6:217) | yes |
| ee | free form (General Part of the Civil Code Act, § 77). Written, electronic and "reproducible in writing" forms are distinguished (§§ 78 to 80) | yes. A breach of an agreed form makes the act void in the cases of § 83 |
| uk | free form for ordinary contracts. A company contracts through a person with authority (Companies Act 2006, s. 43) | yes. A deed follows its own rules (s. 44) |

Consequence: say in the contract how it is signed and which form changes need, and then keep to it. In the NDA, the design partner letter, the pilot and the subscription agreement the decision is `signature`: `qualified` (ink or a qualified electronic signature) or `electronic` (any electronic signature). The amendment has the same decision and must match the contract it changes. In Poland, ask the lawyer whether a lighter form for changes holds when the contract itself was signed in ink.

## 2. Electronic signatures

[Regulation (EU) No 910/2014](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32014R0910) (eIDAS), Art. 25: an electronic signature may not be refused as evidence only because it is electronic. A **qualified** signature has the effect of a handwritten one in all EU countries.

| Level | Example | Use it for |
|---|---|---|
| Simple | typed name, click, drawn signature in a signing service | pilot, order form, NDA, subscription agreement, SLA |
| Advanced | linked to the person and to the document, later changes are visible | the same, with better proof. Good default for larger amounts |
| Qualified | made with a certificate from a trust service on an EU trusted list | everything that needs written form by law: section 3 |

National rules give the qualified signature this effect: Poland, electronic form equals written form (Civil Code Art. 78[1]); Germany, § 126a BGB; Netherlands, BW 3:15a; Estonia, § 80 of the General Part of the Civil Code Act. **UK:** electronic signatures are admissible as evidence (Electronic Communications Act 2000, s. 7), and the Law Commission has concluded that an electronic signature can execute a document. A deed needs a witness and care: lawyer. The UK has its own trust service rules. Whether a qualified signature from the other side counts as qualified: ask the signing service and the lawyer.

Which service to choose is not a legal question for most documents. Compare: who sees the documents, where they are stored, whether the evidence file can be downloaded, whether qualified signatures are possible for the countries of both signatories.

## 3. When a click is not enough

| Case | Form | Source |
|---|---|---|
| Transfer of copyright, or an exclusive licence, Polish law | written, or qualified electronic. Otherwise void. Fields of use must be named, and the contract covers only those | [Copyright Act](https://api.sejm.gov.pl/eli/acts/DU/1994/83/text/U/D19940083Lj.pdf) Arts 41(2), 53, 67(5) |
| Licence without a time limit, Polish law | no special form. But without other terms a licence lasts five years and covers one country, and a licence for an indefinite time can be ended by the author, without another term one year ahead to the end of a calendar year. A licence for more than five years becomes one for an indefinite time after five years. The contract must settle territory, time and notice. The Polish templates give the licence to feedback a five-year notice period, because a complete ban on notice may fail (Civil Code Art. 365[1]) | [Copyright Act](https://api.sejm.gov.pl/eli/acts/DU/1994/83/text/U/D19940083Lj.pdf) Arts 66, 68 |
| Choice of court between two Polish companies | written, so ink or qualified electronic. With a simple electronic signature the choice may fail and the ordinary rules apply: the court at the defendant's seat, or at the place of performance | [Code of Civil Procedure](https://api.sejm.gov.pl/eli/acts/DU/1964/296/text/U/D19640296Lj.pdf) Arts 30, 34, 46 § 1; [Civil Code](https://api.sejm.gov.pl/eli/acts/DU/1964/93/text/U/D19640093Lj.pdf) Arts 78, 78[1] |
| Consent that the buyer of a business takes over the duties under the contract, Polish law | written or qualified electronic, otherwise void. With `signature: electronic` the Polish subscription agreement contains only a promise to sign the consent later | [Civil Code](https://api.sejm.gov.pl/eli/acts/DU/1964/93/text/U/D19640093Lj.pdf) Arts 519, 522 |
| Copyright under German law | a transfer between living people is not possible. You grant rights of use, and state their purpose, because in doubt only what the purpose needs is granted | UrhG [§ 29](https://www.gesetze-im-internet.de/urhg/__29.html), [§ 31(5)](https://www.gesetze-im-internet.de/urhg/__31.html) |
| Rights for uses not yet known, German law | written form | [UrhG § 31a](https://www.gesetze-im-internet.de/urhg/__31a.html) |
| Transfer of author's rights, French law | in writing, each right named, with extent, purpose, place, duration | [Intellectual Property Code](https://www.legifrance.gouv.fr/codes/id/LEGITEXT000006069414) Arts L131-2 and L131-3 |
| Transfer of copyright, Dutch law | a deed signed for this purpose | [Auteurswet Art. 2(3)](https://wetten.overheid.nl/jci1.3:c:BWBR0001886&artikel=2) |
| Transfer of copyright, UK law | in writing, signed by or on behalf of the person who gives the right | [Copyright, Designs and Patents Act 1988, s. 90(3)](https://www.legislation.gov.uk/ukpga/1988/48/section/90) |
| Data processing agreement | in writing, electronic form is enough | GDPR Art. 28(9): skill `data-processing-agreement` |
| Shares, options, guarantees, consumer credit, land | special forms everywhere | not for this skill: lawyer |

So: a subscription needs a click or a simple signature. Under Polish law the subscription itself is valid that way too, but set `signature` to `qualified` because of the choice of court and the consent to a transfer. `deal_pack.py check` stops you when both companies are in a Polish register and the choice is `electronic`. A statement of work with `ownership: customer` needs a qualified signature or ink. If your freelancers wrote the code, the same rules decide whether you own it at all: skill `ip-and-open-source`.

**Germany, "Schriftform" and "Textform".** Written form means ink or a qualified signature (§§ 126, 126a BGB). Text form means a readable statement on a durable medium that names the person, such as an email (§ 126b BGB). A contract that says "Schriftform" for cancellations while everybody uses email produces disputes.

## 4. Who may sign, and how to check it

A signature of somebody without authority may leave you without a contract. Check this before the last draft, not on the day of signing.

| Country | Register | Default rule in a limited company |
|---|---|---|
| pl | National Court Register, KRS (prs.ms.gov.pl) | articles decide. If they are silent and the board has several members: two members, or one member with a commercial proxy ([Commercial Companies Code](https://api.sejm.gov.pl/eli/acts/DU/2000/1037/text/U/D20001037Lj.pdf) Art. 205 § 1). An obligation worth more than twice the share capital needs a shareholders' resolution unless the articles say otherwise (Art. 230) |
| de | Handelsregister (handelsregister.de) | several managing directors sign together unless the articles say otherwise ([§ 35(2) GmbHG](https://www.gesetze-im-internet.de/gmbhg/__35.html)). The register shows "Einzelvertretung" and "Prokura" |
| fr | national business register and the extract "Kbis" | the legal representative named there. Delegated authority: ask for the document |
| nl | KVK Business Register (kvk.nl) | the board, and in principle each director. The articles may require two ([BW 2:240](https://wetten.overheid.nl/jci1.3:c:BWBR0003045&boek=2&artikel=240)) |
| ee | e-Business Register (ariregister.rik.ee) | shown on the company's page, joint representation is entered there |
| uk | Companies House (gov.uk) | a person with express or implied authority. For a formal document: two authorised signatories, or one director with a witness (Companies Act 2006, ss. 43 and 44) |
| other EU | search through the European e-Justice portal, "Find a company" | the national register |

**A startup's own trap in Poland.** A company with the minimum share capital reaches "twice the share capital" with almost every contract. Look into your articles for the clause that switches Art. 230 off. If it is not there, ask the lawyer.

**Somebody else signs** (purchasing manager, head of department): ask for a power of attorney or a written confirmation from the company. Polite sentence: "Our auditor asks for proof of authority. Could you send the register extract or the power of attorney?" In Poland a general power covers ordinary management only, and an act that needs a special form needs a power in that form (Civil Code Arts 98, 99).

**Groups.** The company that pays, the company that uses and the company that signs can be three. The contract names the one that signs. The others get rights only if the text says so.

## 5. The signing routine

1. Names, register numbers and addresses copied from the register on the day.
2. `python3 scripts/deal_pack.py render ... --final --pdf`. It refuses while something is open or nobody has reviewed.
3. Send one PDF per document to the signing service, all in one envelope, in the order of the order form.
4. Date: the day of the last signature. Never an earlier date. An earlier start of the work is written into the text as an earlier start.
5. Store together: signed PDFs, the evidence file of the service, the JSON file, the SHA-256 that `render` printed, the register extracts, and the emails that show what was negotiated.
6. Move the dates from `what-we-commit-to.md` into the calendar on the same day, each with a name.
