#!/usr/bin/env python3
"""Static accessibility check of one HTML page. Python 3 standard library only.

Reads an HTML file or fetches a URL and reports the WCAG 2.2 problems that can
be found in the markup without a browser. It does not run JavaScript, does not
load external stylesheets and cannot judge meaning. A clean report is not a
statement that the page is accessible: it only means the mechanical faults
listed under "What this script checks" were not found.

Examples:
  python3 scripts/a11y_check.py page.html
  python3 scripts/a11y_check.py https://example.com/pricing
  python3 scripts/a11y_check.py https://example.com --json > findings.json
  python3 scripts/a11y_check.py page.html --strict   # exit code 1 on high findings

Network use: with a URL the script sends one GET request to that URL and
nothing else. With a file it uses no network at all.
"""

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser

MAX_BYTES = 3_000_000
USER_AGENT = "a11y-check/1.0 (static accessibility check; Python urllib)"

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "param", "source", "track", "wbr"}
SKIP_TEXT = {"script", "style", "template", "noscript"}

VAGUE_LINKS = {
    # en
    "click here", "here", "read more", "more", "learn more", "link", "this link",
    "details", "more info", "more information", "continue", "see more",
    # pl
    "kliknij tutaj", "tutaj", "czytaj więcej", "więcej", "zobacz więcej", "link",
    # de
    "hier klicken", "hier", "mehr", "weiterlesen", "mehr erfahren", "mehr lesen",
    # fr
    "cliquez ici", "ici", "lire la suite", "en savoir plus", "plus",
    # nl
    "klik hier", "hier", "lees meer", "meer", "meer informatie", "lees verder",
    # et
    "kliki siia", "siit", "loe edasi", "loe lähemalt", "rohkem",
}
SUSPICIOUS_ALT = re.compile(
    r"^(image|img|photo|picture|graphic|icon|logo|screenshot|banner|untitled|"
    r"obraz|zdjęcie|grafika|bild|foto|image|afbeelding|pilt)\s*\d*$|"
    r"\.(png|jpe?g|gif|svg|webp|avif)$", re.I)

NAMED_COLOURS = {
    "black": (0, 0, 0), "white": (255, 255, 255), "red": (255, 0, 0),
    "green": (0, 128, 0), "blue": (0, 0, 255), "gray": (128, 128, 128),
    "grey": (128, 128, 128), "silver": (192, 192, 192), "yellow": (255, 255, 0),
    "orange": (255, 165, 0), "purple": (128, 0, 128), "navy": (0, 0, 128),
    "teal": (0, 128, 128), "maroon": (128, 0, 0), "lime": (0, 255, 0),
    "aqua": (0, 255, 255), "fuchsia": (255, 0, 255), "olive": (128, 128, 0),
    "lightgray": (211, 211, 211), "lightgrey": (211, 211, 211),
    "darkgray": (169, 169, 169), "darkgrey": (169, 169, 169),
    "dimgray": (105, 105, 105), "dimgrey": (105, 105, 105),
    "whitesmoke": (245, 245, 245), "gainsboro": (220, 220, 220),
}


class Node:
    __slots__ = ("tag", "attrs", "children", "parent", "line")

    def __init__(self, tag, attrs, parent, line):
        self.tag = tag
        self.attrs = attrs
        self.children = []
        self.parent = parent
        self.line = line


class TreeBuilder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root", {}, None, 0)
        self.cur = self.root

    def handle_starttag(self, tag, attrs):
        node = Node(tag, {k.lower(): (v if v is not None else "") for k, v in attrs},
                    self.cur, self.getpos()[0])
        self.cur.children.append(node)
        if tag not in VOID:
            self.cur = node

    def handle_startendtag(self, tag, attrs):
        node = Node(tag, {k.lower(): (v if v is not None else "") for k, v in attrs},
                    self.cur, self.getpos()[0])
        self.cur.children.append(node)

    def handle_endtag(self, tag):
        n = self.cur
        while n is not None and n.tag != tag:
            n = n.parent
        if n is not None and n.parent is not None:
            self.cur = n.parent

    def handle_data(self, data):
        self.cur.children.append(data)


def walk(node):
    for c in node.children:
        if isinstance(c, Node):
            yield c
            yield from walk(c)


def hidden(node):
    a = node.attrs
    if "hidden" in a or a.get("aria-hidden", "").lower() == "true":
        return True
    style = a.get("style", "").replace(" ", "").lower()
    return "display:none" in style or "visibility:hidden" in style


def text_of(node, with_alt=True):
    """Visible text of a node, including alt text of images and aria-labels inside."""
    parts = []
    for c in node.children:
        if isinstance(c, str):
            parts.append(c)
        elif c.tag in SKIP_TEXT or hidden(c):
            continue
        elif c.tag == "img":
            if with_alt:
                parts.append(c.attrs.get("alt", ""))
        elif c.tag == "svg":
            if with_alt:
                parts.append(c.attrs.get("aria-label", ""))
                for t in walk(c):
                    if t.tag == "title":
                        parts.append(text_of(t))
        else:
            if with_alt and c.attrs.get("aria-label"):
                parts.append(c.attrs["aria-label"])
            parts.append(text_of(c, with_alt))
    return re.sub(r"\s+", " ", " ".join(parts)).strip()


def acc_name(node, by_id):
    """A rough accessible name: aria-labelledby, aria-label, content, title."""
    a = node.attrs
    if a.get("aria-labelledby"):
        names = [text_of(by_id[i]) for i in a["aria-labelledby"].split() if i in by_id]
        joined = " ".join(n for n in names if n)
        if joined:
            return joined
    if a.get("aria-label", "").strip():
        return a["aria-label"].strip()
    t = text_of(node)
    if t:
        return t
    return a.get("title", "").strip()


def parse_colour(value):
    v = value.strip().lower()
    v = re.sub(r"\s*!important", "", v)
    if v in NAMED_COLOURS:
        return NAMED_COLOURS[v]
    m = re.fullmatch(r"#([0-9a-f]{3}|[0-9a-f]{6})", v)
    if m:
        h = m.group(1)
        if len(h) == 3:
            h = "".join(ch * 2 for ch in h)
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    m = re.fullmatch(r"rgb\(\s*(\d{1,3})\s*[, ]\s*(\d{1,3})\s*[, ]\s*(\d{1,3})\s*\)", v)
    if m:
        rgb = tuple(int(x) for x in m.groups())
        if all(0 <= x <= 255 for x in rgb):
            return rgb
    return None  # alpha, gradients, variables and the rest are not judged


def luminance(rgb):
    def chan(c):
        s = c / 255
        return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4
    r, g, b = (chan(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(fg, bg):
    l1, l2 = sorted((luminance(fg), luminance(bg)), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


def declarations(css):
    out = {}
    for part in css.split(";"):
        if ":" in part:
            k, v = part.split(":", 1)
            out[k.strip().lower()] = v.strip()
    return out


def colour_pair(decl):
    fg = parse_colour(decl["color"]) if "color" in decl else None
    bg_raw = decl.get("background-color") or decl.get("background")
    bg = parse_colour(bg_raw) if bg_raw else None
    return fg, bg


class Report:
    def __init__(self):
        self.items = []

    def add(self, severity, check, sc, message, line=None, fix=None, count=1):
        self.items.append({"severity": severity, "check": check, "wcag": sc,
                           "message": message, "line": line, "fix": fix, "count": count})


def check(html):
    tb = TreeBuilder()
    tb.feed(html)
    root = tb.root
    nodes = list(walk(root))
    rep = Report()
    by_id = {}
    dup = {}
    for n in nodes:
        i = n.attrs.get("id")
        if i:
            if i in by_id:
                dup.setdefault(i, [by_id[i].line]).append(n.line)
            else:
                by_id[i] = n

    # Language of page (3.1.1)
    html_el = next((n for n in nodes if n.tag == "html"), None)
    if html_el is None or not html_el.attrs.get("lang", "").strip():
        rep.add("high", "missing-lang", "3.1.1 Language of Page (A)",
                "The <html> element has no lang attribute.",
                html_el.line if html_el else None,
                'Add the page language, for example <html lang="pl">.')

    # Page title (2.4.2)
    title = next((n for n in nodes if n.tag == "title" and n.parent and n.parent.tag == "head"), None)
    if title is None or not text_of(title):
        rep.add("high", "missing-title", "2.4.2 Page Titled (A)",
                "The page has no <title> or it is empty.", None,
                "Write a title that names the page and the site.")

    # Images (1.1.1)
    for n in nodes:
        if n.tag == "img" and not hidden(n):
            role = n.attrs.get("role", "").lower()
            if "alt" not in n.attrs and role not in ("presentation", "none") \
                    and not n.attrs.get("aria-label") and not n.attrs.get("aria-labelledby"):
                src = n.attrs.get("src", "")[-60:]
                rep.add("high", "img-no-alt", "1.1.1 Non-text Content (A)",
                        f"Image without alt attribute: {src}", n.line,
                        'Describe what the image tells the reader, or use alt="" if it is decoration.')
            elif n.attrs.get("alt") and SUSPICIOUS_ALT.search(n.attrs["alt"].strip()):
                rep.add("medium", "img-weak-alt", "1.1.1 Non-text Content (A)",
                        f'Alt text looks like a file name or a placeholder: "{n.attrs["alt"]}"', n.line,
                        "Say what the image shows and why it is there.")
        if n.tag == "input" and n.attrs.get("type", "").lower() == "image" and not n.attrs.get("alt"):
            rep.add("high", "input-image-no-alt", "1.1.1 Non-text Content (A)",
                    "Image button without alt text.", n.line, "Add alt text that names the action.")

    # Form fields (1.3.1, 3.3.2, 4.1.2)
    labels_for = set()
    for n in nodes:
        if n.tag == "label" and n.attrs.get("for"):
            labels_for.add(n.attrs["for"])
    for n in nodes:
        if n.tag not in ("input", "select", "textarea") or hidden(n):
            continue
        typ = n.attrs.get("type", "text").lower()
        if n.tag == "input" and typ in ("hidden", "submit", "reset", "button", "image"):
            continue
        labelled = (n.attrs.get("id") in labels_for
                    or n.attrs.get("aria-label", "").strip()
                    or n.attrs.get("aria-labelledby", "").strip())
        p = n.parent
        while p is not None and not labelled:
            if p.tag == "label":
                labelled = True
            p = p.parent
        ident = n.attrs.get("name") or n.attrs.get("id") or typ
        if not labelled:
            if n.attrs.get("title", "").strip():
                rep.add("medium", "field-title-only", "3.3.2 Labels or Instructions (A)",
                        f"Field '{ident}' is named only by a title attribute, which most people never see.",
                        n.line, "Add a visible <label> linked with for and id.")
            elif n.attrs.get("placeholder", "").strip():
                rep.add("high", "field-placeholder-only", "3.3.2 Labels or Instructions (A); 4.1.2 Name, Role, Value (A)",
                        f"Field '{ident}' has a placeholder but no label. The hint disappears when typing starts.",
                        n.line, "Add a visible <label> linked with for and id. Keep the placeholder for an example only.")
            else:
                rep.add("high", "field-no-label", "1.3.1 Info and Relationships (A); 4.1.2 Name, Role, Value (A)",
                        f"Field '{ident}' has no label.", n.line,
                        "Add a visible <label> linked with for and id.")
        if typ in ("email", "tel") or (n.attrs.get("name", "").lower() in
                                       ("email", "e-mail", "phone", "tel", "name", "firstname", "lastname")):
            if "autocomplete" not in n.attrs:
                rep.add("low", "field-no-autocomplete", "1.3.5 Identify Input Purpose (AA)",
                        f"Field '{ident}' collects personal details but has no autocomplete attribute.",
                        n.line, 'Add autocomplete, for example autocomplete="email".')

    # Buttons and links without a name (2.4.4, 4.1.2), vague link text
    vague = {}
    for n in nodes:
        if hidden(n):
            continue
        is_button = n.tag == "button" or n.attrs.get("role", "").lower() == "button" or \
            (n.tag == "input" and n.attrs.get("type", "").lower() in ("submit", "button", "reset"))
        if is_button:
            name = n.attrs.get("value", "").strip() if n.tag == "input" else acc_name(n, by_id)
            if n.tag == "input" and not name and n.attrs.get("type", "").lower() in ("submit", "reset"):
                continue  # browsers supply a default label
            if not name:
                rep.add("high", "button-no-name", "4.1.2 Name, Role, Value (A)",
                        "Button without text or accessible name (often an icon button).", n.line,
                        'Add visible text, or aria-label="..." that names the action.')
        elif n.tag == "a" and "href" in n.attrs:
            name = acc_name(n, by_id)
            if not name:
                rep.add("high", "link-no-name", "2.4.4 Link Purpose (In Context) (A); 4.1.2 Name, Role, Value (A)",
                        f"Link without text: {n.attrs.get('href', '')[:60]}", n.line,
                        "Add link text, or alt text on the image inside the link.")
            elif name.lower().strip(" .>»→") in VAGUE_LINKS:
                vague.setdefault(name.lower(), []).append(n.line)
        if n.tag in ("div", "span") and "onclick" in n.attrs and "tabindex" not in n.attrs \
                and not n.attrs.get("role"):
            rep.add("high", "click-not-focusable", "2.1.1 Keyboard (A)",
                    f"<{n.tag}> with onclick cannot be reached or used with a keyboard.", n.line,
                    "Use a <button> or <a href>.")
    for name, lines in vague.items():
        rep.add("medium", "link-vague-text", "2.4.4 Link Purpose (In Context) (A)",
                f'Link text "{name}" says nothing out of context ({len(lines)} time(s)).', lines[0],
                "Name the destination: 'See prices', not 'click here'.", len(lines))

    # Headings (1.3.1, 2.4.6)
    heads = [(int(n.tag[1]), n) for n in nodes if re.fullmatch(r"h[1-6]", n.tag) and not hidden(n)]
    h1 = [n for lvl, n in heads if lvl == 1]
    if not heads:
        rep.add("medium", "no-headings", "1.3.1 Info and Relationships (A)",
                "The page has no headings. Screen reader users navigate by them.", None,
                "Mark the page title as <h1> and section titles as <h2>.")
    else:
        if not h1:
            rep.add("medium", "no-h1", "1.3.1 Info and Relationships (A)",
                    "No <h1> on the page.", heads[0][1].line, "Make the main title an <h1>.")
        elif len(h1) > 1:
            rep.add("low", "several-h1", "1.3.1 Info and Relationships (A)",
                    f"{len(h1)} <h1> elements. One main heading is easier to navigate.", h1[1].line,
                    "Keep one <h1>, demote the rest.")
        prev = None
        for lvl, n in heads:
            if not text_of(n):
                rep.add("medium", "empty-heading", "2.4.6 Headings and Labels (AA)",
                        f"Empty <{n.tag}>.", n.line, "Remove it or give it text.")
            if prev is not None and lvl > prev + 1:
                rep.add("low", "heading-skip", "1.3.1 Info and Relationships (A)",
                        f"Heading level jumps from h{prev} to h{lvl}: \"{text_of(n)[:50]}\"", n.line,
                        "Use levels in order so the headings read as an outline.")
            prev = lvl

    # Duplicate ids
    for i, lines in dup.items():
        referenced = i in labels_for or any(
            i in n.attrs.get(k, "").split() for n in nodes
            for k in ("aria-labelledby", "aria-describedby", "aria-controls"))
        rep.add("high" if referenced else "low", "duplicate-id",
                "1.3.1 / 4.1.2 when the id is used by a label or ARIA reference",
                f'id="{i}" appears {len(lines)} times' +
                (" and a label or ARIA attribute points to it." if referenced else "."),
                lines[1], "Make each id unique.", len(lines))

    # Viewport zoom (1.4.4), tabindex (2.4.3), meta refresh (2.2.1), media, iframes
    for n in nodes:
        if n.tag == "meta" and n.attrs.get("name", "").lower() == "viewport":
            c = n.attrs.get("content", "").replace(" ", "").lower()
            m = re.search(r"maximum-scale=([0-9.]+)", c)
            if "user-scalable=no" in c or "user-scalable=0" in c or (m and float(m.group(1)) < 2):
                rep.add("high", "zoom-blocked", "1.4.4 Resize Text (AA)",
                        "The viewport meta tag stops people from zooming.", n.line,
                        "Remove user-scalable=no and any maximum-scale below 2.")
        if n.tag == "meta" and n.attrs.get("http-equiv", "").lower() == "refresh":
            rep.add("medium", "meta-refresh", "2.2.1 Timing Adjustable (A)",
                    "The page refreshes or redirects on a timer.", n.line,
                    "Use a server redirect, or let the person control the timing.")
        ti = n.attrs.get("tabindex", "")
        if re.fullmatch(r"\d+", ti) and int(ti) > 0:
            rep.add("medium", "positive-tabindex", "2.4.3 Focus Order (A)",
                    f'tabindex="{ti}" overrides the natural focus order.', n.line,
                    'Use tabindex="0" or reorder the markup.')
        if n.tag in ("video", "audio") and "autoplay" in n.attrs and "muted" not in n.attrs:
            rep.add("medium", "autoplay-sound", "1.4.2 Audio Control (A)",
                    f"<{n.tag}> plays automatically with sound.", n.line,
                    "Do not autoplay, or start muted with visible controls.")
        if n.tag == "video" and not any(isinstance(c, Node) and c.tag == "track" for c in n.children):
            rep.add("low", "video-no-track", "1.2.2 Captions (Prerecorded) (A)",
                    "<video> without a <track>. Captions may be burned in or missing: check by eye.",
                    n.line, "Add a captions track if the video has speech.")
        if n.tag == "iframe" and not hidden(n) and not n.attrs.get("title", "").strip() \
                and not n.attrs.get("aria-label"):
            rep.add("medium", "iframe-no-title", "4.1.2 Name, Role, Value (A)",
                    f"<iframe> without a title: {n.attrs.get('src', '')[:60]}", n.line,
                    'Add title="..." that says what the frame contains.')
        if n.tag in ("marquee", "blink"):
            rep.add("medium", "moving-text", "2.2.2 Pause, Stop, Hide (A)",
                    f"<{n.tag}> moves content with no way to stop it.", n.line, "Remove it.")

    # Contrast: inline styles and simple <style> rules that set both colours (1.4.3)
    def judge(fg, bg, where, line):
        ratio = contrast(fg, bg)
        if ratio < 4.5:
            sev = "high" if ratio < 3 else "medium"
            rep.add(sev, "low-contrast", "1.4.3 Contrast (Minimum) (AA)",
                    f"Contrast {ratio:.2f}:1 between text #{'%02x%02x%02x' % fg} and background "
                    f"#{'%02x%02x%02x' % bg} in {where}. Needs 4.5:1 (3:1 for large text of about 24 px, "
                    "or 18.5 px bold).", line,
                    "Darken the text or change the background. Do not round: 4.47 fails.")

    for n in nodes:
        if n.attrs.get("style"):
            fg, bg = colour_pair(declarations(n.attrs["style"]))
            if fg and bg:
                judge(fg, bg, f"inline style on <{n.tag}>", n.line)
    css = "\n".join(text_of_raw(n) for n in nodes if n.tag == "style")
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", css):
        sel, body = m.group(1).strip(), m.group(2)
        fg, bg = colour_pair(declarations(body))
        if fg and bg:
            judge(fg, bg, f"style rule '{sel[:50]}'", None)
    if re.search(r"outline\s*:\s*(none|0)\b", css) and not re.search(r":focus(-visible)?[^{]*\{[^}]*"
                                                                    r"(outline\s*:\s*(?!none|0)|box-shadow|border)", css):
        rep.add("medium", "outline-removed", "2.4.7 Focus Visible (AA)",
                "A style rule removes the focus outline and no replacement :focus style was found in the page's own <style>.",
                None, "Restore the outline or add a clear :focus-visible style. Confirm with the Tab key.")
    return rep


def text_of_raw(node):
    return "".join(c for c in node.children if isinstance(c, str))


def load(source):
    if re.match(r"^https?://", source, re.I):
        req = urllib.request.Request(source, headers={"User-Agent": USER_AGENT, "Accept": "text/html"})
        with urllib.request.urlopen(req, timeout=20) as resp:
            raw = resp.read(MAX_BYTES + 1)
            charset = resp.headers.get_content_charset() or "utf-8"
        if len(raw) > MAX_BYTES:
            raw = raw[:MAX_BYTES]
        return raw.decode(charset, errors="replace")
    if "://" in source:
        raise ValueError("Only http and https addresses are fetched.")
    with open(source, "rb") as f:
        return f.read(MAX_BYTES).decode("utf-8", errors="replace")


CANNOT = [
    "Keyboard use: whether every control can be reached and used, focus order, focus traps (2.1.1, 2.1.2, 2.4.3)",
    "Whether focus is visible and not hidden behind sticky bars or the cookie banner (2.4.7, 2.4.11)",
    "Contrast of colours set in external stylesheets, variables, gradients, images or by scripts (1.4.3, 1.4.11)",
    "Whether alt text, labels, headings and link texts make sense (1.1.1, 2.4.6)",
    "Zoom to 200%, reflow at 320 px width, text spacing (1.4.4, 1.4.10, 1.4.12)",
    "Target size of touch controls (2.5.8)",
    "Error messages, their wording and whether screen readers announce them (3.3.1, 3.3.3, 4.1.3)",
    "Content drawn by JavaScript after load, dialogs, menus, single-page apps",
    "Captions and transcripts of video and audio (1.2.x), motion and flashing (2.2.2, 2.3.1)",
    "Login and checkout flows, timeouts, redundant entry (2.2.1, 3.3.7, 3.3.8)",
]
ORDER = {"high": 0, "medium": 1, "low": 2}


def main():
    ap = argparse.ArgumentParser(
        description="Static accessibility check of one HTML page against the WCAG 2.2 problems "
                    "that can be found without a browser.",
        epilog="A clean result is not proof of accessibility. Do the manual checks as well.")
    ap.add_argument("source", help="path to an HTML file, or an http(s) URL")
    ap.add_argument("--json", action="store_true", help="print findings as JSON")
    ap.add_argument("--strict", action="store_true", help="exit with code 1 if any high finding exists")
    args = ap.parse_args()
    try:
        html = load(args.source)
    except (OSError, ValueError, urllib.error.URLError) as e:
        print(f"Could not read {args.source}: {e}", file=sys.stderr)
        return 2
    rep = check(html)
    items = sorted(rep.items, key=lambda i: (ORDER[i["severity"]], i["check"], i["line"] or 0))
    counts = {s: sum(1 for i in items if i["severity"] == s) for s in ORDER}
    if args.json:
        print(json.dumps({"source": args.source, "counts": counts, "findings": items,
                          "not_checked": CANNOT}, indent=2, ensure_ascii=False))
    else:
        print(f"Static accessibility check: {args.source}")
        print(f"Findings: {counts['high']} high, {counts['medium']} medium, {counts['low']} low\n")
        for i in items:
            where = f" (line {i['line']})" if i["line"] else ""
            print(f"[{i['severity'].upper()}] {i['check']}{where}")
            print(f"  {i['message']}")
            print(f"  WCAG: {i['wcag']}")
            if i["fix"]:
                print(f"  Fix: {i['fix']}")
            print()
        if not items:
            print("No mechanical faults found in the markup. That is a start, not a pass.\n")
        print("This script did NOT check:")
        for c in CANNOT:
            print(f"  - {c}")
        print("\nSeverity: high blocks someone from using the page; medium makes it hard; "
              "low is worth fixing while you are there.")
    return 1 if (args.strict and counts["high"]) else 0


if __name__ == "__main__":
    sys.exit(main())
