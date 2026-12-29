# You are the customer: leave a cloud vendor

The same law gives your company the right to leave. It helps most with contracts that run for years, with vendors that charge for egress, and with "your data is available for 14 days".

## 1. Before you need it

At signing, ask five questions and keep the answers:

1. Which categories of our data and settings can we export, in which format? Show the register (Art. 26(b)).
2. How long is the notice for a switch, and how long can we fetch data afterwards?
3. What does leaving during the term cost? (Art. 29(4): they must tell you before.)
4. Which law governs the servers, and what do you do about foreign authorities? (Art. 28)
5. Is this a "custom-built" or test service for which duties are excluded? (Art. 31(3): they must tell you before.)

For the few vendors that could stop your company, write the one-page plan of `launch-readiness` (platform dependence). `assets/exit-plan.md` is the detailed version for the day you do it.

## 2. Does the right apply?

| Vendor | Right to switch |
|---|---|
| Hosting, database, storage, monitoring, CRM, support desk, accounting in the cloud | yes, assume it |
| Vendor outside the EU with EU customers | yes (Art. 1(3)(f)). Enforcement takes longer |
| Your company is in the UK only | not by this law. Use the contract, and GDPR portability for personal data |
| Payment provider, app store, social network, advertising platform | mostly other rules: contract, payment law, P2B rules in `terms-of-service` |
| Software installed on your own machines | no |
| Mostly custom-built for you | the contract clauses yes, zero charges and equivalence no |

Smaller vendors have the same duties. Some do not know them. Send the article, not a threat.

## 3. The sequence

1. **List** what you have there: data, files, users, settings, automations, integrations, DNS, keys, invoices. Record the counters the product shows today.
2. **Choose** the target and do a trial import with a small export. Do this before giving notice.
3. **Read** the contract: notice, form, fees, prepaid time.
4. **Send** the request: `assets/switching-request.md`. Say which option of Art. 25(3), name the new provider, ask for the calendar. By the way the contract names, with proof.
5. **Export twice:** once for the rehearsal, once at the freeze. Check with `scripts/export_check.py` against the counters.
6. **Switch** at a quiet hour with a way back. Integrations and webhooks break first.
7. **Keep** the old account readable until the first month-end close or full cycle has worked.
8. **Confirm** success in writing: it ends the contract. Ask for confirmation of the end and of erasure.
9. **Clean up:** API keys, sub-users, card, processors list, privacy policy: `data-map-and-vendors`.

Do not let the vendor erase before step 7. If the 30 days are too short for you, extend once (Art. 25(5)).

## 4. Typical answers and replies

| They say | You reply |
|---|---|
| "The contract runs to the end of next year" | Switching is possible during the term. Name notice of at most two months, Art. 25(2)(d). Ask for the early termination penalty and where it was disclosed |
| "Then the whole rest is due" | Ask for the calculation and the page where it stood before signing (Art. 29(4)). A sum that makes leaving pointless is an obstacle under Art. 23. How far that carries is for a lawyer: do not simply stop paying |
| "Export costs EUR 2 000" (example) | Read the day in Art. 29(1). From that day: nothing. Before it: only direct cost, shown, and disclosed before the contract |
| "We only deliver PDF" | Structured, commonly used, machine-readable: Art. 30(5) |
| "Derived data belongs to us" | Which category in the list under Art. 25(2)(f), and which trade secret |
| "30 days are impossible" | Reasons within 14 working days, date within seven months, service goes on: Art. 25(4) |
| No answer | Reminder with a date, then the authority, a certified dispute body (Art. 10(4)) or a lawyer |

## 5. Keep paying, keep calm

You owe the normal fees until the contract ends. Stopping payment lets the vendor block you at the worst time. If a payment is disputed, pay under reservation or ask the lawyer. Personal data at the vendor: you are the controller, and Art. 28(3)(g) GDPR gives you deletion or return at the end in any case.

## 6. Complaint

The authority of your own country takes the complaint (Art. 38(1)): `status-and-authorities.md`. Bring contract, request, proof of receipt, answers, what the delay costs.
