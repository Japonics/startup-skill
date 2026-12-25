# Country notes for choosing an idea

Load this when the candidates are in different countries, or when the founder asks how large the home market is. It says which first numbers to read and what to check per country. For a proper market size, use `market-and-competitors`.

## Why the country goes into the problem sentence

The same problem is handled through different laws, national systems, languages and buying habits in each state. "Accountants lose an evening a month chasing invoices" is one idea in Poland and another in Germany, because the invoicing rules, the software in use and the professional bodies differ. Name the country in every candidate, and ask early what a second country would require.

## First numbers

Two numbers tell whether a home market can carry the idea: people, and enterprises by size. Read them on the day; we give none, because they are revised every year.

| What | Where | Watch for |
|---|---|---|
| Population | Eurostat table `demo_pjan`, https://ec.europa.eu/eurostat/databrowser/view/demo_pjan/default/table | the reference year |
| Enterprises, in total and with 0 to 9 people | Eurostat table `sbs_sc_ovw`, https://ec.europa.eu/eurostat/databrowser/view/sbs_sc_ovw/default/table | farming and the public sector are outside; one-person businesses count; countries register the smallest businesses differently, so compare size bands within a country, not totals between countries |
| United Kingdom | Office for National Statistics, "UK business: activity, size and location" | counts only businesses registered for VAT or payroll, so it cannot be set beside the Eurostat figures |

What to do with them:

- In every EU country most enterprises have fewer than ten people. An idea "for small companies" has many possible buyers who each have little money and no time. Narrow it.
- A founder in Estonia has a home market a small fraction the size of Poland's. The idea has to cross a border early, or the price per customer has to be high. Do the division with today's figures.
- A founder in Germany or France has a home market large enough for many ideas in one language. The second country then arrives late and is harder: decide early whether the idea needs it.

## What to check per country

| Code | Check before choosing | Where |
|---|---|---|
| pl | Whether the problem is tied to a national system or duty (tax, invoicing, health fund, court registers). Whether the buyers are sole traders, who behave like consumers, or companies | the ministry or agency that runs the system, the national statistical office (GUS) for counts |
| de | Whether the field is regulated by profession or by federal state (there are sixteen), and whether buyers expect product, contracts and support in German | the federal ministry or chamber for the profession, Destatis for counts |
| fr | Whether public bodies or regulated professions are the buyers, and which national schemes or portals the product must work with | the regulator or professional order, INSEE for counts |
| nl | Which products the buyers already use for this task, and whether an English-language product and contract are accepted in that segment or Dutch is expected | the sector association, CBS for counts |
| ee | Whether the home market is large enough even at full adoption. Plan the second country from the start | Statistics Estonia for counts |
| uk | Everything separately: the UK is outside the EU, with its own law, regulators and currency. An idea based on an EU regulation may have no UK equivalent, or a different one | the UK regulator for the field, the Office for National Statistics for counts |
| other | The same four questions: which law creates or shapes the problem, which national system the product must connect to, which language the buyers work in, how many buyers exist | the national statistical office, the sector regulator, the chamber of commerce |

The entries above are prompts for what to look up, not findings about any industry. Mark the answers known, assumed or unknown like everything else.

## Counting buyers quickly

For a first count of businesses of one kind in one country, `market-and-competitors` ships a script that reads Eurostat by activity code. If that skill is installed, from its folder:

```bash
python3 scripts/eurostat_enterprises.py --search dental
python3 scripts/eurostat_enterprises.py --nace Q862 --geo PL DE FR NL EE
```

At idea stage a rough count is enough: is this hundreds, thousands or hundreds of thousands of possible buyers? The answer feeds the "size" line of the four-part score.

## Ideas that depend on one country's rule

An idea built on a national duty, such as a mandatory invoicing system or a reporting form, has a clear buyer and a clear date, and stops at the border. That can be a good company. Write in the brief that the market is one country by design, and check with `what-if-it-works.md` whether that market is "enough".
