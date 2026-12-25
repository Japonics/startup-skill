# Consent and law for analytics in Europe

Load this in workflow step 4. Knowledge checked 2026-12-24. The cookbook article behind the country notes is marked "not yet reviewed by a lawyer". Say so to the founder.

## Two separate layers

**Layer 1, the device.** Directive 2002/58/EC (the ePrivacy Directive), Art. 5(3): storing information on a person's device, or reading information already stored there, is allowed only with that person's consent, given after clear information. Two exceptions: what is needed solely to carry a communication, and what is strictly necessary for a service the person explicitly asked for. The directive itself has no exception for statistics. It is a directive, so each country has its own version, and a few have added a narrow statistics exemption.

Layer 1 is about the act of storing or reading, not about whether the data is personal. A random identifier in a cookie or in local storage is covered. The European Data Protection Board's Guidelines 2/2023 on the technical scope of Art. 5(3) (version 2.0, dated 16 October 2024) set out which techniques the authorities consider covered beyond cookies. Open them when a tool claims to avoid the rule by a technical route.

**Layer 2, the data.** GDPR applies whenever personal data is processed, with or without cookies. An IP address used to count visitors is personal data while it is being processed. So even a tool that touches nothing on the device needs: a lawful basis under Art. 6 (for plain statistics, usually legitimate interests, Art. 6(1)(f), with the right to object under Art. 21), information under Art. 13, a processor contract under Art. 28 with the provider, and a check of where the data goes (Chapter V).

A banner answers layer 1. A privacy policy paragraph answers part of layer 2. A tool that avoids layer 1 does not remove layer 2.

## Decision rules

1. Does the tool store or read anything on the device (cookie, local storage, session storage, fingerprint read from the device)? If yes, path B. If the provider says no, path A, and write "according to the provider" until you have checked in the browser.
2. Path A, nothing on the device: no consent under Art. 5(3). Tell visitors in the privacy policy, give a way to object, sign the provider's data processing agreement, check the data location.
3. Path B, something on the device: prior consent, unless every country with meaningful traffic has a statistics exemption and the tool is configured to meet its conditions. In practice that means consent, because a site rarely has visitors from France, the Netherlands and the United Kingdom only.
4. Advertising tags, remarketing, session recording, linking analytics to a named account: consent, in every country below.
5. Visitors from several countries: apply the strictest rule that covers a real share of the traffic.
6. Unsure which path a tool is on: test in the browser (below). The test outranks the marketing page.

### Browser test (ten minutes)

Open the site in a private window with developer tools open. Before touching any banner: in the Application or Storage tab, list cookies, local storage and session storage; in the Network tab, list requests to other domains. Then refuse in the banner and repeat. Then accept and repeat. Anything that appears before acceptance or after refusal, and is not strictly necessary, is a finding. `scripts/tracker_scan.py` gives a first list from the raw HTML but cannot replace this.

## Country table

Basis and position as of 2026-12-24. "Statistics" means first-party audience measurement only, never advertising.

| Country | Rule | Statistics without consent? | Source |
|---|---|---|---|
| pl | Electronic Communications Law, Art. 399: prior information and consent for storing or reading on the device; exceptions for transmission and for a service the user requested | No exemption in the text | Dz.U. 2024 poz. 1221, opened 2026-12-25 |
| de | TDDDG § 25(1) consent after clear information; § 25(2) exceptions only for transmission and for what is strictly necessary for a digital service the user expressly wants | No exemption in the text | gesetze-im-internet.de, opened 2026-12-24 |
| fr | CNIL treats audience measurement as exempt when its conditions are met (next section) | Yes, under conditions; most large tools do not qualify according to CNIL | CNIL, opened 2026-12-24 |
| nl | Telecommunicatiewet Art. 11.7a(3)(b): no consent for information on the quality or effectiveness of a service delivered, if it has no or little effect on the user's privacy. Tracking always needs consent | Yes, for low-impact analytics | Act in the version of 15 August 2026, opened 2026-12-25; Rijksoverheid, opened 2026-12-24 |
| ee | National law does not restate the consent rule directly; the authority (AKI) enforces consent by relying on the directive | Assume no | cookbook source (law firm summary), not re-opened |
| uk | PECR, Schedule A1 para 5, in force 5 February 2026: no consent needed when the sole purpose is statistics about how the service or site is used, in order to improve it, and the conditions in the next section are met | Yes, under conditions | legislation.gov.uk, opened 2026-12-24 |
| other | Look up the data protection authority's cookie guidance. If none exists, ask for consent | Assume no | |

The Dutch act and the government page state the rule in general terms. The detailed conditions a tool must meet, and the position of the Dutch data protection authority, could not be opened on the check date (the authority's site refused the request). Tell the founder to read the authority's cookie page before relying on the exemption.

## Conditions for the national statistics exemptions

**France (CNIL).** All of the following, as CNIL states them on its pages opened 2026-12-24:

- The tracker serves only to measure the audience of the site or app, for the publisher alone. A/B testing is included in CNIL's English sheet.
- It produces anonymous statistical data only.
- No cross-checking with other processing (customer files, statistics from other sites), no passing of non-anonymous data to third parties, no following a person across several sites or apps.
- A provider serving several publishers must collect, process and store each publisher's data separately, with independent trackers.
- Visitors are informed (the privacy policy is given as an example) and can object: the regime moves from opt-in to opt-out.
- CNIL's English sheet also lists truncating the last byte of the IP address.
- CNIL recommends a tracker lifetime of at most 13 months, not extended on new visits, and keeping the collected information for at most 25 months.
- CNIL states that most large audience measurement offers fall outside the exemption whatever their configuration, because the provider reuses data for itself. It publishes a self-assessment tool for providers. The pages we opened do not name products, so do not tell a founder that a given tool "is on CNIL's list" without opening CNIL's current page.

**United Kingdom (PECR Schedule A1, para 5(1)).** All of:

- (a) the person provides an information society service;
- (b) the sole purpose is collecting statistics on how the service or site is used, with a view to improving it;
- (c) the information is not shared with anyone else except to help make those improvements;
- (d) the user gets clear information about the purpose;
- (e) the user has a simple way to object, free of charge, and has not objected.

The Information Commissioner's guidance on storage and access technologies explains how the authority reads these conditions. Its site refused our request on the check date: open it before relying on the exception. UK GDPR still applies to the data.

## Google Analytics 4

What Google's own help pages state (opened 2026-12-24):

- GA4 reads and writes first-party cookies when `analytics_storage` is granted. With consent mode in its basic form, Google tags stay blocked until consent. In the advanced form, tags load first and, when consent is refused, send "cookieless pings" that Google uses for modelling.
- For devices in the EU, Switzerland and the UK, GA4 does not log or store IP addresses; it derives coarse location and discards the address, and collects through servers in those regions before forwarding for processing. Google signals and granular location and device data can be switched off per region.
- The owner sets how long event and user data is kept. The periods on offer are in the property's settings: read them there.

What follows for a European founder:

- **Consent.** GA4 uses cookies, so it is path B: consent before it runs in pl, de and ee, and in any country without an exemption. Consent mode is a way to pass the visitor's choice to Google. It does not replace the banner. Whether the cookieless pings sent after a refusal in advanced mode are compatible with Art. 5(3) and with GDPR is not settled by any source we opened: mark it unknown, prefer basic mode, and let a lawyer decide if the founder wants advanced mode.
- **France.** CNIL's statement about large offers means a founder should not assume GA4 qualifies for the exemption there.
- **Transfers to the United States.** The Commission's adequacy decision for the EU-US Data Privacy Framework (Implementing Decision (EU) 2023/1795) covers transfers to US companies certified under it. The General Court dismissed a challenge (T-553/23, Latombe v Commission) and an appeal was lodged (C-703/25 P). Before you state the position, check two things: that the framework is in force (EUR-Lex, and the case on curia.europa.eu), and that the company is on the framework's list today. Several authorities objected to Google Analytics on transfer grounds before the framework existed. We did not re-open those decisions, so do not cite them from here.
- **What to tell the founder.** Known: the date you checked the decision and the certification. Unknown: how the framework fares in court. If the founder's customers are public bodies, hospitals or banks, a tool run by an EU company removes the question.

## Session recording and product analytics

- Recording screens stores and reads on the device and captures content. Consent in every country in the table. Mask all inputs and text by default and unmask only what is needed.
- Linking events to a logged-in user (an identifier you can tie to a person) is ordinary personal data processing. It needs a lawful basis, a policy entry and, where it relies on device storage beyond what the login itself needs, consent. Inside an app after login, some storage is strictly necessary for the service (the session), but analytics identifiers are not made necessary by being in the same app.
- PostHog documents a cookieless mode with two settings: one that never stores anything in the browser and counts with a server-side anonymous identifier, and one that stores nothing until the visitor answers the banner. Details in `tools-and-setup.md`.

## What may change

The Commission has proposed a "Digital Omnibus" regulation (procedure 2025/0360(COD)) that would change the cookie rules, among others. It was a proposal when this file was checked. Open the procedure on EUR-Lex before telling a founder anything about new exemptions. Until a text is adopted and applies, the rules above stand.

## Lines that are wrong and get repeated

- "No cookies means no GDPR." Layer 2 still applies.
- "Consent mode means no banner." It passes on a choice somebody must first be asked for.
- "The tool is GDPR compliant." Tools are not compliant, uses of them are.
- "Anonymised IP makes GA4 exempt." No authority page we opened says so.
- "Legitimate interest covers analytics cookies." Legitimate interest is a GDPR basis (layer 2). Layer 1 asks for consent or one of its two exceptions.
