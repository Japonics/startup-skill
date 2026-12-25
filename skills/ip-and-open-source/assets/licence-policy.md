# Licence policy: [company]

Version of [date]. Owner and approver: [name]. Applies to everything that goes into our repositories and products: dependencies, copied code, code suggested by AI assistants, fonts, images, datasets and models.

## Three lists

**Use without asking**
MIT, BSD-2-Clause, BSD-3-Clause, ISC, Apache-2.0, 0BSD, Zlib, CC0-1.0, Unlicense. Keep the copyright and licence notices.

**Ask [approver] first**
MPL-2.0, EPL-2.0, LGPL (any version), CC BY (for non-code), anything dual-licensed, any font or image licence. The approver records how it is used and what we must do.

**Do not add**
GPL and AGPL in anything that ships to users or is linked into our code; SSPL, BUSL, Elastic and other source-available licences; non-commercial licences; anything without a licence; "free for personal use".
Exception route: [approver] decides in writing after a lawyer's view, or we buy a commercial licence.

## Rules

1. Before adding a dependency, check its licence in the package registry and in its repository.
2. Code copied from a forum, an article or another repository is a dependency: note the source and licence in the pull request, or rewrite it.
3. AI-suggested code: keep the assistant's public-code filter on [where available]; do not accept a long verbatim block you cannot explain.
4. Server-only tools under GPL or AGPL, run unmodified as separate services, are allowed after approval, with the boundary written in the inventory.
5. The licence scan runs [in CI on every pull request / before each release]: `python3 scripts/license_inventory.py . --only-flagged --fail-on-flagged`.
6. The third-party notices file is regenerated for each release.
7. Contractors and agencies follow this policy and deliver a list of third-party components.
8. We keep the SBOM of each release in [location].

## Our own code

Licence of our published code: [licence]. Contributions from outside: [contributor agreement / Developer Certificate of Origin]. Our name and logo are trade marks and are not licensed by the code licence.

## Changes

| Date | Change | Approved by |
|---|---|---|
