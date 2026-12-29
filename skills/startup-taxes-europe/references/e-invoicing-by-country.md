# E-invoicing by country

What each country's system is, whom it reaches, and where its timetable is written. Timetables of this kind get moved, so there are no start dates here: open the page in the last column and the article named in the row, and only then put a date on the founder's sheet, with the page and the day. The accountant confirms what applies to this company before it changes how it issues invoices.

## What an e-invoice is

A structured data file that software can read and book without a person retyping it, in a format set by law or by a standard. A PDF sent by email is not one. Some countries route e-invoices through a state platform (Poland), some through approved private platforms (France), some let the parties choose the channel (Germany).

Two duties arrive separately in several countries: being able to **receive** e-invoices, and having to **issue** them. Receiving usually comes first and reaches the smallest companies too.

## The EU frame

The VAT in the Digital Age package ([Directive (EU) 2025/516](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32025L0516), Regulation (EU) 2025/517, Implementing Regulation (EU) 2025/518) works in stages:

1. Member States may make domestic e-invoicing mandatory without asking for a derogation, under certain conditions.
2. Digital reporting based on e-invoices for supplies between businesses in different EU countries.
3. National real-time reporting systems aligned with the EU model.

So a company selling to businesses in other EU countries has to plan for structured invoices for those sales whatever its national timeline says. The start of each stage is in the directive's articles on transposition and application, and on the Commission's page [VAT in the Digital Age](https://taxation-customs.ec.europa.eu/taxation/vat/vat-digital-age-vida_en).

## Countries

| | Receive | Issue | Outside the duty | Read the timetable at |
|---|---|---|---|---|
| pl | through KSeF, the state system | through KSeF for invoices to businesses, VAT-exempt sellers included ([ustawa o VAT](https://api.sejm.gov.pl/eli/acts/DU/2004/535/text/U/D20040535Lj.pdf), art. 106ga) | invoices to private people (voluntary); sellers without a seat or fixed establishment in Poland; sales reported under non-Union OSS and import OSS; sales under the cross-border small-business exemption. A relief for sellers with small monthly totals: art. 145m, see the note | [KSeF, legal basis and key dates](https://ksef.podatki.gov.pl/informacje-ogolne-ksef-20/podstawy-prawne-oraz-kluczowe-terminy/) and [scope of the duty](https://ksef.podatki.gov.pl/informacje-ogolne-ksef-20/zakres-obowiazkowego-ksef/) |
| de | every business, *Kleinunternehmer* included. An email inbox is enough | domestic sales between businesses (§ 14 UStG). The transition runs in steps by the seller's turnover in the previous year ([§ 27(38) UStG](https://www.gesetze-im-internet.de/ustg_1980/__27.html)) | *Kleinunternehmer* (§ 34a UStDV), small-amount invoices (§ 33 UStDV), certain exempt supplies | [Finance Ministry, FAQ on the e-invoice](https://www.bundesfinanzministerium.de/Content/DE/FAQ/e-rechnung.html) |
| fr | every business, through a state-approved platform it has chosen | by size of company, the largest first. New mandatory invoice mentions and reporting of transaction data follow the same calendar | some overseas territories | [Entreprendre, Service Public](https://entreprendre.service-public.gouv.fr/actualites/A15683) and impots.gouv.fr |
| nl | look up | invoices to government bodies are electronic. For sales between businesses look for an act: if there is none, the parties agree | | [Business.gov.nl, e-invoicing](https://business.gov.nl/regulations/e-invoicing-government-organisations/) and belastingdienst.nl |
| ee | the buyer decides: a company listed in the commercial register as an e-invoice recipient is entitled to receive one | on such a buyer's request | other buyers can receive an ordinary invoice | [e-Business Register](https://ariregister.rik.ee/eng), emta.ee |
| uk | look up | HMRC's roadmap describes VAT invoices between UK VAT-registered businesses sent over a Peppol-based network. Read there whether the duty has started and for whom | per the roadmap: consumers, unregistered businesses, cross-border transactions | [HMRC, Roadmap for e-invoicing implementation](https://www.gov.uk/government/publications/e-invoicing-implementation-roadmap/roadmap-for-e-invoicing-implementation) |
| other | look up | look up | | the tax authority's website; search for "e-invoicing" and "mandatory" with the country name, and read only the authority's own page |

For the sheet, turn the row into three answers with the day you read them: must this company receive today; must it issue today; if not, from which date, under which condition.

Notes:

- **Poland, access.** The first step is who authenticates for the company, and with what (trusted profile, qualified signature or qualified seal). A company without a qualified seal files form ZAW-FA to name the person who manages its permissions. Give the accountant and whoever issues invoices their own permissions. KSeF has official offline modes and rules for a breakdown: read "Tryby szczególne wystawiania faktur" before you need them.
- **Poland, the small-seller relief.** Open art. 145m and read three things: the period it covers, the monthly limit, and what counts towards it. The limit is measured on sales **with VAT** documented by invoices issued outside KSeF in the month, and the right ends with the invoice that passes it. If today is outside the period, every business invoice goes through KSeF.
- **Poland, penalties.** They are in art. 106ni. The duty to issue and the penalty can start on different days: look at the final provisions of the act that added the article and at later amendments. A postponed penalty is not a postponed duty.
- **Germany.** "Every business must be able to receive" includes landlords and other exempt businesses. Ask the invoicing tool whether its output meets the European standard EN 16931.
- **France.** Choose the platform before the date that applies, not on it. The tax administration publishes the list of approved platforms.

## Readiness in four steps

1. **Check receiving.** Is the company obliged to accept an e-invoice? Where does one arrive, and who sees it?
2. **Choose software.** Ask the vendor in writing: which national format and network do you support today, and from which version?
3. **Give access.** The accountant and whoever issues invoices each get their own account. Shared logins make it impossible to say later who sent what.
4. **Issue one real invoice.** Send it to a friendly customer and confirm that it arrived and could be booked. Do this weeks before the date, not on it.

## Traps

- **"We are too small."** For issuing in Poland and for receiving in Germany and France, size does not exempt for good.
- **A date from an article.** Postponements leave old dates all over the web. Only the authority's page or the act counts.
- **A foreign invoicing tool.** A tool built for another market may not connect to the national platform.
- **One person holds the credentials.** If they are ill at month end, no invoice goes out.
- **Offline days.** State platforms have maintenance windows. Ask the accountant what the fallback procedure is and keep it written down.
