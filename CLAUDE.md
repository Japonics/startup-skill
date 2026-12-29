# CLAUDE.md

Guidance for AI agents working in this repository.

This repository is **Founder Skills** by Japonics: Agent Skills that take a European founder from idea validation to first customers and funding, built on the Japonics Startup Cookbook (https://japonics.io/startups/cookbook).

- `docs/AUTHORING.md` is the contract for every skill. Read it before changing anything under `skills/`.
- `catalog/skills.json` is the list of skills and the cookbook articles that feed each one. The plugin manifest `.claude-plugin/marketplace.json` lists the same skills.
- Generated, never edit by hand: `skills/*/tools/`, `skills/*/scripts/cookbook_tool.py`, `skills/*/scripts/programmes.py`, `skills/*/scripts/document.py`, `skills/*/references/sources.md`, `skills/*/references/official-sources.md`, the "Review required" note in SKILL.md. Change `scripts/`, `tools/`, `data/` or `sources.extra.json`, then run `python3 scripts/build.py`.
- `tools/` and `data/cookbook-index.json` are exported from the cookbook with `scripts/import_cookbook.py <japonics-platform checkout>`; `data/tool-overrides.json` then removes figures that change. Edit the overrides, never `tools/`. `data/programmes.json` is maintained here by hand.
- No dates, no state of the law ("in force since", "from January", "the bill"), no amounts, rates, prices or deadlines that change. Write the rule, its article and the official page where the agent reads today's state; the pages are in `data/official-sources.json`. Thresholds and rates in scripts and tools are inputs, never constants. Reference cases are anonymous. Every legal, tax or money skill tells the founder that a lawyer or accountant must check the result. See `docs/AUTHORING.md`.
- Markdown is the default form of everything a skill gives the founder: templates, reports, the pitch deck, the model. PDF, HTML, slides, a spreadsheet or a Word file are made from it only when somebody asks. Do not add generators for Excel or PowerPoint.
- Contracts are HTML templates with an example JSON, because they need variants, numbering and references; `scripts/document.py` writes them as Markdown, and as PDF or Word on request: read `docs/DOCUMENTS.md`. Never fill in `_status.reviewed_by`.
- After any change: `python3 scripts/build.py && python3 scripts/validate.py`, and `python3 -m unittest discover tests` if you touched `scripts/document.py`, a model, `deck_check.py` or `skills/company-documents`.
- Never invent a source, a figure or a legal provision. Never copy text from Y Combinator or from other skill collections. Europe first, euro, six countries plus "other".
- The plugin namespace is `founder`; a skill is called as `/founder:<skill-name>`.
