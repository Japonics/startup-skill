# Switching: duties of a SaaS or cloud provider

Chapter VI of Regulation (EU) 2023/2854. The aim of the law: a customer can leave, in a known time, with its data, without paying for the exit.

## 1. The rule in one paragraph

The customer gives notice, at most two months. Then the switch is carried out within 30 calendar days while the service goes on. Afterwards the customer can fetch its data for at least 30 more days. Then you erase everything. The contract ends when the switch has worked. This right exists **during** a fixed term, not only at its end.

`scripts/switch_dates.py` turns it into a calendar.

## 2. What the written contract must contain (Art. 25)

The customer gets it before signing, in a form that can be stored. Online terms count if they can be saved.

| Art. | Clause | Usual mistake |
|---|---|---|
| 25(3) | customer chooses: other provider (names it), own systems, or erasure | only "cancel" exists |
| 25(2)(d) | notice at most two months | "three months to the end of the year" |
| 25(2)(a) | transition at most 30 calendar days, contract goes on | access ends on the day of cancellation |
| 25(2)(a)(i) to (iv) | help for customer and helpers it names; continuity with due care; known risks told; security also during transfer and retrieval | "export is self-service, we do not support it" |
| 25(4) | not feasible in 30 days: say so within 14 working days of the request, with reasons, other period of at most seven months | silence, then delay |
| 25(5) | customer may extend once, by the time it thinks right | missing in nearly every contract |
| 25(2)(b) | support for the customer's exit strategy, with information | missing |
| 25(2)(e) | **complete** list of categories of data and digital assets that can be taken along | "your data" |
| 25(2)(f) | **complete** list of data about the inner working of your service that you keep because of trade secrets. May not hinder or delay the switch | a wide exception for "derived data" |
| 25(2)(g) | at least 30 days to fetch, after the transition | 14 days, or counted from cancellation |
| 25(2)(h) | full erasure afterwards, when the switch succeeded | backups not mentioned |
| 25(2)(c) | contract counts as ended after success, or at the end of notice for erasure; you tell the customer | extra cancellation required |
| 25(2)(i) | charges | "export at our hourly rate" |

Template: `assets/switching-annex.html`. If the main contract comes from `b2b-contracts`, its clause "Leaving and taking the data along" already covers the core: use one of the two, or let the annex fill the details, never two sets of periods.

## 3. What can be taken along

- **Exportable data** (Art. 2(38)): data the customer put in and data created by its use, including metadata, alone or together with others. Not: things protected as trade secrets or by intellectual property of you or third parties.
- **Digital assets** (Art. 2(32)): what the customer needs to use its data elsewhere and has the right to use, independent of your contract: applications, configurations, access rights, virtual machines.

Go through the database with a developer, table by table. For each: category, exported or not, format, reason. Typical forgotten items: comments, attachments, history, custom fields, users and roles, tags, automations, templates, API and webhook settings, consent records, audit log. For AI products add prompts, conversations, outputs, labelled examples, evaluation sets and fine-tuning data that the customer supplied. A model trained for one customer alone is a case for the lawyer.

`assets/export-specification.md` is the working file. Test it: `scripts/export_check.py`.

## 4. Technical duties

| Who | Duty |
|---|---|
| Pure infrastructure (compute, storage, network without the software on it) | help the customer reach functional equivalence at the new provider with all reasonable measures (Art. 30(1)) |
| Platforms and software | open interfaces, free, the same for all customers and for the new provider, with enough documentation (30(2)); follow common specifications 12 months after they appear in the central Union repository (30(3)); until then export all exportable data on request in a structured, commonly used, machine-readable format (30(5)) |

Limits: only your own side (Art. 24). You do not have to invent technology, hand over protected assets, weaken security (Art. 30(6)) or rebuild the customer's work at the competitor (recital 92, FAQ 58b).

Two things to publish: how to switch, with methods, formats and known limits (Art. 26(a)), and an online **register** of data structures, formats and standards (Art. 26(b)). `assets/switching-page.md` covers both together with Art. 28 and 29.

**Parallel use** (Art. 34): a customer who uses you next to another provider gets most of these rights too. Then egress may be charged at cost, also after the end of switching charges (Art. 34(2)).

## 5. Money

| Item | Allowed? |
|---|---|
| Switching charges: fees for what this law makes you do, data egress included (Art. 2(36)) | No, from the day in Art. 29(1). Before it: at direct cost only, if disclosed before the contract (Art. 29(2) to (4)). Read the day in the article |
| France | the SREN act (loi 2024-449, Art. 27) has its own rule on data transfer fees for a change of provider, with an order on the amount. Read both on [Légifrance](https://www.legifrance.gouv.fr/), and [Arcep](https://www.arcep.fr/)'s guidelines, which separate basic switching help from extra services |
| Normal subscription fees until the contract ends | yes (recital 89) |
| Extra services beyond the duties: consulting, transformation for the new system, staff training | yes, if the customer orders them freely and the basic help stays free and complete |
| **Early termination penalty** in a fixed term | the Act knows them (Art. 29(4), recital 89) and wants them disclosed before signing. They may not work as an obstacle to switching (Art. 23). How much is proportionate is open |

Working rule for the penalty until courts decide: never the full remaining fee. Name a share or a formula that falls over time and reflects what you lose: the discount given for the long term, minus what you save. Show it on the price page and in the order form. If prepaid, say what is returned. A monthly plan needs none of this.

Business side: annual prepaid contracts are weaker than they look. Count part of that revenue as cancellable with two months' notice: `runway-and-unit-economics`. Investors ask.

## 6. Customers who are private persons

Rights under consumer law come on top (Directive (EU) 2019/770, withdrawal, faults): `terms-of-service` and `returns-and-refunds`. GDPR access and portability also stay.

## 7. When a request comes

1. Confirm in writing on the same day: date, option chosen, calendar.
2. Verify that the person may decide for the customer. Do not turn that into an obstacle.
3. Check feasibility before day 14 (working days).
4. Name one contact. Give export, documentation, checksums.
5. Keep the service running and secure. Do not lower support.
6. Let the customer confirm success. Tell them that the contract has ended.
7. Keep read access or a stored export for the retrieval period.
8. Erase, tell processors to erase, confirm. Keep only what the law requires, blocked.

No counter-offer that blocks the way. One friendly question about the reason is fine.

## 8. Order of work for a small team

1. Zero switching charges. 2. Export of all categories, tested once with a real tenant. 3. Clauses for new contracts. 4. One web page with method, register, jurisdictions, penalties. 5. Note to existing customers: the rights apply to old contracts too, so an additional agreement is cleaner than a dispute. 6. Procedure and owner.
