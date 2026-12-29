#!/usr/bin/env python3
"""Turns a contract or policy template into a document: Markdown, and on request HTML, PDF or Word.

    python3 scripts/document.py start   assets/nda.html startup/contracts/acme-nda.json
    python3 scripts/document.py fields  assets/nda.html
    python3 scripts/document.py check   assets/nda.html startup/contracts/acme-nda.json
    python3 scripts/document.py render  assets/nda.html startup/contracts/acme-nda.json --out startup/contracts/acme-nda --md
    python3 scripts/document.py render  assets/nda.html --out nda-blank --md
    python3 scripts/document.py render  assets/nda.html startup/contracts/acme-nda.json --out startup/contracts/acme-nda --pdf
    python3 scripts/document.py render  startup/legal/terms.md --out startup/legal/terms --pdf
    python3 scripts/document.py compare startup/contracts/acme-nda.html returned-by-customer.docx
    python3 scripts/document.py doctor

start    writes a JSON file with every field and decision of the template, for you to fill in
fields   lists the fields and decisions with their meaning
check    says what is missing, undecided or broken; exit code 1 if anything is
render   writes the document: --md Markdown (without a data file: the blank template), --pdf, --docx; HTML
         comes with PDF and Word, and alone when nothing is chosen. A draft stays marked as a draft. --final refuses while a field is empty,
         a decision is open or nobody is named as the reviewer
compare  shows what changed between two versions (.html .docx .md .txt .pdf), tracked in Word or not
doctor   says which PDF engine this computer has

The contract text stays in the template, the facts of the deal in the JSON file, the look in this script.
Nothing is sent anywhere: templates with scripts or external files are refused and the browser that
prints the PDF gets no network. Python 3.9+, standard library only. A PDF needs Chrome, Chromium, Edge or Brave,
or WeasyPrint, or LibreOffice; without any of them open the HTML and print it to PDF.
"""
import argparse
import base64
import difflib
import hashlib
import html
import io
import json
import mimetypes
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree
from xml.sax.saxutils import escape as xml_escape

VOID = {"br", "hr", "img", "meta", "link", "input", "col", "wbr"}
BLOCKS = {"h1", "h2", "h3", "h4", "p", "li", "dt", "dd", "pre", "table", "hr"}
CONTAINERS = {"html", "body", "main", "header", "footer", "section", "article", "div", "aside", "blockquote",
              "ol", "ul", "dl", "tbody", "thead", "tfoot", "figure"}
FORBIDDEN = {"script", "iframe", "object", "embed", "style", "link", "form", "base", "svg", "video", "audio", "source"}
NOT_XML = re.compile("[^\t\n\r -\uD7FF\uE000-\uFFFD\U00010000-\U0010FFFF]")
PLACEHOLDER = re.compile(r"\{\{\s*([A-Za-z_.][A-Za-z0-9_.]*)\s*(?:\|([^}]*))?\}\}")
WORDS = {
    "en": {"draft": "DRAFT", "status": "Draft. Not reviewed by a {who}. Do not publish, sign or file before review.",
           "lawyer": "lawyer", "accountant": "accountant", "both": "lawyer and an accountant", "annex": "Annex",
           "option": "Option", "notes": "INTERNAL COPY WITH NOTES. Do not send to the other side.", "page": "Page"},
    "pl": {"draft": "PROJEKT", "status": "Projekt. Wymaga sprawdzenia: {who}. Do tego czasu nie publikuj, nie podpisuj i nie składaj.",
           "lawyer": "prawnik", "accountant": "księgowość", "both": "prawnik i księgowość", "annex": "Załącznik nr",
           "option": "Wariant", "notes": "WERSJA WEWNĘTRZNA Z UWAGAMI. Nie wysyłaj drugiej stronie.", "page": "Strona"},
    "de": {"draft": "ENTWURF", "status": "Entwurf. Noch zu prüfen durch: {who}. Bis dahin nicht veröffentlichen, unterschreiben oder einreichen.",
           "lawyer": "Rechtsanwalt oder Rechtsanwältin", "accountant": "Steuerberatung", "both": "Rechtsanwalt oder Rechtsanwältin und Steuerberatung",
           "annex": "Anlage", "option": "Variante", "notes": "INTERNE FASSUNG MIT ANMERKUNGEN. Nicht an die andere Seite senden.", "page": "Seite"},
    "fr": {"draft": "PROJET", "status": "Projet. À faire vérifier par : {who}. Ne pas publier, signer ni déposer avant.",
           "lawyer": "un avocat ou une avocate", "accountant": "un expert-comptable", "both": "un avocat et un expert-comptable",
           "annex": "Annexe", "option": "Variante", "notes": "VERSION INTERNE ANNOTÉE. Ne pas envoyer à l'autre partie.", "page": "Page"},
    "nl": {"draft": "CONCEPT", "status": "Concept. Nog te controleren door: {who}. Niet publiceren, tekenen of indienen vóór controle.",
           "lawyer": "een advocaat of jurist", "accountant": "een accountant", "both": "een advocaat of jurist en een accountant",
           "annex": "Bijlage", "option": "Variant", "notes": "INTERNE VERSIE MET OPMERKINGEN. Niet naar de andere partij sturen.", "page": "Pagina"},
    "et": {"draft": "MUSTAND", "status": "Mustand. Vajab kontrolli: {who}. Enne seda ära avalda, allkirjasta ega esita.",
           "lawyer": "jurist", "accountant": "raamatupidaja", "both": "jurist ja raamatupidaja", "annex": "Lisa",
           "option": "Variant", "notes": "SISEMINE VERSIOON MÄRKUSTEGA. Ära saada teisele poolele.", "page": "Lk"},
}
DRAFTS = "|".join(["draft", *(w["draft"].lower() for w in WORDS.values() if w["draft"] != "DRAFT")])  # draft|projekt|entwurf|...
CSS = """
:root { --accent: #1d3a5f; --ink: #16181d; --soft: #5b6270; --line: #c9ced6; --tint: #f3f5f8; }
* { box-sizing: border-box; }
html { font: 10.5pt/1.5 "Source Serif 4", Georgia, "Times New Roman", "Liberation Serif", serif; color: var(--ink); background: #fff; }
body { margin: 0; overflow-wrap: break-word; hyphens: manual; }
h1, h2, h3, h4, th, .status, .meta, .tag, .running { font-family: "Inter", "Helvetica Neue", Arial, "Liberation Sans", sans-serif; }
h1 { font-size: 19pt; line-height: 1.2; margin: 0 0 4mm; color: var(--accent); }
h2 { font-size: 11.5pt; line-height: 1.3; margin: 7mm 0 2mm; color: var(--accent); break-after: avoid; }
h3, h4 { font-size: 10.5pt; margin: 4mm 0 1mm; break-after: avoid; }
p { margin: 0 0 2.4mm; orphans: 3; widows: 3; }
.logo { max-height: 14mm; max-width: 60mm; margin: 0 0 6mm; display: block; }
.meta { color: var(--soft); font-size: 9pt; }
section.clause > p.numbered { padding-left: 11mm; position: relative; }
section.clause > p.numbered > .num { position: absolute; left: 0; color: var(--soft); font-variant-numeric: tabular-nums; }
section.clause > h2 > .num { display: inline-block; min-width: 11mm; }
section.clause > ol, section.clause > ul { margin-left: 11mm; }
section.annex { break-before: page; }
ol, ul { margin: 0 0 2.4mm; padding: 0; list-style: none; }
li { position: relative; min-height: 1.5em; padding-left: 8mm; margin: 0 0 1.4mm; }
li > .num { position: absolute; left: 0; color: var(--soft); }
p:has(+ table), p:has(+ ol), p:has(+ ul) { break-after: avoid; }
table { width: 100%; border-collapse: collapse; margin: 2mm 0 5mm; font-size: 9.5pt; }
th, td { text-align: left; vertical-align: top; padding: 1.8mm 2.4mm; border: .3mm solid var(--line); }
th { background: var(--tint); font-size: 8.5pt; }
thead { display: table-header-group; }
tr { break-inside: avoid; }
section:has(+ table.signatures), section:has(+ table.signatures) > p:last-of-type { break-after: avoid; }
table.signatures { margin-top: 10mm; break-inside: avoid; }
table.signatures td, table.signatures th { border: 0; background: none; padding: 0 8mm 3mm 0; width: 50%; }
.blank { display: inline-block; min-width: 55mm; border-bottom: .3mm solid var(--ink); height: 1.1em; }
blockquote { margin: 0 0 3mm; padding: 1mm 0 1mm 5mm; border-left: 1mm solid var(--line); }
code, pre { font: 9pt/1.45 "JetBrains Mono", Menlo, Consolas, monospace; }
pre { white-space: pre-wrap; background: var(--tint); padding: 3mm; }
a { color: inherit; }
hr { border: 0; border-top: .3mm solid var(--line); margin: 6mm 0; }
.status { border: .4mm solid #a3341f; color: #8a2a18; padding: 2.4mm 3.2mm; font-size: 9pt; font-weight: 600; margin: 0 0 6mm; }
.watermark { position: fixed; inset: 0; display: flex; align-items: center; justify-content: center; pointer-events: none; z-index: 9;
  font: 700 92pt/1 Arial, sans-serif; letter-spacing: .06em; color: rgba(163, 52, 31, .07); transform: rotate(-32deg); }
.gap { background: #ffe9a8; color: #573d00; padding: 0 1mm; font-style: normal; }
.undecided { outline: .3mm dashed #a3741f; outline-offset: .8mm; }
.tag { font-size: 7.5pt; font-weight: 600; color: #7a5200; background: #ffe9a8; padding: 0 1mm; margin-right: 1.5mm; }
aside.note { font: 8.8pt/1.45 Arial, sans-serif; background: #eef4ff; border-left: 1mm solid #3a68b0; padding: 2mm 3mm; margin: 0 0 3mm; color: #1f3557; }
@media screen { body { max-width: 190mm; margin: 0 auto; padding: 14mm 6mm 24mm; } }
@media (max-width: 640px) { table { display: block; overflow-x: auto; } }
@page { size: A4; margin: 22mm 21mm 20mm; }
"""


class Problem(Exception):
    pass


# ---------------------------------------------------------------- tree

class Node:
    def __init__(self, tag, attrs=None):
        self.tag, self.attrs, self.children = tag, dict(attrs or {}), []

    def has(self, name):
        return name in (self.attrs.get("class") or "").split()

    def add_class(self, name):
        if not self.has(name):
            self.attrs["class"] = f"{self.attrs.get('class') or ''} {name}".strip()

    def walk(self):
        yield self
        for child in self.children:
            if isinstance(child, Node):
                yield from child.walk()

    def text(self):
        return "".join(c if isinstance(c, str) else c.text() for c in self.children)

    def copy(self):
        twin = Node(self.tag, self.attrs)
        twin.children = [c if isinstance(c, str) else c.copy() for c in self.children]
        return twin

    def html(self):
        if self.tag == "#root":
            return "".join(html.escape(c, quote=False) if isinstance(c, str) else c.html() for c in self.children)
        attrs = "".join(f' {k}="{html.escape(str(v), quote=True)}"' if v is not None else f" {k}"
                        for k, v in self.attrs.items() if not k.startswith("data-"))
        if self.tag in VOID:
            return f"<{self.tag}{attrs}>"
        inner = "".join(html.escape(c, quote=False) if isinstance(c, str) else c.html() for c in self.children)
        return f"<{self.tag}{attrs}>{inner}</{self.tag}>"


class Builder(HTMLParser):
    AUTOCLOSE = {"p": {"p"}, "li": {"li"}, "tr": {"tr", "td", "th"}, "td": {"td", "th"}, "th": {"td", "th"}, "dt": {"dt", "dd"}, "dd": {"dt", "dd"}}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root")
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        while self.stack[-1].tag in self.AUTOCLOSE.get(tag, ()):
            self.stack.pop()
        node = Node(tag, attrs)
        self.stack[-1].children.append(node)
        if tag not in VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.stack[-1].children.append(Node(tag, attrs))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        for index in range(len(self.stack) - 1, 0, -1):
            if self.stack[index].tag == tag:
                del self.stack[index:]
                return

    def handle_data(self, data):
        self.stack[-1].children.append(data)


def parse_html(text):
    builder = Builder()
    builder.feed(text)
    builder.close()
    return builder.root


def find(root, tag):
    return next((n for n in root.walk() if n.tag == tag), None)


def el(tag, *children, **attrs):
    node = Node(tag, {k.rstrip("_"): v for k, v in attrs.items()})
    node.children = list(children)
    return node


# ---------------------------------------------------------------- markdown, for the documents other skills write

def inline_md(text):
    out = html.escape(text, quote=False)
    keep = []

    def store(match):
        keep.append(f"<code>{match.group(1)}</code>")
        return f"\0{len(keep) - 1}\0"
    out = re.sub(r"`([^`]+)`", store, out)
    out = re.sub(r"\[([^\]]+)\]\((https?:[^)\s]+|mailto:[^)\s]+|#[^)\s]*|[^)\s]+)\)",
                 lambda m: f'<a href="{m.group(2).replace(chr(34), "%22")}">{m.group(1)}</a>', out)
    out = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"(?<![\w*])\*(?!\s)([^*]+?)\*(?!\w)", r"<em>\1</em>", out)
    out = re.sub(r"(?<!\w)_(?!\s)([^_]+?)_(?!\w)", r"<em>\1</em>", out)
    out = re.sub(r"\[(?![ xX]?\]|\d+\])((?:[^\[\]\n]|\[[^\[\]\n]*\]){1,600})\](?!\()", r'<mark class="gap">[\1]</mark>', out)
    out = out.replace("&lt;br&gt;", "<br>")
    out = re.sub(r"&lt;(?!https?:|/)([^&\n]{2,80})&gt;", r'<mark class="gap">&lt;\1&gt;</mark>', out)
    out = out.replace("\\*", "*")
    return re.sub(r"\0(\d+)\0", lambda m: keep[int(m.group(1))], out)


def markdown(text):
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    lines, out, i = text.splitlines(), [], 0
    item = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$")

    def listing(start, indent):
        first = item.match(lines[start])
        tag, i, body = ("ol" if first.group(2)[0].isdigit() else "ul"), start, []
        begin = int(re.match(r"\d+", first.group(2)).group()) if tag == "ol" else 1
        while i < len(lines):
            match = item.match(lines[i])
            if match and len(match.group(1)) > indent and body:
                nested, i = listing(i, len(match.group(1)))
                body[-1] += nested
            elif match and len(match.group(1)) == indent and (match.group(2)[0].isdigit() == (tag == "ol")):
                content = re.sub(r"^\[([ xX])\]\s*", lambda m: "☐ " if m.group(1) == " " else "☑ ", match.group(3))
                body.append(inline_md(content))
                i += 1
            elif not match and lines[i].strip() and lines[i].startswith(" ") and body:
                body[-1] += " " + inline_md(lines[i].strip())
                i += 1
            elif not lines[i].strip() and i + 1 < len(lines) and item.match(lines[i + 1]) and len(item.match(lines[i + 1]).group(1)) >= indent:
                i += 1
            else:
                break
        return f'<{tag} class="plain" data-start="{begin}">' + "".join(f"<li>{b}</li>" for b in body) + f"</{tag}>", i

    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
        elif line.startswith("```"):
            end = next((j for j in range(i + 1, len(lines)) if lines[j].startswith("```")), len(lines))
            out.append(f"<pre>{html.escape(chr(10).join(lines[i + 1:end]))}</pre>")
            i = end + 1
        elif re.match(r"#{1,6}\s", line):
            level = min(len(line) - len(line.lstrip("#")), 4)
            out.append(f"<h{level}>{inline_md(line.lstrip('#').strip())}</h{level}>")
            i += 1
        elif re.match(r"^\s*([-*_])(\s*\1){2,}\s*$", line):
            out.append("<hr>")
            i += 1
        elif line.lstrip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|?[\s:|-]+\|[\s:|-]*$", lines[i + 1]):
            rows = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append([c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", lines[i].strip().strip("|"))])
                i += 1
            cells = lambda row, tag: "<tr>" + "".join(f"<{tag}>{inline_md(c)}</{tag}>" for c in row) + "</tr>"
            out.append("<table><thead>" + cells(rows[0], "th") + "</thead><tbody>" + "".join(cells(r, "td") for r in rows[2:]) + "</tbody></table>")
        elif line.startswith(">"):
            quote = []
            while i < len(lines) and lines[i].startswith(">"):
                quote.append(lines[i].lstrip("> ").strip())
                i += 1
            out.append("<blockquote>" + "".join(f"<p>{inline_md(p)}</p>" for p in "\n".join(quote).split("\n\n") if p.strip()) + "</blockquote>")
        elif item.match(line):
            block, i = listing(i, len(item.match(line).group(1)))
            out.append(block)
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not re.match(r"#{1,6}\s|```|>|\s*\|", lines[i]) and not (para and item.match(lines[i])):
                para.append(lines[i].strip())
                i += 1
            if not para:
                para, i = [line.strip()], i + 1
            out.append(f"<p>{inline_md(' '.join(para))}</p>")
    return parse_html("<html><head></head><body>" + "\n".join(out) + "</body></html>")


# ---------------------------------------------------------------- data

def lookup(data, key):
    value = data
    for part in key.split("."):
        if not isinstance(value, dict) or part not in value:
            return None
        value = value[part]
    return None if value == "" else value


def clauses_of(expression):
    """'plan=paid|pilot & !trial' -> [(key, operator, values)]"""
    result = []
    for part in expression.split("&"):
        part = part.strip()
        match = re.fullmatch(r"(!?)([A-Za-z_][\w.]*)(?:\s*(!?=)\s*(.+))?", part)
        if not match or (match.group(1) and match.group(3)):
            raise Problem(f"cannot read the condition '{expression}'")
        if match.group(3):
            result.append((match.group(2), match.group(3), [v.strip() for v in match.group(4).split("|")]))
        else:
            result.append((match.group(2), "not" if match.group(1) else "is", []))
    return result


def decide(expression, data):
    """True, False or None when a decision is still open."""
    open_ = False
    for key, operator, values in clauses_of(expression):
        value = lookup(data, key)
        if value is None:
            open_ = True
            continue
        shown = str(value).lower() if isinstance(value, bool) else str(value)
        ok = {"is": bool(value), "not": not value, "=": shown in values, "!=": shown not in values}[operator]
        if not ok:
            return False
    return None if open_ else True


def inventory(root):
    """Every field, decision and list of the template, in reading order."""
    fields, decisions, lists = {}, {}, {}

    def visit(node, scope):
        for attribute in ("data-if", "data-each"):
            if attribute == "data-if" and node.attrs.get(attribute):
                for key, operator, values in clauses_of(node.attrs[attribute]):
                    entry = decisions.setdefault(key, {"values": [], "label": ""})
                    entry["values"] += [v for v in values if v not in entry["values"]]
                    entry["label"] = entry["label"] or node.attrs.get("data-label") or ""
            elif attribute == "data-each" and node.attrs.get(attribute):
                scope = node.attrs[attribute]
                lists.setdefault(scope, {})
        for child in node.children:
            if isinstance(child, Node):
                visit(child, scope)
            else:
                for key, label in PLACEHOLDER.findall(child):
                    if key.startswith("."):
                        lists.setdefault(scope or "?", {}).setdefault(key[1:], label.strip())
                    elif not fields.get(key):
                        fields[key] = label.strip()
        for name, value in node.attrs.items():
            for key, label in PLACEHOLDER.findall(value or ""):
                fields.setdefault(key, label.strip())
    visit(root, None)
    return fields, decisions, lists


def skeleton(root):
    fields, decisions, lists = inventory(root)
    data = {"_status": {"reviewed_by": None, "reviewed_on": None},
            "_help": {**{k: v for k, v in fields.items() if v},
                      **{k: (d["label"] + (" " if d["label"] else "") + ("[" + " | ".join(d["values"]) + "]" if d["values"] else "[true | false]")).strip()
                         for k, d in decisions.items()}}}

    def put(key, value):
        target = data
        *path, last = key.split(".")
        for part in path:
            target = target.setdefault(part, {})
            if not isinstance(target, dict):
                raise Problem(f"'{key}': '{part}' is used both as a value and as a group")
        target.setdefault(last, value)
    for key in list(decisions) + list(fields):
        put(key, None)
    for key, columns in lists.items():
        target = lookup(data, key)
        if target is None:
            *path, last = key.split(".")
            holder = data
            for part in path:
                holder = holder.setdefault(part, {})
            holder[last] = [{c: None for c in columns}]
        data["_help"].update({f"{key}[].{c}": label for c, label in columns.items() if label})
    return data


# ---------------------------------------------------------------- filling in

class Filler:
    def __init__(self, data, words, notes):
        self.data, self.words, self.notes = data, words, notes
        self.gaps, self.open, self.errors = [], [], []

    def value(self, key, row):
        found = lookup(row, key[1:]) if key.startswith(".") else lookup(self.data, key)
        if isinstance(found, bool):
            self.errors.append(f"'{key}' is printed in the text but holds true/false")
        if isinstance(found, list):
            return ", ".join(str(f) for f in found)
        return None if found is None else str(found)

    def string(self, text, row):
        parts, last = [], 0
        for match in PLACEHOLDER.finditer(text):
            parts.append(text[last:match.start()])
            value = self.value(match.group(1), row or {})
            if value is None:
                label = (match.group(2) or match.group(1)).strip()
                self.gaps.append(match.group(1))
                parts.append(el("mark", f"[{label}]", class_="gap"))
            else:
                parts.append(value)
            last = match.end()
            if value and value.endswith(".") and re.match(r"\.(?!\.)", text[last:]):
                last += 1  # "2026 r." or "sp. z o.o." at the end of a sentence
        parts.append(text[last:])
        return [p for p in parts if p != ""]

    def fill(self, node, row=None):
        result = []
        for child in node.children:
            if isinstance(child, str):
                result += self.string(child, row)
                continue
            if child.tag == "aside" and child.has("note") and not self.notes:
                continue
            if child.attrs.get("data-if"):
                verdict = decide(child.attrs["data-if"], {**self.data, **(row or {})})
                if verdict is False:
                    continue
                if verdict is None:
                    self.open.append(child.attrs["data-if"])
                    child.add_class("undecided")
                    tag = el("span", f"[{self.words['option']}: {child.attrs['data-if']}] ", class_="tag")
                    target = next((c for c in child.children if isinstance(c, Node) and c.tag in ("h2", "h3", "td", "p")), child) \
                        if child.tag in CONTAINERS | {"tr"} else child
                    target.children.insert(0, tag)
            each = child.attrs.pop("data-each", None)
            if each:
                rows = lookup(self.data, each)
                if not rows:
                    self.gaps.append(each)
                    rows = [{}]
                source = child.copy()
                for entry in rows:
                    copy = source.copy()
                    self.fill(copy, entry if isinstance(entry, dict) else {"value": entry})
                    result.append(copy)
                continue
            for name, value in list(child.attrs.items()):
                if value and "{{" in value and not name.startswith("data-"):
                    child.attrs[name] = "".join(p if isinstance(p, str) else p.text() for p in self.string(value, row))
            self.fill(child, row)
            result.append(child)
        node.children = result


def letters(number):
    out = ""
    while number:
        number, rest = divmod(number - 1, 26)
        out = chr(97 + rest) + out
    return out


def roman(number):
    out = ""
    for value, sign in ((10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i")):
        while number >= value:
            out, number = out + sign, number - value
    return out


def number(body, words, errors):
    """Writes clause numbers as plain text, so they survive Word, copying and a printout, then fills in references."""
    targets, clause, annex = {}, 0, 0

    def label(node, text):
        node.children.insert(0, el("span", text, class_="num"))

    def lists(node, depth=0):
        for child in node.children:
            if not isinstance(child, Node):
                continue
            if child.tag in ("ol", "ul"):
                count = int(child.attrs.get("data-start") or 1) - 1
                for entry in child.children:
                    if isinstance(entry, Node) and entry.tag == "li":
                        count += 1
                        sign = "•" if child.tag == "ul" else (f"{count}." if child.has("plain") else f"({letters(count) if depth % 2 == 0 else roman(count)})")
                        entry.attrs["data-mark"] = sign
                        if entry.attrs.get("id"):
                            targets[entry.attrs["id"]] = sign
                        lists(entry, depth + 1)
                        label(entry, sign)
            else:
                lists(child, depth)
    for section in [n for n in body.walk() if n.tag == "section"]:
        heading = next((c for c in section.children if isinstance(c, Node) and c.tag == "h2"), None)
        if section.has("clause"):
            clause += 1
            if section.attrs.get("id"):
                targets[section.attrs["id"]] = str(clause)
            if heading:
                label(heading, f"{clause}.")
            count = 0
            for child in section.children:
                if isinstance(child, Node) and child.tag == "p" and not child.has("plain"):
                    count += 1
                    child.add_class("numbered")
                    label(child, f"{clause}.{count}")
                    if child.attrs.get("id"):
                        targets[child.attrs["id"]] = f"{clause}.{count}"
        elif section.has("annex"):
            annex += 1
            if section.attrs.get("id"):
                targets[section.attrs["id"]] = str(annex)
            if heading:
                heading.children.insert(0, f"{words['annex']}\u00a0{annex}. ")
    lists(body)
    for node in body.walk():
        reference = node.attrs.get("data-ref")
        if reference:
            if reference in targets:
                node.children = [targets[reference]]
                node.attrs["href"] = f"#{reference}"
            else:
                errors.append(f"reference to '{reference}', which is not in this version of the document")
                node.children = [el("mark", "[?]", class_="gap")]


def load(path):
    path = Path(path)
    if not path.is_file():
        raise Problem(f"no such file: {path}")
    text = path.read_text(encoding="utf-8")
    root = markdown(text) if path.suffix.lower() in (".md", ".markdown") else parse_html(text)
    if not find(root, "body"):
        raise Problem(f"{path} has no <body>")
    for node in root.walk():
        if node.tag in FORBIDDEN:
            raise Problem(f"{path}: <{node.tag}> is not allowed in a template")
        for name, value in node.attrs.items():
            if name.startswith("on") or name == "style" or (name in ("src", "srcset", "background") and not str(value).startswith("data:image/")):
                raise Problem(f"{path}: attribute {name} on <{node.tag}> is not allowed (no scripts, inline styles or external files)")
            if name == "href" and re.match(r"\s*(javascript|data|file):", str(value), re.I):
                raise Problem(f"{path}: link '{value}' is not allowed")
    return root


def meta(root, name):
    return next((n.attrs.get("content") for n in root.walk() if n.tag == "meta" and n.attrs.get("name") == name), None)


def drop_drafting_notes(body):
    """Leaves out 'Notes for the drafter' sections of a Markdown document, up to the next heading of the same level."""
    kept, level = [], 0
    for child in body.children:
        if isinstance(child, Node) and re.fullmatch(r"h[1-4]", child.tag):
            if level and int(child.tag[1]) <= level:
                level = 0
            if not level and re.match(r"\W*(\d+\.?\s*)?(notes? (for|to) the (drafter|founder|agent|lawyer)|drafting notes?)\b", child.text(), re.I):
                level = int(child.tag[1])
        if not level:
            kept.append(child)
    body.children = kept


def prepare(template, data, notes=False, review=None, lang=None):
    root = load(template)
    is_markdown = Path(template).suffix.lower() in (".md", ".markdown")
    page = find(root, "html")
    lang = lang or (page.attrs.get("lang") if page else None) or "en"
    words = WORDS.get(lang.split("-")[0], WORDS["en"])
    review = review or meta(root, "review") or "lawyer"
    if review not in ("lawyer", "accountant", "both", "none"):
        raise Problem(f"review must be lawyer, accountant, both or none, not '{review}'")
    filler = Filler(data, words, notes)
    body = find(root, "body")
    filler.fill(body)
    number(body, words, filler.errors)
    title = " ".join((find(body, "h1") or find(root, "title") or el("x", Path(template).stem)).text().split())
    if is_markdown and not notes:
        drop_drafting_notes(body)
    if is_markdown:
        filler.gaps += [n.text() for n in body.walk() if n.tag == "mark" and n.has("gap")]
    status = data.get("_status") or {}
    reviewed = bool(status.get("reviewed_by") and status.get("reviewed_on"))
    if is_markdown and reviewed:
        body.children = [c for c in body.children if not (isinstance(c, Node) and re.match(r"\W*status\W*\s*draft", c.text(), re.I))]
    return {"body": body, "title": title, "lang": lang, "words": words, "review": review, "reviewed": reviewed or review == "none",
            "gaps": list(dict.fromkeys(filler.gaps)), "open": list(dict.fromkeys(filler.open)), "errors": list(dict.fromkeys(filler.errors)),
            "own_status": is_markdown and not reviewed and bool(re.search(rf"^\W*status\W*\s*({DRAFTS})\b", body.text(), re.I | re.M))}


# ---------------------------------------------------------------- output: HTML and PDF

def page_html(doc, notes, accent=None, logo=None):
    words, draft = doc["words"], not doc["reviewed"]
    css = CSS.replace("#1d3a5f", accent) if accent else CSS
    footer = f'@page {{ @bottom-right {{ content: counter(page) " / " counter(pages); font: 8pt Arial, sans-serif; color: #5b6270; }} ' \
             f'@bottom-left {{ content: {json.dumps(doc["title"][:90], ensure_ascii=False)}; font: 8pt Arial, sans-serif; color: #5b6270; }} }}'
    top = []
    if logo:
        kind = mimetypes.guess_type(logo)[0] or ""
        if kind not in ("image/png", "image/jpeg", "image/svg+xml", "image/webp"):
            raise Problem("the logo must be PNG, JPEG, WebP or SVG")
        top.append(f'<img class="logo" alt="" src="data:{kind};base64,{base64.b64encode(Path(logo).read_bytes()).decode()}">')
    if notes:
        top.append(f'<p class="status">{html.escape(words["notes"])}</p>')
    if draft:
        top.insert(0, f'<div class="watermark" aria-hidden="true">{words["draft"]}</div>')
        if not doc["own_status"]:
            top.append(f'<p class="status">{html.escape(words["status"].format(who=words[doc["review"]]))}</p>')
    content = "".join(html.escape(c, quote=False) if isinstance(c, str) else c.html() for c in doc["body"].children)
    return (f'<!doctype html>\n<html lang="{html.escape(doc["lang"])}">\n<head>\n<meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">\n<meta name="robots" content="noindex">\n'
            f'<title>{html.escape(doc["title"])}</title>\n<style>{css}{footer}</style>\n</head>\n<body>\n{"".join(top)}\n{content}\n</body>\n</html>\n')


def browsers():
    chosen = os.environ.get("DOCUMENT_BROWSER")
    if chosen:
        yield chosen
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "microsoft-edge-stable", "brave-browser", "chrome", "msedge"):
        if shutil.which(name):
            yield shutil.which(name)
    home = Path.home()
    fixed = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Chromium.app/Contents/MacOS/Chromium",
             "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge", "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser"]
    for variable in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        if os.environ.get(variable):
            fixed += [str(Path(os.environ[variable]) / tail) for tail in ("Google/Chrome/Application/chrome.exe", "Microsoft/Edge/Application/msedge.exe")]
    for cache in (home / ".cache/ms-playwright", home / "Library/Caches/ms-playwright", home / "AppData/Local/ms-playwright"):
        if cache.is_dir():
            for pattern in ("chromium-*/chrome-*/chrome", "chromium-*/chrome-*/chrome.exe", "chromium-*/chrome-*/*.app/Contents/MacOS/*"):
                fixed += sorted((str(p) for p in cache.glob(pattern)), reverse=True)
    yield from (path for path in fixed if Path(path).is_file())


def weasyprint():
    if shutil.which("weasyprint"):
        return [shutil.which("weasyprint")]
    probe = subprocess.run([sys.executable, "-c", "import weasyprint"], capture_output=True)
    return [sys.executable, "-m", "weasyprint"] if probe.returncode == 0 else None


def is_pdf(path):
    return path.is_file() and path.stat().st_size > 800 and path.read_bytes()[:5] == b"%PDF-"


def write_pdf(source, target, docx_bytes):
    """Tries each engine in turn. Returns the name of the one that worked."""
    source, target, tried = Path(source).resolve(), Path(target).resolve(), []
    with tempfile.TemporaryDirectory(prefix="document-") as temp:
        made = Path(temp) / "out.pdf"
        for browser in dict.fromkeys(browsers()):
            command = [browser, "--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check", "--disable-extensions",
                       "--disable-background-networking", "--host-resolver-rules=MAP * ~NOTFOUND", f"--user-data-dir={temp}/profile",
                       "--no-pdf-header-footer", f"--print-to-pdf={made}", source.as_uri()]
            if hasattr(os, "geteuid") and os.geteuid() == 0:
                command.insert(1, "--no-sandbox")
            try:
                subprocess.run(command, capture_output=True, timeout=90)
            except (OSError, subprocess.TimeoutExpired):
                pass
            if is_pdf(made):
                shutil.copyfile(made, target)
                return Path(browser).name
            tried.append(browser)
        engine = weasyprint()
        if engine:
            subprocess.run(engine + [str(source), str(made)], capture_output=True, timeout=120)
            if is_pdf(made):
                shutil.copyfile(made, target)
                return "WeasyPrint"
            tried.append("WeasyPrint")
        office = shutil.which("soffice") or shutil.which("libreoffice")
        if office:
            # LibreOffice from Snap sees neither /tmp nor hidden folders, so it works in a short-lived folder in the home directory.
            snap = "/snap/" in office or "/snap/" in os.path.realpath(office) or Path("/snap/bin/libreoffice").exists()
            with tempfile.TemporaryDirectory(prefix="document-", dir=Path.home() if snap else None) as desk:
                word, made = Path(desk) / "out.docx", Path(desk) / "out.pdf"
                word.write_bytes(docx_bytes)
                subprocess.run([office, f"-env:UserInstallation={(Path(desk) / 'office').as_uri()}", "--headless", "--convert-to", "pdf", "--outdir", desk, str(word)],
                               capture_output=True, timeout=180)
                if is_pdf(made):
                    shutil.copyfile(made, target)
                    return "LibreOffice (through the Word version, simpler look)"
            tried.append("LibreOffice")
    raise Problem("no PDF was made. " + (f"Tried: {', '.join(tried)}. " if tried else "No Chrome, Chromium, Edge, Brave, WeasyPrint or LibreOffice found. ") +
                  f"Open {source} in any browser and print it to PDF.")


# ---------------------------------------------------------------- blocks: the shared base of Word, text and comparison

def runs_of(node, style=()):
    runs = []
    for child in node.children:
        if isinstance(child, str):
            runs.append((re.sub(r"\s+", " ", child), style))
        elif child.tag == "br":
            runs.append(("\n", style))
        elif child.has("num"):
            continue
        elif child.has("blank"):
            runs.append(("_" * 28, style))
        elif child.tag not in BLOCKS | CONTAINERS:
            extra = {"strong": "b", "b": "b", "em": "i", "i": "i", "mark": "g", "code": "c"}.get(child.tag) or ("g" if child.has("tag") else None)
            runs += runs_of(child, style + ((extra,) if extra else ()))
    return runs


def tidy(runs):
    out = []
    for text, style in runs:
        if out and (out[-1][0].endswith((" ", "\n"))) and text.startswith(" "):
            text = text[1:]
        if not out:
            text = text.lstrip(" ")
        if text:
            out.append((text, style))
    if out:
        out[-1] = (out[-1][0].rstrip(), out[-1][1])
    return [r for r in out if r[0]]


def blocks(node, depth=0, kind=None):
    loose = []

    def flush():
        runs = tidy(loose)
        loose.clear()
        if runs:
            yield {"kind": kind or "p", "num": "", "runs": runs, "depth": depth}
    for child in node.children:
        if isinstance(child, str) or (child.tag not in BLOCKS | CONTAINERS):
            holder = el("x", child)
            loose += runs_of(holder)
            continue
        yield from flush()
        mark = next((c.text() for c in child.children if isinstance(c, Node) and c.has("num")), "")
        if child.tag == "table":
            rows = [[list(blocks(cell)) for cell in row.children if isinstance(cell, Node)] for row in child.walk() if row.tag == "tr"]
            heads = [all(c.tag == "th" for c in row.children if isinstance(c, Node)) for row in child.walk() if row.tag == "tr"]
            yield {"kind": "table", "rows": rows, "heads": heads, "plain": child.has("signatures"), "depth": depth}
        elif child.tag in ("ol", "ul"):
            yield from blocks(child, depth + 1)
        elif child.tag == "li":
            yield {"kind": "li", "num": mark or "•", "runs": tidy(runs_of(child)), "depth": depth}
            for inner in blocks(el("x", *[c for c in child.children if isinstance(c, Node) and c.tag in BLOCKS | CONTAINERS]), depth):
                yield inner
        elif child.tag == "hr":
            yield {"kind": "hr", "num": "", "runs": [], "depth": depth}
        elif child.tag == "pre":
            yield {"kind": "p", "num": "", "runs": [(child.text(), ("c",))], "depth": depth}
        elif child.tag in BLOCKS:
            runs = tidy(runs_of(child))
            if runs:
                yield {"kind": child.tag if child.tag[0] == "h" else "p", "num": mark, "runs": runs, "depth": depth,
                       "soft": child.has("meta"), "page": False}
        else:
            inner = list(blocks(child, depth, "note" if child.tag == "aside" else kind))
            if child.tag == "section" and child.has("annex") and inner:
                inner[0]["page"] = True
            yield from inner
    yield from flush()


def plain(block):
    return " ".join("".join(t for t, _ in block["runs"]).split())


def flat(items):
    for block in items:
        if block["kind"] == "table":
            for row in block["rows"]:
                yield " | ".join(" ".join(plain(b) for b in cell if b["kind"] != "table") for cell in row)
        elif block["kind"] != "hr":
            yield plain(block)


# ---------------------------------------------------------------- output: Markdown

def md_text(block, bold=False):
    out = ""
    for text, style in block["runs"]:
        text = text.replace("*", "\\*") if "c" not in style else text
        lead, core, tail = re.fullmatch(r"(\s*)(.*?)(\s*)", text, re.S).groups()
        if core and "c" in style:
            core = f"`{core}`"
        elif core and ("b" in style or bold):
            core = f"**{core}**"
        elif core and "i" in style:
            core = f"*{core}*"
        out += lead + core + tail
    return out.replace("****", "").replace("\n", "<br>")


def md(doc, notes):
    """The same document as Markdown: clause numbers and references are written out."""
    words, out = doc["words"], []
    if notes:
        out.append(f"**{words['notes']}**")
    if not doc["reviewed"] and not doc["own_status"]:
        text = words["status"].format(who=words[doc["review"]])
        out.append("Status: " + text[0].lower() + text[1:])  # "Status: draft. ...", "Status: projekt. ...": own_status reads it back
    listed = False
    for block in blocks(doc["body"]):
        kind, num = block["kind"], block.get("num") or ""
        if kind == "table":
            columns = max((len(r) for r in block["rows"]), default=1) or 1
            rows = [["<br>".join(md_text(b) for b in cell if b["kind"] != "table").replace("|", "\\|") for cell in row] for row in block["rows"]]
            rows = [row + [""] * (columns - len(row)) for row in rows]
            head = rows.pop(0) if rows and block["heads"][0] else [""] * columns
            text = "\n".join("| " + " | ".join(row) + " |" for row in [head, ["---"] * columns, *rows])
        elif kind == "hr":
            text = "---"
        elif kind == "li":
            text = "  " * max(block["depth"] - 1, 0) + (f"{num} " if re.fullmatch(r"\d+\.", num) else "- " if num == "•" else f"- {num} ") + md_text(block)
        elif kind[0] == "h":
            text = "#" * int(kind[1]) + " " + (num + " " if num else "") + md_text(block)
        else:
            text = ("> " if kind == "note" else "") + (num + " " if num else "") + md_text(block)
        if kind == "li" and listed:
            out[-1] += "\n" + text
        else:
            out.append(text)
        listed = kind == "li"
    return "\n\n".join(out) + "\n"


# ---------------------------------------------------------------- output: Word

NS = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'


def w_run(text, style, extra=""):
    props = extra + ("<w:b/>" if "b" in style else "") + ("<w:i/>" if "i" in style else "") + \
        ('<w:highlight w:val="yellow"/>' if "g" in style else "")
    if "c" in style:
        props = '<w:rFonts w:ascii="Consolas" w:hAnsi="Consolas" w:cs="Consolas"/>' + props
    pieces = []
    for index, line in enumerate(text.split("\n")):
        if index:
            pieces.append("<w:br/>")
        for order, part in enumerate(line.split("\t")):
            if order:
                pieces.append("<w:tab/>")
            if part:
                pieces.append(f'<w:t xml:space="preserve">{xml_escape(NOT_XML.sub("", part))}</w:t>')
    return f"<w:r>{f'<w:rPr>{props}</w:rPr>' if props else ''}{''.join(pieces)}</w:r>"


def w_paragraph(block):
    kind, num, props = block["kind"], block.get("num") or "", ""
    style = {"h1": "Title", "h2": "Heading1", "h3": "Heading2", "h4": "Heading3"}.get(kind)
    props += f'<w:pStyle w:val="{style}"/>' if style else ""
    if block.get("page"):
        props += "<w:pageBreakBefore/>"
    if kind == "hr":
        props += '<w:pBdr><w:bottom w:val="single" w:sz="4" w:space="1" w:color="C9CED6"/></w:pBdr>'
    if kind == "note":
        props += '<w:shd w:val="clear" w:color="auto" w:fill="EEF4FF"/>'
    if num and kind == "li":
        left = 624 + 454 * max(block["depth"], 1)
        props += f'<w:tabs><w:tab w:val="left" w:pos="{left}"/></w:tabs><w:ind w:left="{left}" w:hanging="454"/>'
    elif num:
        props += '<w:tabs><w:tab w:val="left" w:pos="624"/></w:tabs><w:ind w:left="624" w:hanging="624"/>'
    elif block.get("depth"):
        props += f'<w:ind w:left="{624 + 454 * block["depth"]}"/>'
    runs = (w_run(num + "\t", ()) if num else "") + "".join(w_run(t, s, '<w:color w:val="5B6270"/>' if block.get("soft") else "") for t, s in block["runs"])
    return f"<w:p>{f'<w:pPr>{props}</w:pPr>' if props else ''}{runs}</w:p>"


def w_table(block):
    columns = max((len(r) for r in block["rows"]), default=1) or 1
    width = 9500 // columns
    line = "none" if block["plain"] else "single"
    borders = "".join(f'<w:{side} w:val="{line}" w:sz="4" w:space="0" w:color="C9CED6"/>' for side in ("top", "left", "bottom", "right", "insideH", "insideV"))
    out = [f'<w:tbl><w:tblPr><w:tblW w:w="{width * columns}" w:type="dxa"/><w:tblBorders>{borders}</w:tblBorders><w:tblLayout w:type="fixed"/>'
           '<w:tblCellMar><w:left w:w="100" w:type="dxa"/><w:right w:w="100" w:type="dxa"/></w:tblCellMar></w:tblPr>'
           f'<w:tblGrid>{"".join(f"<w:gridCol w:w={chr(34)}{width}{chr(34)}/>" for _ in range(columns))}</w:tblGrid>']
    for index, (row, head) in enumerate(zip(block["rows"], block["heads"])):
        cells = []
        for place, cell in enumerate(row):
            inner = "".join(w_paragraph({**b, "runs": [(t, s + (("b",) if head else ())) for t, s in b["runs"]]}) for b in cell if b["kind"] != "table") or "<w:p/>"
            span = columns - len(row) + 1 if place == len(row) - 1 and len(row) < columns else 1
            cells.append(f'<w:tc><w:tcPr><w:tcW w:w="{width * span}" w:type="dxa"/>{f"<w:gridSpan w:val={chr(34)}{span}{chr(34)}/>" if span > 1 else ""}'
                         f'{"<w:shd w:val=%sclear%s w:color=%sauto%s w:fill=%sF3F5F8%s/>" % ((chr(34),) * 6) if head and not block["plain"] else ""}</w:tcPr>{inner}</w:tc>')
        out.append(f'<w:tr><w:trPr><w:cantSplit/>{"<w:tblHeader/>" if head and index == 0 else ""}</w:trPr>{"".join(cells)}</w:tr>')
    return "".join(out) + "</w:tbl><w:p/>"


def docx(doc, notes, accent=None):
    colour = (accent or "#1d3a5f").lstrip("#").upper()
    words, body = doc["words"], []
    warn = lambda text: f'<w:p><w:pPr><w:pBdr>{"".join(f"<w:{s} w:val={chr(34)}single{chr(34)} w:sz={chr(34)}6{chr(34)} w:space={chr(34)}4{chr(34)} w:color={chr(34)}A3341F{chr(34)}/>" for s in ("top", "left", "bottom", "right"))}</w:pBdr></w:pPr>{w_run(text, ("b",), "")}</w:p>'
    if notes:
        body.append(warn(words["notes"]))
    if not doc["reviewed"] and not doc["own_status"]:
        body.append(warn(words["status"].format(who=words[doc["review"]])))
    body += [w_table(b) if b["kind"] == "table" else w_paragraph(b) for b in blocks(doc["body"])]
    size = lambda half: f'<w:sz w:val="{half}"/><w:szCs w:val="{half}"/>'
    head = f'<w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:cs="Arial"/><w:b/><w:color w:val="{colour}"/>'
    heading = lambda ident, name, level, half, before: (
        f'<w:style w:type="paragraph" w:styleId="{ident}"><w:name w:val="{name}"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>'
        f'<w:pPr><w:keepNext/><w:spacing w:before="{before}" w:after="80"/>{f"<w:outlineLvl w:val={chr(34)}{level}{chr(34)}/>" if level is not None else ""}</w:pPr><w:rPr>{head}{size(half)}</w:rPr></w:style>')
    styles = (f'<w:styles {NS}><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Georgia" w:hAnsi="Georgia" w:cs="Times New Roman"/>{size(21)}<w:lang w:val="{xml_escape(doc["lang"])}"/></w:rPr></w:rPrDefault>'
              '<w:pPrDefault><w:pPr><w:spacing w:after="120" w:line="276" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>'
              '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style>'
              + heading("Title", "Title", None, 36, 0) + heading("Heading1", "heading 1", 0, 23, 280) + heading("Heading2", "heading 2", 1, 21, 180)
              + heading("Heading3", "heading 3", 2, 21, 160) + "</w:styles>")
    field = lambda code: f'<w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText xml:space="preserve"> {code} </w:instrText></w:r><w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>1</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r>'
    top = "" if doc["reviewed"] else w_run(words["draft"], ("b",), '<w:color w:val="A3341F"/>')
    parts = {
        "[Content_Types].xml": '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>'
            + "".join(f'<Override PartName="/{p}" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.{t}+xml"/>' for p, t in
                      (("word/document.xml", "document.main"), ("word/styles.xml", "styles"), ("word/header1.xml", "header"), ("word/footer1.xml", "footer")))
            + '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/></Types>',
        "_rels/.rels": '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/></Relationships>',
        "docProps/core.xml": f'<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:title>{xml_escape(doc["title"])}</dc:title><dc:language>{xml_escape(doc["lang"])}</dc:language></cp:coreProperties>',
        "word/_rels/document.xml.rels": '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">' + "".join(
            f'<Relationship Id="rId{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/{t}" Target="{f}"/>' for i, t, f in
            ((1, "styles", "styles.xml"), (2, "header", "header1.xml"), (3, "footer", "footer1.xml"))) + "</Relationships>",
        "word/styles.xml": styles,
        "word/header1.xml": f'<w:hdr {NS}><w:p><w:pPr><w:jc w:val="right"/></w:pPr>{top}</w:p></w:hdr>',
        "word/footer1.xml": f'<w:ftr {NS}><w:p><w:pPr><w:tabs><w:tab w:val="right" w:pos="9500"/></w:tabs></w:pPr>{w_run(doc["title"][:90] + chr(9), (), "")}{field("PAGE")}{w_run(" / ", ())}{field("NUMPAGES")}</w:p></w:ftr>',
        "word/document.xml": f'<w:document {NS}><w:body>{"".join(body)}<w:sectPr><w:headerReference w:type="default" r:id="rId2"/><w:footerReference w:type="default" r:id="rId3"/><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1247" w:right="1191" w:bottom="1134" w:left="1191" w:header="567" w:footer="567" w:gutter="0"/></w:sectPr></w:body></w:document>',
    }
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        for name, content in parts.items():
            archive.writestr(zipfile.ZipInfo(name, (2020, 1, 1, 0, 0, 0)), '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n' + content, zipfile.ZIP_DEFLATED)
    return buffer.getvalue()


# ---------------------------------------------------------------- comparing versions

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def read_docx(path):
    """Paragraphs with all tracked changes accepted, the tracked changes themselves, and the comments."""
    def part(archive, name):
        if archive.getinfo(name).file_size > 40_000_000:
            raise Problem(f"{path}: {name} is too large")
        raw = archive.read(name)
        if b"<!DOCTYPE" in raw or b"<!ENTITY" in raw:
            raise Problem(f"{path}: refused, the file declares XML entities")
        return ElementTree.fromstring(raw)
    try:
        with zipfile.ZipFile(path) as archive:
            root = part(archive, "word/document.xml")
            remarks = part(archive, "word/comments.xml") if "word/comments.xml" in archive.namelist() else None
    except (zipfile.BadZipFile, KeyError, ElementTree.ParseError) as error:
        raise Problem(f"{path} is not a readable .docx file: {error}")

    def words(node, deleted=False):
        out = []
        for child in node:
            if child.tag == W + "t" or (deleted and child.tag == W + "delText"):
                out.append(child.text or "")
            elif child.tag in (W + "tab", W + "br"):
                out.append("\t" if child.tag == W + "tab" else " ")
            elif child.tag in (W + "del", W + "moveFrom") and not deleted:
                continue
            elif child.tag != W + "p":
                out.append(words(child, deleted))
        return "".join(out)
    tracked = []
    for kind, name in (("added", "ins"), ("removed", "del")):
        for change in root.iter(W + name):
            text = words(change, True).strip()
            if text:
                tracked.append((kind, change.get(W + "author") or "unknown", text))
    lines = []

    def visit(node):
        for child in node:
            if child.tag == W + "p":
                lines.append(words(child))
            elif child.tag == W + "tr":
                lines.append(" | ".join(" ".join(words(p) for p in cell.iter(W + "p")).strip() for cell in child.findall(W + "tc")))
            else:
                visit(child)
    visit(root)
    comments = [(c.get(W + "author") or "unknown", " ".join(words(p) for p in c.iter(W + "p")).strip()) for c in remarks] if remarks is not None else []
    return lines, tracked, comments


def read_any(path):
    path = Path(path)
    if not path.is_file():
        raise Problem(f"no such file: {path}")
    kind = path.suffix.lower()
    if kind == ".docx":
        lines, tracked, comments = read_docx(path)
        lines = [re.sub(r"^\s*(\(?[0-9a-z]{1,4}[.)]?(\.\d+)*\)?|•)\t", "", line) for line in lines]
    elif kind == ".pdf":
        if not shutil.which("pdftotext"):
            raise Problem("comparing a PDF needs the program pdftotext (package poppler-utils). Ask the other side for the Word file, it is more reliable anyway")
        text = subprocess.run(["pdftotext", "-layout", str(path), "-"], capture_output=True, text=True).stdout
        lines, tracked, comments = re.split(r"\n\s*\n", text), [], []
    elif kind in (".html", ".htm"):
        root = parse_html(path.read_text(encoding="utf-8"))
        for node in root.walk():
            node.children = [c for c in node.children if isinstance(c, str) or not (c.tag in ("script", "style") or c.has("watermark") or c.has("status"))]
        lines, tracked, comments = list(flat(blocks(find(root, "body") or root))), [], []
    elif kind in (".md", ".markdown"):
        lines, tracked, comments = list(flat(blocks(find(markdown(path.read_text(encoding="utf-8")), "body")))), [], []
    else:
        lines, tracked, comments = path.read_text(encoding="utf-8").splitlines(), [], []
    quotes = str.maketrans({"“": '"', "”": '"', "„": '"', "’": "'", "‘": "'", "\u00a0": " ", "‑": "-"})
    said = {w["status"].format(who=w[k]) for w in WORDS.values() for k in ("lawyer", "accountant", "both")}
    drop = {w["draft"] for w in WORDS.values()} | said | {"Status: " + text[0].lower() + text[1:] for text in said}
    drop |= {" ".join(line.translate(quotes).split()) for line in drop}
    lines = [" ".join(line.translate(quotes).split()) for line in lines]
    return [line for line in lines if line and line not in drop], tracked, comments


def word_changes(old, new):
    a, b, out = old.split(), new.split(), []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal":
            part = a[i1:i2]
            out.append(" ".join(part) if len(part) <= 14 else " ".join(part[:6]) + " ... " + " ".join(part[-6:]))
        else:
            out += [f"[-{' '.join(a[i1:i2])}-]"] if i2 > i1 else []
            out += [f"{{+{' '.join(b[j1:j2])}+}}"] if j2 > j1 else []
    return " ".join(out)


def compare(old_path, new_path):
    old, _, _ = read_any(old_path)
    new, tracked, comments = read_any(new_path)
    out = [f"# Changes from {Path(old_path).name} to {Path(new_path).name}", "", "[-removed-] {+added+}. Every line below needs a decision: accept, refuse or answer.", ""]
    count = 0
    if ".pdf" in (Path(old_path).suffix.lower(), Path(new_path).suffix.lower()):
        out.append("One file is a PDF, so the text is compared as one stream and page headers show up as changes.")
        text = word_changes(" ".join(old), " ".join(new))
        count = text.count("[-") + text.count("{+")
        out += ["", text]
    else:
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
            if op == "equal":
                continue
            left, right = old[i1:i2], new[j1:j2]
            pairs = []
            for line in left:
                best = max(right, key=lambda r: difflib.SequenceMatcher(None, line.split(), r.split(), autojunk=False).ratio(), default=None)
                if best is not None and difflib.SequenceMatcher(None, line.split(), best.split(), autojunk=False).ratio() > 0.35:
                    right.remove(best)
                    pairs.append(("changed", word_changes(line, best)))
                else:
                    pairs.append(("removed", f"[-{line}-]"))
            pairs += [("added", f"{{+{line}+}}") for line in right]
            for kind, text in pairs:
                count += 1
                out.append(f"{count}. **{kind}**: {text}")
    if tracked:
        out += ["", "## Tracked in Word by the other side", ""] + [f"- {kind} by {who}: {text}" for kind, who, text in tracked]
        out += ["", "A change listed above but not here was made without tracking. Ask about it."]
    elif Path(new_path).suffix.lower() == ".docx" and count:
        out += ["", "The Word file has no tracked changes, so every difference above was made without tracking."]
    if comments:
        out += ["", "## Comments in the file", ""] + [f"- {who}: {text}" for who, text in comments]
    out += ["", f"{count} difference{'' if count == 1 else 's'}."]
    return "\n".join(out), count


# ---------------------------------------------------------------- commands

def read_data(path):
    if not path:
        return {}
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise Problem(f"no such file: {path}")
    except ValueError as error:
        raise Problem(f"{path} is not valid JSON: {error}")
    if not isinstance(data, dict):
        raise Problem(f"{path} must hold a JSON object")
    return data


def unknown_keys(template, data):
    fields, decisions, lists = inventory(load(template))
    known = set(fields) | set(decisions) | set(lists)

    def paths(value, prefix=""):
        for key, inner in value.items():
            if key.startswith("_") and not prefix:
                continue
            full = prefix + key
            if isinstance(inner, dict) and full not in known:
                yield from paths(inner, full + ".")
            elif inner not in (None, "", []) and full not in known:
                yield full
    return list(paths(data))


def report(doc, template, data):
    lines = [f"missing field: {key}" for key in doc["gaps"]] + [f"open decision: {key}" for key in doc["open"]] + [f"error: {e}" for e in doc["errors"]]
    if Path(template).suffix.lower() not in (".md", ".markdown"):
        lines += [f"warning: '{key}' is in the data but not in the template (typo?)" for key in unknown_keys(template, data)]
    return lines


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("start", "fields", "check", "render", "compare", "doctor"):
        sub = commands.add_parser(name)
        if name == "compare":
            sub.add_argument("old")
            sub.add_argument("new")
            sub.add_argument("--out", help="write the report to a file instead of the screen")
        elif name != "doctor":
            sub.add_argument("template", help="an .html template, or .md for check and render")
        if name == "start":
            sub.add_argument("data")
        if name in ("check", "render"):
            sub.add_argument("data", nargs="?")
            sub.add_argument("--review", choices=["lawyer", "accountant", "both", "none"], help="who has to check it; the template's own setting by default")
            sub.add_argument("--lang", help="language of the labels, for Markdown files: en pl de fr nl et")
        if name == "render":
            sub.add_argument("--out", required=True, help="path without extension")
            sub.add_argument("--md", action="store_true", help="Markdown, to read and correct")
            sub.add_argument("--pdf", action="store_true", help="PDF, to sign or send")
            sub.add_argument("--docx", action="store_true", help="Word, when the other side asks for it")
            sub.add_argument("--final", action="store_true", help="refuse unless complete, decided and reviewed")
            sub.add_argument("--notes", action="store_true", help="keep the drafting notes, for your own reading or your lawyer")
            sub.add_argument("--reviewed-by", help="name of the reviewer (or put it in the data file under _status)")
            sub.add_argument("--reviewed-on", help="date of the review")
            sub.add_argument("--accent", help="heading colour, such as #1d3a5f")
            sub.add_argument("--logo", help="image file placed on top")
    args = parser.parse_args()

    if args.command == "doctor":
        found = list(dict.fromkeys(browsers()))
        print("browser:     " + (found[0] if found else "none"))
        print("WeasyPrint:  " + ("yes" if weasyprint() else "no"))
        print("LibreOffice: " + (shutil.which("soffice") or shutil.which("libreoffice") or "no"))
        print("pdftotext:   " + (shutil.which("pdftotext") or "no (only needed to compare PDFs)"))
        return 0
    if args.command == "compare":
        text, _ = compare(args.old, args.new)
        if args.out:
            Path(args.out).write_text(text + "\n", encoding="utf-8")
            print(f"wrote {args.out}")
        else:
            print(text)
        return 0
    if args.command == "fields":
        root = load(args.template)
        fields, decisions, lists = inventory(root)
        print("Decisions")
        for key, entry in decisions.items():
            print(f"  {key}: {' | '.join(entry['values']) or 'true | false'}" + (f"   {entry['label']}" if entry["label"] else ""))
        print("Fields")
        for key, label in fields.items():
            print(f"  {key}" + (f": {label}" if label else ""))
        for key, columns in lists.items():
            print(f"List {key}, one entry per line, each with: {', '.join(columns)}")
        return 0
    if args.command == "start":
        target = Path(args.data)
        if target.exists():
            raise Problem(f"{target} already exists; it was left alone")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(skeleton(load(args.template)), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"wrote {target}. Fill it in, then run check.")
        return 0

    data = read_data(args.data)
    if args.command == "check":
        lines = report(prepare(args.template, data, review=args.review, lang=args.lang), args.template, data)
        reviewed = (data.get("_status") or {}).get("reviewed_by")
        print("\n".join(lines) or "complete: every field filled, every decision made")
        print(f"review: {reviewed or 'nobody named yet, the document stays a draft'}")
        return 1 if [l for l in lines if not l.startswith("warning")] else 0

    if args.reviewed_by or args.reviewed_on:
        data["_status"] = {**(data.get("_status") or {}), **{k: v for k, v in (("reviewed_by", args.reviewed_by), ("reviewed_on", args.reviewed_on)) if v}}
    if args.accent and not re.fullmatch(r"#[0-9a-fA-F]{6}", args.accent):
        raise Problem("--accent must look like #1d3a5f")
    doc = prepare(args.template, data, notes=args.notes, review=args.review, lang=args.lang)
    lines = report(doc, args.template, data)
    blocking = [l for l in lines if not l.startswith("warning")]
    if args.final:
        if args.notes:
            raise Problem("--final and --notes do not go together: the notes are internal")
        if not doc["reviewed"]:
            blocking.append("nobody is named as the reviewer (_status.reviewed_by and _status.reviewed_on)")
        if blocking:
            raise Problem("this is not final yet:\n  " + "\n  ".join(blocking))
    for line in lines:
        print(line, file=sys.stderr)
    out = Path(args.out)
    if out.is_dir():
        raise Problem(f"--out needs a file name without extension, and {out} is a folder")
    if out.suffix.lower() in (".html", ".pdf", ".docx", ".md"):
        out = out.with_suffix("")
    out.parent.mkdir(parents=True, exist_ok=True)
    target = lambda kind: out.with_name(out.name + kind)
    if Path(args.template).resolve() in (target(".html").resolve(), target(".md").resolve() if args.md else None):
        raise Problem("--out would overwrite the template")
    if args.md:
        target(".md").write_text(md(doc, args.notes), encoding="utf-8")
        print(f"wrote {target('.md')}")
    if args.pdf or args.docx or not args.md:
        target(".html").write_text(page_html(doc, args.notes, args.accent, args.logo), encoding="utf-8")
        print(f"wrote {target('.html')}")
    word = docx(doc, args.notes, args.accent) if args.docx or args.pdf else b""
    if args.docx:
        target(".docx").write_bytes(word)
        print(f"wrote {target('.docx')}")
    if args.pdf:
        engine = write_pdf(target(".html"), target(".pdf"), word)
        print(f"wrote {target('.pdf')} with {engine}, sha256 {hashlib.sha256(target('.pdf').read_bytes()).hexdigest()}")
    if not doc["reviewed"]:
        print("status: draft, waiting for review")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Problem as problem:
        print(f"document.py: {problem}", file=sys.stderr)
        sys.exit(2)
