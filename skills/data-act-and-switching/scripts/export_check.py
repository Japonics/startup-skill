#!/usr/bin/env python3
"""Checks an export folder against the list of data a customer must get.

    python3 scripts/export_check.py start export-spec.json
    python3 scripts/export_check.py check ./export export-spec.json
    python3 scripts/export_check.py check ./export export-spec.json --manifest manifest.json

Use it in both roles: as a provider, before you promise in a contract that an
export is complete; as a customer, before you let a vendor delete the original.

For each category it looks whether files are there, whether they open, whether the
format is open and machine-readable, whether the named fields exist, whether the
number of records fits, and whether rows of another customer slipped in. It cannot
know what the vendor left out of your list. Reads only, offline, nothing is
unpacked or run. Standard library only, Python 3.9+.
"""
import argparse
import csv
import fnmatch
import hashlib
import io
import json
import os
import sys
import xml.etree.ElementTree as ElementTree

DATA = {"csv", "tsv", "json", "jsonl", "ndjson", "xml", "geojson", "parquet", "avro", "sqlite", "sqlite3", "yaml", "yml",
        "ics", "vcf", "eml", "mbox", "gpx", "kml", "sql"}
MEDIA = {"pdf", "png", "jpg", "jpeg", "gif", "webp", "svg", "tif", "tiff", "mp4", "webm", "mp3", "wav", "ogg", "flac",
         "txt", "md", "html", "htm", "docx", "xlsx", "pptx", "odt", "ods", "odp", "epub"}
CLOSED = {"bak": "backup of one database product", "mdf": "database file of one product", "dmp": "dump of one product", "dump": "dump of one product",
          "pkl": "Python only, and unsafe to open", "pickle": "Python only, and unsafe to open", "mdb": "old Access", "accdb": "Access",
          "xls": "old Excel", "doc": "old Word", "ppt": "old PowerPoint", "psd": "one program", "ai": "one program", "fig": "one program",
          "sketch": "one program", "sav": "one program", "dat": "says nothing about its structure", "bin": "says nothing about its structure"}
ARCHIVES = {"zip", "gz", "tgz", "tar", "7z", "rar", "bz2", "xz"}
MAGIC = {"parquet": b"PAR1", "avro": b"Obj\x01", "sqlite": b"SQLite format 3\x00", "sqlite3": b"SQLite format 3\x00", "pdf": b"%PDF-",
         "png": b"\x89PNG", "docx": b"PK", "xlsx": b"PK", "pptx": b"PK", "odt": b"PK", "ods": b"PK", "jpg": b"\xff\xd8", "jpeg": b"\xff\xd8"}
KEYS = {"name", "kind", "files", "required", "fields", "records", "only", "references", "note"}
PARSE_LIMIT = 200 * 1024 * 1024

EXAMPLE = {
    "_note": "One entry for each category of data in the contract annex. files: patterns inside the export folder. kind: data (must be machine-readable), "
             "file (documents and media the customer uploaded), asset (settings, templates, code). fields: names each record must have. records: number the "
             "product shows, or null. only: every record must have this value, to find rows of other customers. references: a field that names a file, and the folder where it must be.",
    "categories": [
        {"name": "Contacts", "kind": "data", "files": ["contacts*.csv"], "required": True, "fields": ["id", "email", "created_at"], "records": None, "only": {"account_id": "A-1"}},
        {"name": "Invoices", "kind": "data", "files": ["invoices/*.json"], "required": True, "fields": ["number", "total", "currency", "pdf"], "records": None, "references": {"field": "pdf", "folder": "files"}},
        {"name": "Uploaded files", "kind": "file", "files": ["files/*"], "required": True},
        {"name": "Settings and templates", "kind": "asset", "files": ["settings.json"], "required": False},
    ],
}


def stop(text):
    sys.exit("Error: " + text)


def load_spec(path):
    try:
        with open(path, encoding="utf-8") as handle:
            spec = json.load(handle)
    except (OSError, ValueError) as error:
        stop(f"cannot read {path}: {error}")
    items = spec.get("categories") if isinstance(spec, dict) else None
    if not isinstance(items, list) or not items:
        stop("the list needs 'categories' with at least one entry")
    for number, item in enumerate(items, 1):
        if not isinstance(item, dict) or not isinstance(item.get("name"), str) or not item["name"].strip():
            stop(f"category {number} needs a name")
        where = f"category '{item['name']}'"
        extra = set(item) - KEYS
        if extra:
            stop(f"{where}: unknown keys {', '.join(sorted(extra))}")
        if item.get("kind", "data") not in ("data", "file", "asset"):
            stop(f"{where}: kind must be data, file or asset")
        files = item.get("files")
        if not isinstance(files, list) or not files or not all(isinstance(f, str) and f for f in files):
            stop(f"{where}: files must be a list of patterns")
        if not isinstance(item.get("fields", []), list):
            stop(f"{where}: fields must be a list")
        count = item.get("records")
        if count is not None and (isinstance(count, bool) or not isinstance(count, int) or count < 0):
            stop(f"{where}: records must be a whole number or null")
        if not isinstance(item.get("only", {}), dict):
            stop(f"{where}: only must be an object such as {{\"account_id\": \"A-1\"}}")
        refs = item.get("references")
        if refs is not None and (not isinstance(refs, dict) or not refs.get("field") or not isinstance(refs.get("folder"), str)):
            stop(f"{where}: references needs field and folder")
    return items


def listing(root):
    found = []
    for folder, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if not os.path.islink(os.path.join(folder, d)))
        for name in sorted(files):
            path = os.path.join(folder, name)
            found.append((os.path.relpath(path, root).replace(os.sep, "/"), path))
    return found


def kind_of(name):
    return name.rsplit(".", 1)[-1].lower() if "." in name.rsplit("/", 1)[-1] else ""


def matches(name, pattern):
    return fnmatch.fnmatch(name, pattern) if "/" in pattern else fnmatch.fnmatch(name.rsplit("/", 1)[-1], pattern) and "/" not in name


def records_in(data):
    if isinstance(data, list):
        return [r for r in data if isinstance(r, dict)], len(data)
    if isinstance(data, dict):
        lists = [v for v in data.values() if isinstance(v, list) and v and all(isinstance(r, dict) for r in v)]
        if len(lists) == 1:
            return lists[0], len(lists[0])
        return [data], 1
    return [], 0


def read(path, extension):
    """Returns records (or None if the content was not parsed), their number (or None) and a problem."""
    size = os.path.getsize(path)
    if size == 0:
        return None, None, "is empty"
    if extension in MAGIC:
        with open(path, "rb") as handle:
            if not handle.read(20).startswith(MAGIC[extension]):
                return None, None, f"does not look like {extension}: damaged or renamed"
        return None, None, None
    if extension not in ("csv", "tsv", "json", "geojson", "jsonl", "ndjson", "xml"):
        return None, None, None
    if size > PARSE_LIMIT:
        return None, None, None
    try:
        with open(path, encoding="utf-8-sig", newline="") as handle:
            text = handle.read()
    except UnicodeDecodeError:
        return None, None, "is not UTF-8: letters such as ł, ü or é may be lost"
    try:
        if extension in ("csv", "tsv"):
            csv.field_size_limit(10 * 1024 * 1024)
            mark = "\t" if extension == "tsv" else ","
            head = text.split("\n", 1)[0]
            if extension == "csv" and head.count(";") > head.count(","):
                mark = ";"
            reader = csv.DictReader(io.StringIO(text), delimiter=mark, strict=True)
            rows = list(reader)
            if not reader.fieldnames:
                return None, None, "has no header row"
            uneven = [i for i, row in enumerate(rows, 2) if None in row or None in row.values()]
            if uneven:
                return rows, len(rows), f"has rows with a wrong number of columns, first near line {uneven[0]}"
            if not rows:
                return [dict.fromkeys(reader.fieldnames)], 0, None
            return rows, len(rows), None
        if extension in ("json", "geojson"):
            rows, count = records_in(json.loads(text))
            return rows, count, None
        if extension in ("jsonl", "ndjson"):
            rows = [json.loads(line) for line in text.splitlines() if line.strip()]
            return [r for r in rows if isinstance(r, dict)], len(rows), None
        if "<!DOCTYPE" in text or "<!ENTITY" in text:
            return None, None, "has a document type definition and was not opened for safety: look at it by hand"
        ElementTree.fromstring(text)
        return None, None, None
    except (ValueError, csv.Error, ElementTree.ParseError, RecursionError) as error:
        return None, None, f"cannot be read as {extension}: {str(error)[:120]}"


def check(root, items):
    files = listing(root)
    names = {name for name, _ in files}
    used, results, errors, warnings = set(), [], [], []
    for item in items:
        label, kind = item["name"], item.get("kind", "data")
        required = item.get("required", True)
        hits = [(n, p) for n, p in files if any(matches(n, pattern) for pattern in item["files"])]
        used.update(n for n, _ in hits)
        row = {"category": label, "files": len(hits), "records": None, "state": "ok"}
        results.append(row)
        start = len(errors)
        if not hits:
            (errors if required else warnings).append(f"{label}: no file found ({', '.join(item['files'])})")
            row["state"] = "MISSING" if required else "absent, optional"
            continue
        total, counted = 0, True
        for name, path in hits:
            extension = kind_of(name)
            if extension in ARCHIVES:
                errors.append(f"{label}: {name} is packed. Unpack it and check again")
                counted = False
                continue
            if extension in CLOSED:
                errors.append(f"{label}: {name} is not an open format ({CLOSED[extension]})")
                counted = False
                continue
            if kind == "data" and extension in MEDIA:
                errors.append(f"{label}: {name} is readable for people, not machine-readable data")
                counted = False
                continue
            if extension not in DATA and extension not in MEDIA and extension:
                warnings.append(f"{label}: {name}: unknown format, ask which program opens it")
            elif not extension:
                warnings.append(f"{label}: {name} has no ending: format unknown")
            if extension == "sql":
                warnings.append(f"{label}: {name}: SQL text, note for which database and version it is written")
            rows, count, problem = read(path, extension)
            if problem:
                errors.append(f"{label}: {name} {problem}")
            if count is None:
                counted = False
            else:
                total += count
            if kind == "file":
                continue
            if rows is None:
                if item.get("fields") or item.get("only"):
                    warnings.append(f"{label}: {name}: fields not checked, open it by hand")
                continue
            keys = set().union(*(set(r) for r in rows)) if rows else set()
            missing = [f for f in item.get("fields", []) if f not in keys]
            if missing and (rows or count == 0):
                errors.append(f"{label}: {name} has no field {', '.join(missing)}")
            for field, value in item.get("only", {}).items():
                foreign = [r for r in rows if count and str(r.get(field)) != str(value)]
                if foreign:
                    errors.append(f"{label}: {name}: {len(foreign)} record(s) with another {field}. Stop: possibly data of another customer")
            refs = item.get("references")
            if refs and count:
                folder = refs["folder"].strip("/")
                lost = []
                for r in rows:
                    value = r.get(refs["field"])
                    if value and f"{folder}/{str(value).lstrip('/')}".lstrip("/") not in names and str(value).lstrip("/") not in names:
                        lost.append(str(value))
                if lost:
                    errors.append(f"{label}: {name}: {len(lost)} named file(s) are not in the export, for example {lost[0]}")
        if kind == "file":
            row["records"] = len(hits)
            counted, total = True, len(hits)
        elif counted:
            row["records"] = total
        expected = item.get("records")
        if expected is not None:
            if not counted:
                warnings.append(f"{label}: number of records not checked, expected {expected}")
            elif total != expected:
                errors.append(f"{label}: {total} records, expected {expected}")
        elif kind == "data":
            warnings.append(f"{label}: no expected number given. Take it from the product's own counter")
        if len(errors) > start:
            row["state"] = "PROBLEM"
    rest = [n for n in names if n not in used]
    documents = [n for n in rest if any(word in n.lower() for word in ("readme", "schema", "dictionary", "format", "manifest", "checksum"))]
    if not documents:
        warnings.append("No description of the format found (README, schema or data dictionary). Without it another provider has to guess")
    for name in sorted(set(rest) - set(documents)):
        warnings.append(f"File in no category: {name}. Add it to the list or ask what it is")
    return results, errors, warnings, files


def manifest(files):
    result = []
    for name, path in files:
        digest = hashlib.sha256()
        with open(path, "rb") as handle:
            for block in iter(lambda: handle.read(1024 * 1024), b""):
                digest.update(block)
        result.append({"file": name, "bytes": os.path.getsize(path), "sha256": digest.hexdigest()})
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("start", help="write an example list to change")
    p.add_argument("spec")
    p = sub.add_parser("check", help="check a folder against the list")
    p.add_argument("folder")
    p.add_argument("spec")
    p.add_argument("--json", action="store_true", help="machine-readable result")
    p.add_argument("--manifest", help="also write names, sizes and SHA-256 of all files to this JSON file")
    args = parser.parse_args()
    if args.command == "start":
        if os.path.exists(args.spec):
            stop(f"{args.spec} exists")
        folder = os.path.dirname(args.spec)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(args.spec, "w", encoding="utf-8") as handle:
            json.dump(EXAMPLE, handle, indent=2, ensure_ascii=False)
            handle.write("\n")
        print(f"Wrote {args.spec}. Replace the example categories with those of the contract.")
        return
    if not os.path.isdir(args.folder):
        stop(f"{args.folder} is not a folder")
    items = load_spec(args.spec)
    results, errors, warnings, files = check(args.folder, items)
    if args.manifest:
        if os.path.exists(args.manifest):
            stop(f"{args.manifest} exists")
        with open(args.manifest, "w", encoding="utf-8") as handle:
            json.dump(manifest(files), handle, indent=2, ensure_ascii=False)
            handle.write("\n")
    if args.json:
        print(json.dumps({"categories": results, "errors": errors, "warnings": warnings}, indent=2, ensure_ascii=False))
    else:
        width = max(len(r["category"]) for r in results)
        for r in results:
            count = "not counted" if r["records"] is None else str(r["records"])
            print(f"{r['category']:<{width}}  files {r['files']:>5}  records {count:>11}  {r['state']}")
        for line in errors:
            print("ERROR   " + line)
        for line in warnings:
            print("warning " + line)
        print("Complete against this list. The list itself is yours to check." if not errors else f"{len(errors)} problem(s): do not delete the original.")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
