#!/usr/bin/env python3
"""Writes a small software bill of materials (CycloneDX 1.6 JSON) from lockfiles.

    python3 scripts/sbom_lite.py create . --name "Lamp App" --version 2.4.0 --out sbom/lamp-app-2.4.0.cdx.json
    python3 scripts/sbom_lite.py check sbom/lamp-app-2.4.0.cdx.json
    python3 scripts/sbom_lite.py diff sbom/lamp-app-2.3.0.cdx.json sbom/lamp-app-2.4.0.cdx.json

Reads: package-lock.json, npm-shrinkwrap.json, pnpm-lock.yaml, yarn.lock, requirements*.txt,
Pipfile.lock, poetry.lock, uv.lock, go.sum, Cargo.lock, composer.lock, Gemfile.lock,
packages.lock.json (NuGet), gradle.lockfile, pubspec.lock, Podfile.lock, Package.resolved.

It lists what it found but could not read, and says so in the file. It reads what
lockfiles declare, not what ends up in the shipped build: copied code, system
libraries, base images, fonts, models and tools are missing. A build tool made for
your ecosystem gives a better list. Use this one to start, and to compare releases.
Offline: nothing is sent, nothing is installed, no vulnerability lookup.
Standard library only, Python 3.9+.
"""
import argparse
import base64
import binascii
import datetime
import json
import os
import re
import sys
import uuid
from urllib.parse import quote, unquote

SKIP = {".git", ".hg", ".svn", "node_modules", "vendor", "venv", ".venv", "env", "__pycache__", "dist", "build",
        "target", ".tox", ".next", "Pods", ".gradle", ".dart_tool", "site-packages"}
UNREAD = {"bun.lock": "Bun lockfile", "bun.lockb": "Bun lockfile, binary", "pom.xml": "Maven: export the resolved dependency tree with the build tool",
          "build.gradle": "Gradle: turn on dependency locking", "build.gradle.kts": "Gradle: turn on dependency locking",
          "Dockerfile": "base image and system packages", "Containerfile": "base image and system packages",
          "conanfile.txt": "Conan", "conanfile.py": "Conan", "conan.lock": "Conan", "vcpkg.json": "vcpkg", "CMakeLists.txt": "C or C++ build",
          "mix.lock": "Elixir", "environment.yml": "Conda", "pdm.lock": "PDM", "deno.lock": "Deno", "Cartfile.resolved": "Carthage",
          ".gitmodules": "git submodules", "flake.lock": "Nix", "west.yml": "Zephyr", "idf_component.yml": "ESP-IDF", "platformio.ini": "PlatformIO",
          "go.mod": "", "package.json": "", "pyproject.toml": "", "Cargo.toml": "", "composer.json": "", "Gemfile": "", "pubspec.yaml": "", "Podfile": "", "Package.swift": "", "Pipfile": ""}
NEEDS_LOCK = {"go.mod": ("go.sum",), "package.json": ("package-lock.json", "npm-shrinkwrap.json", "pnpm-lock.yaml", "yarn.lock", "bun.lock", "bun.lockb"),
              "pyproject.toml": ("poetry.lock", "uv.lock", "pdm.lock"), "Cargo.toml": ("Cargo.lock",), "composer.json": ("composer.lock",),
              "Gemfile": ("Gemfile.lock",), "pubspec.yaml": ("pubspec.lock",), "Podfile": ("Podfile.lock",),
              "Package.swift": ("Package.resolved",), "Pipfile": ("Pipfile.lock",)}
BUILD_WITH_LOCK = {"build.gradle": "gradle.lockfile", "build.gradle.kts": "gradle.lockfile"}
HASHES = {"sha1": "SHA-1", "sha256": "SHA-256", "sha384": "SHA-384", "sha512": "SHA-512", "md5": "MD5"}
SIZES = {"SHA-1": 40, "SHA-256": 64, "SHA-384": 96, "SHA-512": 128, "MD5": 32}
LIMIT = 60 * 1024 * 1024


class Unreadable(Exception):
    pass


def purl(kind, name, version):
    if kind == "pypi":
        name = re.sub(r"[-_.]+", "-", name).lower()
    elif kind in ("composer", "golang"):
        name = name.lower()
    if kind == "maven":
        name = name.replace(":", "/", 1)
    subspec = ""
    if kind == "cocoapods" and "/" in name:
        name, subspec = name.split("/", 1)
        subspec = "#" + quote(subspec, safe="/")
    path = "/".join(quote(p, safe="") for p in name.split("/"))
    return f"pkg:{kind}/{path}" + (f"@{quote(version, safe='')}" if version else "") + subspec


def comp(kind, name, version, direct=None, dev=None, digest=None, licences=None):
    return {"kind": kind, "name": name, "version": version or "", "direct": direct, "dev": dev,
            "hashes": digest or [], "licences": licences or []}


def sri(value):
    found = []
    for part in (value or "").split():
        algorithm, _, data = part.partition("-")
        name = HASHES.get(algorithm.lower())
        try:
            text = binascii.hexlify(base64.b64decode(data.split("?")[0], validate=True)).decode()
        except (binascii.Error, ValueError):
            continue
        if name and len(text) == SIZES[name]:
            found.append((name, text))
    return found


def as_json(text):
    try:
        data = json.loads(text)
    except json.JSONDecodeError as error:
        raise Unreadable(f"not valid JSON: {error}")
    if not isinstance(data, dict):
        raise Unreadable("unexpected structure")
    return data


def npm_lock(text, folder):
    data, out = as_json(text), []
    packages = data.get("packages")
    if isinstance(packages, dict):
        direct = {}
        for path, info in packages.items():
            if "node_modules/" not in path:
                for group in ("dependencies", "optionalDependencies", "devDependencies"):
                    for name in info.get(group) or {}:
                        direct[name] = True
        for path, info in packages.items():
            if "node_modules/" not in path or info.get("link"):
                continue
            name = info.get("name") or path.rsplit("node_modules/", 1)[1]
            licence = info.get("license")
            out.append(comp("npm", name, info.get("version"), path.count("node_modules/") == 1 and name in direct,
                            bool(info.get("dev") or info.get("devOptional")), sri(info.get("integrity")),
                            [licence] if isinstance(licence, str) else None))
        return out
    if not isinstance(data.get("dependencies"), dict):
        if data.get("lockfileVersion"):
            return []
        raise Unreadable("no packages or dependencies found")

    def walk(tree):
        for name, info in tree.items():
            out.append(comp("npm", name, info.get("version"), None, bool(info.get("dev")), sri(info.get("integrity"))))
            if isinstance(info.get("dependencies"), dict):
                walk(info["dependencies"])
    walk(data["dependencies"])
    return out


def split_at(spec):
    spec = spec.strip("'\"").lstrip("/")
    spec = spec.split("(", 1)[0]
    cut = spec.find("@", 1)
    if cut > 0:
        return spec[:cut], spec[cut + 1:]
    parts = spec.split("/")
    if len(parts) >= 2 and re.match(r"\d", parts[-1]):
        return "/".join(parts[:-1]), parts[-1].split("_", 1)[0]
    return None, None


def pnpm_lock(text, folder):
    if not re.search(r"^lockfileVersion:", text, re.M):
        raise Unreadable("no lockfileVersion")
    out, section, direct, last, group = [], None, set(), None, None
    for line in text.splitlines():
        if re.match(r"^\S", line):
            section = line.split(":", 1)[0]
            group = section if section in ("dependencies", "devDependencies", "optionalDependencies") else None
            continue
        indent = len(line) - len(line.lstrip())
        body = line.strip()
        if section == "importers":
            if indent == 4:
                group = body.rstrip(":") if body.rstrip(":").lower().endswith("dependencies") else None
            elif indent == 6 and group:
                direct.add(body.split(":", 1)[0].strip("'\""))
        elif group and indent == 2:
            direct.add(body.split(":", 1)[0].strip("'\""))
        elif section == "packages":
            if indent == 2 and body.endswith(":"):
                name, version = split_at(body[:-1])
                last = comp("npm", name, version) if name else None
                if last:
                    out.append(last)
            elif last:
                match = re.search(r"integrity:\s*([^,}\s]+)", body)
                if match:
                    last["hashes"] = sri(match.group(1).strip("'\""))
                if body == "dev: true":
                    last["dev"] = True
    for item in out:
        item["direct"] = item["name"] in direct if direct else None
    return out


def yarn_lock(text, folder):
    direct, out, name, item = set(), [], None, None
    manifest = os.path.join(folder, "package.json")
    if os.path.isfile(manifest):
        try:
            with open(manifest, encoding="utf-8") as handle:
                data = json.load(handle)
            for group in ("dependencies", "devDependencies", "optionalDependencies"):
                direct.update(data.get(group) or {})
        except (OSError, ValueError, AttributeError, TypeError):
            direct = set()
    if "# yarn lockfile" not in text and "__metadata:" not in text:
        raise Unreadable("not a yarn.lock")
    for line in text.splitlines():
        if line and not line[0].isspace() and not line.startswith("#"):
            first = line.rstrip(":").split(",")[0].strip().strip('"')
            cut = first.find("@", 1)
            name = first[:cut] if cut > 0 else None
            local = "@workspace:" in first
            item = None
            if name == "__metadata" or local:
                name = None
            continue
        body = line.strip()
        if not name:
            continue
        match = re.match(r'^"?version"?:?\s+"?([^"\s]+)"?$', body)
        if match and item is None:
            item = comp("npm", name, match.group(1), name in direct if direct else None)
            out.append(item)
        match = re.match(r"^integrity\s+(\S+)", body)
        if match and item:
            item["hashes"] = sri(match.group(1))
    return out


def requirements(text, folder):
    out, open_lines = [], []
    for line in re.sub(r"\\\r?\n", " ", text).splitlines():
        line = re.sub(r"(^|\s)#.*$", "", line).strip()
        if not line:
            continue
        match = re.match(r"^([A-Za-z0-9][A-Za-z0-9._-]*)\s*(?:\[[^\]]*\])?\s*={2,3}\s*([A-Za-z0-9.!+_-]+)\s*(?:$|;|--|\s)", line)
        if match:
            digests = [("SHA-256", h.lower()) for h in re.findall(r"--hash=sha256:([0-9a-fA-F]{64})", line)]
            out.append(comp("pypi", match.group(1), match.group(2), None, None, digests if len(digests) == 1 else None))
        elif not re.match(r"^--?(index-url|extra-index-url|find-links|trusted-host|no-binary|only-binary|i|f)\b", line):
            open_lines.append(line if line.startswith("-") else re.split(r"[\s;<>=~!]", line)[0])
    return out, ("not pinned to one version, so left out: " + ", ".join(open_lines[:12]) + (" and more" if len(open_lines) > 12 else "")) if open_lines else None


def pipfile_lock(text, folder):
    data, out = as_json(text), []
    for group, dev in (("default", False), ("develop", True)):
        for name, info in (data.get(group) or {}).items():
            out.append(comp("pypi", name, str(info.get("version", "")).lstrip("="), None, dev))
    return out


def toml_packages(kind):
    def read(text, folder):
        out, own = [], []
        blocks = re.split(r"^\[\[package\]\]\s*$", text, flags=re.M)
        if len(blocks) == 1 and "version" not in text:
            raise Unreadable("no [[package]] entries")
        direct = set()
        parsed = []
        for block in blocks[1:]:
            head = re.split(r"^\[(?!\[package\]\])[^\n]*\]\s*$", block, maxsplit=1, flags=re.M)[0]
            field = lambda key, where=head: (re.search(rf'^{key}\s*=\s*"([^"]*)"', where, re.M) or [None, None])[1]
            name, version = field("name"), field("version")
            if not name:
                continue
            source = re.search(r"^source\s*=\s*(.+)$", head, re.M)
            source = source.group(1) if source else ""
            local = ("editable" in source or "virtual" in source or '"."' in source) if kind == "pypi" else not source
            deps = re.search(r"^dependencies\s*=\s*\[(.*?)^\]", head, re.M | re.S) or re.search(r"^dependencies\s*=\s*\[(.*?)\]", head, re.S)
            names = []
            if deps:
                names = re.findall(r'name\s*=\s*"([^"]+)"', deps.group(1)) or [d.split()[0] for d in re.findall(r'"([^"]+)"', deps.group(1))]
            parsed.append((name, version, local, field("checksum"), names, field("category")))
            if local:
                own.append(name)
                direct.update(names)
        for name, version, local, digest, _, category in parsed:
            if local:
                continue
            hashes = [("SHA-256", digest)] if digest and re.match(r"^[0-9a-f]{64}$", digest) else None
            out.append(comp(kind, name, version, name in direct if own else None, category == "dev" if category else None, hashes))
        return out, ("own or local packages left out: " + ", ".join(sorted(set(own)))) if own else None
    return read


def go_sum(text, folder):
    direct = {}
    mod = os.path.join(folder, "go.mod")
    if os.path.isfile(mod):
        with open(mod, encoding="utf-8", errors="replace") as handle:
            for line in handle:
                if "=>" in line:
                    continue
                match = re.match(r"^\s*(?:require\s+)?([^\s/]+\.[^\s]+)\s+(v[^\s]+)(\s*//\s*indirect)?", line)
                if match:
                    direct[(match.group(1), match.group(2))] = not match.group(3)
    out, seen = [], set()
    for line in text.splitlines():
        parts = line.split()
        if len(parts) != 3 or parts[1].endswith("/go.mod"):
            continue
        key = (parts[0], parts[1])
        if key in seen or (direct and key not in direct):
            continue
        seen.add(key)
        out.append(comp("golang", parts[0], parts[1], direct.get(key)))
    if direct:
        missing = [n for (n, v) in direct if (n, v) not in seen]
        out += [comp("golang", n, v, d) for (n, v), d in direct.items() if n in missing]
        return out
    return out, "no go.mod beside it: go.sum may list more versions than the build uses"


def composer_lock(text, folder):
    data, out = as_json(text), []
    for group, dev in (("packages", False), ("packages-dev", True)):
        for info in data.get(group) or []:
            out.append(comp("composer", info.get("name", ""), str(info.get("version", "")), None, dev, None,
                            [x for x in info.get("license") or [] if isinstance(x, str)]))
    return out


def gemfile_lock(text, folder):
    out, section, inside = [], None, False
    direct = set()
    for line in text.splitlines():
        if re.match(r"^[A-Z]", line):
            section, inside = line.strip(), False
        elif line == "  specs:":
            inside = True
        elif section == "DEPENDENCIES" and line.startswith("  "):
            direct.add(line.strip().split(" ")[0].rstrip("!"))
        elif inside and section in ("GEM", "GIT"):
            match = re.match(r"^ {4}(\S+) \(([^)]+)\)$", line)
            if match:
                out.append(comp("gem", match.group(1), match.group(2)))
    for item in out:
        item["direct"] = item["name"] in direct if direct else None
    return out


def nuget_lock(text, folder):
    data, out = as_json(text), []
    for packages in (data.get("dependencies") or {}).values():
        for name, info in packages.items():
            if info.get("type") != "Project":
                out.append(comp("nuget", name, info.get("resolved"), info.get("type") == "Direct"))
    return out


def gradle_lock(text, folder):
    out = []
    for line in text.splitlines():
        match = re.match(r"^([^#:=\s]+:[^:=\s]+):([^=\s]+)=(.*)$", line)
        if match:
            groups = match.group(3).split(",")
            out.append(comp("maven", match.group(1), match.group(2), None, all("test" in g.lower() for g in groups)))
    return out


def pubspec_lock(text, folder):
    out, name, info = [], None, {}

    def flush():
        if name and info.get("source") in ("hosted", "git"):
            out.append(comp("pub", name, info.get("version"), info.get("dependency", "").startswith("direct"), info.get("dependency") == "direct dev"))
    for line in text.splitlines():
        if re.match(r"^\S", line):
            flush()
            name = None
        match = re.match(r"^  ([A-Za-z0-9_]+):\s*$", line)
        if match:
            flush()
            name, info = match.group(1), {}
            continue
        match = re.match(r'^    (dependency|source|version):\s*"?([^"]*)"?\s*$', line)
        if match:
            info[match.group(1)] = match.group(2)
    flush()
    return out


def podfile_lock(text, folder):
    out, section, direct = [], None, set()
    for line in text.splitlines():
        if re.match(r"^[A-Z]", line):
            section = line.split(":", 1)[0]
            continue
        if section == "PODS":
            match = re.match(r'^  - "?([^\s"]+) \(([^)]+)\)"?:?"?$', line)
            if match:
                out.append(comp("cocoapods", match.group(1), match.group(2)))
        elif section == "DEPENDENCIES":
            match = re.match(r'^  - "?([^\s"]+)', line)
            if match:
                direct.add(match.group(1))
    for item in out:
        item["direct"] = item["name"] in direct
    return out


def swift_resolved(text, folder):
    data, out = as_json(text), []
    pins = data.get("pins") or (data.get("object") or {}).get("pins") or []
    for pin in pins:
        place = pin.get("location") or pin.get("repositoryURL") or ""
        name = re.sub(r"^[a-z+]+://|^git@|\.git$", "", place).replace(":", "/") or pin.get("identity") or pin.get("package", "")
        state = pin.get("state") or {}
        out.append(comp("swift", name, state.get("version") or state.get("revision")))
    return out


READERS = {"package-lock.json": npm_lock, "npm-shrinkwrap.json": npm_lock, "pnpm-lock.yaml": pnpm_lock, "yarn.lock": yarn_lock,
           "Pipfile.lock": pipfile_lock, "poetry.lock": toml_packages("pypi"), "uv.lock": toml_packages("pypi"), "Cargo.lock": toml_packages("cargo"),
           "go.sum": go_sum, "composer.lock": composer_lock, "Gemfile.lock": gemfile_lock, "packages.lock.json": nuget_lock,
           "gradle.lockfile": gradle_lock, "pubspec.lock": pubspec_lock, "Podfile.lock": podfile_lock, "Package.resolved": swift_resolved}


def collect(root):
    components, read, unread = {}, [], []
    for folder, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP and not os.path.islink(os.path.join(folder, d)))
        for name in sorted(files):
            path = os.path.join(folder, name)
            shown = os.path.relpath(path, root)
            reader = READERS.get(name) or (requirements if re.match(r"^requirements[\w.-]*\.txt$", name) else None)
            if reader:
                try:
                    if os.path.getsize(path) > LIMIT:
                        raise Unreadable("larger than 60 MB")
                    with open(path, encoding="utf-8") as handle:
                        result = reader(handle.read(), folder)
                    items, remark = result if isinstance(result, tuple) else (result, None)
                    items = [i for i in items if i["name"]]
                except (Unreadable, OSError, UnicodeDecodeError, AttributeError, TypeError, KeyError) as error:
                    unread.append((shown, f"could not be read: {error}"))
                    continue
                read.append((shown, len(items)))
                if remark:
                    unread.append((shown, remark))
                for item in items:
                    key = purl(item["kind"], item["name"], item["version"])
                    old = components.get(key)
                    if old is None:
                        item["files"] = [shown]
                        components[key] = item
                    else:
                        if shown not in old["files"]:
                            old["files"].append(shown)
                        old["direct"] = old["direct"] or item["direct"]
                        if old["dev"] and not item["dev"]:
                            old["dev"] = item["dev"]
            elif name in NEEDS_LOCK:
                if not any(os.path.isfile(os.path.join(folder, lock)) for lock in NEEDS_LOCK[name]):
                    unread.append((shown, "no lockfile beside it: exact versions unknown (in a workspace the lockfile may sit in a parent folder)"))
            elif name in BUILD_WITH_LOCK:
                if BUILD_WITH_LOCK[name] not in files:
                    unread.append((shown, "not read. " + UNREAD[name]))
            elif name in UNREAD or name.endswith((".csproj", ".fsproj")):
                if name.endswith("proj") and "packages.lock.json" in files:
                    continue
                unread.append((shown, "not read. " + UNREAD.get(name, "NuGet: turn on the lock file")))
    return components, read, unread


def build(args):
    if not os.path.isdir(args.folder):
        sys.exit(f"Error: {args.folder} is not a folder")
    if args.out and os.path.exists(args.out) and not args.force:
        sys.exit(f"Error: {args.out} exists. An SBOM belongs to one release: use a new name, or --force")
    components, read, unread = collect(args.folder)
    if not read:
        for path, reason in unread:
            print(f"  not read  {path}: {reason}", file=sys.stderr)
        sys.exit("Error: no readable lockfile found. Nothing written.")
    if args.no_dev:
        components = {k: v for k, v in components.items() if not v["dev"]}
    now = args.timestamp or datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if not re.match(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$", now):
        sys.exit("Error: --timestamp must look like 2026-12-25T10:00:00Z")
    root = {"type": args.type, "bom-ref": "product", "name": args.name, "version": args.version}
    if args.supplier:
        root["supplier"] = {"name": args.supplier}
    items = []
    for key in sorted(components):
        c = components[key]
        entry = {"type": "library", "bom-ref": key, "name": c["name"]}
        if c["kind"] == "maven":
            entry["group"], entry["name"] = c["name"].split(":", 1)
        elif c["kind"] == "npm" and c["name"].startswith("@") and "/" in c["name"]:
            entry["group"], entry["name"] = c["name"].split("/", 1)
        if c["version"]:
            entry["version"] = c["version"]
        if c["hashes"]:
            entry["hashes"] = [{"alg": a, "content": h} for a, h in c["hashes"]]
        if c["licences"]:
            entry["licenses"] = [{"license": {"name": name}} for name in c["licences"]]
        entry["purl"] = key
        entry["properties"] = [{"name": "founder:source", "value": ", ".join(c["files"])}]
        if c["direct"] is not None:
            entry["properties"].append({"name": "founder:direct", "value": "true" if c["direct"] else "false"})
        if c["dev"]:
            entry["scope"] = "excluded"
        items.append(entry)
    bom = {"$schema": "http://cyclonedx.org/schema/bom-1.6.schema.json", "bomFormat": "CycloneDX", "specVersion": "1.6",
           "serialNumber": "urn:uuid:" + str(uuid.uuid4()), "version": 1,
           "metadata": {"timestamp": now, "tools": {"components": [{"type": "application", "name": "sbom_lite.py"}]}, "component": root,
                        "properties": [{"name": "founder:not-read", "value": f"{p}: {r}"} for p, r in unread]},
           "components": items,
           "dependencies": [{"ref": "product", "dependsOn": sorted(k for k, v in components.items() if v["direct"])}],
           "compositions": [{"aggregate": "incomplete", "assemblies": ["product"]}]}
    text = json.dumps(bom, indent=2, ensure_ascii=False) + "\n"
    if args.out:
        folder = os.path.dirname(args.out)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as handle:
            handle.write(text)
    else:
        print(text, end="")
    say = lambda line: print(line, file=sys.stdout if args.out else sys.stderr)
    known = [v for v in components.values() if v["direct"] is not None]
    say(f"{len(items)} components from {len(read)} file(s)" + (f", written to {args.out}" if args.out else ""))
    for path, count in read:
        say(f"  read      {path}: {count}")
    for path, reason in unread:
        say(f"  MISSING   {path}: {reason}")
    say(f"Direct dependencies marked: {sum(1 for v in known if v['direct'])}. Unknown whether direct: {len(components) - len(known)}.")
    say("Not covered in any case: copied code, system libraries, base images, models, build tools, services. Add them by hand.")


def load_bom(path):
    try:
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError) as error:
        sys.exit(f"Error: cannot read {path}: {error}")
    if not isinstance(data, dict) or data.get("bomFormat") != "CycloneDX" or not isinstance(data.get("components", []), list):
        sys.exit(f"Error: {path} is not a CycloneDX JSON file")
    return data


def full_name(c):
    return (c["group"] + "/" if c.get("group") else "") + str(c.get("name", "?"))


def key_of(c):
    text = c.get("purl")
    if text:
        base, _, subpath = text.partition("#")
        base = base.split("?")[0]
        head, cut, _ = base.rpartition("@")
        return unquote(head if cut else base) + ("#" + subpath if subpath else "")
    return full_name(c)


def check(args):
    data = load_bom(args.file)
    errors, warnings = [], []
    if not re.match(r"^urn:uuid:[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$", str(data.get("serialNumber", ""))):
        warnings.append("no valid serialNumber")
    meta = data.get("metadata") or {}
    if not meta.get("timestamp"):
        warnings.append("no timestamp")
    root = meta.get("component") or {}
    if not root.get("name") or not root.get("version"):
        errors.append("the product itself has no name or version (metadata.component)")
    refs = [c.get("bom-ref") for c in data.get("components", []) if c.get("bom-ref")]
    if len(refs) != len(set(refs)):
        errors.append("a bom-ref is used twice")
    for c in data.get("components", []):
        if not c.get("name") or not c.get("type"):
            errors.append(f"component without name or type: {c.get('bom-ref', '?')}")
        elif not c.get("version"):
            warnings.append(f"no version: {full_name(c)}")
        elif not c.get("purl") and not c.get("cpe"):
            warnings.append(f"no purl or cpe, so no database will match it: {full_name(c)}")
    missing = [p["value"] for p in meta.get("properties", []) if p.get("name") == "founder:not-read"]
    warnings += ["not covered: " + m for m in missing]
    for line in errors:
        print("ERROR   " + line)
    for line in warnings:
        print("warning " + line)
    print(f"{len(data.get('components', []))} components, {len(errors)} error(s), {len(warnings)} warning(s). Not a full schema validation.")
    sys.exit(1 if errors else 0)


def diff(args):
    def table(path):
        result = {}
        for c in load_bom(path).get("components", []):
            result.setdefault(key_of(c), set()).add(str(c.get("version", "?")))
        return result
    old, new = table(args.old), table(args.new)
    lines = []
    for name in sorted(set(old) | set(new)):
        before, after = old.get(name), new.get(name)
        if before is None:
            lines.append(f"added    {name} {', '.join(sorted(after))}")
        elif after is None:
            lines.append(f"removed  {name} {', '.join(sorted(before))}")
        elif before != after:
            lines.append(f"changed  {name} {', '.join(sorted(before))} -> {', '.join(sorted(after))}")
    print("\n".join(lines) if lines else "No difference in components.")
    print(f"{len(lines)} difference(s). Added components need the component check.")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("create", help="read lockfiles under a folder and write the SBOM")
    p.add_argument("folder")
    p.add_argument("--name", required=True, help="name of the product")
    p.add_argument("--version", required=True, help="version of this release")
    p.add_argument("--supplier", help="your company")
    p.add_argument("--type", default="application", choices=("application", "library", "firmware", "container", "device", "framework", "operating-system"))
    p.add_argument("--no-dev", action="store_true", help="leave out packages the lockfile marks as development only")
    p.add_argument("--timestamp", help="fixed time, for repeatable builds")
    p.add_argument("--out", help="file to write, default: print")
    p.add_argument("--force", action="store_true", help="overwrite")
    p.set_defaults(run=build)
    p = sub.add_parser("check", help="look for gaps in a CycloneDX JSON file")
    p.add_argument("file")
    p.set_defaults(run=check)
    p = sub.add_parser("diff", help="what changed between two releases")
    p.add_argument("old")
    p.add_argument("new")
    p.set_defaults(run=diff)
    args = parser.parse_args()
    args.run(args)


if __name__ == "__main__":
    main()
