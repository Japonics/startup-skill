#!/usr/bin/env python3
"""Lists the outside companies a product probably sends personal data to, from evidence on disk.

Inputs (at least one):
  PATH          a repository, a folder or one file. Reads dependency manifests, lockfiles, templates
                and scripts, NAMES of environment variables, Content-Security-Policy headers,
                hosting files and WordPress plug-in folders.
  --page FILE   a page saved from the browser as HTML
  --har FILE    a HAR recording of a page load: shows what was really contacted

Output: one row per likely recipient with category, evidence (file and line), how strong the evidence
is, what such a service typically receives and a lighter alternative. Everything has the status
"confirm": a match shows that a name is there, not that data flows, and never the contract, the
country or the role. Signatures live in vendor_signatures.json next to this script.

The script makes no network requests and changes nothing. It never prints values of environment
variables, query strings, cookies or whole source lines. Standard library only.

    vendor_scan.py ./my-app --site example.eu
    vendor_scan.py ./my-app --format json --out vendors.json
    vendor_scan.py --page saved.html --har load.har --site example.eu
"""
import argparse
import json
import os
import re
import sys
from urllib.parse import urlsplit

HERE = os.path.dirname(os.path.abspath(__file__))
SKIP_DIRS = {"node_modules", ".git", ".hg", ".svn", "dist", "build", "out", ".next", ".nuxt", ".svelte-kit", ".output",
             "vendor", "venv", ".venv", "env", "__pycache__", "coverage", "target", "bin", "obj", "Pods", ".gradle",
             ".terraform", ".cache", ".idea", ".turbo", "site-packages"}
CODE = {".html", ".htm", ".js", ".jsx", ".mjs", ".cjs", ".ts", ".tsx", ".vue", ".svelte", ".astro", ".php", ".phtml", ".erb",
        ".haml", ".cshtml", ".razor", ".liquid", ".njk", ".hbs", ".ejs", ".twig", ".j2", ".jinja", ".pug", ".mdx", ".css", ".scss",
        ".py", ".rb", ".go", ".cs", ".java", ".kt", ".swift", ".dart", ".rs", ".ex", ".exs"}
CONFIG = {".yml", ".yaml", ".toml", ".tf", ".conf", ".ini", ".json", ".xml", ".plist", ".properties", ".htaccess"}
CONFIG_NAMES = {"_headers", "_redirects", "Dockerfile", "Caddyfile", ".htaccess", "Procfile"}
MANIFESTS = {"package.json", "pyproject.toml", "Pipfile", "setup.cfg", "setup.py", "Gemfile", "composer.json", "go.mod", "Podfile",
             "pubspec.yaml", "Cargo.toml", "Package.swift", "pom.xml", "build.gradle", "build.gradle.kts", "libs.versions.toml",
             "packages.config", "Directory.Packages.props"}
LOCKFILES = {"package-lock.json", "yarn.lock", "pnpm-lock.yaml", "bun.lock", "poetry.lock", "uv.lock", "Pipfile.lock", "Gemfile.lock",
             "composer.lock", "Podfile.lock", "pubspec.lock", "go.sum", "Cargo.lock", "npm-shrinkwrap.json"}
MAX_BYTES, MAX_LOCK_BYTES = 2_000_000, 30_000_000
PUBLIC_PREFIX = re.compile(r"^(?:NEXT_PUBLIC_|VITE_|REACT_APP_|EXPO_PUBLIC_|NUXT_PUBLIC_|NUXT_|GATSBY_|PUBLIC_|VUE_APP_)")
ENV_IN_CODE = re.compile(
    r"(?:process\.env\.|import\.meta\.env\.|\bENV\.fetch\(\s*['\"]|\bENV\[\s*['\"]|os\.environ(?:\.get)?[\[(]\s*['\"]|"
    r"(?:os\.)?getenv\(\s*['\"]|Deno\.env\.get\(\s*['\"]|\benv\(\s*['\"]|os\.Getenv\(\s*['\"]|process\.env\[\s*['\"]|"
    r"GetEnvironmentVariable\(\s*['\"])([A-Z][A-Z0-9_]{2,})")
ENV_LINE = re.compile(r"^\s*(?:export\s+|-\s*)?([A-Z][A-Z0-9_]{2,})\s*[=:]")
OUTSIDE_NAME = re.compile(r"_(?:API_KEY|API_TOKEN|ACCESS_TOKEN|AUTH_TOKEN|DSN|WEBHOOK_URL|WRITE_KEY|CLIENT_SECRET)$")
OWN_NAME = re.compile(r"^(?:JWT|SESSION|NEXTAUTH|AUTH|APP|API|COOKIE|CSRF|CRON|ADMIN|INTERNAL|ENCRYPTION|SECRET|TEST|MY|OAUTH|USER)_")
URL = re.compile(r"(?:\b(?:https?|wss?):)?//(?:[^/\s\"'<>@]*@)?((?:[a-z0-9_-]+\.)+[a-z]{2,})(?::\d+)?(/[^\s\"'<>`)\\?#]*)?", re.I)
# Places where an address makes the browser or the server contact the host (used for hosts not in the table).
LOADS = re.compile(r"<(?:script|img|iframe|embed|source|video|audio|form|link|input)\b[^>]*?\b(?:src|href|action)\s*=\s*[{\"'`]*\s*$"
                   r"|(?:fetch|axios(?:\.\w+)?|importScripts|sendBeacon|requests\.\w+|httpx\.\w+|WebSocket|EventSource)\(\s*[\"'`]$"
                   r"|@import\s+(?:url\()?\s*[\"']?$|url\(\s*[\"']?$|import\s*\(?\s*[\"']$|\bfrom\s+[\"']$", re.I | re.S)
CSP = re.compile(r"\b(?:default|script|style|img|connect|font|frame|media|child|worker|manifest|form-action|object)(?:-(?:src|elem|attr))*\s+([^;\"`\n]+)", re.I)
CSP_HOST = re.compile(r"(?<![\w.@-])(?:(?:https?|wss?)://)?(\*\.)?((?:[a-z0-9_-]+\.)+[a-z]{2,})(?::[\d*]+)?(/[^\s;]*)?", re.I)
NOT_RECIPIENTS = ("w3.org", "schema.org", "example.com", "example.org", "example.net", "sitemaps.org", "purl.org", "ogp.me", "json-schema.org",
                  "schemas.android.com", "schemas.microsoft.com", "apache.org", "opensource.org", "gnu.org", "creativecommons.org", "gmpg.org",
                  "registry.npmjs.org", "json.schemastore.org", "schemas.xmlsoap.org", "maven.org", "apple.com/dtds")
RESERVED_TLDS = {"local", "localhost", "test", "example", "invalid", "internal"}
TEST_PATH = re.compile(r"(?:^|/)(?:tests?|__tests__|__mocks__|specs?|e2e|fixtures?|examples?|docs?|stories|storybook)/|\.(?:test|spec|stories)\.\w+$", re.I)
TWO_PART = {"co.uk", "org.uk", "com.pl", "net.pl", "org.pl", "com.au", "co.nz", "com.br", "co.jp", "com.tr"}
STRENGTH = ["contacted", "loaded in page", "used in code", "plug-in installed", "dependency", "configured", "allowed by policy header", "lockfile only", "link in a data file"]


def load_signatures():
    with open(os.path.join(HERE, "vendor_signatures.json"), encoding="utf-8") as handle:
        table = json.load(handle)
    for vendor in table["vendors"]:
        if "code" in vendor:
            vendor["code"] = re.compile(vendor["code"])
    return table


def registrable(host):
    parts = host.lower().strip(".").split(".")
    size = 3 if ".".join(parts[-2:]) in TWO_PART else 2
    return ".".join(parts[-size:])


def host_matches(entry, host, path):
    name, _, prefix = entry.partition("/")
    if host != name and not host.endswith("." + name):
        return False
    return not prefix or path.lstrip("/").startswith(prefix)


class Findings:
    def __init__(self, table, site):
        self.table, self.site, self.rows = table, site, {}
        self.packages = [(p.lower(), v) for v in table["vendors"] for p in v.get("packages", [])]
        self.env = [(p, v) for v in table["vendors"] for p in v.get("env", [])]
        self.hosts = [(h.lower(), v) for v in table["vendors"] for h in v.get("hosts", [])]
        self.plugins = {s: v for v in table["vendors"] for s in v.get("wordpress", [])}

    def add(self, name, category, where, line, strength, match):
        row = self.rows.setdefault(name, {"vendor": name, "category": category, "evidence": {}})
        key = (where, strength, match)
        row["evidence"].setdefault(key, {"file": where, "line": line, "kind": strength, "match": match,
                                         "test_or_docs": bool(TEST_PATH.search(where))})

    def package(self, name, where, line, strength):
        low, best = name.lower(), None
        for pattern, vendor in self.packages:
            if low == pattern or (pattern.endswith("*") and low.startswith(pattern[:-1])):
                if best is None or len(pattern) > len(best[0]):
                    best = (pattern, vendor)
        if best:
            self.add(best[1]["name"], best[1]["category"], where, line, strength, name)

    def variable(self, name, where, line):
        bare = PUBLIC_PREFIX.sub("", name)
        best = max(((p, v) for p, v in self.env if bare.startswith(p)), key=lambda x: len(x[0]), default=None)
        if best:
            self.add(best[1]["name"], best[1]["category"], where, line, "configured", f"variable {name}")
        elif OUTSIDE_NAME.search(bare) and not OWN_NAME.match(bare):
            self.add(f"Unknown service behind {OUTSIDE_NAME.sub('', bare)}", "unknown", where, line, "configured", f"variable {name}")

    def host(self, host, path, where, line, strength, unknown_too):
        host, path = host.lower(), path or ""
        if self.site and registrable(host) == self.site:
            return
        best = max(((h, v) for h, v in self.hosts if host_matches(h, host, path)), key=lambda x: len(x[0]), default=None)
        if best:
            self.add(best[1]["name"], best[1]["category"], where, line, strength, host)
        elif unknown_too and host.rsplit(".", 1)[-1] not in RESERVED_TLDS and not any(host_matches(h, host, path) for h in NOT_RECIPIENTS):
            self.add(f"Unknown host {registrable(host)}", "unknown", where, line, strength, host)

    def result(self):
        rows = []
        lock_only = lambda row: all(e["kind"] == "lockfile only" for e in row["evidence"])
        for row in self.rows.values():
            row["evidence"] = sorted(row["evidence"].values(), key=lambda e: (e["test_or_docs"], STRENGTH.index(e["kind"]), e["file"], e["line"]))
            if lock_only(row):
                row["evidence"] = row["evidence"][:3]
            info = self.table["categories"][row["category"]]
            row["strongest_evidence"] = row["evidence"][0]["kind"]
            row["only_in_tests_or_docs"] = all(e["test_or_docs"] for e in row["evidence"])
            row["typically_receives"], row["lighter_alternative"] = info["typically_receives"], info["lighter_alternative"]
            row["status"] = "confirm"
            rows.append(row)
        return sorted(rows, key=lambda r: (r["only_in_tests_or_docs"], r["category"] == "unknown", STRENGTH.index(r["strongest_evidence"]),
                                           r["category"], r["vendor"].lower()))


def blank(match):
    return re.sub(r"[^\n]", " ", match.group(0))


def without_links_and_comments(text, suffix):
    """Removes what does not contact anybody: ordinary links, comments, meta tags, structured data."""
    text = re.sub(r"<!--.*?-->", blank, text, flags=re.S)
    text = re.sub(r"<script[^>]+application/ld\+json[^>]*>.*?</script>", blank, text, flags=re.S | re.I)
    text = re.sub(r"<(?:a|Link|NextLink|NuxtLink|area)\b(?:[^>\"'{]|\"[^\"]*\"|'[^']*'|\{[^{}]*\})*>", blank, text)
    text = re.sub(r"<meta\b(?![^>]*http-equiv)[^>]*>", blank, text, flags=re.I)
    text = re.sub(r"<link\b[^>]*\brel\s*=\s*[\"']?(?:canonical|alternate|me|author|license|profile)\b[^>]*>", blank, text, flags=re.I)
    if suffix not in {".html", ".htm"}:
        text = re.sub(r"^[ \t]*/\*.*?\*/", blank, text, flags=re.S | re.M)
        text = re.sub(r"\{/\*.*?\*/\}", blank, text, flags=re.S)
        marks = r"#|--" if suffix in {".py", ".rb", ".yml", ".yaml", ".toml", ".tf", ".conf", ".ini", ".properties", ".ex", ".exs", ""} else r"//|\*(?!\.)"
        text = re.sub(rf"^[ \t]*(?:{marks}).*$", blank, text, flags=re.M)
    return text


def line_of(text, position):
    return text.count("\n", 0, position) + 1


def read(path, limit=MAX_BYTES):
    try:
        if os.path.islink(path) or os.path.getsize(path) > limit:
            return None
        with open(path, encoding="utf-8", errors="replace") as handle:
            return handle.read()
    except OSError:
        return None


def scan_text(found, text, where, suffix, strength="used in code"):
    clean = without_links_and_comments(text, suffix)
    markup = suffix in {".html", ".htm", ".php", ".phtml", ".liquid", ".twig", ".erb", ".cshtml", ".njk", ".hbs", ".ejs", ".astro"}
    policy = list(CSP.finditer(clean)) if re.search(r"Content-Security-Policy|script-src|connect-src", clean, re.I) else []
    for match in URL.finditer(clean):
        if any(d.start(1) <= match.start() < d.end(1) for d in policy):
            continue
        loads = bool(LOADS.search(clean[max(0, match.start() - 400):match.start()]))
        kind = strength if strength != "used in code" else ("loaded in page" if loads and markup else "used in code")
        host = match.group(1).lower()
        if kind == "used in code" and suffix in {".json", ".xml", ".plist"} and host in {registrable(host), "www." + registrable(host)}:
            kind = "link in a data file"  # a home page or article, not an API address
        found.host(host, match.group(2), where, line_of(clean, match.start()), kind, loads)
    for vendor in found.table["vendors"]:
        if "code" in vendor:
            match = vendor["code"].search(clean)
            if match:
                kind = "loaded in page" if strength == "loaded in page" else "used in code"
                found.add(vendor["name"], vendor["category"], where, line_of(clean, match.start()), kind, "code pattern")
    for match in ENV_IN_CODE.finditer(clean):
        found.variable(match.group(1), where, line_of(clean, match.start()))
    for directive in policy:
        for host in CSP_HOST.finditer(directive.group(1)):
            found.host(host.group(2), host.group(3), where, line_of(clean, directive.start(1) + host.start()), "allowed by policy header", True)


def scan_env_file(found, text, where):
    for number, line in enumerate(text.splitlines(), 1):
        match = ENV_LINE.match(line)
        if match:
            found.variable(match.group(1), where, number)


def scan_manifest(found, name, text, where):
    if name in {"package.json", "composer.json"}:
        try:
            data = json.loads(text)
        except ValueError:
            data = {}
        sections = ("dependencies", "devDependencies", "optionalDependencies", "peerDependencies", "require", "require-dev")
        for section in sections:
            block = data.get(section) if isinstance(data, dict) else None
            for package in block if isinstance(block, dict) else []:
                position = text.find(json.dumps(package), max(0, text.find(f'"{section}"')))
                found.package(package, where, line_of(text, max(0, position)), "dependency")
        return
    for number, line in enumerate(text.splitlines(), 1):
        line = re.sub(r"(?:^|\s)(?:#|//).*$|<!--.*?-->", "", line)
        if re.match(r"\s*(?:name|description|version|authors?|module|homepage|repository)\b\s*[=:]?\s*[\"'\w]", line, re.I) and "implementation" not in line:
            continue
        for token in set(re.findall(r"[@A-Za-z0-9][A-Za-z0-9_.:/@-]*", line)):
            token = token.strip(".:-")
            found.package(re.split(r"(?<=.)@|:(?=\d)", token)[0], where, number, "dependency")


def scan_lockfile(found, text, where):
    for number, line in enumerate(text.splitlines(), 1):
        for token in set(re.findall(r"[@A-Za-z0-9][A-Za-z0-9_./@-]*", line[:400])):
            token = token.split("node_modules/")[-1]
            token = re.split(r"(?<=.)@", token, maxsplit=1)[0]
            if token not in {"integrity", "resolved", "version"}:
                found.package(token, where, number, "lockfile only")


def is_env_file(name):
    return name == ".env" or name.startswith(".env.") or name.endswith(".env") or name in {"env.example", "env.sample", ".envrc", ".dev.vars"}


def scan_folder(found, root, max_files):
    stats = {"files_read": 0, "skipped_large": 0, "stopped_at_limit": False, "lockfiles": 0}
    known_files = {f: v for v in found.table["vendors"] for f in v.get("files", [])}
    single = os.path.isfile(root)
    base = os.path.dirname(root) if single else root
    walker = [(base, [], [os.path.basename(root)])] if single else os.walk(root)
    for folder, dirs, names in walker:
        place = folder.replace(os.sep, "/")
        if re.search(r"(?:^|/)(?:wp-content|mu-plugins|web/app|app)/plugins$|/wp-content/mu-plugins$", place) or (
                not single and place.rstrip("/").endswith("plugins") and folder == root):
            entries = [d for d in dirs] + [n[:-4] for n in names if n.endswith(".php") and n not in {"index.php", "hello.php"}]
            for slug in sorted(entries):
                vendor = found.plugins.get(slug)
                where = os.path.relpath(os.path.join(folder, slug), base).replace(os.sep, "/")
                if vendor:
                    found.add(vendor["name"], vendor["category"], where, 0, "plug-in installed", f"WordPress plug-in {slug}")
                else:
                    found.add(f"Unknown WordPress plug-in {slug}", "unknown", where, 0, "plug-in installed", f"WordPress plug-in {slug}")
            dirs[:] = []
            continue
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not os.path.islink(os.path.join(folder, d))
                         and (not d.startswith(".") or d in {".github", ".vercel", ".well-known"}))
        for name in sorted(names):
            path = os.path.join(folder, name)
            where = os.path.relpath(path, base).replace(os.sep, "/")
            suffix = os.path.splitext(name)[1].lower()
            for known, vendor in known_files.items():
                if where == known or where.endswith("/" + known):
                    found.add(vendor["name"], vendor["category"], where, 1, "configured", f"file {name}")
            manifest = name in MANIFESTS or suffix in {".csproj", ".fsproj", ".gemspec"} or re.fullmatch(r"requirements[\w.-]*\.(?:txt|in)", name)
            wanted = manifest or name in LOCKFILES or is_env_file(name) or suffix in CODE or suffix in CONFIG or name in CONFIG_NAMES
            if not wanted:
                continue
            if stats["files_read"] >= max_files:
                stats["stopped_at_limit"] = True
                return stats
            text = read(path, MAX_LOCK_BYTES if name in LOCKFILES else MAX_BYTES)
            if text is None:
                stats["skipped_large"] += 1
                continue
            stats["files_read"] += 1
            if name in LOCKFILES:
                stats["lockfiles"] += 1
                scan_lockfile(found, text, where)
            elif is_env_file(name):
                scan_env_file(found, text, where)
            elif manifest:
                scan_manifest(found, name, text, where)
            else:
                scan_text(found, text, where, suffix)
                if suffix in {".yml", ".yaml", ".toml", ".tf"} or name == "Dockerfile":
                    scan_env_file(found, re.sub(r"(?m)^\s*(?:ENV|ARG)\s+", "", text), where)
    return stats


def scan_har(found, path):
    try:
        with open(path, encoding="utf-8", errors="replace") as handle:
            entries = json.load(handle)["log"]["entries"]
        first = urlsplit(entries[0]["request"]["url"]).hostname or ""
    except (OSError, ValueError, KeyError, IndexError, TypeError) as error:
        raise SystemExit(f"{path}: cannot read this as a HAR recording ({type(error).__name__})")
    if not found.site:
        found.site = registrable(first)
    for number, entry in enumerate(entries, 1):
        address = urlsplit(entry.get("request", {}).get("url", ""))
        if address.scheme in {"http", "https", "ws", "wss"} and address.hostname:
            found.host(address.hostname, address.path, os.path.basename(path), number, "contacted", True)
    return len(entries)


def cell(value):
    return str(value).replace("|", "\\|").replace("\n", " ")


def markdown(report):
    rows = report["vendors"]
    out = ["# Likely recipients of personal data", "",
           "Found by pattern. Every row has the status **confirm**: check that it is in use, what it really receives, the legal entity, the country,",
           "the role and the contract, then copy it into the vendor register. The columns on data and alternatives are typical for the category, not facts",
           "about this product. A line number in a HAR is the number of the request.", ""]
    if not rows:
        return "\n".join(out + ["No known service found. That is not proof that there is none: see the limits below.", ""] + limits(report))
    for title, chosen in (("Known services", [r for r in rows if r["category"] != "unknown" and not r["only_in_tests_or_docs"] and r["strongest_evidence"] != STRENGTH[-1]]),
                          ("Only linked from a data file, probably not in use", [r for r in rows if r["category"] != "unknown" and not r["only_in_tests_or_docs"] and r["strongest_evidence"] == STRENGTH[-1]]),
                          ("Unknown: look these up", [r for r in rows if r["category"] == "unknown" and not r["only_in_tests_or_docs"]]),
                          ("Seen only in tests, examples or documentation", [r for r in rows if r["only_in_tests_or_docs"]])):
        if not chosen:
            continue
        out += [f"## {title}", "", "| Service | Category | Strongest evidence | Where | Typically receives | Lighter alternative | Status |", "|---|---|---|---|---|---|---|"]
        for row in chosen:
            places = [f"`{cell(e['file'])}{':' + str(e['line']) if e['line'] else ''}` ({cell(e['match'])})" for e in row["evidence"][:4]]
            if len(row["evidence"]) > 4:
                places.append(f"and {len(row['evidence']) - 4} more")
            out.append(f"| {cell(row['vendor'])} | {row['category']} | {row['strongest_evidence']} | {'; '.join(places)} | "
                       f"{cell(row['typically_receives'])} | {cell(row['lighter_alternative'])} | confirm |")
        out.append("")
    return "\n".join(out + limits(report))


def limits(report):
    out = ["## What this scan cannot see", "",
           "- Tools used outside the code: mailbox, CRM, spreadsheets, accounting, chat, AI assistants, call recorders. Ask, and read the invoices.",
           "- Scripts loaded by a tag manager or by another script, and server-side forwarding. Record a HAR for the first; read the settings for the second.",
           "- What is behind a site builder, a mobile SDK's own SDKs, or a WordPress plug-in's code.",
           "- Whether a dependency is used, what is sent, the region, the contract. \"lockfile only\" usually means another package brought it along.", ""]
    scan = report["scan"]
    if scan.get("stopped_at_limit"):
        out += ["**The scan stopped at the file limit: raise --max-files.**", ""]
    out.append("Read: " + ", ".join(f"{value} {key.replace('_', ' ')}" for key, value in scan.items() if value and key != "stopped_at_limit") + ".")
    return out + [""]


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", nargs="?", help="repository, folder or file to read")
    parser.add_argument("--page", action="append", default=[], help="page saved from the browser as HTML (may be repeated)")
    parser.add_argument("--har", action="append", default=[], help="HAR recording of a page load (may be repeated)")
    parser.add_argument("--site", default="", help="the product's own domain, so that it is not listed as an outside company")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    parser.add_argument("--no-lockfiles", action="store_true", help="leave out services seen only in lockfiles")
    parser.add_argument("--max-files", type=int, default=20000, help="stop after this many files (default 20000)")
    parser.add_argument("--out", help="write the report to this file instead of the screen")
    args = parser.parse_args()
    if not (args.path or args.page or args.har):
        parser.error("give a PATH, --page or --har")
    site = registrable(urlsplit(args.site if "//" in args.site else "//" + args.site).hostname or "") if args.site else ""
    found = Findings(load_signatures(), site)
    scan = {}
    if args.path:
        path = os.path.abspath(args.path)
        if not os.path.exists(path):
            raise SystemExit(f"{args.path}: no such file or folder")
        scan = scan_folder(found, path, args.max_files)
    if args.har:
        scan["requests_in_har"] = sum(scan_har(found, har) for har in args.har)
    for page in args.page:
        text = read(page, MAX_LOCK_BYTES)
        if text is None:
            raise SystemExit(f"{page}: cannot read this page")
        scan_text(found, text, os.path.basename(page), ".html", "loaded in page")
        scan["pages"] = scan.get("pages", 0) + 1
    vendors = found.result()
    if args.no_lockfiles:
        vendors = [v for v in vendors if v["strongest_evidence"] != "lockfile only"]
    report = {"note": "Pattern matches. Confirm every row before it enters the vendor register.", "site": found.site or None, "scan": scan, "vendors": vendors}
    text = json.dumps(report, indent=2, ensure_ascii=False) if args.format == "json" else markdown(report)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
        print(f"written to {args.out}: {len(vendors)} rows to confirm")
    else:
        print(text)


if __name__ == "__main__":
    main()
