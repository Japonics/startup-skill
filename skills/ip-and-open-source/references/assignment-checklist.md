# What a transfer of rights has to contain

This is a checklist to take to a lawyer and a way to read an existing contract. It is not contract wording. A draft that follows it is in `assets/ip-assignment.html`; it switches its wording by country, because the same sentence is valid in London and void in Warsaw. **A lawyer of the author's country drafts or checks every transfer before anyone signs it.**

## Contents

1. Reading an existing contract: ten questions
2. Clause checklist
3. Country additions
4. Repairing the past
5. Agencies and software houses
6. Severity of gaps
7. The brief for the lawyer

## 1. Reading an existing contract: ten questions

1. Who are the parties? The company, or a founder personally? The person, or their own company?
2. Is it signed, by whom, how (wet ink, qualified electronic signature, a click, an email)?
3. Does it say "transfers" or "grants an exclusive licence", or only "will transfer" or "the client owns the results"?
4. Which works does it cover: named project and repository, or "all services"?
5. Does it list the ways of use (in Poland: fields of use; in France: each right with extent, purpose, place, duration)?
6. Does it allow the company to change the work and have others change it?
7. When do the rights pass: on creation, delivery, acceptance, payment? Has that moment occurred, and can the company prove it?
8. Does it cover work done before the signature date?
9. Does it deal with third-party code, open source, AI tools and the contractor's own pre-existing libraries?
10. May the company transfer the rights onward, for example on a sale of the business?

A "no" or "not clear" on 2, 3, 5 or 6 is a gap in most of the countries covered.

## 2. Clause checklist

| Topic | What to settle | Why |
|---|---|---|
| Works | Project, repositories, code, documentation, designs, database structures, texts, the name and logo if the person created them | General formulas fail in several countries |
| Transfer or licence | Transfer where the law allows; exclusive, unlimited, transferable, sub-licensable grant where it does not (Germany) | A non-exclusive licence leaves the author free to license others |
| Moment | On creation or delivery is safest for the company. "After full payment" is common and fair: then agree what happens in a dispute over the last invoice, for example a licence in the meantime | A clause to read twice |
| Ways of use | Reproduce, run, modify, translate, adapt, combine, distribute, rent, make available over a network, provide as a service | Named uses are the only ones covered in Poland, and the default scope elsewhere |
| Changes and derivative works | The company and third parties it chooses may modify the work and use the modified versions | Separate clause required in Poland; needed everywhere |
| Fee | States that it covers the transfer for all listed uses | Avoids later claims for separate pay |
| Pre-existing material | The contractor's own tools and libraries: listed, and licensed to the company perpetually for use within the product | Otherwise part of the product is not covered |
| Third-party and open-source code | Only under the company's licence policy; list delivered | Links to Part B |
| AI tools | Disclosure of tools and plans used; no confidential data in consumer tools | Evidence for ownership and confidentiality |
| Moral rights | As far as the law allows: consent to changes, to use without naming the author, and to decide on first publication | Cannot be waived in France and elsewhere; can be managed |
| Warranties | The person is the author, has not transferred the rights elsewhere, did not copy | Basis for a claim if untrue |
| Subcontractors | Only with consent; the contractor obtains the same transfer from them, in the form their law requires, and shows it on request | The chain breaks at the weakest link |
| Onward transfer | The company may transfer or license the rights to anyone, including on a sale of the business | Needed for an exit; consent required by statute in Germany unless given |
| Handover | Source, history, credentials, documentation, at the end and on request | Access is not a right, and a right without access is little use |
| Confidentiality | Survives the end of the contract | |
| Governing law, form | One law; the stricter form of the two countries | Section 9 of the country reference |

## 3. Country additions

| Code | Add or watch |
|---|---|
| pl | Written form or qualified electronic signature. Name each field of use. Separate clause for the right to permit adaptations. No "all future works": tie to the project and repeat with an annex or acceptance protocol per delivery |
| de | Exclusive rights of use, not assignment. Name the types of use; cover unknown types in writing. Consent to onward transfer and sub-licensing. For employees add other works beyond code |
| fr | Each right listed with extent, purpose, place, duration. No global assignment of future works: assign on each delivery or by purchase order. Check whether the founder is an employee or a corporate officer |
| nl | A deed that itself transfers ("hereby transfers"), signed, describing the work so it can be identified. Holding-company structures: both the person and the holding sign |
| ee | Written author's contract; state that the transfer is unlimited in purpose, term, territory and manner. Employee code: the company has an exclusive licence by law, not the copyright (§ 32(5)); add a transfer if it must own the code. For other works describe duties broadly enough to cover what they build. Confirm the signature type |
| uk | Written assignment signed by the assignor. Use present-tense words of assignment; an agreement to assign in future gives a weaker position. Consider a deed where no payment is made |
| other | The four questions in the country reference, section 9 |

## 4. Repairing the past

Order of work, extending the cookbook's five steps:

1. **List** authors from the repository history and from memory (design, copy, early prototypes).
2. **Classify** each: employee, contractor, founder, agency, helper. Country.
3. **Match** each to a document. Mark covered, gap or unknown.
4. **Prioritise** by share of the current product and by relationship. Someone still working with the company signs this week. Someone who left on bad terms needs a plan.
5. **Sign a confirmatory transfer** of existing work for each gap: lists repositories and a cut-off commit and date, states that it covers everything the person created for the project up to that date, meets the form of their country, and is supported by consideration where that law needs it.
6. **Fix the template** so the gap does not reopen with the next contractor.
7. **If someone refuses or cannot be found:** measure their part (lines still present, modules), estimate a clean rewrite by people who have not copied it, and compare with the price asked. Record the decision. A lawyer advises on the negotiation.
8. **File** the signed originals where a buyer's lawyer can be shown them: one folder, one index.

Do not backdate. A confirmatory transfer signed today with today's date, stating that it covers past work, is the honest and effective form.

## 5. Agencies and software houses

- The agency's staff are its employees or its contractors. The company needs the agency to hold the rights first: ask for a warranty that it does, and for the right to see the underlying transfers.
- Agencies reuse their own frameworks and components. Expect a licence, not a transfer, for those: it must be perpetual, cover modification, survive the end of the relationship and a sale of the company, and come with source code.
- Check the moment of transfer against the payment schedule, and what happens to work in progress if the relationship ends early.
- The repository should be the company's from day one, with the agency given access, not the reverse.

Japonics is such a supplier. The same checks apply to a contract with Japonics.

## 6. Severity of gaps

| Severity | Situation | Why |
|---|---|---|
| Critical | A departed founder or contractor wrote a material part and signed nothing valid | They can block a sale or a round, and know it |
| High | Current contractors or founders without a valid transfer; agency contract with licence only; form defect (email, click) in a country requiring writing | Fixable now, cheaply. Later it costs more |
| Medium | Transfer exists but omits modification rights, onward transfer or pre-existing material; rights pass on payment and an invoice is disputed | Narrow but real |
| Low | Employees with standard contracts but no clause for non-code works; missing handover clause | Tidy up at the next contract change |

## 7. The brief for the lawyer

One page, so the lawyer drafts instead of interviewing:

- the company: name, country, date of incorporation;
- the product and its repositories;
- the author table: name, country, relationship, period, what they made, existing document and how it was signed, status;
- pre-incorporation work and who did it;
- employers, universities or grants in the background;
- how the product ships and the open-source decisions pending;
- what is coming: round, sale, big customer, and when;
- the questions: which documents to sign, in which form, under which law, and the tax treatment of contributing pre-incorporation work.
