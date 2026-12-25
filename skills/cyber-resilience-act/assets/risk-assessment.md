Status: draft. Not reviewed by a lawyer. Do not publish, sign or file before review.

# Cybersecurity risk assessment: [product, version]

Regulation (EU) 2024/2847, Art. 13(2) to (4). Internal document, part of the technical documentation.

| | |
|---|---|
| Written by | [names, roles] |
| Date, next review | [date], [date, at most one year later] |
| Covers | [versions, platforms, server part] |
| First offered in the EU | [date and proof, or "not yet"] |

## 1. Purpose and use

- Intended purpose: [one or two sentences, the same as in the user information]
- Users and places: [who, where, on which devices and networks]
- Expected time in use: [years, why]
- Foreseeable misuse: [for example shared accounts, old phone, public network, device resold without reset]
- Not meant for: [limits]

## 2. What needs protection

| Asset | Where | Harm if read, changed or lost |
|---|---|---|
| [account data] | [app, server] | |
| [signing key for updates] | | |
| [commands to the device] | | |
| [the user's network and other devices] | | |

## 3. Picture of the system

[Diagram or list: app, device, server, each third party, build and update path. Mark each line where data passes from one zone of trust to another.]

| Part | Ours, component or outside service | Function that stops without it |
|---|---|---|
| | | |

## 4. Risks

Likelihood and impact: low, medium, high, each with a reason. Kinds to go through for every line and store: pretending to be someone, changing data, hiding traces, leaking, blocking, gaining rights. Then: updates and build, components, failure of an outside service, end of support.

| No. | What can happen, by whom | Where | Likelihood, why | Impact, why | Answer | Evidence or ticket | Risk left, accepted by |
|---|---|---|---|---|---|---|---|
| 1 | [stolen password opens the account from another country] | [sign-in] | | | | | |
| 2 | [build account taken over, false update shipped] | [release] | | | | | |
| 3 | [customer A sees data of customer B] | [server] | | | | | |

## 5. Requirements of Annex I Part I

| Point | Applies? | Why, or why not | How it is met | Evidence |
|---|---|---|---|---|
| (1) level of security fits the risks | yes | always | | |
| (2)(a) no known exploitable vulnerabilities | | | | |
| (2)(b) secure by default, reset | | | | |
| (2)(c) security updates, automatic by default where suitable | | | | |
| (2)(d) protection from unauthorised access | | | | |
| (2)(e) confidentiality | | | | |
| (2)(f) integrity | | | | |
| (2)(g) only needed data | | | | |
| (2)(h) availability of essential functions | | | | |
| (2)(i) no harm to other devices and networks | | | | |
| (2)(j) small attack surface | | | | |
| (2)(k) damage limited | | | | |
| (2)(l) security logs, user can opt out | | | | |
| (2)(m) data removed for good, moved safely | | | | |

Part II (vulnerability handling) applies in full: see `vulnerability-handling.md`.

## 6. Planned changes

| Planned feature | When | New ways of attack, scenarios, likelihood, impact | Covered by which answer |
|---|---|---|---|
| [stay signed in on this device] | | | |

A planned change that is assessed here is less likely to be a substantial modification later.

## 7. Review log

| Date | Trigger (release, incident, new component, yearly) | What changed | Who |
|---|---|---|---|
| | | | |
