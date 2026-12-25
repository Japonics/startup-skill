#!/usr/bin/env python3
"""List the analytics, advertising and embed scripts present in a page's raw HTML.

Reads an HTML file or fetches a URL once, without running JavaScript and
without clicking anything. Whatever it finds is therefore loaded BEFORE a
visitor has answered a consent banner, unless the tag is visibly held back
(type="text/plain" or a data attribute used by consent tools). The script also
lists cookies set by the first response and looks for a consent-mode default.

It cannot see tags injected later by a tag manager or by scripts. The real
test is the browser: open a private window, open the developer tools, look at
the Network and Application tabs before touching the banner.

Examples:
  python3 scripts/tracker_scan.py https://example.com/
  python3 scripts/tracker_scan.py saved-page.html --json

Network use: with a URL, one GET request to that URL. Nothing else.
"""

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser

UA = "tracker-scan/1.0 (consent check by site owner; Python urllib)"
MAX_BYTES = 3_000_000

# (pattern, name, kind, note). kind: analytics | ads | replay | tagmanager | embed | cookieless
KNOWN = [
    (r"googletagmanager\.com/gtm\.js|GTM-[A-Z0-9]{4,}", "Google Tag Manager", "tagmanager",
     "A container: it can load anything. Open the container and list its tags."),
    (r"googletagmanager\.com/gtag/js|google-analytics\.com|gtag\(\s*['\"]config['\"]\s*,\s*['\"]G-", "Google Analytics 4", "analytics",
     "Uses cookies after consent. Needs consent before it runs in most of Europe: see references/consent-and-law.md."),
    (r"AW-\d{6,}|googleadservices\.com|doubleclick\.net|googlesyndication\.com", "Google Ads / DoubleClick", "ads",
     "Advertising. Consent first, everywhere in Europe."),
    (r"connect\.facebook\.net|fbq\(", "Meta Pixel", "ads", "Advertising. Consent first."),
    (r"snap\.licdn\.com|_linkedin_partner_id", "LinkedIn Insight Tag", "ads", "Advertising. Consent first."),
    (r"analytics\.tiktok\.com|ttq\.load", "TikTok Pixel", "ads", "Advertising. Consent first."),
    (r"static\.ads-twitter\.com|twq\(", "X (Twitter) Pixel", "ads", "Advertising. Consent first."),
    (r"bat\.bing\.com", "Microsoft Advertising UET", "ads", "Advertising. Consent first."),
    (r"static\.hotjar\.com|hotjar\.com/c/hotjar", "Hotjar", "replay", "Recordings and heatmaps. Consent first; mask inputs."),
    (r"clarity\.ms", "Microsoft Clarity", "replay", "Session recordings. Consent first; mask inputs."),
    (r"fullstory\.com", "FullStory", "replay", "Session recordings. Consent first; mask inputs."),
    (r"posthog\.com|posthog\.init|i\.posthog\.com", "PostHog", "analytics",
     "Depends on configuration: cookieless_mode, persistence, session replay. Read the init call."),
    (r"cdn\.segment\.com|analytics\.load\(", "Segment", "analytics", "Forwards events to other tools. List the destinations."),
    (r"cdn\.mxpnl\.com|mixpanel\.init", "Mixpanel", "analytics", "Usually stores an identifier on the device. Check in the browser; if it does, consent first."),
    (r"cdn\.amplitude\.com|amplitude\.init", "Amplitude", "analytics", "Usually stores an identifier on the device. Check in the browser; if it does, consent first."),
    (r"js\.hs-scripts\.com|js\.hs-analytics\.net|hs-banner", "HubSpot tracking", "analytics", "Usually sets visitor cookies. Check in the browser; if it does, consent first."),
    (r"matomo\.(js|php)|piwik\.(js|php)|_paq\.push", "Matomo", "analytics",
     "Can be configured without cookies or under CNIL's exemption. Check the configuration."),
    (r"plausible\.io/js|data-domain=[\"'][^\"']+[\"'][^>]*plausible|/js/(script|plausible)\.[a-z.\-]*js", "Plausible (or a proxy of it)", "cookieless",
     "The provider states it stores nothing on the device. Still name it in the privacy policy."),
    (r"cdn\.usefathom\.com", "Fathom", "cookieless", "The provider states it uses no cookies. Name it in the privacy policy."),
    (r"simpleanalyticscdn\.com|scripts\.simpleanalyticscdn", "Simple Analytics", "cookieless", "The provider states it uses no cookies."),
    (r"cloudflareinsights\.com", "Cloudflare Web Analytics", "cookieless", "The provider states it uses no cookies."),
    (r"umami\.(is|js)|data-website-id=", "Umami (likely)", "cookieless", "The project states it uses no cookies."),
    (r"vercel-insights|/_vercel/insights|va\.vercel-scripts\.com", "Vercel Analytics", "cookieless", "The provider states it uses no cookies."),
    (r"youtube\.com/embed|youtube\.com/iframe_api", "YouTube embed", "embed",
     "Third-party embed that usually sets cookies on load. Check in the browser; load it after a click if it does."),
    (r"player\.vimeo\.com", "Vimeo embed", "embed", "Third-party embed. Check its cookies in the browser; load it after a click if it sets any."),
    (r"google\.com/recaptcha|gstatic\.com/recaptcha", "Google reCAPTCHA", "embed",
     "Third-party script from an advertising company. Whether it counts as strictly necessary is disputed: run cookie-consent."),
    (r"maps\.googleapis\.com|google\.com/maps/embed", "Google Maps embed", "embed", "Third-party embed. Check its cookies in the browser; load it after a click if it sets any."),
    (r"fonts\.googleapis\.com|fonts\.gstatic\.com", "Google Fonts (remote)", "embed",
     "No cookies, but each visitor's IP address goes to Google. Hosting the font files yourself avoids it."),
    (r"widget\.intercom\.io|js\.intercomcdn\.com", "Intercom", "embed", "Chat widgets usually set cookies. Check in the browser; load on click or after consent."),
    (r"client\.crisp\.chat", "Crisp chat", "embed", "Chat widgets usually set cookies. Check in the browser; load on click or after consent."),
    (r"calendly\.com/assets|assets\.calendly\.com", "Calendly embed", "embed", "Third-party embed. Check its cookies."),
]
CMP = [
    (r"cookiebot\.com|Cookiebot", "Cookiebot"), (r"cookielaw\.org|onetrust", "OneTrust"),
    (r"usercentrics", "Usercentrics"), (r"iubenda", "iubenda"), (r"cookieyes", "CookieYes"),
    (r"klaro", "Klaro"), (r"tarteaucitron", "tarteaucitron"), (r"axeptio", "Axeptio"),
    (r"didomi", "Didomi"), (r"cookieconsent|cc-window", "a cookieconsent library"),
    (r"complianz", "Complianz"), (r"osano", "Osano"), (r"termly", "Termly"),
]


class Scripts(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.items = []   # (kind, attrs, inline_text, line)
        self._in = None
        self._buf = []

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "script":
            self._in = (a, self.getpos()[0])
            self._buf = []
        elif tag in ("iframe", "img", "link"):
            self.items.append((tag, a, "", self.getpos()[0]))

    def handle_endtag(self, tag):
        if tag == "script" and self._in:
            self.items.append(("script", self._in[0], "".join(self._buf), self._in[1]))
            self._in = None

    def handle_data(self, data):
        if self._in:
            self._buf.append(data)


def held_back(attrs):
    t = attrs.get("type", "").lower()
    if t in ("text/plain", "text/template", "javascript/blocked"):
        return True
    return any(k in attrs for k in ("data-cookieconsent", "data-cookiecategory", "data-category",
                                    "data-usercentrics", "data-cmp-src", "data-consent"))


def load(source):
    if re.match(r"^https?://", source, re.I):
        req = urllib.request.Request(source, headers={"User-Agent": UA, "Accept": "text/html"})
        with urllib.request.urlopen(req, timeout=20) as resp:
            raw = resp.read(MAX_BYTES)
            cookies = resp.headers.get_all("Set-Cookie") or []
            return raw.decode(resp.headers.get_content_charset() or "utf-8", errors="replace"), cookies
    if "://" in source:
        raise ValueError("Only http and https addresses are fetched.")
    with open(source, "rb") as f:
        return f.read(MAX_BYTES).decode("utf-8", errors="replace"), []


def main():
    ap = argparse.ArgumentParser(
        description="List analytics, advertising and embed scripts found in a page's raw HTML, "
                    "that is, loaded before any consent choice.",
        epilog="Tags injected by a tag manager or by scripts are invisible here. Confirm in a browser.")
    ap.add_argument("source", help="path to an HTML file, or an http(s) URL")
    ap.add_argument("--json", action="store_true", help="print the result as JSON")
    args = ap.parse_args()
    try:
        html, cookies = load(args.source)
    except (OSError, ValueError, urllib.error.URLError) as e:
        print(f"Could not read {args.source}: {e}", file=sys.stderr)
        return 2
    p = Scripts()
    p.feed(html)
    found = {}
    for tag, attrs, inline, line in p.items:
        hay = " ".join([attrs.get("src", ""), attrs.get("href", ""), attrs.get("data-src", ""), inline,
                        " ".join(f'{k}="{v}"' for k, v in attrs.items() if k.startswith("data-"))])
        for pat, name, kind, note in KNOWN:
            if re.search(pat, hay, re.I):
                rec = found.setdefault(name, {"name": name, "kind": kind, "note": note, "lines": [], "held_back": True})
                rec["lines"].append(line)
                if not held_back(attrs):
                    rec["held_back"] = False
    cmps = sorted({name for pat, name in CMP if re.search(pat, html, re.I)})
    consent_default = bool(re.search(r"gtag\(\s*['\"]consent['\"]\s*,\s*['\"]default['\"]", html))
    cookie_names = [c.split("=", 1)[0].strip() for c in cookies]
    pii_in_links = sorted(set(re.findall(r"[?&](?:email|e-mail|mail|phone|tel|name|imie|nazwisko)=[^&\"'\s]{3,}", html, re.I)))[:5]
    result = {"source": args.source, "tools": sorted(found.values(), key=lambda r: r["kind"]),
              "consent_tool_detected": cmps, "consent_mode_default_found": consent_default,
              "cookies_set_by_first_response": cookie_names, "personal_data_in_urls": pii_in_links}
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0
    print(f"Tracker scan (raw HTML, no consent given): {args.source}\n")
    if not found:
        print("No known analytics, advertising or embed scripts in the raw HTML.")
    for r in result["tools"]:
        state = "present but marked as held back until consent" if r["held_back"] else "LOADS BEFORE CONSENT"
        if r["kind"] == "cookieless" and not r["held_back"]:
            state = "loads without consent (provider says nothing is stored on the device)"
        print(f"- {r['name']} [{r['kind']}]: {state} (line {r['lines'][0]})")
        print(f"    {r['note']}")
    print(f"\nConsent tool detected: {', '.join(cmps) or 'none found in the HTML'}")
    print(f"Google consent mode default call found: {'yes' if consent_default else 'no'}")
    print(f"Cookies set by the first response: {', '.join(cookie_names) or 'none'}")
    if cookie_names:
        print("    Check each one: is it necessary for something the visitor asked for?")
    if pii_in_links:
        print(f"Possible personal data in link addresses: {', '.join(pii_in_links)}")
        print("    Addresses end up in analytics. Remove personal data from URLs.")
    print("\nLimits: no JavaScript was run and nothing was clicked. Tags added by a tag manager, by a consent tool "
          "after acceptance, or by app code do not show here. Confirm in a private browser window with the "
          "developer tools open (Network and Application tabs) before and after answering the banner.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
