# Where to count customers in Europe

Load this in step 2. It lists the official sources for counting businesses and people, what each can and cannot tell you, and how to read a figure. It gives no counts: statistics are revised and republished, so every figure in a founder's document is read at the source, with its reference year and the day.

## Start with the unit

| The customer is | Count it in | Unit to expect |
|---|---|---|
| A business of a certain kind | structural business statistics by activity code | enterprise |
| A business of a certain size | the same, by size band | enterprise by persons employed |
| A profession (dentists, notaries, tax advisers) | the professional chamber's public register, cross-checked with statistics | person or practice |
| A household or a person | population and household statistics | person, household |
| A location (shops, clinics, branches) | national business registers that record establishments | establishment |
| A public body (schools, municipalities) | the ministry's or the statistical office's lists | institution |

An enterprise in the statistics is a statistical unit. It is not the same as a legal entity, a location or a brand. A chain with forty branches may be one enterprise. A doctor with a one-person practice is one too. Say which unit a figure counts.

## Activity codes

European statistics classify businesses by NACE, the EU's classification of economic activities. Codes have a letter for the section and up to four digits: `Q` human health, `Q86` health activities, `Q862` medical and dental practice, `Q8623` dental practice. National classifications (PKD in Poland, WZ in Germany, NAF in France, SBI in the Netherlands, EMTAK in Estonia) follow NACE to four digits and add their own detail below.

Things to know:

- A company is counted under its main activity only. A hotel with a restaurant is a hotel.
- The code is self-declared at registration in many countries and often out of date.
- New kinds of business have no code of their own. They sit in "other" classes.
- **Two versions exist side by side.** The classification is revised from time to time: NACE Rev. 2.1 ([Delegated Regulation (EU) 2023/137](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023R0137)) amends NACE Rev. 2, and national lists follow (in Poland PKD 2025 after PKD 2007). A statistical table and a company register can use different versions on the same day. Read the version in the title or notes of the table, and in the register extract. The same number can mean another activity in the other version: match by description, with the correspondence table on [Eurostat's NACE page](https://ec.europa.eu/eurostat/web/nace). Counts are not comparable across a change of version.

Find a code with `python3 scripts/eurostat_enterprises.py --search TEXT`, which searches the English labels of the classes Eurostat publishes.

## Eurostat

The statistical office of the EU. Its structural business statistics describe the business economy by activity and size, collected from the national offices under common rules.

| Dataset | Gives | Detail |
|---|---|---|
| `sbs_sc_ovw` | enterprises, persons employed, net turnover and more, by size band | activity to three digits. Size bands by persons employed: 0 to 9, 10 to 19, 20 to 49, 50 to 249, 250 or more |
| `sbs_ovw_act` | enterprises and more by detailed activity | four digits, no size bands |
| `demo_pjan` | population on 1 January by age and sex | countries. Regional tables exist separately |

Access is free, with no account, through the data browser and a public API. The script calls the API at `ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/<dataset>`.

Limits:

- **Coverage.** The business-economy total covers NACE sections B to S excluding public administration (O) and membership organisations (S94). Agriculture is outside.
- **Delay.** The latest reference year is usually about two years back. Write the reference year next to the figure, not only the day you read it.
- **Gaps.** A cell may be unpublished for confidentiality or quality reasons. Unpublished is not zero. A detailed activity can be present for one country and missing for its neighbour: then use the national office or the profession's register.
- **No United Kingdom.** Use the Office for National Statistics.
- **Sole traders.** Whether very small units and the self-employed are fully covered depends on national practice. If the customer is a one-person business, cross-check with the national office.

### Two reads to make first

```bash
python3 scripts/eurostat_enterprises.py --nace B-S_X_O_S94 --geo EU DE PL
python3 scripts/eurostat_enterprises.py --population --geo EU DE PL
```

The first gives all enterprises of the business economy by size band, the second population. Use them for scale, then go to the activity code of the actual customer.

What the size split usually shows: the great majority of enterprises have fewer than ten people. A product that needs a customer with a department and a budget is selling to the small remainder. Always run the size split before quoting a headline count, and state which band the product is for.

### The EU definition of small and medium-sized enterprises

Used in grant rules and often in sales segmentation ([Commission Recommendation 2003/361/EC](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32003H0361), Annex, Art. 2):

| Category | Staff | and one of two money limits |
|---|---|---|
| Micro | under 10 | turnover, or balance sheet total: read both amounts in Art. 2(3) |
| Small | under 50 | Art. 2(2) |
| Medium | under 250 | Art. 2(1) |

Headcount is the main test, and a firm that belongs to a group may have to count the group (Art. 3 and 6). Some schemes add a category above "medium" (small mid-caps): read the scheme's own definition. Statistical size bands use persons employed only, so "micro" in a table and "micro" in a grant rule are close and not identical.

## National statistical offices

Go here for regions, legal forms, finer activity detail, establishments and anything Eurostat leaves blank.

| Code | Office | Where the data is | Notes read on the page |
|---|---|---|---|
| pl | Statistics Poland (GUS) | Local Data Bank (BDL), `bdl.stat.gov.pl`, with an API at `api.stat.gov.pl` | data down to municipality level. Published under CC BY 4.0. Entities in the REGON register by PKD activity are the usual table for counting businesses: confirm the table name on the site |
| de | Federal Statistical Office (Destatis) | the statistical business register, in the GENESIS database under code 52111 | enterprises and local units by activity, size and federal state |
| fr | INSEE | the Sirene register of enterprises and establishments | identity data for enterprises and establishments, free through the Annuaire des Entreprises, the Sirene API and files on data.gouv.fr. Lists can be built by activity, location and staff band. The register includes units that have ceased: filter for active ones |
| nl | Statistics Netherlands (CBS) | StatLine, also as open data | tables on businesses by activity (SBI) and size. Free, with an open-data interface |
| ee | Statistics Estonia | the statistical database at `andmed.stat.ee` | economic units by activity, size, legal form and county. |
| uk | Office for National Statistics | "UK business: activity, size and location" | a yearly release. The count is built on VAT and PAYE registration, so a business with neither is outside it. Activity codes are UK SIC: check how they map to NACE before comparing with EU tables |
| other | the national statistical office | its business-register or structural business tables | start from Eurostat, then look for the national table by the national name of the activity classification |

Different sources give different totals for the same country because they count different things: reference year, coverage of the smallest units and the definition of an enterprise. State which one a figure comes from and do not mix them in one funnel.

## Other sources that count

- **Professional chambers and regulators.** Dentists, doctors, lawyers, notaries, tax advisers, architects, pharmacies, banks, insurers and many trades have public registers. They count licence holders, which is often the unit a founder wants.
- **Trade associations.** Member counts and annual reports. Membership is voluntary in many, so treat as a lower bound.
- **Company registers.** For counting companies of a legal form, or listing them by name. See `company-registers.md`.
- **Public procurement.** The EU's Tenders Electronic Daily and national portals show what public bodies buy and from whom. Useful when the customer is a public body.
- **Analyst reports and press articles.** Use as a cross-check on the order of magnitude. Method and unit are rarely stated. Never the base of a count.

These are places to look. What each publishes, and how it counts, has to be read on its own site.

## Recording a figure

Each count in `market-size.md` carries:

```text
Figure:            (number)
What it counts:    (unit, activity code, size band, country)
Source:            (office, table code, link)
Reference year:    (year the data describes)
Opened:            (date)
Status:            known
Caveat:            (coverage, unpublished cells, classification)
```

If the figure was typed in by hand from a browser table, say so. If it could not be found, write "unknown: not published at this level" and name the next source to try. Do not fill the gap with a ratio borrowed from another country without marking it assumed.
