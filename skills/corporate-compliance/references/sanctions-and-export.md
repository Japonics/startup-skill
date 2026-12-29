# Sanctions and export control for a software company

Sanctions change several times a year. Open the current consolidated version of the regulation, and the acts published after it, before you answer a real case, and note the day.

## Why three people should care

Sanctions apply to everyone, with no size threshold. States must treat intentional breaches as crimes and hold companies liable ([Directive (EU) 2024/1226](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024L1226) Art. 3 and 6). For a company with customers only in the EU the check takes minutes. For a product with open sign-up it is a design question.

## The check in four steps

1. **Who.** Full name, register number, country, owners. Look at who owns more than half and who controls.
2. **Lists.** The EU consolidated list and the national list if there is one (Poland has one). Record the date and the result. The lists of the United States and the United Kingdom matter if you have a person, a bank or a customer there.
3. **Country and sector.** For Russia: [Regulation (EU) No 833/2014](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32014R0833). The latest amendment can be days old: look at "Amended by" on EUR-Lex.
   - Art. 5n bans, for the Russian government and companies established in Russia, among others IT consultancy, artificial intelligence services, high-performance computing and managed security services, and the supply of listed software for enterprise management and industrial design.
   - Art. 12 bans taking part in circumvention, for example through a reseller.
   - Art. 12g asks exporters of certain listed goods to put a ban on re-export to Russia into the contract.
   - Exceptions and licences exist. A lawyer reads them, not the founder.
   - Belarus, Iran, North Korea, Syria and others have their own regulations.
4. **Write it down.** `assets/sanctions-check.html`, one page for each new company outside the EU.

**Open sign-up.** Block countries where you may not sell, by billing address and not only by IP address. Forbid use there in the terms. Screen paying companies at the first invoice. Decide who looks at a hit and stop the service until then. Do not promise "full compliance" in the terms.

## Export control: is software a dual-use item?

[Regulation (EU) 2021/821](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32021R0821). Items in Annex I need a licence for export out of the EU (Art. 3). Sending software electronically, or making it available to someone outside the EU, is export (Art. 2). Inside the EU transfers are free except for the few most sensitive items.

| Product | Usual result | What to do |
|---|---|---|
| business software with standard encryption to protect data, sold to anyone | normally outside, through the cryptography note and other notes to category 5 part 2 | write two sentences on why, with the note used |
| own cryptographic product, protocol or library sold as security | may be listed | classification by a lawyer or the authority before the first export |
| interception, intrusion, monitoring of people | may be listed; also Art. 5 for cyber-surveillance used in repression | stop, ask first |
| drones, sensors, high-end computing, quantum, advanced chips | often listed | classification by an engineer with a lawyer |
| anything, when you know or are told that it is meant for weapons, or for the military of a country under an arms embargo | licence needed even if not listed (Art. 4) | stop, ask first |

The cryptography note asks for several things together: generally available through ordinary sales, encryption the user cannot easily change, installation without much help. A product made for one customer may fail it. Published open source and basic research have their own notes: have them checked.

Keep export records at least five years from the end of the year of the export (Art. 27(3)). The authority differs by country, in Germany BAFA, in Poland the ministry responsible for the economy: confirm the name and the procedure on its page.

## What this skill does not do

It does not clear a customer. It prepares the page on which a person decides. A hit, a link to Russia or Belarus, or an unusual product goes to a lawyer before anything is signed or switched on.
