# The rule country by country

Checked on 24 December 2026, the Polish and Dutch provisions read again on 25 December 2026. Not yet reviewed by a lawyer. The EU text is the same everywhere; what differs is the national provision, who enforces it, and whether simple statistics are let off. Confirm each row at the linked authority before you rely on it, and tell the founder you did.

## Contents

1. Summary table
2. Poland
3. Germany
4. France
5. The Netherlands
6. Estonia
7. United Kingdom
8. Any other country
9. Serving several countries
10. The Digital Omnibus: a proposal, not law

## 1. Summary table

| Code | National provision | Statistics without consent? | Authority for the device rule | Points that differ |
|---|---|---|---|---|
| pl | Electronic Communications Law (Prawo komunikacji elektronicznej, Dz.U. 2024 poz. 1221), Art. 399 | No | Lawyer to confirm the split between UKE (electronic communications) and UODO (personal data) | Consent may be given through settings (Art. 399(2)), to the data protection standard (Art. 400) |
| de | TDDDG § 25 | No. § 25(2) has two exemptions only and neither mentions statistics | Data protection authority of the federal state where the company sits | Warning letters from competitors and associations are a practical risk |
| fr | Loi Informatique et Libertés, Art. 82 | Yes, under CNIL's conditions | CNIL | CNIL publishes detailed recommendations and enforces them |
| nl | Telecommunicatiewet, Art. 11.7a | Yes, for information on the quality or effectiveness of the service, with little or no effect on privacy | Autoriteit Persoonsgegevens (AP) checks banners; ACM also publishes on cookies | Cookie walls do not give valid consent |
| ee | No express national provision; the regulator AKI applies the EU principle | Assume no | Andmekaitse Inspektsioon (AKI) | Position rests on regulator practice: confirm before relying on it |
| uk | PECR regulation 6 and Schedule A1 | Yes, under Schedule A1 paragraph 5 | Information Commissioner's Office (ICO) | Outside the EU: its own exceptions since the 2025 Act |
| other | Search the authority's site | Assume no unless you find a clear rule | See section 8 | Design for the strictest market |

## 2. Poland (pl)

- **Provision.** Art. 399 of the Electronic Communications Law requires prior information and consent for storing information on, or reading it from, an end user's device, except what is necessary for transmission or for a service the user requested. Read in Dz.U. 2024 poz. 1221. Art. 399(2) lets a user consent through the settings of the browser or the service. Do not read that as "browser defaults are consent": Art. 400 applies the data protection standard for consent. Lawyer to confirm.
- **Statistics.** No separate exception. Treat visitor statistics as needing consent.
- **Email.** A separate consent (Art. 398): `consent-and-forms`.
- **Check.** The split of enforcement between the President of UKE and the President of UODO, and any UODO guidance on banners published after this date.

## 3. Germany (de)

- **Provision.** § 25 TDDDG (Telekommunikation-Digitale-Dienste-Datenschutz-Gesetz). § 25(1): storing information on the end user's device, or accessing information stored there, needs consent based on clear and full information, and information and consent follow the GDPR. § 25(2): no consent where the sole purpose is transmitting a message over a public network, or where it is strictly necessary so that the provider of a digital service can provide a service the user expressly asked for.
- **Statistics.** Not mentioned. No exemption.
- **Authority.** Usually the data protection authority of the federal state where the company is based.
- **Practice.** German courts and authorities read "strictly necessary" narrowly. Tools that claim to need no consent because they set no cookie should be checked against the IP address passage in `what-counts-and-what-is-exempt.md`, section 3, with a German lawyer.
- **Email.** A separate consent (UWG § 7): `consent-and-forms`.

## 4. France (fr)

- **Provision.** Art. 82 of the Loi Informatique et Libertés, applied through CNIL's guidelines and recommendation.
- **Statistics: the exemption and its conditions** (CNIL, "Solutions pour les outils de mesure d'audience", opened 24 December 2026). All of these must hold:
  - the trackers are strictly limited to measuring the audience of the site or app, for the publisher's own account only;
  - they produce anonymous statistical data only;
  - the data is not combined with other processing and no non-anonymous data goes to third parties;
  - there is no following of a person across different sites or apps, which rules out one identifier shared by several sites.
- **CNIL recommendations on top** (not strict conditions): tell users, for example in the privacy policy; limit the tracker's life to a period that allows comparison over time, with 13 months given as an example, not extended on each visit; keep the collected data 25 months at most; review these periods regularly.
- **Which tools.** CNIL runs a self-assessment for providers. A provider that passes may say its tool "can be implemented without requiring user consent if properly configured" and must hand over documentation. It may not say "certified" or "validated by the CNIL". The self-assessment does not bind CNIL, and both the publisher and the provider can be held liable. The publisher is responsible for the choice and the configuration.
- **Other exempt cases CNIL names** (FAQ, opened 24 December 2026): trackers that only secure the site or the login; cashback tracking after a Conseil d'État decision of 8 April 2022. Not exempt: affiliate billing, email retargeting.
- **Refusing.** CNIL recommends a "refuse all" button on the first screen, at the same level and in the same form as "accept all", and does not accept refusal offered only on a second screen. Continuing to browse counts as refusal.
- **How long to keep the choice.** No fixed legal period. CNIL calls about 6 months good practice for both consent and refusal, and says not to re-ask on every page.
- **Cookie walls.** Not banned outright. CNIL assesses case by case and looks hard at whether a real alternative exists.

## 5. The Netherlands (nl)

- **Provision.** Art. 11.7a Telecommunicatiewet. Paragraph 3 exempts transmission, what is strictly necessary for a service the user asked for, and, if it has no or little effect on the user's privacy, obtaining information about the quality or effectiveness of a service delivered. Paragraph 4 presumes that combining data on the use of several services to treat people differently is processing of personal data.
- **Statistics.** The government's guidance for businesses (Ondernemersplein, opened 24 December 2026): functional cookies need no consent; analytical cookies need none when they have little effect on visitors' privacy; cookies that collect privacy-sensitive information, such as tracking cookies, always need consent. Even without consent the site must say that it places cookies.
- **What to tell people when asking.** Which information is collected, why, how long it is kept, which companies receive it and how to withdraw.
- **Cookie walls.** A wall that blocks access or normal use after refusal does not give valid consent. Pre-ticked boxes and "by continuing you agree" are invalid too.
- **Authority.** The AP checks banners. Its own cookie pages refused automated reading on the day of checking, so open them by hand: autoriteitpersoonsgegevens.nl, theme "cookies".
- **Check.** What "little effect on privacy" requires of a specific tool. Analytics that pass data to an advertising company do not fit.

## 6. Estonia (ee)

- **Provision.** The cookbook article reports that the cookie rule was never written expressly into Estonian law, and that the regulator AKI applies the EU principle and orders companies to collect consent. We did not open a primary Estonian source for this while writing.
- **Statistics.** Assume consent is needed.
- **Check.** AKI's current guidance at aki.ee, and whether the Electronic Communications Act has been amended. Mark the Estonian position "assumed" in the result.

## 7. United Kingdom (uk)

The UK is outside the EU. PECR regulation 6 sets the rule; Schedule A1 (legislation.gov.uk, opened 24 December 2026) lists when it does not apply. "Website" in the Schedule includes mobile apps.

| Schedule A1 | Exception | Conditions |
|---|---|---|
| para 2 | Consent | Clear and full information about the purpose, and consent. Needed only at first use for the same purpose |
| para 3 | Transmission | Sole purpose is carrying the communication |
| para 4 | Strictly necessary for a requested service | Examples in the text: protecting information, security of the device, preventing or detecting fraud or technical faults, authenticating the user, remembering selections or information entered |
| para 5 | Statistics | Sole purpose is statistics on how the service or site is used, in order to improve it; not shared except to help make those improvements; clear information given; a simple, free way to object, and the user has not objected |
| para 6 | Appearance and functionality | Sole purpose is adapting or improving how the site looks or works for the user; clear information; a simple, free way to object |
| para 7 | Emergency assistance | Locating a user who has asked for emergency help |

- **Reading it right.** Paragraphs 5 and 6 are not a free pass. Each needs clear information and a working opt-out, and "sole purpose" excludes any tool that also feeds advertising. Advertising still needs consent.
- **Guidance.** The ICO published final guidance on storage and access technologies dated 29 April 2026. Its site refused automated reading on the day of checking: read it at ico.org.uk before relying on paragraph 5 or 6.
- **Email.** A separate rule (PECR regulation 22): `consent-and-forms`.

## 8. Any other country (other)

1. Find the data protection authority through the European Data Protection Board's list of members. In some countries a telecoms regulator enforces the cookie rule instead: check both.
2. Search its site for "cookies", "analytics cookies" and "audience measurement" in the local language.
3. Look for three things: a statistics exemption and its conditions; a position on a reject button on the first layer; a position on cookie walls.
4. If there is no clear exemption, treat statistics as needing consent.
5. Norway, Iceland and Liechtenstein apply the ePrivacy rule through the EEA. Switzerland has its own law: ask locally.

## 9. Serving several countries

The device rule is enforced country by country, with no lead authority (EDPB Cookie Banner Taskforce report, paragraph 4). So:

- List the countries the site targets: language versions, currencies, delivery, ads bought there.
- Take the strictest position on each point across those countries. In practice: no statistics exemption, reject on the first layer, no wall.
- A site that serves only France, the Netherlands or the UK may use the national exemption for statistics, with its conditions documented.
- Geo-specific behaviour (banner in Germany, none in the UK) is possible but adds a way to get it wrong. Recommend it only when the founder has someone to maintain it.

## 10. The Digital Omnibus: a proposal, not law

- The European Commission has proposed a "Digital Omnibus" (COM(2025) 837) that, among other things, would move the cookie rule into the GDPR. When this file was checked it was a proposal: we found no adopted act.
- Before you say anything about it, open the procedure on EUR-Lex and check three things: adopted or not, published or not, and the date from which each part applies.
- Until a text is adopted and applies, the rules above stand. Do not design a banner around a draft, and do not tell a founder that banners are "about to go away".
