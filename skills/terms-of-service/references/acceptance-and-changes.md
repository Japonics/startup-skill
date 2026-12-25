# Versions, proof of acceptance and changing terms lawfully

Not reviewed by a lawyer. Provisions cited are explained in `references/eu-consumer-law.md`, `references/platform-duties.md` and `references/country-layer.md`.

Terms protect the company only if it can show three things later: what the text said on a given day, that this person accepted that text, and that the person could read and keep it before accepting. Most startups can show none of them, because the page was edited in place.

## 1. Versioning

- Every version has a number or date and a **permanent address** (for example `/terms/business/2026-12-08`). The current version is also at the short address.
- Keep the source in version control. The diff between versions is the change log.
- Compute a **hash** (SHA-256) of the published text of each version and store it with the version record. It proves later that the archived text is the one that was shown.
- Show "last updated" with the date at the top. If the document is edited often, include the time.
- Keep a public or internal change log: version, date, what changed, why, how users were told.
- Never edit a published version. A typo fix is a new version with a note that nothing of substance changed.

## 2. Presenting terms so that they bind

- Before the contract, not after login. A link next to the signup or pay button, reachable without an account.
- In a form the person can store and reproduce (Directive 2000/31/EC Art. 10(3)): a normal page that prints, plus the accepted version by email after purchase. In Poland a user is not bound by provisions that were not made available this way (UŚUDE art. 8 ust. 2).
- An active step: an unticked box or a button whose label says that it accepts the terms. "By browsing you agree" proves nothing.
- Separate things stay separate: accepting the terms, consenting to marketing, the express request to start a service within the withdrawal period, and the acknowledgement that the right of withdrawal ends. One box for all of them makes each of them doubtful.
- Do not ask anyone to "accept" the privacy policy. It is information. At most: "I have read the privacy policy".
- For consumers the order button carries the payment wording of the country (CRD Art. 8(2)).
- Repeat acceptance at the moment that matters: ask for it again when a trial becomes a paid subscription, and record both.

## 3. What to log for each acceptance

One record per acceptance, kept in the database, never only in web server logs.

| Field | Why |
|---|---|
| document type (business terms, user terms, processing agreement) | several documents exist |
| version identifier and hash of the text | which text |
| timestamp with time zone | when |
| account id, or email for people without an account | who |
| the organisation or transaction it relates to | in what context |
| how it was given (checkbox at signup, button at checkout, invitation accepted) | proves an active step |
| the wording of the checkbox or button, or its version | what the person saw |
| IP address and user agent, if kept | supporting evidence; personal data, so it needs a row in the privacy policy |
| for consumer statements: express request to start, acknowledgement of losing the right, each as its own record | the withdrawal exceptions depend on them |
| confirmation email sent: time and message id | the durable-medium confirmation (CRD Art. 8(7)) |

This record is personal data. The privacy policy needs a row for it: purpose (concluding the contract and proving its terms), basis (contract, and legitimate interest in defending claims), retention (the contract plus the limitation period of the country). It survives account deletion for that period, and both documents must say so.

Template: `assets/acceptance-log.md`.

## 4. Changing terms

A change clause that is too wide is void, and then no change binds. What the law asks:

| Audience | Rule | Source |
|---|---|---|
| consumers, open-ended contract | a valid reason stated in the contract; reasonable notice; the consumer is free to end the contract | Directive 93/13/EEC Annex (j) and point 2(b) |
| consumers, change to the digital service itself | allowed by the contract with a valid reason, no extra cost, clear information; if it hurts: advance notice on a durable medium and 30 days to terminate free of charge | Directive (EU) 2019/770 Art. 19 |
| everyone, hosting services | inform users of any significant change | DSA Art. 14(2) |
| business users of an online intermediation platform | at least 15 days' notice on a durable medium, longer if they must adapt; right to terminate; no retroactive changes | Regulation (EU) 2019/1150 Arts 3(2), 8 |
| Germany, standard terms | silence counts as consent only with a reasonable period and a specific notice of what silence means | § 308 Nr. 5 BGB |
| Poland, continuing contracts | new terms bind if delivered properly and the other party did not terminate at the nearest notice date | Kodeks cywilny art. 384(1) |

A procedure that satisfies all of them:

1. **List the reasons in the terms**: change in law or an authority's decision, new or changed features, security, change of suppliers that affects the service, correction of errors. "For any reason" is not a reason.
2. **Notify individually** by email and in the product, not by updating the page. State what changes, in plain words, with a link to a comparison of the versions, and the date it takes effect.
3. **Give time**: at least 14 days for small changes; 30 days for price or scope changes; at least 15 days where P2B applies.
4. **Give the exit**: the person may terminate before the date without cost. For prepaid periods say what happens to the unused part.
5. **Do not rely on silence** for changes that take something away from consumers or raise the price. Ask for acceptance at the next login or renewal, or apply the change only from the next billing period.
6. **No retroactive effect.** A one-off transaction stays under the version accepted for it.
7. **Record** the notice (when, to whom, message id) and each new acceptance.

Price changes are terms changes with money attached: reasons listed in advance, notice, effect from the next period, right to leave.

## 5. Several languages

One language version is the binding one for a given market: the language of that market. If the terms exist in two languages, say which prevails for whom. A consumer's own language version cannot be overridden by an English "master" where national law requires the local language (Poland does for consumers).

## 6. When a customer wants to negotiate

Online terms are for self-service customers. A larger customer will send its own paper or ask for changes. Keep the online terms as the base, put changes in a short order form or addendum that says it prevails, and record which customers have one. That is the point to pay a lawyer for a proper agreement: the cookbook's template library lists open-licensed starting points and their limits.
