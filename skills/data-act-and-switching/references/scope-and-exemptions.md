# Who is touched, and which exemptions are real

[Regulation (EU) 2023/2854](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023R2854), the Data Act. Start dates: section 5. FAQ means the Commission's [questions and answers](https://digital-strategy.ec.europa.eu/en/library/commission-publishes-frequently-asked-questions-about-data-act): helpful, not binding. Question numbers can shift between versions, so search by topic.

## 1. Four doors

A startup can stand in several at once.

| Door | You are | Load |
|---|---|---|
| **A. You offer a cloud service**, SaaS included | provider of a data processing service: chapter VI, Arts 28 and 32 | `switching-for-providers.md`, `transparency-and-international-access.md` |
| **B. You sell a connected device, or the app that runs it** | manufacturer, seller, provider of a related service, data holder: chapter II | `connected-products.md` |
| **C. You use cloud services or connected devices of others** | customer or user with rights | `leaving-a-vendor.md` |
| **D. You impose or receive contract terms about data between companies** | both sides of Art. 13 | `unfair-terms-and-model-clauses.md` |

It reaches providers wherever they sit if the customers are in the Union (Art. 1(3)(f)), and users in the Union.

Other chapters exist and rarely matter to an early startup: requests by public bodies in exceptional need (chapter V), smart contracts for data sharing (Art. 36), data spaces (Art. 33).

## 2. Is my SaaS a "data processing service"?

The definition (Art. 2(8)): a digital service for a customer that gives on-demand network access to a shared pool of configurable, scalable and elastic computing resources, provided quickly with little effort by the provider. Recital 81 and the FAQ (question 58a) say that infrastructure, platforms **and software as a service** are meant.

| Service | Working answer |
|---|---|
| Ordinary multi-tenant SaaS, sign up and use, for companies | yes, assume it |
| Storage, database, hosting, model API with self-service access | yes, assume it |
| SaaS sold to private persons | possible: a customer may be a natural person (Art. 2(30)). Storage, notes, photo apps are close; watching a film is only use of a function enabled by such a service (FAQ 58a) |
| Service set up and run by your people for each client | open. If each start needs a project, the "minimal effort" part is doubtful. Ask the lawyer |
| Marketplace, shop, media, game | usually not: the customer buys goods or content, not computing resources. Unclear for a paid seller back office |
| Software the customer installs | no, but its cloud part may be |

Write the reason next to the answer. Where it stays open, treat the service as covered: the clauses cost little and sell well.

## 3. Exemptions as they are written

**There is no size exemption for cloud providers.** Chapter VI and Arts 28 and 32 apply to a company of two. Many founders remember "small companies are exempt": that is Art. 7, and it is only about devices.

| Exemption | What it frees | What stays | Conditions |
|---|---|---|---|
| **Custom-built**, Art. 31(1) | functional equivalence (23(d), 30(1)), switching charges rules (29), standards (30(3)) | the contract clauses of Art. 25, information (26), good faith (27), transparency (28), open interfaces (30(2)), export (30(5)) | most main features built for one customer, or all components developed for one customer, **and** not offered at broad scale through your catalogue |
| **Test version**, Art. 31(2) | the whole chapter | | not for production, for testing and evaluation, for a limited time |
| Both | | you must tell the customer **before the contract** which duties do not apply (Art. 31(3)) | |
| **Micro and small makers of devices**, Art. 7(1) | chapter II | other chapters | no partner or linked company that is larger, and not subcontracted to make or design the product or provide the service. Medium-sized for less than a year: also free. Products of a medium-sized maker: free for one year after placing |

A paid pilot in production is not a test version. A configured standard product is not custom-built. Settings, a logo and one special report do not make it so.

"Micro" and "small": Recommendation 2003/361/EC, group companies count.

## 4. Check whether Art. 31 has changed

COM(2025) 837, the "Digital Omnibus", proposes to add to Art. 31, for services other than pure infrastructure and for contracts concluded up to a cut-off day in the past:

- services mostly adapted to the customer's needs, and
- providers that are small or medium-sized companies or small mid-caps

would be free from most of chapter VI, but not from the rules on switching charges. It would also say openly that proportionate early termination penalties may stand in fixed-term contracts.

1. Open the consolidated [Art. 31](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023R2854). Is there a paragraph on small providers or adapted services?
2. **No:** the proposal is not law. Say so with the day, look up its stage in the [Legislative Observatory](https://oeil.europarl.europa.eu/oeil/en) (procedure 2025/0360(COD)), and do not build on it.
3. **Yes:** read which contracts it covers. If the cut-off day is before the founder's contract, nothing changes for that contract.

## 5. When each part applies

Read each day in the article and put it into the plan.

| Part | Where the day stands |
|---|---|
| Most rules, chapter VI included, also for contracts signed earlier | Art. 50, second paragraph |
| Devices designed so that data is accessible (Art. 3(1)) | Art. 50, third paragraph: it counts for devices placed on the market after that day |
| Unfair terms (Art. 13) | Art. 50, fifth paragraph for contracts concluded after a day; sixth paragraph for older ones without an end or with a long remaining term |
| No switching charges at all (Art. 29(1)) | Art. 29(1). Before that day at cost at most (Art. 29(2), (3)) |
