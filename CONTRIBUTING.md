# Contributing

Thank you for helping founders get better answers. Read [docs/AUTHORING.md](docs/AUTHORING.md) first: it is the contract every skill keeps.

## What helps most

1. **A fact that changed.** A law that came into force, a programme that closed or works differently, an official page that moved. Amounts, rates and deadlines do not belong here: see "Figures that change" in docs/AUTHORING.md. Open an issue or a pull request with the official page and the date you opened it. Blog posts and search results are not sources.
2. **A country.** The skills cover Poland, Germany, France, the Netherlands, Estonia and the United Kingdom in detail. To add one, add its section wherever a reference has a country table, with primary sources for every claim.
3. **A failing case.** A request where a skill gave a wrong, vague or flattering answer. Add it to the skill's `evals/evals.json` with conditions that have a yes or no answer, then fix the skill.
4. **A new skill**, when it ends with a finished result that no existing skill produces and it beats the same model without it on at least four test cases.

## Rules

- Your own words. Do not paste text from Y Combinator, other skill collections, law firm blogs or templates. Link and credit.
- A source goes into `sources.extra.json` only if you opened it. Give the date.
- Legal, tax and health content says what a specialist must confirm. If you are that specialist and reviewed something, say so in the pull request and we will record the review with your name or role.
- Scripts use the Python standard library only, make no network calls beyond their stated purpose and never print secrets.
- Reference cases stay anonymous: never name or link the company whose document you studied.
- No promotion of products or services, including Japonics'.

## Before you open a pull request

```bash
python3 scripts/build.py
python3 scripts/validate.py
```

Tools (`tools/`) are exported from the Startup Cookbook with `scripts/import_cookbook.py`, then `data/tool-overrides.json` removes prices, programme amounts and deadlines. Change the overrides, not the tools. Report an error in a formula as an issue: it has to be fixed at the source. `data/programmes.json` is maintained here by hand.

## Commit messages

Conventional commits: `feat:`, `fix:`, `docs:`, `data:` for facts and programmes, `test:` for evals.
