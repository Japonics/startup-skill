# What a company of this size really needs

The main job of this skill is to leave things out. A policy nobody follows is worse than none: it proves that the company knew the rule and ignored it. Sort first, write second.

`scripts/obligations.py` applies these rules. It asks you for every figure that can change: read it at the page in the last table and write down page and day.

## Contents

- The rule in five questions
- Table by size
- Table by activity
- Papers not to write
- Thresholds and where they stand in the law
- When to sort again

## The rule in five questions

Ask them for each document somebody proposes, in this order. Stop at the first clear answer.

1. **Does a law demand it from a company like ours?** Name the article and the threshold. No article, no duty.
2. **Does a signed contract demand it?** An investor, a customer, a bank, a grant. Name the clause.
3. **Did the thing it guards against happen, or could one event end the company?** Then a short rule is worth it without a law.
4. **Will somebody use it this month?** If not, write one line in the register saying when to come back.
5. **Can one sentence in the board minutes do the job?** For three people it usually can.

## Table by size

People means everybody who works for pay, counted as the named act counts them.

| Size | Needed | Usually enough | Not yet |
|---|---|---|---|
| Founders only | accounts, annual resolution, beneficial owners, share register, minutes for the few real decisions, record of processing, tax | question about interests at each board meeting, two-person approval in the bank | policies, committees, channels |
| 1 to 9 people | the above, employment papers | a page on who may sign, sanctions check for customers outside the EU | reporting channel, codes of conduct |
| 10 to 49 | the above | signing matrix, yearly declarations of interests for buyers and the board, one page on gifts | internal audit, compliance officer |
| 50 to 249 | internal reporting channel and procedure, NIS2 if in a listed sector, audit limits close or crossed | the above in written form, a person with time for it | a sustainability report |
| 250 and more | outside the scope of this skill: hire or retain a specialist | | |

## Table by activity

Activity beats size. One of these can bring heavy duties to three people.

| Activity | What it brings | Where to go |
|---|---|---|
| finance, payments, crypto, accounting for others, company services | licence, anti-money-laundering duties, reporting channel at any size | `regulated-product-check`, lawyer |
| public electronic communications, trust service, DNS, domain registry | NIS2 at any size | `references/annual-cycle.md`, `incident-and-breach-response` |
| health data or a medical product | impact assessment, contracts, medical device rules | `regulated-product-check`, `data-map-and-vendors` |
| consumers | information duties, withdrawal, complaints, accessibility | `terms-of-service`, `returns-and-refunds`, `accessibility-check` |
| AI in the product | role and risk class | `ai-act-check` |
| software or devices sold as a product | security through the life of the product | `cyber-resilience-act` |
| customers outside the EU, own encryption, surveillance or intrusion tools | sanctions and export control | `references/sanctions-and-export.md` |
| public customers, agents abroad | written rule on bribery and gifts | `assets/integrity-policy.html` |
| investors | duties from the agreement: reports, consents, budget | contract register in `assets/compliance-file.html` |

## Papers not to write

Say no, and say why, when a small company asks for:

- a whistleblowing procedure for eight people "because the template pack has one". The threshold is 50, except under the EU acts on finance, money laundering prevention, transport safety and the environment;
- a code of ethics of fifteen pages. One page with a gift limit and a name works;
- a sustainability report because a large customer sent a questionnaire. Answer what you know, and point to the voluntary standard for smaller companies. Directive 2013/34/EU lets a smaller company refuse a reporting customer data beyond that standard: read Art. 19a and 29a for the size;
- a modern slavery statement, a tax strategy, a supplier code: copied from groups. Check the threshold first;
- a compliance officer. Name a board member instead;
- a business continuity plan of a bank. A page with the second person for each account does it.

The opposite mistake is also common: the company has five policies and no signed resolution approving last year's accounts.

## Thresholds and where they stand in the law

| Duty | Threshold | Source |
|---|---|---|
| Internal reporting channel | 50 workers. No threshold for companies under the EU acts on financial services, money laundering prevention, transport safety and protection of the environment (annex, parts I.B and II) | [Directive (EU) 2019/1937](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32019L1937) Art. 8(3) and (4); Poland: [Whistleblower Act](https://api.sejm.gov.pl/eli/acts/DU/2024/928/text/T/D20240928L.pdf) art. 23(1) and (3); Germany: [HinSchG § 12](https://www.gesetze-im-internet.de/hinschg/__12.html) |
| NIS2 | medium-sized or larger, in a listed sector; some digital services at any size | [Directive (EU) 2022/2555](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32022L2555) Art. 2(1) and (2) |
| what "medium-sized" means there | staff at the figure for small enterprises or above it, or turnover and balance sheet total both above theirs; partner and linked companies are counted. Read the figures in Art. 2(2) | [Recommendation 2003/361/EC](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32003H0361), annex, Art. 2, 3 and 6 |
| CSRD | turnover and staff, both above the figures in the article; far above any startup | [Directive 2013/34/EU](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32013L0034) Art. 19a(1): open the current consolidated version |
| Audit, EU frame | medium and large companies. Small means that two of three limits (staff, turnover, balance sheet total) are not exceeded. States choose the money limits within a range | [Directive 2013/34/EU](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32013L0034) Art. 3(2) and 34 |
| Audit, Poland | two of three reached in the year before; an S.A. always | [Accounting Act](https://api.sejm.gov.pl/eli/acts/DU/1994/591/text/U/D19940591Lj.pdf) art. 64(1)(4) |
| Audit, Germany | not small: two of three exceeded at two year ends in a row | [HGB § 267](https://www.gesetze-im-internet.de/hgb/__267.html) and [§ 316](https://www.gesetze-im-internet.de/hgb/__316.html) |
| Audit, France | two of three crossed; the duty starts with the next year | [Service Public, F31440](https://entreprendre.service-public.gouv.fr/vosdroits/F31440) |
| Audit, Netherlands | not small: two of three crossed on two balance dates in a row, group companies added | [BW 2:396](https://wetten.overheid.nl/jci1.3:c:BWBR0003045&boek=2&artikel=396) and [2:393](https://wetten.overheid.nl/jci1.3:c:BWBR0003045&boek=2&artikel=393) |
| Audit, Estonia | two steps. Audit: two of three exceeded, or one of three at a higher level (§ 91). Review, a smaller check by an auditor: the same test with lower limits (§ 92). Estonian limits are lower than the EU frame, so check early | Auditors Activities Act (audiitortegevuse seadus) on [Riigi Teataja](https://www.riigiteataja.ee/en/) |
| Audit, United Kingdom | exempt when two of three are not exceeded, with exceptions for groups and some activities | [GOV.UK](https://www.gov.uk/audit-exemptions-for-private-limited-companies), Companies Act 2006 s. 477 |
| Record of processing | an exemption for smaller employers with exceptions that catch most software companies, such as regular processing | [GDPR](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679) Art. 30(5): read the headcount and the exceptions in the current consolidated version |

Whatever Art. 30(5) says on the day, keep the list of processing: you need it to answer a customer's questionnaire and a person's request.

## When to sort again

Once a year with the accounts, and on each of these days: the tenth and the fiftieth person, the first employee abroad, the first customer outside the EU, the first public tender, the first consumer, a new AI feature, an investor, a new shareholder, turnover or balance sheet total at half of the lowest audit limit you read.
