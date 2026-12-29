# Reviewing a DPA someone sent

Open the text behind each rule before you rely on it (links here and in `official-sources.md`), check that it applies today, and write the page and the day into the result. Not reviewed by a lawyer. The checklist separates what the law requires (GDPR Art. 28) from what is merely usual or merely asked for. A review that calls every unusual term "non-compliant" is wrong, and so is one that accepts everything because the counterparty is large.

## Contents

1. Before reading clause by clause
2. Checklist when the startup is the processor (a customer's DPA)
3. Checklist when the startup is the controller (a vendor's DPA)
4. Positions: accept, ask, refuse
5. How to ask
6. Security questionnaires

## 1. Before reading clause by clause

- **Which side, and is that right?** Compare the roles in the document with the role map. A customer's template that calls the startup a "joint controller", or a vendor's terms that call the vendor an "independent controller" of the startup's customer data, changes everything that follows. Stop and raise it first.
- **Is it the whole agreement?** Find the main contract, the security annex, the sub-processor list and any linked web pages. A DPA that incorporates "the policies at the following URL as updated from time to time" has to be read with those pages, and the phrase "as updated" is itself a finding.
- **What is the deal worth, and who has the stronger hand?** Write it down. It decides how many points to raise. With a hyperscaler the review is a risk record, not a negotiation.
- **What can the company actually do?** Have the facts to hand: backup retention, who is on call, where data sits, the real sub-processor list.

## 2. Checklist when the startup is the processor (a customer's DPA)

Legal minimum means Art. 28 requires the term. Commercial means the customer is asking for more than the law does.

| # | Point | Legal minimum | Usual | Watch for | Typical position |
|---|---|---|---|---|---|
| 1 | Description of processing | Subject, duration, nature, purpose, data types, categories of people | An annex the processor fills in | An annex written for a different product; "all personal data" | Replace with your Annex II |
| 2 | Instructions | Only on documented instructions | Contract, configuration and written instructions | Instructions by any employee of the customer by any channel; duty to follow instructions that change the service for free | Ask: instructions in writing from named contacts; instructions beyond the service are a change request |
| 3 | Confidentiality of staff | Required | One sentence | Named individuals to be approved by the customer | Ask to remove approval |
| 4 | Security measures | Art. 32 measures | The processor's annex | The customer's own security policy imposed wholesale (specific certificates, annual penetration tests by a named firm, on-premise key management) | Accept what exists; for the rest state what is in place and offer a date or refuse |
| 5 | Sub-processors | Prior authorisation, notice of changes, flow-down, liability | General authorisation, 14 to 30 days' notice | Specific approval for every change; a veto with no consequence defined; right to see sub-processor contracts in full | Ask for general authorisation with notice; termination right for the customer if an objection is not resolved; summaries or redacted copies |
| 6 | International transfers | A tool for each transfer | List plus clauses | Blanket ban on any processing outside the EEA, including remote support access | Check your real list. If one vendor is outside, disclose it and name the tool. Do not sign a ban you already break |
| 7 | Assistance with requests and assessments | Required, taking into account the nature of processing | Forward within a few days; self-service tools | Answer data subjects directly on the customer's behalf; unlimited free assistance | Forward only; reasonable assistance, with heavy work chargeable |
| 8 | Breach notification | Without undue delay | 24 to 72 hours | 12 hours or "immediately"; notice of any "suspected" incident; penalty per hour | 48 hours from awareness of a breach affecting the customer's data; no penalties |
| 9 | Audit | Information plus audits including inspections | Reports and questionnaires first; on-site at most yearly, with notice | Any time, unannounced, at the processor's cost, with access to all systems | Once a year with notice, more after a breach; auditor bound by confidentiality; no access to other customers' data; customer pays its own costs |
| 10 | Deletion and return | At the controller's choice at the end | 30 to 90 days including backups | Certified destruction within days; return in a format you cannot produce | State your real periods |
| 11 | Liability and indemnity | Not an Art. 28 term | Follows the main contract's cap | Unlimited liability for any data protection breach; indemnity for fines and for the customer's own failures; liquidated damages | This is the point for a lawyer. Usual ask: same cap as the main contract, or a separate higher cap, never unlimited |
| 12 | Insurance | Not an Art. 28 term | Sometimes requested | Cyber cover at a level the company does not have | State actual cover |
| 13 | Records and co-operation with authorities | Art. 30(2), Art. 31 | One sentence | Duty to notify the customer of every authority contact about any matter | Limit to matters concerning the customer's data |
| 14 | Data location | Not required by Art. 28 | Often asked | "Data shall remain in [one country]" | Check hosting and backups before agreeing |
| 15 | Order of precedence | Not required | DPA prevails on data protection | DPA prevails on everything, including price and liability | Limit to data protection matters |
| 16 | Changes | Not required | By agreement | Customer may update the DPA unilaterally by notice | Ask for mutual agreement |

## 3. Checklist when the startup is the controller (a vendor's DPA)

Here the startup needs the Art. 28 terms to be present. Vendors' DPAs are usually accepted by click and cannot be negotiated at startup volumes, so the review produces a decision: use, use with settings changed, or do not use for this data.

| # | Point | What to find | Red flag |
|---|---|---|---|
| 1 | Is there a DPA, and is it concluded? | A DPA incorporated into the terms or signable online; note the version and date | "Available for enterprise plans only" on a plan you are not on |
| 2 | Vendor's role | Processor for your content | Vendor is "controller" of your customers' data, or uses it "to improve our services" without limits |
| 3 | Use for the vendor's own purposes | None beyond providing the service; aggregated statistics at most | Training models on your data by default; advertising use |
| 4 | Sub-processors | A public list with a way to subscribe to changes, and a notice period | No list; "we may use any third party" |
| 5 | Location and transfers | Where data is stored and accessed from; transfer tool named | Silence. Country without adequacy and no clauses |
| 6 | Security | A measures annex or security page with specifics; independent reports where the data is sensitive | Marketing language only |
| 7 | Breach notice | A commitment to notify without undue delay, ideally with hours | "Where required by law" only |
| 8 | Deletion | What happens at termination and on request, with periods; backup retention | Indefinite retention; deletion "at our discretion" |
| 9 | Audit and information | Reports, questionnaires, and some audit route | No information rights at all |
| 10 | Assistance | Tools or a contact for data subject requests | None |
| 11 | Flow-down | Vendor binds its sub-processors to equivalent terms and stays liable | Liability for sub-processors excluded |
| 12 | Liability | Often capped at fees paid. Note it; it limits what you can recover, not what you owe your own customers | Cap near zero on a vendor holding your core data: record the risk |
| 13 | Fit with your own promises | The vendor's periods and notice are at least as good as what your own DPA promises your customers | You promise 48 hours and the vendor promises nothing: you cannot keep your promise |

Row 13 is the one most often skipped. A processor's DPA is only as strong as the weakest sub-processor term beneath it (Art. 28(4)).

## 4. Positions: accept, ask, refuse

- **Accept**: meets Art. 28 and the company can perform it.
- **Ask**: meets Art. 28 but is heavier than usual, or cannot be performed as written. Propose the usual term from the tables.
- **Refuse**: the company would be in breach on day one (a location ban it already violates, a deletion period shorter than its backups), or the term is open-ended exposure (unlimited liability, penalties) on a small deal.
- **Legal gap**: an Art. 28 term is missing. When the startup is the controller, this is a reason not to use the vendor for personal data. When the startup is the processor, point it out: a customer's template that omits a required term is the customer's risk, and adding it costs nothing.

Never write "this DPA is compliant" or "safe to sign". Write what was checked, what was found, and what remains for a lawyer.

## 5. How to ask

Three to five points, most important first, each with the clause number, the problem in one sentence, and the proposed wording in plain terms. Example of tone (made-up clause numbers):

- Clause 6.2, breach notice within 12 hours of any suspected incident. We can commit to 48 hours from becoming aware of a breach affecting your data, with the Art. 33(3) details as they become known. That still leaves you a day within your own 72 hours.
- Clause 9.1, sub-processor changes need your prior written approval. We serve all customers from one platform, so we propose general authorisation with 30 days' notice and your right to object and, if we cannot resolve it, to terminate with a refund of prepaid fees.
- Clause 12, unlimited liability. We propose the cap in the main agreement.

Send it from the founder, not as a legal memo. Keep the full review internal.

## 6. Security questionnaires

Customers often send a spreadsheet alongside or instead of a DPA.

- Answer from Annex III and the vendor register. If an answer would be "no", write "no" and, where true, the date it will change. A false "yes" becomes a contract term when the questionnaire is attached to the order.
- Keep the answers in one file and reuse them. Note the date and the customer.
- A question about certifications asks about the company's own certificate. The hosting provider's report can be offered as supporting material, labelled as such.
- If the questionnaire asks for something the product should have and does not (two-factor login for admins, tested restores), take it to `launch-readiness` as work to do.
