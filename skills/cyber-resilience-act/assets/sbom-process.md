Status: draft. Not reviewed by a lawyer. Do not publish, sign or file before review.

# SBOM process: [company]

Internal. Annex I Part II (1): identify and document components, at least the top-level dependencies, in a common machine-readable format.

| Question | Decision |
|---|---|
| Format | CycloneDX JSON, version [1.6], or SPDX if a customer needs it |
| Made when | automatically with every release build, never by hand afterwards |
| Tool | [tool of the ecosystem in the build]. Until then: `scripts/sbom_lite.py create` |
| One file per | product, platform and version: `sbom/<product>-<platform>-<version>.cdx.json` |
| Stored | with the release, unchanged, as long as the technical file |
| Who may see it | authority on request; customer under contract; not public by default |
| Owner, stand-in | [name], [name] |

## Added by hand

What lockfiles do not show. Repeat at each release:

| Part | Version | Source | Where used |
|---|---|---|---|
| [copied code or snippet] | | | |
| [base image, system library] | | | |
| [model, font, binary] | | | |
| [outside service with its own SDK] | | | |

## At each release

1. Create the SBOM. Run `check` and look at what was not read.
2. `diff` with the last release. Each added component gets the check below.
3. Compare with vulnerability databases. This step needs a scanner or service: name it: [tool].
4. Triage hits: reachable in our product? exploited? Record decision and reason.
5. Store SBOM and triage note with the release.

Between releases: alerts for new vulnerabilities on the components of all supported versions, not only the newest. Read by [name] every [working day].

## Check of a new component (Art. 13(5))

| Component | Maintained? last release | How security problems are handled | Known vulnerabilities | What it can reach in our product | Decision, who, date |
|---|---|---|---|---|---|
| | | | | | |
