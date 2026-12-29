# Incorporation documents by country

Which papers exist, who signs them, in what form and where they go. Fees, minimum amounts and processing times are left out: read them on the official page. Every rule names its article: open it through `official-sources.md` before the founder signs, and note page and day. "Confirm" marks what the notary or the register must answer.

Load the founder's country only. The script prints the same list for one case:

```bash
python3 scripts/incorporation_documents.py --country pl --form sp-zoo --founders 2 --route template
```

## Contents

- The nine papers every company needs
- pl, de, fr, nl, ee, uk, other
- The same person on both sides
- What EU law gives
- Mistakes that cost a second visit

## The nine papers every company needs

| # | Paper | Template here | Real document |
|---|---|---|---|
| 1 | Articles or deed | `assets/articles-worksheet.html` (decisions only) | made by the notary, the state form or a lawyer |
| 2 | Appointment of the first board | `assets/shareholders-resolution.html`, clause "Appointment" | often already in the deed |
| 3 | Consent and statement of each board member | `assets/board-member-consent.html` | the register's form comes first |
| 4 | List of shareholders | `assets/share-register.html` | filed in some countries, kept by the company in others |
| 5 | Right to use the address | landlord's consent or lease | not always filed, asked for by banks |
| 6 | Proof that capital is paid | bank statement or certificate | depends on the form |
| 7 | Beneficial owner filing | data sheet in `corporate-compliance` | online, the register's own form |
| 8 | Tax and VAT registration | none, official forms only | see `first-30-days.md` |
| 9 | First decisions: bank, accountant, contracts before registration, loans | `assets/board-resolution.html`, `assets/shareholders-resolution.html`, `assets/founder-loan.html` | the company's own paper |

The founders' agreement is not on this list because no register asks for it. It comes before all nine (`founders-agreement`), and the articles must not contradict it.

Each template has a Polish version drafted under Polish law (`*.pl.html`) and an English version for a company anywhere in the EU. The English version is a base for a lawyer in that country, not a finished national document.

## pl

Forms: sp. z o.o. and prosta spółka akcyjna (PSA). Law: [Kodeks spółek handlowych (KSH)](https://api.sejm.gov.pl/eli/acts/DU/2000/1037/text/U/D20001037Lj.pdf), [KRS Act](https://api.sejm.gov.pl/eli/acts/DU/1997/769/text/U/D19970769Lj.pdf). The consolidated texts print amendments that have not started yet between marks, with the start date in the margin: take the wording for the day of signing.

| Document | Who signs | Form | Where it goes |
|---|---|---|---|
| Articles of a sp. z o.o. | all shareholders | notarial deed (KSH art. 157 § 2), or the S24 form with a qualified, trusted or personal e-signature (art. 157¹) | register court (KRS) |
| Articles of a PSA | all shareholders | notarial deed (art. 300⁶), or S24 (art. 300⁷) | KRS |
| Application to the register | all board members (art. 164 § 1; PSA art. 300¹²) | electronic only (National Court Register Act, KRS Act, art. 19(2)): S24, or the court register portal with a notarial deed | KRS |
| Statement that contributions were made in full | all board members (art. 167) | signed electronically; with S24, within 7 days of the entry if not attached | KRS |
| List of shareholders | all board members (art. 167 § 2) | the same | KRS; again after every change (art. 188 § 3) |
| Appointment of the board, if not in the articles | shareholders | resolution, secret ballot (art. 247 § 2) | KRS |
| Consent and address for service of each board member | the person appointed | writing; not needed separately if the person signs the application or the consent is in the minutes (KRS Act art. 19a(5)) | KRS |
| Agent for service, if the address is outside the EU | the board member | power of attorney (KRS Act art. 19a(5a)) | KRS |
| Beneficial owners | a person who may represent the company, never the accountant (AML act art. 61) | online, qualified or trusted signature | CRBR, 14 days from the entry, Saturdays and public holidays not counted (art. 60) |
| Address for electronic delivery (e-Doręczenia, ADE) | a person who represents the company | in the register application or online ([Electronic Delivery Act](https://api.sejm.gov.pl/eli/acts/DU/2020/2320/text/U/D20202320Lj.pdf) art. 9(1)(8), 11) | national database of electronic addresses; two people read the mailbox |
| NIP-8 | the company | online or paper, 21 days from the entry (NIP Act art. 5(2c)) | tax office |
| PCC-3, sp. z o.o. only | the company | only with S24; a notary collects the tax on a deed. A PSA is outside this tax (PCC Act art. 1a(2)) | tax office |
| Share book | board (art. 188) | ordinary writing | stays in the company |
| PSA only: contract for the register of shareholders | board, after the shareholders choose the operator (art. 300³¹) | contract with an authorised operator, at once after the entry (art. 300³²) | operator |

**What S24 gives.** A fixed text with variants, resolutions for the most common later changes, and a filing in the same system. Cash contributions only, paid at the latest within 7 days of the entry (art. 158 § 1¹). No own clauses: no compulsory redemption of a leaver's shares with your own grounds, no contribution in kind.

**Before the entry** the company exists "in organisation" (art. 161). The board represents it, or an agent appointed by all shareholders. A sole shareholder cannot represent it at all, except to file the application (art. 162): so a one-person team signs no contracts between the deed and the entry, or appoints an agent. The people who act are liable together with the company (art. 13). A sale of shares before the entry is void (art. 16).

**A PSA and its register.** What the register of shareholders contains, in what form a shareholder agrees to being struck out or changed (art. 300³³ and 300³⁴ § 3), and what the board reports to the register court about the operator are in KSH art. 300³⁰ to 300³⁸. Read these articles with the margin notes and, for an existing PSA, the transitional provisions of the amending act: they set the time to adapt.

## de

Forms: GmbH and UG (haftungsbeschränkt). Law: [GmbHG](https://www.gesetze-im-internet.de/gmbhg/).

| Document | Who signs | Form | Where it goes |
|---|---|---|---|
| Articles, or the model protocol (Musterprotokoll) | all shareholders | notarial form (§ 2(1)); by video with a notary (§ 2(3)); a representative needs a notarised or certified power of attorney (§ 2(2)) | commercial register through the notary |
| Appointment of the managing director | shareholders | in the articles or by resolution | with the filing (§ 8(1)) |
| List of shareholders | the directors, later usually the notary (§ 40) | signed | with the filing. In the model protocol the protocol itself counts as the list (§ 2(1a)) |
| Filing with the assurance on contributions and on no bar to office | all managing directors | publicly certified (§ 8(2) and (3), HGB § 12) | commercial register |
| Contracts and a report on contributions in kind | shareholders | writing | with the filing (§ 8(1) nos. 4 and 5) |
| Trade notification | director | local form | trade office, before starting |
| Tax questionnaire | director | electronic | tax office |
| Beneficial owners | the company | online | Transparenzregister, without delay (GwG § 20) |

**What the model protocol gives.** One deed for at most three shareholders and one managing director. The law allows no departures from the text (§ 2(1a)), so vesting, a right to call in shares and limits on transfers are missing. The director is released from the ban on self-dealing by the protocol. It fits a single founder who wants a cheap start. For two or more founders, ask the notary what separate articles cost, before choosing.

**Between deed and entry** the company is a GmbH in formation. Anyone who acts for it before the entry is liable personally and jointly (§ 11(2)).

**A director who is the only shareholder** may contract with the company only if the articles release him or her from BGB § 181, and must write down each such contract without delay (GmbHG § 35(3)).

## fr

Forms: SAS or SASU, SARL or EURL. The list comes from the official page on registering a company ([Service Public, F35934](https://entreprendre.service-public.gouv.fr/vosdroits/F35934)). The page lists the articles of the Code de commerce: open them on [Légifrance](https://www.legifrance.gouv.fr/) (SAS: art. L227-1 to L227-20; SARL: art. L223-1 and following) and have the lawyer confirm.

| Document | Who signs | Form | Where it goes |
|---|---|---|---|
| Articles (statuts) | all partners | writing, dated and signed; ask when a notary is needed (contribution of real estate) | guichet unique (procedures.inpi.fr), which passes them to the registers |
| Appointment of the president or manager, if not in the statuts | partners | writing | guichet unique |
| Certificate of deposit of funds | the bank, a notary or the Caisse des dépôts | original | guichet unique |
| Notice of formation in a journal of legal notices | the founders order it | certificate of publication | guichet unique |
| Proof of the address | landlord or owner | lease, contract or statement | guichet unique |
| Identity document and signed declaration of no conviction and of parentage | each manager | original | guichet unique |
| Beneficial owners | legal representative | declared with the registration | guichet unique |
| Report of the contributions auditor, for contributions in kind | auditor | writing | annexed to the statuts; ask when it may be skipped |
| List of acts done for the company in formation | founders | annex to the statuts | with the statuts |

**The guichet unique is a filing counter, not a source of articles.** EU law asks states to offer templates (Directive (EU) 2017/1132, Art. 13h): look on the guichet and ask whether there is one for your form. The freedom of the SAS means that the statuts decide almost everything, including the majority, transfers and the powers of the president. Have them drafted.

**First weeks.** Open the register of share movements and the register of decisions. For a single-partner SASU the justice ministry's page calls both compulsory and says a decision not entered can be annulled. Before the entry use the words "société en cours de formation" on every document.

## nl

Form: BV. Law: [Burgerlijk Wetboek (BW) Book 2](https://wetten.overheid.nl/BWBR0003045/).

| Document | Who signs | Form | Where it goes |
|---|---|---|---|
| Deed of incorporation with articles | all founders | notarial deed (2:175(2)), or an electronic notarial deed (2:175a); in Dutch, for the electronic deed English is allowed (2:176); a representative needs a written power of attorney | notary, then KVK |
| Appointment of the first directors | in the deed (2:242) | part of the deed | KVK |
| Registration of the company and deposit of a copy of the deed | the directors, in practice the notary (2:180(1)) | the notary's filing | KVK. Until the first filing the directors are liable next to the company (2:180(2)) |
| Beneficial owners | director, in practice through the notary | KVK form | UBO register at KVK |
| Shareholders' register | board (2:194) | writing | stays in the company |
| Ratification of acts before incorporation | board | express or by conduct, better in writing (2:203) | stays in the company |
| Tax and VAT | the tax administration writes after the registration | | Belastingdienst |

**The notary brings the articles.** A deed is always needed, so there is no route without a notary; ask whether the notary offers the standard text for electronic formation. For own articles ask for: more than one class of shares, voting by class, a transfer clause that matches the founders' agreement, and written decisions outside a meeting (2:238). A later issue or transfer of shares needs a notarial deed as well ([2:196](https://wetten.overheid.nl/jci1.3:c:BWBR0003045&boek=2&artikel=196)), so think twice before giving one percent to five helpers.

**One shareholder who also represents the company**: each contract between the two is put in writing, unless it belongs to ordinary business on the terms stated in the law (2:247).

## ee

Form: OÜ. Law: Commercial Code (äriseadustik) and Commercial Register Act on [Riigi Teataja](https://www.riigiteataja.ee/en/). Each version there shows the days between which it is valid: choose the one for the day of filing and compare the section numbers below with it. The English translation can lag behind.

| Document | Who signs | Form | Where it goes |
|---|---|---|---|
| Memorandum and articles, expedited procedure | all founders | digital signature in the e-Business Register; standard articles set by the ministry, no additions (§ 139¹) | e-Business Register |
| Memorandum and own articles | all founders | notarised (§§ 138, 139) | notary to the register |
| Petition for entry with its attachments, including the consent of each board member | all board members (§ 144) | digital, or notarised | e-Business Register |
| Proof of paid contributions | bank or the register's account | with the petition; capital must be fully paid before it (§ 140(2)) | register |
| Beneficial owners | board | in the same online session | e-Business Register |
| List of shareholders | filed data | kept in the commercial register (§ 182) | register |
| Contact person | board | needed when the address or the board is abroad: Commercial Register Act | register |

**The standard articles are fast and closed.** A leaver clause, classes of shares or a first right to buy with your own terms needs own articles and a notary. An expedited petition is handled by the next working day (Commercial Register Act § 42), others within five working days (§ 41).

**Contracts with a board member**: the shareholders decide on the contract and appoint the person who signs (§ 168(1)10)). Without their consent it is void, except for everyday business at a market price (§ 181(3)). With a sole shareholder it must be in writing (§ 177(2)).

## uk

Form: private company limited by shares. Law: [Companies Act 2006](https://www.legislation.gov.uk/ukpga/2006/46/contents). The Economic Crime and Corporate Transparency Act 2023 changes it in stages: read the note on outstanding changes above each section.

| Document | Who signs | Form | Where it goes |
|---|---|---|---|
| Memorandum of association | every subscriber (s. 8) | prescribed text, electronic in the online service | Companies House |
| Articles | nobody has to file them: without a filing the model articles apply | own articles as a PDF, or model articles | Companies House |
| Application (form IN01 or online) with share capital, proposed officers, significant control and compliance (ss. 9 to 13) | subscribers or their agent | online; identity of each director verified before filing (s. 12(2A)) | Companies House |
| Statement of people with significant control (s. 12A) | in the application | online | Companies House |
| Register of members | the company (s. 113) | paper or electronic | stays in the company |
| Share certificates | the company | ordinary | shareholders |

**Registers.** The company keeps its register of members (s. 113). Data on directors and on people with significant control goes to Companies House; checklists that also ask for the company's own registers of them follow an earlier text. The list to keep is on [GOV.UK](https://www.gov.uk/running-a-limited-company/company-and-accounting-records).

**Model articles** suit one founder or two with equal shares and no plan. They have no leaver clause and no drag along.

**A sole member who is also a director**: a contract with the company outside ordinary business is put in writing or recorded (s. 231).

## other

Ask a notary or lawyer these ten questions, in this order, and write the answers into the worksheet:

1. Is there an online formation with a state template, and what can the template not say?
2. Which form do the articles need: notary, certified signatures, e-signature?
3. Who files, and who must sign the filing in person?
4. What does a founder or director from abroad need: tax number, agent for service, translated documents, certified copies?
5. How is payment of capital proved and when can the money be used?
6. What consent and what statement does each director sign?
7. Who keeps the list of shareholders, and must it be filed after each change?
8. By when and by whom are beneficial owners reported?
9. Who is liable for contracts signed before the entry, and how does the company take them over?
10. Who signs for the company when a director is the other party?

## The same person on both sides

A founder sells code, lends money, rents a room or takes a paid contract. Each time the founder is one party and runs the other. This is the most common defect that investors' lawyers find.

| Country | Rule | What to prepare |
|---|---|---|
| pl | supervisory board or an agent appointed by a shareholders' resolution signs for the company (KSH art. 210 § 1; PSA art. 300⁶⁷ for a management board, art. 300⁷⁹ for a board of directors). The agent is appointed at a meeting by secret ballot (art. 247 § 2), not by a written vote. Sole shareholder who is the only board member: notarial deed (§ 2). Loans also need the shareholders' consent (art. 15); without it the contract is void, and the consent can follow within two months (art. 17). A liability above twice the share capital needs a resolution as well, but there a missing one does not make the contract void (art. 230) | resolution with clauses "loan" and "proxy", before the contract |
| de | self-dealing is barred unless allowed (BGB § 181); a one-person company also records the contract (GmbHG § 35(3)) | clause in the articles, or a resolution |
| nl | a director with a conflicting interest does not take part in the decision (BW 2:239(6)); written record with a sole shareholder (2:247) | board minutes with the interest declared |
| ee | shareholders decide and appoint the signatory (§ 168(1)10)) | shareholders' resolution |
| uk | the director declares the interest (s. 177); members approve a large purchase from or sale to a director (s. 190) and a loan to a director (s. 197) | board minutes, members' resolution |
| fr | agreements between the company and its president or partners follow a control procedure or, in a one-person SASU, an entry in the register of decisions: the lawyer confirms which | entry in the register, report if required |

Do you need a separate contract for work as a board member? Usually not in the first year. A resolution can set the pay for the office (template, clause "Pay of the board"). A separate contract makes sense when the founder does other work, such as programming, and the company needs the copyright, or when an investor asks for a service agreement. Then use `ip-and-open-source` for the rights and `employment-documents` for the work, and sign it through the rule in the table above. This skill gives no contract template for it: the choice between employment, services and office changes tax and social insurance in every country.

## What EU law gives

- **Online formation exists everywhere for the basic private company.** [Directive (EU) 2017/1132](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32017L1132) asks each member state to let founders form at least the listed limited liability company fully online, from templates the state publishes (Art. 13h) and without coming in person except in justified cases (Art. 13g). A state may still involve a notary, online. It may exclude contributions in kind (Art. 13g(4)).
- **[Directive (EU) 2025/25](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32025L0025)** goes further. Read Art. 2 for the days by which states transpose and apply it, then look for the national act among its transposition measures on EUR-Lex. It brings a preventive control of the filed documents in every state (Art. 10), use of company data already in another EU register when a company forms a subsidiary (the once-only rule), an EU Company Certificate (Art. 16b), a digital EU power of attorney (Art. 16c) and an end to legalisation of copies from registers (Art. 16d). If the state of either company does not apply it yet, plan with certified copies and translations.
- **Representation.** What the register shows binds the company towards outsiders, even when an internal limit was crossed (Directive (EU) 2017/1132, Art. 9). Hence internal limits belong in an authority matrix, not in a hope that customers know them.
- **EU Inc**: read the stage first, `eu-inc-status.md`.
- **Beneficial owners.** [Regulation (EU) 2024/1624](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1624) counts 25 percent or more (Art. 52); most national laws say more than 25 percent. Read in Art. 90 from which day the regulation applies: from then four founders with a quarter each are reportable. Details: `corporate-compliance`.

## Mistakes that cost a second visit

- The name was free in the register and taken as a trade mark. Search both.
- Two founders signed the template, then found that it has no leaver clause. The first change of the articles cost more than a notary at the start.
- The board was appointed, but one member lives outside the EU and nobody named an agent for service.
- The contribution was "know-how". The court or notary refused it.
- The capital was paid after the filing although the form requires it before.
- A founder signed the office lease in the company's name before the deed. Nobody ratified it, and the landlord turned to the founder.
- The laptop, the domain and the cloud account still belong to a founder a year later. List them as acts before registration and transfer them.
- The list of shareholders in the register and the cap table show different numbers. Start both from the same document on the same day.
