# E-invoicing by country

What each country requires and where its timetable is. These timetables have been moved more than once (Poland postponed its start by over a year), so this file gives the order of the stages and the law behind them, and the workflow opens the official page before any date goes on the founder's sheet. Mechanisms checked on 2026-12-25. The accountant confirms what applies to this company before it changes how it issues invoices.

## What an e-invoice is

A structured data file that software can read and book without a person retyping it, in a format set by law or by a standard. A PDF sent by email is not one. Some countries route e-invoices through a state platform (Poland), some through approved private platforms (France), some let the parties choose the channel (Germany), some plan a common network with certified access points (United Kingdom).

Two duties arrive separately in several countries: being able to **receive** e-invoices, and having to **issue** them. Receiving usually comes first and applies to the smallest companies too.

## The EU frame

The VAT in the Digital Age package (Directive (EU) 2025/516, Regulation (EU) 2025/517, Implementing Regulation (EU) 2025/518) is in force and applies in stages:

1. Member States may make domestic e-invoicing mandatory without asking for a derogation, under certain conditions.
2. Digital reporting based on e-invoices for supplies between businesses in different EU countries.
3. National real-time reporting systems aligned with the EU model.

So a company selling to businesses in other EU countries will issue structured invoices for those sales whatever its national timeline says. Dates of each stage: the Commission's page "VAT in the Digital Age (ViDA)" and the consolidated VAT Directive on EUR-Lex.

## Countries

| | Receive | Issue | Outside the duty | Timetable at |
|---|---|---|---|---|
| pl | through KSeF, the state system: already compulsory | through KSeF for invoices to businesses, brought in from the largest sellers down to the smallest, VAT-exempt sellers included. The last relief is for sellers with small monthly invoice totals, and it is temporary (ustawa o VAT, art. 145m) | invoices to private people (voluntary); sellers without a seat or fixed establishment in Poland; sales reported under non-Union OSS and import OSS; sales under the cross-border small-business exemption | ksef.podatki.gov.pl, "Podstawy prawne oraz kluczowe terminy" and "Zakres obowiązkowego KSeF" |
| de | every business, *Kleinunternehmer* included: already compulsory. An email inbox is enough | domestic sales between businesses. The transition runs in steps by the seller's turnover in the previous year (§ 27(38) UStG) | *Kleinunternehmer* (§ 34a UStDV), small-amount invoices (§ 33 UStDV), certain exempt supplies | bundesfinanzministerium.de, FAQ "E-Rechnung"; gesetze-im-internet.de/ustg_1980/__27.html |
| fr | every business, through a state-approved platform it has chosen: already compulsory | large and mid-sized companies first, then small, medium and micro businesses. New mandatory invoice mentions and reporting of transaction data follow the same calendar | some overseas territories | entreprendre.service-public.gouv.fr/actualites/A15683 and impots.gouv.fr |
| nl | suppliers to government already use it; between businesses it is voluntary until the law changes | a duty has been announced, not enacted, when we checked | | business.gov.nl and belastingdienst.nl |
| ee | the buyer decides: a company listed in the commercial register as an e-invoice recipient is entitled to receive one | on such a buyer's request | other buyers can receive an ordinary invoice | e-Business Register, emta.ee |
| uk | announced, not yet applicable when we checked: VAT-registered businesses will have to receive | and issue VAT invoices to other UK VAT-registered businesses as e-invoices over a Peppol-based network | consumers, unregistered businesses, cross-border transactions | HMRC "Roadmap for e-invoicing implementation" on gov.uk |
| other | look up | look up | | the tax authority's website; search for "e-invoicing" and "mandatory" with the country name, and read only the authority's own page |

For the sheet, turn the row into three answers with the day you read them: must this company receive today; must it issue today; if not, from which date, under which condition.

Notes:

- **Poland.** The first step is access: who authenticates for the company, and with what (trusted profile, qualified signature or qualified seal). A company without a qualified seal files form ZAW-FA to name the person who manages its permissions. Give the accountant and whoever issues invoices their own permissions. KSeF has official offline modes and rules for a breakdown: read "Tryby szczególne wystawiania faktur" before you need them. Penalties and related duties, such as quoting the KSeF number in payments, may start later than the duty itself. A postponed penalty is not a postponed duty.
- **Germany.** "Every business must be able to receive" includes landlords and other exempt businesses. Ask the invoicing tool whether its output meets the European standard EN 16931.
- **France.** Choose the platform before the date that applies, not on it. The tax administration publishes the list of approved platforms.

## Readiness in four steps

1. **Check receiving.** Is the company already obliged to accept an e-invoice? Where does one arrive, and who sees it?
2. **Choose software.** Ask the vendor in writing: which national format and network do you support today, and from which version?
3. **Give access.** The accountant and whoever issues invoices each get their own account. Shared logins make it impossible to say later who sent what.
4. **Issue one real invoice.** Send it to a friendly customer and confirm that it arrived and could be booked. Do this weeks before the date, not on it.

## Traps

- **"We are too small."** For issuing in Poland and for receiving in Germany and France, size does not exempt for good.
- **A date from an article.** Postponements leave old dates all over the web. Only the authority's page or the act counts.
- **A foreign invoicing tool.** A tool built for another market may not connect to the national platform.
- **One person holds the credentials.** If they are ill at month end, no invoice goes out.
- **Offline days.** State platforms have maintenance windows. Ask the accountant what the fallback procedure is and keep it written down.
