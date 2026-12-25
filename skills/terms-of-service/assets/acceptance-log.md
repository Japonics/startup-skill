# Acceptance and version records: [product]

Spec for the developer and a checklist for the founder. Method: `references/acceptance-and-changes.md`.

## Document versions

| Document | Version | Published on | Permanent URL | SHA-256 of the text | What changed | Users told on, how |
|---|---|---|---|---|---|---|
| | | | | | | |

## Acceptance record (one row per acceptance, stored in the database)

| Field | Type | Example | Implemented? |
|---|---|---|---|
| document_type | text | business-terms | |
| document_version | text | 2026-12-08 | |
| document_hash | text | sha256 of the published text | |
| accepted_at | timestamp with time zone | | |
| account_id or email | reference or text | | |
| organisation_id or order_id | reference | | |
| method | text | signup-checkbox, checkout-button, invitation | |
| ui_text_version | text | wording of the box or button | |
| ip_address, user_agent | text, optional | | |
| confirmation_sent_at, message_id | timestamp, text | | |

## Consumer statements (separate records)

| Statement | Recorded as | Shown in confirmation email? |
|---|---|---|
| order with obligation to pay | | |
| express request to start the service within 14 days | | |
| acknowledgement that the right of withdrawal ends (downloads, fully performed services) | | |
| consent to marketing (never bundled) | | |

## Checks

- [ ] terms reachable without login, from signup and checkout
- [ ] box not ticked in advance
- [ ] accepted version emailed after purchase
- [ ] old versions stay online at their permanent URLs
- [ ] privacy policy has a row for these records with a retention period
- [ ] records survive account deletion for the stated period, and both documents say so
