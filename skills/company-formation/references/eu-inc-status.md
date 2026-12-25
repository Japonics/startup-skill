# EU Inc: where it stands

This is a law in the making. The skill never answers "can I form one" from this file: it opens the procedure page each time and gives the founder the stage and the day it was read. If the page does not open, say so and give the link.

Check here, in this order:

1. European Parliament, Legislative Observatory, procedure 2026/0074(COD): https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2026/0074(COD) . The most reliable source: stage, committee, rapporteur and dated events.
2. European Commission, EU Inc page: https://commission.europa.eu/topics/business-and-industry/company-law-and-corporate-governance/eu-inc-new-harmonised-corporate-legal-regime_en . What the proposal contains.
3. Only if the procedure page shows a final act: the regulation on EUR-Lex. Read its last article for the day it starts to apply. Entry into force and application are usually different days.

## How to read the stage

| The procedure page shows | It means | Answer to the founder |
|---|---|---|
| awaiting committee decision, or a vote in committee | the Parliament has no position yet | cannot be formed; form a national company if you need one |
| Parliament or Council position, negotiations ("trilogue") | the text is still being negotiated | the same; a position of one institution is not law |
| procedure completed, act published in the Official Journal | the law exists | read the application date; until then it cannot be formed |
| applies | national registers must offer it | compare it with the national form in this founder's country, with a lawyer: the first registrations will have rough edges |

Historical status, December 2026, not current: proposal by the Commission in March 2026, COM(2026)0321; Council position in autumn 2026; the Parliament's page showed "awaiting committee decision" at first reading on 2026-12-25. No institution had given a date for the first registrations.

## What the proposal contains

From the Commission's page. The final text can differ, so read this as intent:

- An optional company form next to the national ones, which is why documents call it the "28th regime". An EU regulation, so the same text everywhere.
- Fully online registration within a fixed short time and with a capped fee.
- Simpler procedures across the company's life, digital share transfers and capital operations, fully digital insolvency procedures.
- Company data passed to authorities once, automatically.
- A common, optional employee stock option scheme with harmonised deferred taxation. Who may use it was one of the disputed points.
- Open to any founder, designed with startups in mind.

What it is not: one European tax. It is mainly company law. Corporate tax, VAT, employment law and sector rules stay national, with few exceptions. It is designed for the EU: a founder in the United Kingdom, Switzerland or another non-EU country checks in the final text who may form one.

The main dispute is about workers' rights: how to stop companies choosing a country of registration to avoid them. Some founders, on the other side, think the draft was weakened too far. Both are reported positions, not ours.

## Estimating when

Do not. If the founder insists, list what must still happen according to the procedure page (position of the Parliament, negotiation, approval by both institutions, publication, implementation period) and say that no plan should depend on it.

## What to do meanwhile

Run `python3 scripts/cookbook_tool.py run eu-inc answers=...`. The tree asks whether the founder will sign contracts, take money or hire within a year, whether an investor named a country, and why EU Inc interests them. Its five results map to five answers:

| Situation | Answer |
|---|---|
| Still testing, nothing to sign within a year | no company of any kind is needed yet |
| An investor or accelerator named another country | their terms come first: `us-parent-and-flip.md` |
| Customers in several EU countries | a national company can already sell across the EU; the question is VAT, not company form |
| Wants a simple, cheap start | register a national company now: online formation is already an EU rule (`legal-forms-by-country.md`) |
| Wants options for the team | use the option rules of the home country; check them before fixing the form |

Whatever happens to the draft, these make a later conversion or move cheap:

1. Form a national company when one is needed.
2. Keep a cap table: every change with a date and a document.
3. Collect the rights to code and brand in the company, in writing, from each person.
4. Ask the lawyer for contracts that survive a change of legal form.
5. Check the status once a quarter at the Parliament's page.

## Warnings

- Before the regulation applies, anyone selling "EU Inc registration" is selling something else. Ask which company is formed, under which country's law. A waiting list is not a company.
- "EU passes" headlines: a position of the Council or of a committee is not law.
- Similar names: "EU-INC" is also a founders' campaign. The European Company (SE) is an older form for large businesses and is not this.
- Do not postpone the founders' agreement because of it. Terms on equity and leaving are needed under any legal form.
