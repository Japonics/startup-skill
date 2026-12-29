#!/usr/bin/env python3
"""Check a built landing page before it is published.

Reads HTML files on disk (and the CSS and images they point to) and reports
what a reviewer would otherwise have to find by eye:

  - placeholders left in the page ([[...]], lorem ipsum, TODO)
  - the basics of a readable, findable page: lang, title, description,
    viewport, exactly one h1, heading order, Open Graph tags
  - accessibility basics that can be read from markup: images without alt,
    inputs without a label, links and buttons without a name, positive tabindex
  - anything loaded from another host (fonts, scripts, pixels, embeds):
    each one is a request that tells a third party about the visitor and
    may need consent
  - inline event handlers and scripts, cookie writes, autoplaying media
  - the legal footer: an address element, an email address, and links that
    look like a legal notice and a privacy policy
  - weight: bytes of HTML, CSS, scripts and images referenced locally

It reads files only. It makes no network requests and changes nothing.
It cannot judge the copy, the contrast of colours or whether the company
details are correct: those stay with the reviewer.

Usage:
  python3 page_check.py path/to/site            # every .html in the folder
  python3 page_check.py path/to/index.html --lang de
Exit status: 0 no failures, 1 at least one [FAIL], 2 could not run.

Python 3.8+, standard library only.
"""
import argparse
import json
import os
import re
import sys
from html.parser import HTMLParser
from urllib.parse import urlparse

# Names of a legal notice only. "About", "contact" or "company" say nothing about
# whether the register details are there.
LEGAL_WORDS = ("legal notice", "legal-notice", "legal information", "legal details",
               "company details", "company information", "imprint", "impressum",
               "mentions légales", "mentions-legales", "mentions legales",
               "nota prawna", "nota-prawna", "informacje prawne", "dane firmy",
               "dane-firmy", "colofon", "bedrijfsgegevens", "juridische informatie",
               "õigusteave", "õiguslik teave", "ettevõtte andmed")
PRIVACY_WORDS = ("privacy", "datenschutz", "prywatno", "confidentialit",
                 "privacyverklaring", "privaatsus", "protection des données",
                 "données personnelles")
WEIGHT_WARN = 500 * 1024
WEIGHT_FAIL = 1500 * 1024


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang = None
        self.title = ""
        self.meta = {}
        self.og = {}
        self.headings = []
        self.images = []
        self.inputs = []
        self.labels_for = set()
        self.resources = []      # (tag, url)
        self.links = []          # (href, text)
        self.inline_scripts = 0
        self.handlers = []
        self.tabindex = []
        self.autoplay = []
        self.unnamed = []
        self.has_address = False
        self.has_main = False
        self.has_viewport = False
        self.text = []
        self._stack = []
        self._capture = None
        self._buf = []
        self._label_depth = 0

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        for k in a:
            if k.startswith("on"):
                self.handlers.append("%s %s" % (tag, k))
        if a.get("tabindex", "").lstrip("+").isdigit() and int(a["tabindex"]) > 0:
            self.tabindex.append(tag)
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "meta":
            name = a.get("name", "").lower()
            prop = a.get("property", "").lower()
            if name:
                self.meta[name] = a.get("content", "")
            if prop.startswith("og:"):
                self.og[prop] = a.get("content", "")
                if prop == "og:image":
                    self.resources.append(("og:image", a.get("content", "")))
            if name == "viewport":
                self.has_viewport = True
            if a.get("http-equiv", "").lower() == "refresh":
                self.handlers.append("meta refresh")
        elif tag == "link":
            rel = a.get("rel", "").lower()
            if a.get("href") and rel != "canonical":
                self.resources.append(("link " + rel, a["href"]))
        elif tag == "script":
            if a.get("src"):
                self.resources.append(("script", a["src"]))
            elif a.get("type", "").lower() not in ("application/ld+json",):
                self.inline_scripts += 1
        elif tag in ("img", "source", "iframe", "video", "audio", "embed", "object"):
            src = a.get("src") or a.get("data") or ""
            if not src and a.get("srcset"):
                src = a["srcset"].split(",")[0].split()[0]
            if src:
                self.resources.append((tag, src))
            if tag == "img":
                self.images.append({"src": src, "alt": a.get("alt"),
                                    "width": a.get("width"), "height": a.get("height"),
                                    "hidden": a.get("aria-hidden") == "true"
                                    or a.get("role") == "presentation"})
            if tag in ("video", "audio") and "autoplay" in a:
                self.autoplay.append(tag)
        elif tag in ("input", "select", "textarea"):
            if a.get("type", "text").lower() not in ("hidden", "submit", "button", "image"):
                self.inputs.append({"id": a.get("id"), "name": a.get("name"),
                                    "aria": a.get("aria-label") or a.get("aria-labelledby"),
                                    "wrapped": self._label_depth > 0,
                                    "type": a.get("type", "text"),
                                    "autocomplete": a.get("autocomplete")})
        elif tag == "label":
            self._label_depth += 1
            if a.get("for"):
                self.labels_for.add(a["for"])
        elif tag == "address":
            self.has_address = True
        elif tag == "main":
            self.has_main = True
        if tag in ("title", "h1", "h2", "h3", "h4", "h5", "h6", "a", "button"):
            self._stack.append((tag, a))
            self._capture = tag
            self._buf = []

    def handle_endtag(self, tag):
        if tag == "label" and self._label_depth:
            self._label_depth -= 1
        if self._stack and self._stack[-1][0] == tag:
            t, a = self._stack.pop()
            text = " ".join("".join(self._buf).split())
            if t == "title":
                self.title = text
            elif t in ("h1", "h2", "h3", "h4", "h5", "h6"):
                self.headings.append((int(t[1]), text))
            elif t == "a":
                self.links.append((a.get("href", ""), text or a.get("aria-label", "")))
                if not text and not a.get("aria-label") and a.get("href"):
                    self.unnamed.append("link to " + a.get("href", ""))
            elif t == "button":
                if not text and not a.get("aria-label"):
                    self.unnamed.append("button")
            self._capture = self._stack[-1][0] if self._stack else None
            self._buf = []

    def handle_data(self, data):
        self.text.append(data)
        if self._capture:
            self._buf.append(data)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_comment(self, data):
        pass


def is_external(url):
    u = urlparse(url)
    return bool(u.netloc) or url.startswith("//")


def local_size(base, url):
    u = urlparse(url)
    if u.scheme in ("data", "mailto", "tel") or is_external(url) or not u.path:
        return None
    path = os.path.normpath(os.path.join(base, u.path.lstrip("/")
                                         if u.path.startswith("/") else u.path))
    return os.path.getsize(path) if os.path.isfile(path) else -1


def check(path, want_lang):
    out = []

    def add(level, text):
        out.append((level, text))

    raw = open(path, encoding="utf-8", errors="replace").read()
    page = Page()
    page.feed(raw)
    base = os.path.dirname(os.path.abspath(path))
    visible = re.sub(r"<!--.*?-->", "", raw, flags=re.S)

    # placeholders
    left = sorted(set(re.findall(r"\[\[[^\]]{0,60}\]\]", visible)))
    if left:
        add("fail", "%d placeholder(s) left, for example: %s"
            % (len(left), "; ".join(left[:4])))
    for word in ("lorem ipsum", "TODO", "FIXME", "yourcompany.", "example.com"):
        if word.lower() in visible.lower():
            add("fail", "Template text left in the page: \"%s\"" % word)

    # document basics
    if not page.lang:
        add("fail", "<html> has no lang attribute. Screen readers and translators "
            "need it (WCAG 3.1.1).")
    elif want_lang and not page.lang.lower().startswith(want_lang.lower()):
        add("fail", "lang is \"%s\" but the page should be \"%s\"." % (page.lang, want_lang))
    if not page.has_viewport:
        add("fail", "No viewport meta tag: the page will not fit a phone.")
    if not page.title:
        add("fail", "No <title>.")
    else:
        if len(page.title) > 65:
            add("warn", "Title is %d characters; search results cut long titles. "
                "Aim for 65 or fewer." % len(page.title))
        if page.title.strip().lower() in ("home", "homepage", "start", "strona główna",
                                          "startseite", "accueil", "index"):
            add("fail", "Title \"%s\" says nothing. Put the product and what it is."
                % page.title)
    desc = page.meta.get("description", "")
    if not desc:
        add("warn", "No meta description.")
    elif not 50 <= len(desc) <= 170:
        add("warn", "Meta description is %d characters; 50 to 170 reads well in "
            "search results." % len(desc))
    if page.meta.get("robots", "").lower().find("noindex") >= 0:
        add("warn", "robots is set to noindex: search engines will skip the page. "
            "Right for a draft, wrong for launch.")

    # headings
    h1 = [t for lvl, t in page.headings if lvl == 1]
    if len(h1) != 1:
        add("fail", "%d h1 headings; a page needs exactly one." % len(h1))
    elif len(h1[0].split()) > 16:
        add("warn", "The h1 has %d words. A headline that long is not read in one "
            "look." % len(h1[0].split()))
    prev = 0
    for lvl, t in page.headings:
        if prev and lvl > prev + 1:
            add("warn", "Heading level jumps from h%d to h%d at \"%s\"."
                % (prev, lvl, t[:40]))
        prev = lvl
    if not page.has_main:
        add("warn", "No <main> element: keyboard and screen reader users cannot "
            "jump to the content.")

    # Open Graph
    is_home = os.path.basename(path).lower() in ("index.html", "index.htm")
    for prop in ("og:title", "og:type", "og:image", "og:url"):
        if is_home and not page.og.get(prop):
            add("warn", "Missing %s: a shared link will show without it." % prop)
    if page.og.get("og:image") and not page.og.get("og:image:alt"):
        add("warn", "og:image has no og:image:alt.")
    img = page.og.get("og:image", "")
    if img and not img.startswith("https://"):
        add("warn", "og:image should be a full https:// address; relative paths "
            "are not resolved by most networks.")

    # accessibility that markup can show
    for im in page.images:
        if im["alt"] is None and not im["hidden"]:
            add("fail", "Image without alt: %s. Describe it, or use alt=\"\" if it "
                "is decoration." % (im["src"] or "(no src)"))
        if not (im["width"] and im["height"]):
            add("warn", "Image without width and height: %s. The page jumps while "
                "it loads." % (im["src"] or "(no src)"))
    for inp in page.inputs:
        labelled = inp["aria"] or inp["wrapped"] or (inp["id"] in page.labels_for)
        if not labelled:
            add("fail", "Form field \"%s\" has no label (WCAG 3.3.2). A placeholder "
                "is not a label." % (inp["name"] or inp["id"] or inp["type"]))
        if inp["type"] == "email" and not inp["autocomplete"]:
            add("warn", "Email field without autocomplete=\"email\".")
    for u in page.unnamed:
        add("fail", "A %s has no text or aria-label." % u)
    if page.tabindex:
        add("warn", "Positive tabindex on: %s. It breaks the keyboard order."
            % ", ".join(sorted(set(page.tabindex))))
    for tag in page.autoplay:
        add("warn", "<%s autoplay>: moving or sounding content needs a way to stop "
            "it, and delays the page." % tag)

    # third parties and scripts
    hosts = {}
    for tag, url in page.resources:
        if tag == "og:image":
            continue
        if is_external(url):
            hosts.setdefault(urlparse(url if "://" in url else "https:" + url).netloc,
                             []).append(tag)
    for host, kinds in sorted(hosts.items()):
        add("fail", "Loads from another host: %s (%s). Each such request tells a "
            "third party about the visitor; fonts, analytics and embeds may need "
            "consent. Host the file yourself or remove it."
            % (host, ", ".join(sorted(set(kinds)))))
    if page.inline_scripts:
        add("warn", "%d inline script(s). Check that none sets cookies or loads "
            "trackers." % page.inline_scripts)
    if page.handlers:
        add("warn", "Inline handlers or refresh: %s." % ", ".join(sorted(set(page.handlers))[:6]))
    if re.search(r"document\.cookie|localStorage|sessionStorage", raw):
        add("warn", "The page writes to cookies or browser storage. Storing "
            "anything not strictly necessary needs consent first.")

    # legal footer
    text = " ".join(" ".join(page.text).split())
    if not page.has_address and is_home:
        add("warn", "No <address> element: are the company's name and registered "
            "address on the page?")
    if not re.search(r"[\w.+-]+@[\w-]+\.[\w.-]+", text) and \
            not any(h.startswith("mailto:") for h, _ in page.links):
        add("fail", "No email address on the page. EU law asks for one "
            "(Directive 2000/31/EC, Art. 5(1)(c)).")
    link_text = " | ".join((t + " " + h).lower() for h, t in page.links)
    if not any(w in link_text for w in PRIVACY_WORDS):
        add("fail", "No link that looks like a privacy policy.")
    if not any(w in link_text for w in LEGAL_WORDS) and not page.has_address:
        add("fail", "No <address> element and no link to a legal notice "
            "(Impressum, mentions légales, nota prawna). A link to \"About\" or "
            "\"Contact\" does not count: open it and see what it holds.")
    for href, t in page.links:
        if href in ("", "#") or href.lower().startswith("javascript:"):
            add("fail", "Link \"%s\" goes nowhere." % (t or href))

    # weight and missing files
    total = len(raw.encode("utf-8"))
    seen = set()
    for tag, url in page.resources:
        if url in seen or "[[" in url:
            continue
        seen.add(url)
        size = local_size(base, url)
        if size == -1:
            add("fail", "File not found: %s (%s)." % (url, tag))
        elif size:
            total += size
            if tag == "img" and size > 300 * 1024:
                add("warn", "%s is %d KB. Resize it or save it as WebP or AVIF."
                    % (url, size // 1024))
    level = "fail" if total > WEIGHT_FAIL else "warn" if total > WEIGHT_WARN else "ok"
    add(level, "Page weight with local files: %d KB%s." % (
        total // 1024, "" if level == "ok" else
        " (aim for under %d KB on a first visit)" % (WEIGHT_WARN // 1024)))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Check built landing page files before publishing. Read-only, "
                    "no network.",
        epilog="Exit status: 0 no failures, 1 at least one [FAIL], 2 could not run.")
    ap.add_argument("path", help="an .html file or a folder of them")
    ap.add_argument("--lang", help="expected language code of the page, e.g. de")
    ap.add_argument("--json", action="store_true", help="print findings as JSON")
    args = ap.parse_args(argv)

    if os.path.isdir(args.path):
        files = sorted(os.path.join(dp, f) for dp, _, fs in os.walk(args.path)
                       for f in fs if f.lower().endswith((".html", ".htm")))
    elif os.path.isfile(args.path):
        files = [args.path]
    else:
        print("error: %s not found" % args.path, file=sys.stderr)
        return 2
    if not files:
        print("error: no .html files in %s" % args.path, file=sys.stderr)
        return 2

    results, failed = {}, False
    for f in files:
        results[f] = check(f, args.lang)
        failed = failed or any(lvl == "fail" for lvl, _ in results[f])
    if args.json:
        print(json.dumps({f: [{"level": l, "text": t} for l, t in r]
                          for f, r in results.items()}, indent=2))
    else:
        tag = {"ok": "[ OK ]", "warn": "[WARN]", "fail": "[FAIL]"}
        for f, r in results.items():
            print(f)
            for lvl, t in r:
                print("  %s %s" % (tag[lvl], t))
            print()
        print("Not checked here: the copy, colour contrast, keyboard use, whether "
              "the company details are right, and how the page looks on a phone.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
