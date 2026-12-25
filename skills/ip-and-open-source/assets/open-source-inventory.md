Status: draft. Not reviewed by a lawyer. Do not hand it to a customer or an investor before review. Reviewed by: ______ on ______

# Open-source inventory: [product]

Date: [date]. Repository and commit: [repo @ hash]. Method: `scripts/license_inventory.py` on lockfiles and installed packages [plus GitHub SBOM export of (date)]. Reviewed by hand: [what].

Not covered by the scan: [copied snippets, vendored files, fonts, images, datasets, model weights, container base images: state what was checked by hand].

How the product ships: [SaaS server / browser front end / mobile app / desktop / on-premise image / SDK].

## Summary

| Class | Count | Ship to users | Decisions open |
|---|---|---|---|
| Not open source | | | |
| Network copyleft (AGPL, EUPL, OSL) | | | |
| Strong copyleft (GPL) | | | |
| Unknown | | | |
| Weak copyleft (LGPL, MPL, EPL) | | | |
| Permissive | | | |

## Flagged components

| Component, version | Licence | Where used | Ships to users? | Modified? | Linked or separate service | Risk | Decision | Duty to fulfil | Owner |
|---|---|---|---|---|---|---|---|---|---|
| [name 1.2.3] | [GPL-3.0] | [image filters in the app] | yes | no | linked | high | [replace with ... by (date)] | | |
| [name] | [AGPL-3.0] | [analytics] | no | no | separate container, HTTP | medium | [keep; boundary recorded] | [pin version; publish changes if modified] | |
| [name] | [not found] | | | | | unknown | [read LICENSE file] | | |

Decision values: keep / keep with boundary written down / replace / buy commercial licence / ask a lawyer.

## Non-code material

| Item | Source | Licence | Commercial use allowed? | Attribution | Decision |
|---|---|---|---|---|---|
| [Font] | | | | | |
| [Icon set] | | | | | |
| [Dataset or model weights] | | | | | |

## Attribution

Third-party notices are [generated in the build by ... / kept in ...] and shown to users at [app settings screen / URL / documentation].

## For a lawyer

One case per line: library, licence, how it is connected, what the user receives.
