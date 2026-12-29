#!/usr/bin/env python3
"""List the licences of a project's dependencies, offline.

Reads what is already on disk: lockfiles, manifests, installed package
metadata and SBOM files (SPDX or CycloneDX JSON). It never opens a network
connection and never changes a file in the project.

Each component gets a licence (when one can be read) and a class:

  permissive        MIT, BSD, ISC, Apache-2.0 and similar
  weak-copyleft     MPL, EPL, LGPL, CDDL
  strong-copyleft   GPL
  network-copyleft  AGPL, EUPL, OSL
  not-open-source   BUSL, SSPL, Elastic, non-commercial, proprietary
  unknown           no licence found, or one this script does not recognise

The class is a first sort by licence family. It is not a legal conclusion:
what a licence requires depends on how the component is used and shipped.

Examples:
  license_inventory.py .
  license_inventory.py /path/to/repo --sbom sbom.spdx.json
  license_inventory.py . --only-flagged --format json --out flagged.json
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

SKIP_DIRS = {".git", ".hg", ".svn", "dist", "build", "out", "target", ".next",
             ".nuxt", ".cache", "__pycache__", ".tox", ".mypy_cache", "coverage"}
MAX_FILE_BYTES = 64 * 1024 * 1024

CLASS_ORDER = ["not-open-source", "network-copyleft", "strong-copyleft",
               "unknown", "weak-copyleft", "permissive"]
FLAGGED = {"not-open-source", "network-copyleft", "strong-copyleft", "unknown"}

# Order matters: the first matching pattern wins for a single licence id.
RULES = [
    ("not-open-source", r"busl|business source|sspl|server side public|elastic|"
                        r"commons clause|confluent community|fsl-|functional source|"
                        r"polyform|-nc\b|-nc-|noncommercial|non-commercial|"
                        r"proprietary|commercial|unlicensed|\bjson\b|"
                        r"all rights reserved"),
    ("network-copyleft", r"agpl|affero|eupl|\bosl-|open software licen[cs]e|"
                         r"cpal|rpl-|reciprocal public"),
    ("weak-copyleft", r"lgpl|lesser general public|library general public|\bmpl|"
                      r"mozilla public|\bepl|eclipse public|cddl|common development and "
                      r"distribution|cecill-c|ms-rl|cc-by-sa|\bofl|open font"),
    ("strong-copyleft", r"gpl|general public licen[cs]e|cecill|qpl|sleepycat"),
    ("permissive", r"\bmit\b|mit licen[cs]e|\bx11\b|bsd|\bisc\b|apache|zlib|"
                   r"unlicense\b|cc0|0bsd|wtfpl|python-2|psf|python software "
                   r"foundation|bsl-1|boost|artistic|ms-pl|postgresql|unicode|"
                   r"blueoak|cc-by-[1-4]|cc-by\b|public domain|\bcurl\b|ncsa|"
                   r"\bhpnd\b|\bmulanpsl|upl-1|\bntp\b|\bicu\b|openssl|libpng|"
                   r"bzip2|\bw3c\b|zpl|zope"),
]
COMPILED = [(c, re.compile(p, re.I)) for c, p in RULES]


def classify_single(lic):
    text = lic.strip()
    if not text or text.upper() in {"NOASSERTION", "NONE", "UNKNOWN", "N/A"}:
        return "unknown"
    for cls, rx in COMPILED:
        if rx.search(text):
            return cls
    return "unknown"


# Operators of an SPDX expression, plus the separators that package files use instead.
TOKENS = re.compile(r"\(|\)|\|\||;|,(?!\s*Version\b)(?=\s*[A-Z(])|\b(?:OR|AND)\b|(?<=\s)or(?=\s+[A-Z(])")
RANK = {c: i for i, c in enumerate(CLASS_ORDER)}


def tokenize(text):
    """Split into operators and licence names. Brackets inside a name, 'Apache License (2.0)', stay in the name."""
    out, start = [], 0
    opened = []
    for match in TOKENS.finditer(text):
        name, mark = text[start:match.start()].strip(), match.group(0)
        if mark == "(":
            group = not name
            opened.append(group)
            if not group:
                continue
        elif mark == ")":
            group = opened.pop() if opened else True
            if not group:
                continue
        elif opened and not opened[-1]:
            continue  # a comma or a word inside the brackets of a name
        if name:
            out.append(name)
        out.append({"(": "(", ")": ")", "||": "OR", "OR": "OR", "or": "OR"}.get(mark, "AND"))
        start = match.end()
    if text[start:].strip():
        out.append(text[start:].strip())
    return out


def classify(expr):
    """Classify a licence string or SPDX expression.

    For 'A OR B' the user may choose, so the mildest known class applies.
    For 'A AND B' both apply, so the strictest class applies.
    AND binds tighter than OR, brackets go first. An expression that cannot be read is "unknown".
    """
    tokens = tokenize(str(expr or "").strip())
    position = 0

    def peek():
        return tokens[position] if position < len(tokens) else None

    def item():
        nonlocal position
        token = peek()
        if token in (None, "OR", "AND", ")"):
            raise ValueError("a licence name is missing")
        position += 1
        if token != "(":
            return classify_single(re.sub(r"\s+WITH\s+.*$", "", token))
        value = either()
        if peek() != ")":
            raise ValueError("a bracket is not closed")
        position += 1
        # "(...) WITH exception" keeps the class of the brackets
        if peek() and re.match(r"WITH\s", peek()):
            position += 1
        return value

    def both():
        nonlocal position
        value = item()
        while peek() == "AND":
            position += 1
            value = min(value, item(), key=RANK.get)
        return value

    def either():
        nonlocal position
        values = [both()]
        while peek() == "OR":
            position += 1
            values.append(both())
        # An unknown alternative cannot be relied on; a known one can.
        known = [v for v in values if v != "unknown"]
        return max(known, key=RANK.get) if known else "unknown"

    try:
        result = either()
        return result if position == len(tokens) else "unknown"
    except ValueError:
        return "unknown"


def read_text(path):
    try:
        if path.stat().st_size > MAX_FILE_BYTES:
            return None
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None


def read_json(path):
    text = read_text(path)
    if text is None:
        return None
    try:
        return json.loads(text)
    except ValueError:
        return None


def norm_licence(value):
    """Turn the many shapes of a 'license' field into one string."""
    if value is None:
        return ""
    if isinstance(value, str):
        return value.strip()
    if isinstance(value, dict):
        return str(value.get("type") or value.get("id") or value.get("name") or "").strip()
    if isinstance(value, list):
        parts = [norm_licence(v) for v in value]
        return " OR ".join(p for p in parts if p)
    return str(value)


class Inventory:
    def __init__(self):
        self.items = {}
        self.sources = []
        self.notes = []

    def add(self, ecosystem, name, version, licence, source, scope=""):
        if not name:
            return
        key = (ecosystem, name.lower(), version or "")
        licence = (licence or "").strip()
        cur = self.items.get(key)
        if cur is None:
            self.items[key] = {"ecosystem": ecosystem, "name": name, "version": version or "",
                               "licence": licence, "scope": scope, "found_in": [source]}
            return
        if source not in cur["found_in"]:
            cur["found_in"].append(source)
        if licence and not cur["licence"]:
            cur["licence"] = licence
        if scope and not cur["scope"]:
            cur["scope"] = scope

    def fill_missing_from_same_name(self):
        """A lockfile row without a licence can borrow it from the same
        package and version found elsewhere (installed metadata, SBOM)."""
        known = {}
        for (eco, name, ver), item in self.items.items():
            if item["licence"]:
                known.setdefault((eco, name), {})[ver] = item["licence"]
        for (eco, name, ver), item in self.items.items():
            if not item["licence"]:
                versions = known.get((eco, name), {})
                if ver in versions:
                    item["licence"] = versions[ver]
                elif len(set(versions.values())) == 1 and not ver:
                    item["licence"] = next(iter(versions.values()))


# ---------- readers ----------

def read_package_lock(path, inv, rel):
    data = read_json(path)
    if not isinstance(data, dict):
        return
    inv.sources.append(rel)
    packages = data.get("packages")
    if isinstance(packages, dict):
        for key, meta in packages.items():
            if not key or not isinstance(meta, dict):
                continue
            name = meta.get("name") or key.split("node_modules/")[-1]
            scope = "dev" if meta.get("dev") else ""
            inv.add("npm", name, meta.get("version", ""), norm_licence(meta.get("license")), rel, scope)
        return
    deps = data.get("dependencies")

    def walk(tree):
        for name, meta in (tree or {}).items():
            if isinstance(meta, dict):
                inv.add("npm", name, meta.get("version", ""), "", rel, "dev" if meta.get("dev") else "")
                walk(meta.get("dependencies"))
    if isinstance(deps, dict):
        walk(deps)


def read_node_package_json(path, inv, rel):
    data = read_json(path)
    if not isinstance(data, dict) or not data.get("name") or not data.get("version"):
        return
    lic = norm_licence(data.get("license") or data.get("licenses"))
    inv.add("npm", str(data["name"]), str(data["version"]), lic, "node_modules")


def read_composer_lock(path, inv, rel):
    data = read_json(path)
    if not isinstance(data, dict):
        return
    inv.sources.append(rel)
    for section, scope in (("packages", ""), ("packages-dev", "dev")):
        for pkg in data.get(section) or []:
            if isinstance(pkg, dict):
                inv.add("composer", pkg.get("name", ""), str(pkg.get("version", "")),
                        norm_licence(pkg.get("license")), rel, scope)


def read_python_metadata(path, inv, rel):
    text = read_text(path)
    if text is None:
        return
    head = text.split("\n\n", 1)[0]
    name = version = licence = expr = ""
    classifiers = []
    for line in head.splitlines():
        if line.startswith("Name:"):
            name = line[5:].strip()
        elif line.startswith("Version:"):
            version = line[8:].strip()
        elif line.startswith("License-Expression:"):
            expr = line.split(":", 1)[1].strip()
        elif line.startswith("License:"):
            licence = line[8:].strip()
        elif line.startswith("Classifier: License ::"):
            classifiers.append(line.split("::")[-1].strip())
    chosen = expr
    if not chosen and licence and len(licence) <= 80 and licence.upper() != "UNKNOWN":
        chosen = licence
    if not chosen and classifiers:
        chosen = " AND ".join(c for c in classifiers if c != "OSI Approved") or ""
    inv.add("pypi", name, version, chosen, "installed Python packages")


def read_requirements(path, inv, rel):
    text = read_text(path)
    if text is None:
        return
    inv.sources.append(rel)
    for line in text.splitlines():
        line = line.split("#", 1)[0].strip()
        if not line or line.startswith(("-", "git+", "http")):
            continue
        m = re.match(r"^([A-Za-z0-9][A-Za-z0-9._-]*)(?:\[[^\]]*\])?\s*(?:==\s*([^\s;,]+))?", line)
        if m:
            inv.add("pypi", m.group(1), m.group(2) or "", "", rel)


def read_toml_packages(path, inv, rel, ecosystem):
    """poetry.lock, uv.lock and Cargo.lock share the [[package]] layout."""
    text = read_text(path)
    if text is None:
        return
    inv.sources.append(rel)
    for block in re.split(r"^\[\[package\]\]\s*$", text, flags=re.M)[1:]:
        block = re.split(r"^\[", block, maxsplit=1, flags=re.M)[0]
        name = re.search(r'^name\s*=\s*"([^"]+)"', block, re.M)
        version = re.search(r'^version\s*=\s*"([^"]+)"', block, re.M)
        if name:
            inv.add(ecosystem, name.group(1), version.group(1) if version else "", "", rel)


def read_go_mod(path, inv, rel):
    text = read_text(path)
    if text is None:
        return
    inv.sources.append(rel)
    in_block = False
    for line in text.splitlines():
        line = line.split("//", 1)[0].strip()
        if line.startswith("require ("):
            in_block = True
            continue
        if in_block and line == ")":
            in_block = False
            continue
        if line.startswith("require "):
            line = line[8:].strip()
        elif not in_block:
            continue
        parts = line.split()
        if len(parts) >= 2:
            inv.add("go", parts[0], parts[1], "", rel)


def read_gemfile_lock(path, inv, rel):
    text = read_text(path)
    if text is None:
        return
    inv.sources.append(rel)
    in_specs = False
    for line in text.splitlines():
        if line.strip() == "specs:":
            in_specs = True
            continue
        if in_specs:
            m = re.match(r"^ {4}([A-Za-z0-9_.-]+) \(([^)]+)\)\s*$", line)
            if m:
                inv.add("rubygems", m.group(1), m.group(2), "", rel)
            elif line and not line.startswith(" "):
                in_specs = False


def read_yarn_lock(path, inv, rel):
    text = read_text(path)
    if text is None:
        return
    inv.sources.append(rel)
    name = None
    for line in text.splitlines():
        if line and not line.startswith((" ", "#")) and line.rstrip().endswith(":"):
            first = line.rstrip(":").split(",")[0].strip().strip('"')
            first = re.sub(r"@npm:", "@", first)
            at = first.rfind("@")
            name = first[:at] if at > 0 else first
        elif name:
            m = re.match(r'^\s+version:?\s+"?([^"\s]+)"?', line)
            if m:
                inv.add("npm", name, m.group(1), "", rel)
                name = None


def read_pnpm_lock(path, inv, rel):
    text = read_text(path)
    if text is None:
        return
    inv.sources.append(rel)
    in_packages = False
    for line in text.splitlines():
        if re.match(r"^packages:\s*$", line):
            in_packages = True
            continue
        if in_packages and line and not line.startswith(" "):
            in_packages = False
        if in_packages:
            m = re.match(r"^  ['\"]?/?((?:@[^/@'\"]+/)?[^/@'\"]+)[@/]([^:'\"(]+)", line)
            if m and line.rstrip().endswith(":"):
                inv.add("npm", m.group(1), m.group(2), "", rel)


def spdx_package_ecosystem(pkg):
    for ref in pkg.get("externalRefs") or []:
        loc = str(ref.get("referenceLocator", ""))
        m = re.match(r"pkg:([a-z0-9.+-]+)/", loc)
        if m:
            return m.group(1)
    return "sbom"


def read_sbom(path, inv, rel):
    data = read_json(path)
    if not isinstance(data, dict):
        return False
    doc = data.get("sbom") if isinstance(data.get("sbom"), dict) else data
    if "spdxVersion" in doc or "SPDXID" in doc:
        inv.sources.append(rel + " (SPDX)")
        for pkg in doc.get("packages") or []:
            if not isinstance(pkg, dict):
                continue
            lic = pkg.get("licenseConcluded") or ""
            if lic in ("", "NOASSERTION", "NONE"):
                lic = pkg.get("licenseDeclared") or ""
            if lic in ("NOASSERTION", "NONE"):
                lic = ""
            name = str(pkg.get("name", ""))
            eco = spdx_package_ecosystem(pkg)
            name = re.sub(r"^(npm|pip|pypi|composer|cargo|go|golang|maven|nuget|rubygems|actions):", "", name)
            inv.add({"golang": "go"}.get(eco, eco), name, str(pkg.get("versionInfo", "")), lic, rel)
        return True
    if doc.get("bomFormat") == "CycloneDX" or "components" in doc:
        inv.sources.append(rel + " (CycloneDX)")

        def walk(components):
            for comp in components or []:
                if not isinstance(comp, dict):
                    continue
                lics = []
                for entry in comp.get("licenses") or []:
                    if not isinstance(entry, dict):
                        continue
                    if entry.get("expression"):
                        lics.append(str(entry["expression"]))
                    elif isinstance(entry.get("license"), dict):
                        lic = entry["license"]
                        lics.append(str(lic.get("id") or lic.get("name") or ""))
                purl = str(comp.get("purl", ""))
                m = re.match(r"pkg:([a-z0-9.+-]+)/", purl)
                name = comp.get("name", "")
                if comp.get("group"):
                    name = "%s/%s" % (comp["group"], name)
                inv.add(m.group(1) if m else "sbom", str(name), str(comp.get("version", "")),
                        " AND ".join(x for x in lics if x), rel)
                walk(comp.get("components"))
        walk(doc.get("components"))
        return True
    return False


LOCKFILES = {
    "package-lock.json": read_package_lock,
    "npm-shrinkwrap.json": read_package_lock,
    "composer.lock": read_composer_lock,
    "go.mod": read_go_mod,
    "Gemfile.lock": read_gemfile_lock,
    "yarn.lock": read_yarn_lock,
    "pnpm-lock.yaml": read_pnpm_lock,
}


def scan(root, inv, include_installed=True):
    root = root.resolve()
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        here = Path(dirpath)
        base = here.name
        in_node_modules = "node_modules" in here.parts[len(root.parts):]
        is_dist_info = base.endswith((".dist-info", ".egg-info"))
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not os.path.islink(os.path.join(dirpath, d))]
        if not include_installed:
            dirnames[:] = [d for d in dirnames if d != "node_modules" and not d.endswith((".dist-info", ".egg-info"))
                           and d not in {"site-packages", ".venv", "venv", "vendor"}]
        for fname in filenames:
            path = here / fname
            rel = str(path.relative_to(root))
            if in_node_modules:
                if fname == "package.json":
                    read_node_package_json(path, inv, rel)
                continue
            if is_dist_info:
                if fname in ("METADATA", "PKG-INFO"):
                    read_python_metadata(path, inv, rel)
                continue
            if "site-packages" in here.parts[len(root.parts):]:
                continue
            reader = LOCKFILES.get(fname)
            if reader:
                reader(path, inv, rel)
            elif fname in ("poetry.lock", "uv.lock"):
                read_toml_packages(path, inv, rel, "pypi")
            elif fname == "Cargo.lock":
                read_toml_packages(path, inv, rel, "cargo")
            elif re.match(r"^requirements[\w.-]*\.txt$", fname):
                read_requirements(path, inv, rel)
            elif re.search(r"(sbom|bom|spdx|cyclonedx)[\w.-]*\.json$", fname, re.I):
                read_sbom(path, inv, rel)
    if "node_modules" in " ".join(i for item in inv.items.values() for i in item["found_in"]):
        inv.sources.append("node_modules/*/package.json")
    if any("installed Python packages" in item["found_in"] for item in inv.items.values()):
        inv.sources.append("*.dist-info/METADATA")


def build_rows(inv, only_flagged, hide_dev):
    inv.fill_missing_from_same_name()
    rows = []
    for item in inv.items.values():
        cls = classify(item["licence"])
        if only_flagged and cls not in FLAGGED:
            continue
        if hide_dev and item["scope"] == "dev":
            continue
        row = dict(item)
        row["class"] = cls
        rows.append(row)
    rank = {c: i for i, c in enumerate(CLASS_ORDER)}
    rows.sort(key=lambda r: (rank[r["class"]], r["ecosystem"], r["name"].lower(), r["version"]))
    return rows


WHAT_NEXT = {
    "not-open-source": "Read the licence. Production or commercial use may be restricted. Ask the vendor or a lawyer.",
    "network-copyleft": "Decide how it is used: separate unmodified service, modified, or linked into your code. See the licences reference, section 5.",
    "strong-copyleft": "Does it ship to users (app, on-premise, browser bundle)? If yes, replace or take the case to a lawyer.",
    "unknown": "Open the package's own LICENSE file or registry page. No licence means no permission.",
    "weak-copyleft": "Keep notices; publish changes you make to the component itself; for LGPL keep it replaceable.",
    "permissive": "Keep the copyright and licence notices in what you ship.",
}


def cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ").strip()


def to_markdown(rows, inv, root, total):
    out = ["# Open-source licence inventory", ""]
    out.append("Scanned: `%s`" % root)
    out.append("")
    out.append("Method: offline reading of lockfiles, manifests, installed package metadata and SBOM files. "
               "Classes are a first sort by licence family, not a legal conclusion. "
               "Not seen by this scan: copied snippets, vendored files, fonts, images, datasets, model weights, "
               "container base images.")
    out.append("")
    if inv.sources:
        out.append("Read: " + ", ".join("`%s`" % s for s in sorted(set(inv.sources))))
        out.append("")
    counts = {}
    for row in rows:
        counts[row["class"]] = counts.get(row["class"], 0) + 1
    out.append("## Summary")
    out.append("")
    out.append("| Class | Components | What to do |")
    out.append("|---|---|---|")
    for cls in CLASS_ORDER:
        if counts.get(cls):
            out.append("| %s | %d | %s |" % (cls, counts[cls], WHAT_NEXT[cls]))
    out.append("")
    out.append("Components listed: %d of %d found." % (len(rows), total))
    out.append("")
    for cls in CLASS_ORDER:
        group = [r for r in rows if r["class"] == cls]
        if not group:
            continue
        out.append("## %s (%d)" % (cls, len(group)))
        out.append("")
        out.append("| Ecosystem | Component | Version | Licence | Scope | Found in |")
        out.append("|---|---|---|---|---|---|")
        for r in group:
            found = ", ".join(r["found_in"][:2]) + (" ..." if len(r["found_in"]) > 2 else "")
            out.append("| %s | %s | %s | %s | %s | %s |" % (
                cell(r["ecosystem"]), cell(r["name"]), cell(r["version"]),
                cell(r["licence"] or "not found"), cell(r["scope"]), cell(found)))
        out.append("")
    for note in inv.notes:
        out.append("Note: " + note)
    return "\n".join(out).rstrip() + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="List dependency licences from lockfiles, manifests, installed packages and SBOM files. "
                    "Offline and read-only.",
        epilog="Exit code 0: finished. 1: nothing found to read. 2: bad arguments or unreadable path. "
               "With --fail-on-flagged: 3 when a flagged class is present.")
    parser.add_argument("path", nargs="?", default=".", help="project folder to scan (default: current folder)")
    parser.add_argument("--sbom", action="append", default=[], metavar="FILE",
                        help="SPDX or CycloneDX JSON file to include, for example a GitHub SBOM export; repeatable")
    parser.add_argument("--no-installed", action="store_true",
                        help="do not read node_modules, virtual environments or vendor folders")
    parser.add_argument("--only-flagged", action="store_true",
                        help="list only not-open-source, network-copyleft, strong-copyleft and unknown")
    parser.add_argument("--hide-dev", action="store_true",
                        help="leave out components a lockfile marks as development-only")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    parser.add_argument("--out", metavar="FILE", help="write the result to FILE instead of standard output")
    parser.add_argument("--fail-on-flagged", action="store_true",
                        help="exit with code 3 if any flagged component is found (for CI)")
    args = parser.parse_args(argv)

    root = Path(args.path)
    if not root.is_dir():
        print("error: not a folder: %s" % root, file=sys.stderr)
        return 2
    inv = Inventory()
    scan(root, inv, include_installed=not args.no_installed)
    for extra in args.sbom:
        p = Path(extra)
        if not p.is_file():
            print("error: SBOM file not found: %s" % p, file=sys.stderr)
            return 2
        if not read_sbom(p, inv, p.name):
            print("error: not an SPDX or CycloneDX JSON file: %s" % p, file=sys.stderr)
            return 2
    total = len(inv.items)
    if total == 0:
        print("Nothing found to read in %s. Looked for package-lock.json, yarn.lock, pnpm-lock.yaml, "
              "composer.lock, requirements*.txt, poetry.lock, uv.lock, Cargo.lock, go.mod, Gemfile.lock, "
              "installed packages and SBOM JSON files." % root.resolve(), file=sys.stderr)
        return 1
    rows = build_rows(inv, args.only_flagged, args.hide_dev)
    if args.format == "json":
        result = json.dumps({"scanned": str(root.resolve()), "read": sorted(set(inv.sources)),
                             "components_found": total, "components": rows}, indent=2, ensure_ascii=False) + "\n"
    else:
        result = to_markdown(rows, inv, root.resolve(), total)
    if args.out:
        out_path = Path(args.out)
        if out_path.exists() and out_path.is_dir():
            print("error: --out is a folder: %s" % out_path, file=sys.stderr)
            return 2
        out_path.write_text(result, encoding="utf-8")
        print("Wrote %s (%d components)" % (out_path, len(rows)), file=sys.stderr)
    else:
        sys.stdout.write(result)
    if args.fail_on_flagged and any(r["class"] in FLAGGED for r in rows):
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
