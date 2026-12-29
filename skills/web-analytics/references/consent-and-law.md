# Consent and law for analytics in Europe

Load this in workflow step 4. Open the text behind each rule before you rely on it (links here and in `official-sources.md`), check that it applies today, and write the page and the day into the result. Not reviewed by a lawyer. The home of the device rules is `cookie-consent`; if the two differ, the official text decides. The cookbook article behind the country notes is marked "not yet reviewed by a lawyer". Say so to the founder.

## Two separate layers

**Layer 1, the device.** [Directive 2002/58/EC](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32002L0058) (the ePrivacy Directive), Art. 5(3): storing information on a person's device, or reading information already stored there, is allowed only with that person's consent, given after clear information. Two exceptions: what is needed solely to carry a communication, and what is strictly necessary for a service the person explicitly asked for. The directive itself has no exception for statistics. It is a directive, so each country has its own version, and a few have added a narrow statistics exemption.

Layer 1 is about the act of storing or reading, not about whether the data is personal. A random identifier in a cookie or in local storage is covered. The European Data Protection Board's Guidelines 2/2023 on the technical scope of Art. 5(3) (version 2.0) set out which techniques the authorities consider covered beyond cookies. Open them when a tool claims to avoid the rule by a technical route.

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

"Statistics" means first-party audience measurement only, never advertising.

| Country | Rule | Statistics without consent? | Source |
|---|---|---|---|
| pl | Electronic Communications Law, Art. 399: prior information and consent for storing or reading on the device; and no change to the device's configuration (Art. 399(1)(1) to (3)); exceptions for transmission and for a service the user requested (399(3)). Supervised by the President of UKE, the personal data by the President of UODO | No exemption in the text | [Act, Art. 399](https://api.sejm.gov.pl/eli/acts/DU/2024/1221/text.pdf) |
| de | TDDDG § 25(1) consent after clear information; § 25(2) exceptions only for transmission and for what is strictly necessary for a digital service the user expressly wants | No exemption in the text | [TDDDG § 25](https://www.gesetze-im-internet.de/ttdsg/__25.html) |
| fr | Loi Informatique et Libertés Art. 82; CNIL treats audience measurement as exempt when its conditions are met (next section) | Yes, under conditions; most large tools do not qualify according to CNIL | [CNIL](https://www.cnil.fr/fr/cookies-et-autres-traceurs/regles/cookies-solutions-pour-les-outils-de-mesure-daudience) |
| nl | Telecommunicatiewet Art. 11.7a(3)(b): no consent for information on the quality or effectiveness of a service delivered, if it has no or little effect on the user's privacy. Tracking always needs consent | Yes, for low-impact analytics | [Art. 11.7a](https://wetten.overheid.nl/jci1.3:c:BWBR0009950&artikel=11.7a); [Rijksoverheid](https://www.rijksoverheid.nl/themas/overheid-en-democratie/privacy-en-persoonsgegevens/vraag-en-antwoord/internet-radio-en-telefonie/mag-een-website-ongevraagd-cookies-plaatsen) |
| ee | National law does not restate the consent rule directly; the authority (AKI) enforces consent by relying on the directive | Assume no, mark "assumed" | Cookbook article. Verify at aki.ee and in the [Electronic Communications Act](https://www.riigiteataja.ee/akt/ESS): search for "lõppseade" |
| uk | PECR, Schedule A1 para 5: no consent needed when the sole purpose is statistics about how the service or site is used, in order to improve it, and the conditions in the next section are met | Yes, under conditions | [Schedule A1](https://www.legislation.gov.uk/uksi/2003/2426/schedule/A1) |
| other | Look up the data protection authority's cookie guidance. If none exists, ask for consent | Assume no | |

The Dutch act and the government page state the rule in general terms. The detailed conditions a tool must meet are on the cookie pages of the Dutch data protection authority (autoriteitpersoonsgegevens.nl): open them in a browser before relying on the exemption, or tell the founder to.

## Conditions for the national statistics exemptions

**France (CNIL).** All of the following, as CNIL states them:

- The tracker serves only to measure the audience of the site or app, for the publisher alone. A/B testing is included in CNIL's English sheet.
- It produces anonymous statistical data only.
- No cross-checking with other processing (customer files, statistics from other sites), no passing of non-anonymous data to third parties, no following a person across several sites or apps.
- A provider serving several publishers must collect, process and store each publisher's data separately, with independent trackers.
- Visitors are informed (the privacy policy is given as an example) and can object: the regime moves from opt-in to opt-out.
- CNIL's English sheet also lists truncating the last byte of the IP address.
- CNIL recommends a tracker lifetime of at most 13 months, not extended on new visits, and keeping the collected information for at most 25 months.
- CNIL states that most large audience measurement offers fall outside the exemption whatever their configuration, because the provider reuses data for itself. It publishes a self-assessment tool for providers. Do not tell a founder that a given tool "is on CNIL's list" without opening CNIL's page.

**United Kingdom (PECR Schedule A1, para 5(1)).** All of:

- (a) the person provides an information society service;
- (b) the sole purpose is collecting statistics on how the service or site is used, with a view to improving it;
- (c) the information is not shared with anyone else except to help make those improvements;
- (d) the user gets clear information about the purpose;
- (e) the user has a simple way to object, free of charge, and has not objected.

The regulator (the Information Commission, still called ICO) explains in its guidance on storage and access technologies how it reads these conditions: open it at ico.org.uk before relying on the exception. UK GDPR still applies to the data.

## Google Analytics 4

What Google's own help pages state ([consent mode](https://support.google.com/analytics/answer/9976101?hl=en), [EU data](https://support.google.com/analytics/answer/12017362?hl=en)); read them again before you quote them:

- GA4 reads and writes first-party cookies when `analytics_storage` is granted. With consent mode in its basic form, Google tags stay blocked until consent. In the advanced form, tags load first and, when consent is refused, send "cookieless pings" that Google uses for modelling.
- For devices in the EU, Switzerland and the UK, GA4 does not log or store IP addresses; it derives coarse location and discards the address, and collects through servers in those regions before forwarding for processing. Google signals and granular location and device data can be switched off per region.
- The owner sets how long event and user data is kept. The periods on offer are in the property's settings: read them there.

What follows for a European founder:

- **Consent.** GA4 uses cookies, so it is path B: consent before it runs in pl, de and ee, and in any country without an exemption. Consent mode is a way to pass the visitor's choice to Google. It does not replace the banner. Whether the cookieless pings sent after a refusal in advanced mode are compatible with Art. 5(3) and with GDPR is not settled by Google's pages or by the EDPB's guidelines: mark it unknown, prefer basic mode, and let a lawyer decide if the founder wants advanced mode.
- **France.** CNIL's statement about large offers means a founder should not assume GA4 qualifies for the exemption there.
- **Transfers to the United States.** The Commission's adequacy decision for the EU-US Data Privacy Framework (Implementing Decision (EU) 2023/1795) covers transfers to US companies certified under it. It has been challenged in court (T-553/23, Latombe v Commission; appeal C-703/25 P). Before you state the position, check two things: that the decision is in force (EUR-Lex, and the outcome of the case on curia.europa.eu), and that the company is on the framework's list today. Do not cite older decisions of authorities against Google Analytics as if they judged transfers under this framework.
- **What to tell the founder.** Known: the date you checked the decision and the certification. Unknown: how the framework fares in court. If the founder's customers are public bodies, hospitals or banks, a tool run by an EU company removes the question.

## Session recording and product analytics

- Recording screens stores and reads on the device and captures content. Consent in every country in the table. Mask all inputs and text by default and unmask only what is needed.
- Linking events to a logged-in user (an identifier you can tie to a person) is ordinary personal data processing. It needs a lawful basis, a policy entry and, where it relies on device storage beyond what the login itself needs, consent. Inside an app after login, some storage is strictly necessary for the service (the session), but analytics identifiers are not made necessary by being in the same app.
- PostHog documents a cookieless mode with two settings: one that never stores anything in the browser and counts with a server-side anonymous identifier, and one that stores nothing until the visitor answers the banner. Details in `tools-and-setup.md`.

## What may change

The Commission's "Digital Omnibus" (procedure 2025/0360(COD)) proposes to change the cookie rules, among others. Before you tell a founder anything about further exemptions, open the [procedure file](https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2025/0360(COD)): adopted, published, applicable from when? Unless all three are answered yes for today, the rules above stand. If they are, read the act and use its text in place of the table.

## Lines that are wrong and get repeated

- "No cookies means no GDPR." Layer 2 still applies.
- "Consent mode means no banner." It passes on a choice somebody must first be asked for.
- "The tool is GDPR compliant." Tools are not compliant, uses of them are.
- "Anonymised IP makes GA4 exempt." GA4 still uses cookies, and CNIL says most large offers do not qualify.
- "Legitimate interest covers analytics cookies." Legitimate interest is a GDPR basis (layer 2). Layer 1 asks for consent or one of its two exceptions.
