#!/usr/bin/env python3
"""Technical search check of one URL. Python 3 standard library only.

Fetches the page, its robots.txt and its sitemap, and reports what a search
engine or an AI search crawler would find in the raw HTML: status and
redirects, indexability, title, description, canonical, hreflang, structured
data, text visible without JavaScript, and which named crawlers robots.txt
lets in.

It does not run JavaScript, does not measure speed or Core Web Vitals, and
cannot see rankings, impressions or what an AI assistant answers. Use Search
Console and PageSpeed Insights for those.

Examples:
  python3 scripts/seo_check.py https://example.com/
  python3 scripts/seo_check.py https://example.com/pl/cennik --check-alternates
  python3 scripts/seo_check.py https://example.com/ --json > search-check.json

Network use: GET requests to the site you name (the page, /robots.txt, the
sitemap, and with --check-alternates up to 12 hreflang alternates). Nothing is
sent anywhere else.
"""

import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
from html.parser import HTMLParser

UA = "seo-check/1.0 (technical check by site owner; Python urllib)"
MAX_BYTES = 3_000_000
TIMEOUT = 20

# Examples of crawler tokens the vendors document, not a complete list. Add
# others with --crawler. Vendor pages: references/ai-search-known-and-speculative.md.
CRAWLERS = [
    ("Googlebot", "Google Search, including AI Overviews and AI Mode", "search"),
    ("Bingbot", "Bing Search", "search"),
    ("OAI-SearchBot", "OpenAI: ChatGPT search", "search"),
    ("Claude-SearchBot", "Anthropic: search in Claude", "search"),
    ("PerplexityBot", "Perplexity: search index", "search"),
    ("ChatGPT-User", "OpenAI: fetch when a user asks (robots.txt may not apply)", "user"),
    ("Claude-User", "Anthropic: fetch when a user asks", "user"),
    ("Perplexity-User", "Perplexity: fetch when a user asks (generally ignores robots.txt)", "user"),
    ("GPTBot", "OpenAI: model training", "training"),
    ("ClaudeBot", "Anthropic: model training", "training"),
    ("Google-Extended", "Google: control token for AI training use, not a crawler", "training"),
]

LANG_RE = re.compile(r"^[a-z]{2,3}(-[a-z]{4})?(-[a-z]{2})?$", re.I)
NOT_REGIONS = {"uk": "use GB for the United Kingdom", "eu": "EU is not a region code"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = None
        self.metas = []
        self.links = []
        self.jsonld = []
        self.h1 = []
        self.lang = None
        self.text_chars = []
        self._stack = []
        self._buf = None
        self.a_count = 0

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "meta":
            self.metas.append(a)
        elif tag == "link":
            self.links.append(a)
        elif tag == "a" and a.get("href"):
            self.a_count += 1
        if tag in ("title", "h1") or (tag == "script" and "ld+json" in a.get("type", "").lower()):
            self._buf = []
            self._stack.append(("ld" if tag == "script" else tag))
        elif tag in ("script", "style", "noscript", "template"):
            self._stack.append("skip")

    def handle_endtag(self, tag):
        if not self._stack:
            return
        top = self._stack[-1]
        if tag == "script" and top == "ld":
            self.jsonld.append("".join(self._buf or []))
        elif tag == "title" and top == "title" and self.title is None:
            self.title = re.sub(r"\s+", " ", "".join(self._buf or [])).strip()
        elif tag == "h1" and top == "h1":
            self.h1.append(re.sub(r"\s+", " ", "".join(self._buf or [])).strip())
        elif not (tag in ("script", "style", "noscript", "template") and top == "skip"):
            return
        self._stack.pop()
        self._buf = None

    def handle_data(self, data):
        if self._stack:
            if self._stack[-1] in ("title", "h1", "ld") and self._buf is not None:
                self._buf.append(data)
            if self._stack[-1] in ("skip", "ld", "title"):
                return
        self.text_chars.append(data)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def fetch(url, follow=True, max_hops=6):
    """Returns (final_url, status, headers, body_text, hops). Follows redirects by hand to record them."""
    hops = []
    opener = urllib.request.build_opener(NoRedirect)
    for _ in range(max_hops):
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,*/*"})
        try:
            resp = opener.open(req, timeout=TIMEOUT)
            status, headers = resp.status, resp.headers
            raw = resp.read(MAX_BYTES)
        except urllib.error.HTTPError as e:
            status, headers = e.code, e.headers
            raw = e.read(MAX_BYTES) if e.fp else b""
        if status in (301, 302, 303, 307, 308) and headers.get("Location") and follow:
            nxt = urllib.parse.urljoin(url, headers["Location"])
            hops.append((url, status, nxt))
            url = nxt
            continue
        charset = headers.get_content_charset() or "utf-8"
        return url, status, headers, raw.decode(charset, errors="replace"), hops
    return url, 0, {}, "", hops


def norm(u):
    p = urllib.parse.urlsplit(u)
    return urllib.parse.urlunsplit((p.scheme.lower(), p.netloc.lower(), p.path or "/", p.query, ""))


def check_hreflang(value):
    v = value.strip()
    if v.lower() == "x-default":
        return None
    if not LANG_RE.match(v):
        return f'"{v}" is not a valid language or language-region code'
    parts = v.split("-")
    if len(parts[0]) != 2:
        return f'"{v}": Google expects a two-letter ISO 639-1 language code first'
    region = parts[-1].lower() if len(parts) > 1 and len(parts[-1]) == 2 else None
    if region in NOT_REGIONS:
        return f'"{v}": {NOT_REGIONS[region]}'
    return None


def main():
    ap = argparse.ArgumentParser(description="Technical search check of one URL: robots.txt, sitemap, "
                                             "indexability, title, description, canonical, hreflang, structured data.")
    ap.add_argument("url", help="full http(s) address of the page to check")
    ap.add_argument("--check-alternates", action="store_true",
                    help="also fetch up to 12 hreflang alternates and check that each links back")
    ap.add_argument("--crawler", action="append", default=[], metavar="TOKEN",
                    help="also check this crawler token against robots.txt; repeat for several. "
                         "The built-in tokens are examples, not a complete list")
    ap.add_argument("--json", action="store_true", help="print the result as JSON")
    args = ap.parse_args()
    if not re.match(r"^https?://", args.url, re.I):
        print("Give a full address starting with http:// or https://", file=sys.stderr)
        return 2

    out = {"url": args.url, "findings": [], "facts": {}}

    def add(level, area, msg):
        out["findings"].append({"level": level, "area": area, "message": msg})

    try:
        final, status, headers, body, hops = fetch(args.url)
    except (urllib.error.URLError, OSError, ValueError) as e:
        print(f"Could not fetch {args.url}: {e}", file=sys.stderr)
        return 2
    f = out["facts"]
    f["final_url"], f["status"], f["redirects"] = final, status, hops
    if not final.startswith("https://"):
        add("problem", "https", "The page is not served over HTTPS.")
    if hops:
        add("note" if len(hops) == 1 else "warning", "redirects",
            f"{len(hops)} redirect(s) before the page: " + " -> ".join([hops[0][0]] + [h[2] for h in hops]))
    if status != 200:
        add("problem", "status", f"The page answers with HTTP {status}. Search engines index pages that answer 200.")

    xrobots = headers.get("X-Robots-Tag", "") if headers else ""
    page = Page()
    page.feed(body)
    metas = {(m.get("name") or m.get("property") or "").lower(): m.get("content", "") for m in page.metas}
    robots_meta = ", ".join(x for x in (metas.get("robots", ""), metas.get("googlebot", ""), xrobots) if x)
    f["robots_meta"] = robots_meta
    if re.search(r"\b(noindex|none)\b", robots_meta, re.I):
        add("problem", "indexability", f'The page asks not to be indexed ("{robots_meta}"). '
            "Site builders have a switch for this: turn it off after launch.")
    if re.search(r"\bnosnippet\b", robots_meta, re.I):
        add("warning", "indexability", "nosnippet is set: the page cannot be shown with a snippet, "
            "which Google also requires for its AI features.")

    # Title and description
    f["title"] = page.title
    if not page.title:
        add("problem", "title", "No <title>.")
    else:
        if len(page.title) < 15:
            add("warning", "title", f'Title is very short: "{page.title}". Say what is on the page and for whom.')
        if page.title.strip().lower() in ("home", "homepage", "strona główna", "startseite", "accueil", "blog"):
            add("warning", "title", f'Title "{page.title}" describes nothing.')
    desc = metas.get("description", "")
    f["description"] = desc
    if not desc:
        add("warning", "description", "No meta description. Google may write its own snippet from the page text.")
    f["h1"] = page.h1
    if not page.h1:
        add("warning", "headings", "No <h1> in the raw HTML.")
    f["lang"] = page.lang
    if not page.lang:
        add("warning", "language", "No lang attribute on <html>. It matters for screen readers and browsers; "
            "Google detects language from the text itself.")
    if "viewport" not in metas:
        add("warning", "mobile", "No viewport meta tag: the page may not fit a phone screen.")
    for k in ("og:title", "og:description", "og:image"):
        if not metas.get(k):
            add("note", "sharing", f"No {k}: links pasted into LinkedIn or chat apps will look bare.")

    # Text without JavaScript
    text = re.sub(r"\s+", " ", " ".join(page.text_chars)).strip()
    words = len(text.split())
    f["words_in_raw_html"] = words
    f["links_in_raw_html"] = page.a_count
    if words < 80:
        add("problem", "rendering", f"Only {words} words of text in the raw HTML. Either the page is nearly empty or "
            "its content is drawn by JavaScript. Google can render scripts with delay; several AI crawlers do not. Serve the text in the HTML.")

    # Canonical
    canon = [l.get("href", "") for l in page.links if "canonical" in l.get("rel", "").lower().split()]
    f["canonical"] = canon
    if not canon:
        add("warning", "canonical", "No rel=canonical. Add a self-referencing absolute canonical to each page.")
    elif len(canon) > 1:
        add("problem", "canonical", f"{len(canon)} canonical links on one page. Keep one.")
    else:
        c = canon[0]
        if not re.match(r"^https?://", c):
            add("problem", "canonical", f'Canonical "{c}" is not an absolute URL.')
        elif norm(c) != norm(final):
            add("warning", "canonical", f"Canonical points to another address: {c}. Right if this page is a duplicate, "
                "wrong if this is the page you want found.")
        if c.startswith("http://"):
            add("warning", "canonical", "Canonical uses http, not https.")

    # hreflang
    alts = [(l.get("hreflang", ""), l.get("href", "")) for l in page.links
            if "alternate" in l.get("rel", "").lower().split() and l.get("hreflang")]
    f["hreflang"] = alts
    if alts:
        codes = [a[0].lower() for a in alts]
        for code, href in alts:
            err = check_hreflang(code)
            if err:
                add("problem", "hreflang", err)
            if not re.match(r"^https?://", href):
                add("problem", "hreflang", f'hreflang="{code}" uses a relative address ({href}). Use full URLs.')
        if not any(norm(urllib.parse.urljoin(final, h)) == norm(final) for _, h in alts):
            add("problem", "hreflang", "The page does not list itself among its hreflang alternates.")
        if "x-default" not in codes:
            add("note", "hreflang", "No x-default alternate for visitors whose language you do not cover.")
        if len(set(codes)) != len(codes):
            add("problem", "hreflang", "The same hreflang code is used twice.")
        if canon and re.match(r"^https?://", canon[0]) and norm(canon[0]) != norm(final):
            add("problem", "hreflang", "Page has hreflang but its canonical points elsewhere. Each language version "
                "should be canonical to itself.")
        if args.check_alternates:
            for code, href in alts[:12]:
                target = urllib.parse.urljoin(final, href)
                if norm(target) == norm(final):
                    continue
                try:
                    t_final, t_status, _, t_body, _ = fetch(target)
                except (urllib.error.URLError, OSError, ValueError) as e:
                    add("problem", "hreflang", f"Alternate {code} could not be fetched: {e}")
                    continue
                if t_status != 200:
                    add("problem", "hreflang", f"Alternate {code} answers HTTP {t_status}: {target}")
                    continue
                tp = Page()
                tp.feed(t_body)
                back = [urllib.parse.urljoin(t_final, l.get("href", "")) for l in tp.links
                        if "alternate" in l.get("rel", "").lower().split() and l.get("hreflang")]
                if not any(norm(b) == norm(final) for b in back):
                    add("problem", "hreflang", f"Alternate {code} ({target}) does not link back to this page. "
                        "Without return links Google may ignore the annotations.")
    else:
        add("note", "hreflang", "No hreflang annotations in the HTML. Fine for a one-language site. They may also "
            "live in the sitemap or HTTP headers, which this check does not read for hreflang.")

    # Structured data
    types = []
    for block in page.jsonld:
        try:
            data = json.loads(block)
        except json.JSONDecodeError as e:
            add("problem", "structured data", f"A JSON-LD block does not parse: {e.msg} (line {e.lineno}).")
            continue
        stack = [data]
        while stack:
            d = stack.pop()
            if isinstance(d, list):
                stack.extend(d)
            elif isinstance(d, dict):
                t = d.get("@type")
                if t:
                    types.extend(t if isinstance(t, list) else [t])
                stack.extend(v for v in d.values() if isinstance(v, (dict, list)))
    f["structured_data_types"] = sorted(set(types))
    if not page.jsonld:
        add("note", "structured data", "No JSON-LD. Not required for ranking or for AI answers; Organization markup "
            "on the home page is a cheap way to state name, logo and profiles.")

    # robots.txt
    base = urllib.parse.urlsplit(final)
    root = f"{base.scheme}://{base.netloc}"
    robots = {"exists": False, "sitemaps": [], "crawlers": []}
    try:
        _, r_status, _, r_body, _ = fetch(root + "/robots.txt")
    except (urllib.error.URLError, OSError, ValueError):
        r_status, r_body = 0, ""
    if r_status == 200 and "<html" not in r_body[:500].lower():
        robots["exists"] = True
        rp = urllib.robotparser.RobotFileParser()
        rp.parse(r_body.splitlines())
        robots["sitemaps"] = re.findall(r"(?im)^\s*sitemap:\s*(\S+)", r_body)
        named = {m.lower() for m in re.findall(r"(?im)^\s*user-agent:\s*(\S+)", r_body)}
        known = {token.lower() for token, _, _ in CRAWLERS}
        extra = [(t, "added with --crawler", "user") for t in dict.fromkeys(args.crawler) if t.lower() not in known]
        for token, purpose, kind in CRAWLERS + extra:
            allowed = rp.can_fetch(token, final)
            robots["crawlers"].append({"token": token, "purpose": purpose, "kind": kind, "allowed": allowed,
                                       "named_in_file": token.lower() in named})
            if not allowed and kind == "search":
                add("problem", "robots.txt", f"robots.txt blocks {token} ({purpose}) from this page.")
            elif not allowed and kind == "user":
                add("warning", "robots.txt", f"robots.txt blocks {token} ({purpose}).")
        if not robots["sitemaps"]:
            add("note", "robots.txt", "robots.txt has no Sitemap: line.")
    elif r_status in (401, 403) or r_status >= 500:
        add("problem", "robots.txt", f"/robots.txt answers HTTP {r_status}. Crawlers may treat the whole site as "
            "blocked or put crawling on hold. It should answer 200, or 404 if you have none.")
    else:
        add("note", "robots.txt", f"No robots.txt (HTTP {r_status}). Crawlers then assume everything is allowed.")
    f["robots_txt"] = robots

    # Sitemap
    sm_urls = robots["sitemaps"] or [root + "/sitemap.xml"]
    sm = {"checked": sm_urls[0], "status": None, "urls": 0, "lists_this_page": None, "is_index": False}
    try:
        _, s_status, _, s_body, _ = fetch(sm_urls[0])
        sm["status"] = s_status
        if s_status == 200:
            locs = [l.strip() for l in re.findall(r"<loc>\s*([^<]+)\s*</loc>", s_body)]
            sm["urls"] = len(locs)
            sm["is_index"] = "<sitemapindex" in s_body
            if not sm["is_index"]:
                sm["lists_this_page"] = any(norm(l.replace("&amp;", "&")) == norm(final) for l in locs)
                if not sm["lists_this_page"]:
                    add("warning", "sitemap", f"The sitemap ({sm_urls[0]}) does not list this page.")
                if any(l.startswith("http://") for l in locs):
                    add("warning", "sitemap", "The sitemap lists http addresses. List the https canonical URLs.")
            if not locs:
                add("warning", "sitemap", "The sitemap has no <loc> entries.")
        else:
            add("warning", "sitemap", f"No sitemap found at {sm_urls[0]} (HTTP {s_status}). Small sites are found "
                "through links anyway, but a sitemap helps new pages get discovered.")
    except (urllib.error.URLError, OSError, ValueError) as e:
        add("warning", "sitemap", f"Sitemap could not be fetched: {e}")
    f["sitemap"] = sm

    order = {"problem": 0, "warning": 1, "note": 2}
    out["findings"].sort(key=lambda x: order[x["level"]])
    out["not_checked"] = [
        "Whether the page is actually in Google's index: search site:yourdomain.com or use URL Inspection in Search Console",
        "Speed and Core Web Vitals: PageSpeed Insights and the Search Console report",
        "Content rendered by JavaScript, and hreflang given in the sitemap or HTTP headers",
        "Bot protection at the host, CDN or DNS provider that blocks crawlers by IP or behaviour, not by robots.txt",
        "Whether titles and text answer what people search for",
        "Rankings, impressions, clicks, and what AI assistants say about the company",
    ]
    if args.json:
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0
    print(f"Technical search check: {args.url}")
    print(f"Final address: {final} (HTTP {status})")
    print(f"Title: {page.title or '(none)'}")
    print(f"Description: {desc or '(none)'}")
    print(f"H1: {'; '.join(page.h1) or '(none)'}")
    print(f"Canonical: {', '.join(canon) or '(none)'}")
    print(f"Robots meta / X-Robots-Tag: {robots_meta or '(none)'}")
    print(f"hreflang: {', '.join(c for c, _ in alts) or '(none)'}")
    print(f"Structured data types: {', '.join(f['structured_data_types']) or '(none)'}")
    print(f"Words of text without JavaScript: {words}")
    print(f"Sitemap: {sm['checked']} (HTTP {sm['status']}, {sm['urls']} addresses"
          f"{', an index of sitemaps' if sm['is_index'] else ''})")
    if robots["exists"]:
        print("\nrobots.txt and this page:")
        for c in robots["crawlers"]:
            mark = "allowed" if c["allowed"] else "BLOCKED"
            named = "" if c["named_in_file"] else " (not named, general rules apply)"
            print(f"  {c['token']:<17} {mark:<8} {c['purpose']}{named}")
    print()
    for x in out["findings"]:
        print(f"[{x['level'].upper()}] {x['area']}: {x['message']}")
    if not out["findings"]:
        print("No technical faults found.")
    print("\nThis script did NOT check:")
    for c in out["not_checked"]:
        print(f"  - {c}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
