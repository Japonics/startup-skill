#!/usr/bin/env python3
"""site_scan.py: what a page does before anyone has consented to anything.

Fetches one page that the founder owns and reports, from the raw HTML and the
HTTP headers only:

  * cookies the server sets on first load, before any consent
  * third-party hosts the page loads resources from
  * known tracker, embed and consent-tool signatures
  * links to privacy, cookies, terms, legal notice, withdrawal and cancellation
    pages, whether they sit in the footer, and whether they answer
  * forms and their fields, including boxes that are ticked in advance
  * wording in the legal pages that dates a document (dead ODR link, repealed acts)

What it does NOT do, and why a clean report proves nothing on its own:

  * It does not run JavaScript. Cookies written by scripts, tags injected by a
    tag manager, and anything a single-page app renders later are invisible.
  * It does not click the banner, so it cannot tell whether "reject" works.
  * It reads one page per run. Run it on the home page, the signup page, the
    checkout and the contact page.

Use it to find evidence quickly, then confirm in a real browser with a private
window (see references/audit-method.md).

Network behaviour: GET requests only, to the URL you give, to legal pages that
page links to, and to scripts on the same site. It never fetches a third-party
script, never submits a form, never sends cookies back, and sends no data other
than a generic User-Agent. Standard library only.

Examples:
  python3 scripts/site_scan.py https://example.com
  python3 scripts/site_scan.py https://example.com/signup --json > scan.json
  python3 scripts/site_scan.py https://example.com --no-follow
"""

import argparse
import gzip
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import zlib
from html.parser import HTMLParser

VERSION = "1.0.0"
USER_AGENT = f"site-scan/{VERSION} (standard-library page checker)"
MAX_BYTES = 3_000_000
MAX_REDIRECTS = 8

# (label, category, pattern). Categories: analytics, advertising, session-recording,
# embed, chat, marketing, payment, security, fonts-cdn, error-tracking, consent-tool.
SIGNATURES = [
    ("Google Tag Manager", "tag-manager", r"googletagmanager\.com/gtm\.js|googletagmanager\.com/ns\.html|GTM-[A-Z0-9]{4,}"),
    ("Google Analytics / gtag", "analytics", r"google-analytics\.com|googletagmanager\.com/gtag/js|\bgtag\s*\(|\bG-[A-Z0-9]{8,}\b|\bUA-\d{4,}-\d+"),
    ("Google Ads / DoubleClick", "advertising", r"doubleclick\.net|googleadservices\.com|googlesyndication\.com|\bAW-\d{6,}"),
    ("Meta Pixel", "advertising", r"connect\.facebook\.net|\bfbq\s*\(|facebook\.com/tr\?"),
    ("LinkedIn Insight Tag", "advertising", r"snap\.licdn\.com|_linkedin_partner_id|px\.ads\.linkedin\.com"),
    ("TikTok Pixel", "advertising", r"analytics\.tiktok\.com|\bttq\.(load|page|track)"),
    ("X (Twitter) Pixel", "advertising", r"static\.ads-twitter\.com|\btwq\s*\("),
    ("Pinterest Tag", "advertising", r"pinimg\.com/ct/|\bpintrk\s*\("),
    ("Microsoft Ads (UET)", "advertising", r"bat\.bing\.com"),
    ("Reddit Pixel", "advertising", r"redditstatic\.com/ads|\brdt\s*\("),
    ("Criteo", "advertising", r"static\.criteo\.net|criteo\.com"),
    ("Hotjar", "session-recording", r"static\.hotjar\.com|\bhj\s*\(|hotjar\.com"),
    ("Microsoft Clarity", "session-recording", r"clarity\.ms"),
    ("FullStory", "session-recording", r"fullstory\.com"),
    ("LogRocket", "session-recording", r"logrocket\.(com|io)|lr-ingest\.io"),
    ("Smartlook", "session-recording", r"smartlook\.com"),
    ("PostHog", "analytics", r"posthog\.com|i\.posthog\.com|\bposthog\.init"),
    ("Mixpanel", "analytics", r"mixpanel\.com|\bmixpanel\.init"),
    ("Amplitude", "analytics", r"amplitude\.com"),
    ("Segment", "analytics", r"cdn\.segment\.com|segment\.io"),
    ("Heap", "analytics", r"heapanalytics\.com|heap-api\.com"),
    ("Yandex Metrica", "analytics", r"mc\.yandex\.(ru|com)"),
    ("Plausible", "analytics", r"plausible\.io"),
    ("Matomo", "analytics", r"matomo\.(js|php|cloud)|\b_paq\.push"),
    ("Fathom", "analytics", r"usefathom\.com"),
    ("Umami", "analytics", r"umami\.is|data-website-id="),
    ("Simple Analytics", "analytics", r"simpleanalyticscdn\.com"),
    ("Cloudflare Web Analytics", "analytics", r"static\.cloudflareinsights\.com"),
    ("Vercel Analytics", "analytics", r"/_vercel/insights|va\.vercel-scripts\.com"),
    ("HubSpot", "marketing", r"js\.hs-scripts\.com|js\.hsforms\.net|hs-analytics\.net|hsforms\.com"),
    ("Mailchimp", "marketing", r"list-manage\.com|chimpstatic\.com"),
    ("Klaviyo", "marketing", r"klaviyo\.com"),
    ("Brevo (Sendinblue)", "marketing", r"sibforms\.com|sendinblue\.com|brevo\.com"),
    ("MailerLite", "marketing", r"mailerlite\.com|mlcdn\.com"),
    ("ActiveCampaign", "marketing", r"activehosted\.com|trackcmp\.net"),
    ("Intercom", "chat", r"widget\.intercom\.io|intercomcdn\.com|\bIntercom\s*\("),
    ("Crisp", "chat", r"client\.crisp\.chat"),
    ("Tawk.to", "chat", r"embed\.tawk\.to"),
    ("Drift", "chat", r"js\.driftt\.com"),
    ("Zendesk", "chat", r"static\.zdassets\.com|zopim"),
    ("Tidio", "chat", r"code\.tidio\.co"),
    ("YouTube embed", "embed", r"youtube\.com/embed|youtube-nocookie\.com/embed|ytimg\.com"),
    ("Vimeo embed", "embed", r"player\.vimeo\.com"),
    ("Google Maps embed", "embed", r"maps\.googleapis\.com|google\.com/maps/embed|maps\.google\.com"),
    ("Calendly", "embed", r"assets\.calendly\.com|calendly\.com"),
    ("Typeform", "embed", r"embed\.typeform\.com|typeform\.com"),
    ("Tally", "embed", r"tally\.so"),
    ("Google Fonts (remote)", "fonts-cdn", r"fonts\.googleapis\.com|fonts\.gstatic\.com"),
    ("Adobe Fonts", "fonts-cdn", r"use\.typekit\.net"),
    ("Google reCAPTCHA", "security", r"google\.com/recaptcha|gstatic\.com/recaptcha|recaptcha/api\.js"),
    ("hCaptcha", "security", r"hcaptcha\.com"),
    ("Cloudflare Turnstile", "security", r"challenges\.cloudflare\.com"),
    ("Stripe.js", "payment", r"js\.stripe\.com"),
    ("PayPal", "payment", r"paypal\.com/sdk|paypalobjects\.com"),
    ("Paddle", "payment", r"cdn\.paddle\.com"),
    ("Sentry", "error-tracking", r"sentry\.io|sentry-cdn\.com|browser\.sentry-cdn"),
    ("Datadog RUM", "error-tracking", r"datadoghq-browser-agent\.com|datadoghq\.(com|eu)"),
    ("Cookiebot", "consent-tool", r"consent\.cookiebot\.com|cookiebot\.com"),
    ("OneTrust", "consent-tool", r"cdn\.cookielaw\.org|onetrust\.com|optanon"),
    ("Usercentrics", "consent-tool", r"usercentrics\.(eu|com)"),
    ("iubenda", "consent-tool", r"iubenda\.com"),
    ("CookieYes", "consent-tool", r"cookieyes\.com|cdn-cookieyes\.com"),
    ("Complianz", "consent-tool", r"complianz|cmplz"),
    ("Klaro", "consent-tool", r"klaro(\.min)?\.js|klaro-config|kiprotect\.com/klaro"),
    ("Osano", "consent-tool", r"osano\.com"),
    ("Didomi", "consent-tool", r"didomi\.io|privacy-center\.org"),
    ("Axeptio", "consent-tool", r"axept\.io|axeptio"),
    ("Termly", "consent-tool", r"termly\.io"),
    ("tarteaucitron", "consent-tool", r"tarteaucitron"),
    ("vanilla-cookieconsent", "consent-tool", r"cookieconsent(\.umd)?(\.min)?\.(js|css)|cc-window|cc_cookie"),
    ("Borlabs Cookie", "consent-tool", r"borlabs-cookie"),
    ("Google Consent Mode call", "consent-signal", r"gtag\s*\(\s*['\"]consent['\"]\s*,\s*['\"]default['\"]"),
]

# Cookie names that are almost never "strictly necessary".
COOKIE_HINTS = [
    (r"^_ga($|_)|^_gid$|^_gat", "Google Analytics", "analytics"),
    (r"^_gcl_", "Google Ads conversion linker", "advertising"),
    (r"^_fbp$|^_fbc$|^fr$", "Meta", "advertising"),
    (r"^IDE$|^test_cookie$|^DSID$|^NID$", "Google advertising", "advertising"),
    (r"^_hj", "Hotjar", "session-recording"),
    (r"^_clck$|^_clsk$|^MUID$|^CLID$", "Microsoft Clarity / Bing", "session-recording"),
    (r"^_uet", "Microsoft Ads", "advertising"),
    (r"^li_|^bcookie$|^lidc$|^UserMatchHistory$|^AnalyticsSyncHistory$", "LinkedIn", "advertising"),
    (r"^_tt_|^ttwid$", "TikTok", "advertising"),
    (r"^_pin_|^_pinterest", "Pinterest", "advertising"),
    (r"^hubspotutk$|^__hs", "HubSpot", "marketing"),
    (r"^mp_.*_mixpanel$", "Mixpanel", "analytics"),
    (r"^amplitude_|^AMP_", "Amplitude", "analytics"),
    (r"^ph_.*_posthog$", "PostHog", "analytics"),
    (r"^ajs_", "Segment", "analytics"),
    (r"^_pk_", "Matomo", "analytics"),
    (r"^intercom-", "Intercom", "chat"),
    (r"^crisp-client", "Crisp", "chat"),
    (r"^__cf_bm$|^cf_clearance$|^_cfuvid$|^__cfruid$", "Cloudflare bot protection", "security"),
    (r"^__stripe_", "Stripe fraud prevention", "payment"),
    (r"^PHPSESSID$|^JSESSIONID$|^ASP\.NET_SessionId$|sessionid|^connect\.sid$|^laravel_session$", "session", "functional"),
    (r"csrf|xsrf|^__Host-|^__Secure-next-auth|antiforgery", "security token or auth", "functional"),
    (r"^(lang|locale|language|i18n|NEXT_LOCALE|pll_language)", "language preference", "functional"),
    (r"consent|cookieyes|CookieConsent|OptanonConsent|euconsent|cmplz|cc_cookie|klaro|borlabs", "consent record", "functional"),
]

# kind -> patterns matched against link text and href (lowercased).
LEGAL_LINKS = {
    "privacy": r"privacy|prywatno|datenschutz|confidentialit|vie priv|donn[ée]es personnelles|privacyverklaring|privacybeleid|privaatsus|andmekaitse|privacidad|riservatezza",
    "cookies": r"cookie|ciasteczk|plik[óo]w cookie|küpsis",
    "terms": r"\bterms\b|terms[-_ ]of|conditions|regulamin|\bagb\b|nutzungsbedingungen|gesch[äa]ftsbedingungen|\bcgu\b|\bcgv\b|voorwaarden|tingimused|\btos\b|condiciones|condizioni",
    "legal-notice": r"impressum|imprint|mentions[-_ ]l[ée]gales|legal[-_ ]notice|legal[-_ ]information|colofon|nota[-_ ]prawna|aviso[-_ ]legal|note[-_ ]legali|company[-_ ]details|dane[-_ ]firmy",
    "withdrawal": r"withdraw|odst[ąa]pi|widerruf|r[ée]tractation|herroep|taganemi|zwrot[yów]|returns|refund",
    "cancel-subscription": r"vertr[äa]ge hier k[üu]ndigen|k[üu]ndigen|r[ée]silier|cancel (my |your )?(subscription|contract)|opzeggen|anuluj subskrypc",
    "accessibility": r"accessib|dost[ęe]pno[śs][ćc]|barrierefrei|toegankelijk",
    "report-content": r"report (illegal )?content|zg[łl]o[śs] (nielegaln|tre[śs][ćc])|inhalt melden|signaler un contenu|notice and action",
}

# Wording that dates a legal page. (label, pattern, why)
STALE_MARKERS = [
    ("Link to the EU ODR platform", r"ec\.europa\.eu/consumers/odr|webgate\.ec\.europa\.eu/odr|platform[aęy]? ODR|ODR platform|OS-Plattform|plateforme (de )?RLL",
     "The ODR platform no longer exists (Regulation (EU) 2024/3228). Remove the link and the paragraph."),
    ("Privacy Shield as transfer basis", r"privacy shield|tarcz[aąy] prywatno[śs]ci",
     "Privacy Shield was invalidated (CJEU C-311/18). Look for the vendor on the EU-US Data Privacy Framework list, or for standard contractual clauses, and check that the adequacy decision still stands."),
    ("Safe Harbor as transfer basis", r"safe harbou?r",
     "Safe Harbour was invalidated (CJEU C-362/14)."),
    ("German TMG cited", r"§\s*5\s*TMG|Telemediengesetz|§\s*\d+\s*TMG\b",
     "The Telemediengesetz was replaced by the Digitale-Dienste-Gesetz (DDG). The legal notice is now section 5 DDG."),
    ("German TTDSG cited", r"\bTTDSG\b",
     "The act is now titled TDDDG."),
    ("Polish Telecommunications Law art. 172 (direct marketing) cited", r"\bart\.?\s*172\b(?:(?!\bart\.?\s*\d)[^;\n]){0,90}?Praw[oa] telekomunikacyjne",
     "Direct marketing is now in the Electronic Communications Law (Prawo komunikacji elektronicznej, articles 398 and 400)."),
    ("Polish Telecommunications Law art. 173 (cookies) cited", r"\b(?:art\.?|i|oraz|lub|,|/)\s*173\b(?:(?!\bart\.?\s*\d)[^;\n]){0,90}?Praw[oa] telekomunikacyjne",
     "Cookies and other storage on the device are now in the Electronic Communications Law (Prawo komunikacji elektronicznej, articles 399 and 400)."),
    ("Polish 1997 data protection act cited", r"ustaw[ayę] z dnia 29 sierpnia 1997|GIODO",
     "Replaced by the GDPR and the Polish data protection act. The authority is the President of UODO."),
    ("Directive 95/46/EC cited", r"95/46/(EC|WE|EG|CE)",
     "Directive 95/46/EC was repealed by the GDPR (Art. 94)."),
    ("Universal Analytics mentioned", r"universal analytics",
     "Universal Analytics no longer processes data. Check which tool really runs."),
    ("Placeholder text left in", r"\[(company|your company|nazwa firmy|firma|insert|adres|address|email|date|data)[^\]]{0,30}\]|lorem ipsum|XXXX|\{\{[^}]{1,40}\}\}",
     "A template placeholder was never filled in."),
]

DATE_PATTERN = re.compile(
    r"(last (updated|modified|revised)|effective( date)?|updated on|version|ostatnia aktualizacja|obowi[ąa]zuje od|wersja|"
    r"stand|zuletzt (aktualisiert|ge[äa]ndert)|g[üu]ltig ab|derni[èe]re mise [àa] jour|en vigueur|laatst (bijgewerkt|gewijzigd)|"
    r"viimati (uuendatud|muudetud))[^<\n]{0,60}",
    re.I,
)

MULTI_LABEL_SUFFIXES = {
    "co.uk", "org.uk", "ac.uk", "gov.uk", "com.pl", "net.pl", "org.pl", "edu.pl", "gov.pl", "waw.pl",
    "com.au", "co.nz", "co.jp", "com.br", "com.tr", "co.at", "or.at", "com.es", "com.pt", "co.il",
    "com.ua", "co.za", "com.mx", "github.io", "vercel.app", "netlify.app", "pages.dev", "web.app",
    "herokuapp.com", "azurewebsites.net", "webflow.io", "framer.website", "carrd.co",
}

VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}


def site_of(host):
    """Registrable domain, approximately. Good enough to tell first party from third."""
    host = (host or "").lower().strip(".")
    if re.fullmatch(r"[\d.]+", host) or ":" in host:
        return host
    parts = host.split(".")
    if len(parts) <= 2:
        return host
    if ".".join(parts[-2:]) in MULTI_LABEL_SUFFIXES and len(parts) >= 3:
        return ".".join(parts[-3:])
    return ".".join(parts[-2:])


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


OPENER = urllib.request.build_opener(NoRedirect)


def fetch(url, timeout, user_agent):
    """GET with manual redirects. Returns a dict; never raises for HTTP errors."""
    chain, cookies = [], []
    current = url
    for _ in range(MAX_REDIRECTS + 1):
        parts = urllib.parse.urlsplit(current)
        if parts.scheme not in ("http", "https"):
            return {"url": current, "status": None, "error": f"refused scheme {parts.scheme!r}", "chain": chain, "cookies": cookies}
        request = urllib.request.Request(current, method="GET", headers={
            "User-Agent": user_agent,
            "Accept": "text/html,application/xhtml+xml,*/*;q=0.8",
            "Accept-Encoding": "gzip, deflate",
            "Accept-Language": "en,pl;q=0.8,de;q=0.7,fr;q=0.6",
        })
        try:
            response = OPENER.open(request, timeout=timeout)
            status, headers = response.status, response.headers
            raw = response.read(MAX_BYTES + 1)
        except urllib.error.HTTPError as error:
            status, headers = error.code, error.headers
            try:
                raw = error.read(MAX_BYTES + 1)
            except Exception:
                raw = b""
        except Exception as error:  # DNS, TLS, timeout
            return {"url": current, "status": None, "error": f"{type(error).__name__}: {error}", "chain": chain, "cookies": cookies}
        for value in headers.get_all("Set-Cookie") or []:
            cookies.append(parse_set_cookie(value, parts.hostname or ""))
        if status in (301, 302, 303, 307, 308) and headers.get("Location"):
            target = urllib.parse.urljoin(current, headers["Location"])
            chain.append({"from": current, "status": status, "to": target})
            current = target
            continue
        truncated = len(raw) > MAX_BYTES
        raw = raw[:MAX_BYTES]
        encoding = (headers.get("Content-Encoding") or "").lower()
        try:
            if "gzip" in encoding:
                raw = gzip.decompress(raw)
            elif "deflate" in encoding:
                try:
                    raw = zlib.decompress(raw)
                except zlib.error:
                    raw = zlib.decompress(raw, -zlib.MAX_WBITS)
        except Exception:
            pass
        content_type = headers.get("Content-Type") or ""
        charset = re.search(r"charset=([\w-]+)", content_type, re.I)
        if not charset:
            charset = re.search(rb"<meta[^>]+charset=[\"']?([\w-]+)", raw[:4000], re.I)
            name = charset.group(1).decode("ascii", "replace") if charset else "utf-8"
        else:
            name = charset.group(1)
        try:
            text = raw.decode(name, "replace")
        except LookupError:
            text = raw.decode("utf-8", "replace")
        return {
            "url": current, "status": status, "error": None, "chain": chain, "cookies": cookies,
            "content_type": content_type, "text": text, "truncated": truncated,
            "headers": {key: headers.get(key) for key in ("Content-Security-Policy", "Server", "X-Powered-By", "Link") if headers.get(key)},
        }
    return {"url": current, "status": None, "error": "too many redirects", "chain": chain, "cookies": cookies}


def parse_set_cookie(value, host):
    pieces = [piece.strip() for piece in value.split(";")]
    name, _, _ = pieces[0].partition("=")
    cookie = {"name": name.strip(), "set_by": host, "domain": host, "lifetime": "session", "flags": []}
    for piece in pieces[1:]:
        key, _, val = piece.partition("=")
        key = key.strip().lower()
        if key == "domain" and val:
            cookie["domain"] = val.strip().lstrip(".")
        elif key == "max-age" and val.strip().lstrip("-").isdigit():
            cookie["lifetime"] = human_seconds(int(val))
        elif key == "expires" and cookie["lifetime"] == "session":
            cookie["lifetime"] = f"until {val.strip()}"
        elif key in ("secure", "httponly"):
            cookie["flags"].append(key)
        elif key == "samesite":
            cookie["flags"].append(f"samesite={val.strip().lower()}")
    cookie["guess"], cookie["category"] = "unknown: ask the developer what it is for", "unknown"
    for pattern, label, category in COOKIE_HINTS:
        if re.search(pattern, cookie["name"], re.I):
            cookie["guess"], cookie["category"] = label, category
            break
    return cookie


def human_seconds(seconds):
    if seconds <= 0:
        return "deleted at once"
    for unit, size in (("years", 31536000), ("days", 86400), ("hours", 3600), ("minutes", 60)):
        if seconds >= size:
            return f"{seconds / size:.1f} {unit}".replace(".0 ", " ")
    return f"{seconds} seconds"


class PageParser(HTMLParser):
    """Collects resources, links, forms and inline scripts in one pass."""

    def __init__(self, base):
        super().__init__(convert_charrefs=True)
        self.base = base
        self.resources = []      # (kind, absolute url, note)
        self.links = []          # dicts: href, text, in_footer
        self.forms = []          # dicts
        self.loose_fields = []
        self.inline_scripts = []
        self.blocked_scripts = 0  # type=text/plain: usually held back until consent
        self.title = ""
        self.lang = None
        self.meta = {}
        self._footer = None      # [tag, depth]
        self._form = None
        self._link = None
        self._in_script = False
        self._in_title = False
        self._script_buffer = []

    def absolute(self, value):
        return urllib.parse.urljoin(self.base, value.strip()) if value else None

    def handle_starttag(self, tag, attrs):
        a = {key: (value or "") for key, value in attrs}
        marker = (a.get("id", "") + " " + a.get("class", "") + " " + a.get("role", "")).lower()
        if self._footer is None and tag not in VOID_TAGS and (tag == "footer" or "footer" in marker or "contentinfo" in marker):
            self._footer = [tag, 1]
        elif self._footer and tag == self._footer[0]:
            self._footer[1] += 1
        if tag == "html" and a.get("lang"):
            self.lang = a["lang"]
        elif tag == "base" and a.get("href"):
            self.base = urllib.parse.urljoin(self.base, a["href"])
        elif tag == "title":
            self._in_title = True
        elif tag == "meta":
            key = (a.get("name") or a.get("property") or a.get("http-equiv") or "").lower()
            if key in ("generator", "robots", "content-security-policy"):
                self.meta[key] = a.get("content", "")
        elif tag == "script":
            kind = a.get("type", "").lower()
            if kind in ("text/plain", "text/partytown-blocked") or "data-cookieconsent" in a or "data-category" in a or "data-cookiecategory" in a:
                self.blocked_scripts += 1
            if a.get("src"):
                self.resources.append(("script", self.absolute(a["src"]), "held until consent" if kind == "text/plain" else ""))
            elif kind not in ("application/ld+json", "application/json", "importmap"):
                self._in_script = True
                self._script_buffer = []
        elif tag == "link" and a.get("href"):
            rel = a.get("rel", "").lower()
            if any(word in rel for word in ("stylesheet", "preload", "modulepreload", "prefetch", "icon", "manifest")):
                self.resources.append(("link:" + rel.split()[0], self.absolute(a["href"]), ""))
            elif "preconnect" in rel or "dns-prefetch" in rel:
                self.resources.append(("hint:" + rel.split()[0], self.absolute(a["href"]), "connection hint only"))
        elif tag in ("img", "iframe", "embed", "video", "audio", "source", "track") and (a.get("src") or a.get("data-src")):
            lazy = "" if a.get("src") else "lazy, loads later"
            self.resources.append((tag, self.absolute(a.get("src") or a.get("data-src")), lazy))
        elif tag == "object" and a.get("data"):
            self.resources.append(("object", self.absolute(a["data"]), ""))
        elif tag == "a" and a.get("href"):
            self._link = {"href": self.absolute(a["href"]), "text": a.get("aria-label", "") + " " + a.get("title", ""),
                          "in_footer": self._footer is not None, "in_form": self._form is not None}
        elif tag == "form":
            self._form = {"action": self.absolute(a.get("action")) or self.base, "method": (a.get("method") or "get").lower(),
                          "id": a.get("id") or a.get("name") or "", "fields": [], "links_inside": []}
            self.forms.append(self._form)
        elif tag in ("input", "select", "textarea", "button"):
            kind = a.get("type", "text" if tag == "input" else tag).lower()
            if tag == "button" and kind not in ("submit", "button", "reset"):
                kind = "submit"
            field = {"tag": tag, "type": kind, "name": a.get("name") or a.get("id") or "", "required": "required" in a,
                     "autocomplete": a.get("autocomplete", ""), "placeholder": a.get("placeholder", ""),
                     "prechecked": kind in ("checkbox", "radio") and "checked" in a}
            (self._form["fields"] if self._form else self.loose_fields).append(field)

    def handle_endtag(self, tag):
        if self._footer and tag == self._footer[0]:
            self._footer[1] -= 1
            if self._footer[1] <= 0:
                self._footer = None
        if tag == "script" and self._in_script:
            self.inline_scripts.append("".join(self._script_buffer))
            self._in_script = False
        elif tag == "title":
            self._in_title = False
        elif tag == "a" and self._link:
            self._link["text"] = " ".join(self._link["text"].split())
            self.links.append(self._link)
            if self._form is not None:
                self._form["links_inside"].append(self._link)
            self._link = None
        elif tag == "form":
            self._form = None

    def handle_data(self, data):
        if self._in_script:
            self._script_buffer.append(data)
        elif self._in_title:
            self.title += data
        elif self._link is not None:
            self._link["text"] += " " + data


def visible_text(html):
    html = re.sub(r"(?is)<(script|style|noscript|svg)\b.*?</\1>", " ", html)
    text = re.sub(r"(?s)<[^>]+>", " ", html)
    for entity, char in (("&nbsp;", " "), ("&amp;", "&"), ("&sect;", "§"), ("&#167;", "§")):
        text = text.replace(entity, char)
    return re.sub(r"\s+", " ", text).strip()


def find_signatures(text):
    found = []
    for label, category, pattern in SIGNATURES:
        match = re.search(pattern, text, re.I)
        if match:
            found.append({"name": label, "category": category, "matched": match.group(0)[:60]})
    return found


def classify_link(link):
    haystack = (link["text"] + " " + urllib.parse.unquote(urllib.parse.urlsplit(link["href"]).path)).lower()
    return [kind for kind, pattern in LEGAL_LINKS.items() if re.search(pattern, haystack, re.I)]


def stale_in(text):
    found = []
    for label, pattern, why in STALE_MARKERS:
        match = re.search(pattern, text, re.I)
        if match:
            found.append({"marker": label, "why": why, "matched": match.group(0)[:60]})
    return found


def scan(url, timeout=20, user_agent=USER_AGENT, follow=True, max_follow=12, delay=0.4):
    if not re.match(r"^https?://", url, re.I):
        url = "https://" + url
    report = {
        "tool": f"site_scan.py {VERSION}", "requested": url, "scanned_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "limits": [
            "No JavaScript was run: cookies written by scripts, tags injected by a tag manager and content rendered in the browser are not seen.",
            "The consent banner was not clicked: whether 'reject' really blocks trackers must be tested in a browser.",
            "One page was read. Repeat for signup, checkout, contact and any page with a form or an embed.",
            "A signature match shows that code is present in the page, not that it fired.",
            "Only GET requests were made: to the page, to legal pages it links and to same-site scripts.",
        ],
    }
    page = fetch(url, timeout, user_agent)
    report["page"] = {key: page.get(key) for key in ("url", "status", "error", "chain", "content_type", "truncated", "headers")}
    if page.get("error") or not page.get("text"):
        report["fatal"] = page.get("error") or f"no content (HTTP {page.get('status')})"
        return report
    final = page["url"]
    own_site = site_of(urllib.parse.urlsplit(final).hostname)
    parser = PageParser(final)
    try:
        parser.feed(page["text"])
    except Exception as error:
        report.setdefault("warnings", []).append(f"HTML parser stopped early: {error}")
    report["page"].update({"title": parser.title.strip(), "lang": parser.lang, "generator": parser.meta.get("generator"),
                           "bytes": len(page["text"]), "https": final.startswith("https://")})
    body_text = visible_text(page["text"])
    report["page"]["visible_words"] = len(body_text.split())
    if page.get("status") and page["status"] >= 400:
        report.setdefault("warnings", []).append(f"The page answered HTTP {page['status']}: what follows describes an error page.")
    if report["page"]["visible_words"] < 60 and len(parser.resources) > 0:
        report.setdefault("warnings", []).append(
            "Very little text in the HTML: either a near-empty page or one rendered by JavaScript. If it is the second, most of what a visitor sees is invisible to this scan.")

    # cookies before consent
    report["cookies_on_first_load"] = list(page["cookies"])

    # resources and third parties
    hosts = {}
    for kind, target, note in parser.resources:
        if not target or not target.startswith("http"):
            continue
        host = urllib.parse.urlsplit(target).hostname or ""
        if site_of(host) == own_site:
            continue
        entry = hosts.setdefault(host, {"host": host, "kinds": [], "examples": [], "only_hint_or_lazy": True})
        if kind not in entry["kinds"]:
            entry["kinds"].append(kind)
        if len(entry["examples"]) < 2:
            entry["examples"].append(target[:140])
        if not note:
            entry["only_hint_or_lazy"] = False
    report["third_party_hosts"] = sorted(hosts.values(), key=lambda item: item["host"])

    # signatures: page HTML first, then same-site scripts
    signatures = {item["name"]: dict(item, where="page HTML") for item in find_signatures(page["text"])}
    own_scripts = [target for kind, target, _ in parser.resources
                   if kind == "script" and target and site_of(urllib.parse.urlsplit(target).hostname) == own_site]
    fetched = []
    if follow:
        for target in list(dict.fromkeys(own_scripts))[:max_follow]:
            time.sleep(delay)
            result = fetch(target, timeout, user_agent)
            fetched.append({"url": target, "status": result.get("status"), "error": result.get("error")})
            report["cookies_on_first_load"].extend(result.get("cookies") or [])
            for item in find_signatures(result.get("text") or ""):
                signatures.setdefault(item["name"], dict(item, where="same-site script " + target[:100]))
    report["scripts_fetched"] = fetched
    report["same_site_scripts_not_read"] = max(0, len(set(own_scripts)) - len(fetched))
    report["signatures"] = sorted(signatures.values(), key=lambda item: (item["category"], item["name"]))
    report["scripts_held_until_consent"] = parser.blocked_scripts

    # legal links
    legal = {}
    for link in parser.links:
        if not link["href"] or not link["href"].startswith("http"):
            continue
        for kind in classify_link(link):
            entry = legal.setdefault(kind, {})
            key = link["href"].split("#")[0]
            item = entry.setdefault(key, {"href": key, "text": link["text"][:80], "in_footer": False})
            item["in_footer"] = item["in_footer"] or link["in_footer"]
    report["legal_links"] = {}
    checked = {}
    budget = max_follow
    for kind in LEGAL_LINKS:
        items = sorted(legal.get(kind, {}).values(), key=lambda item: (not item["in_footer"], len(item["href"])))[:3]
        for item in items:
            if follow and kind != "accessibility":
                if item["href"] not in checked and budget > 0:
                    time.sleep(delay)
                    budget -= 1
                    result = fetch(item["href"], timeout, user_agent)
                    info = {"status": result.get("status"), "error": result.get("error"), "final_url": result.get("url")}
                    if result.get("text"):
                        text = visible_text(result["text"])
                        info["words"] = len(text.split())
                        date = DATE_PATTERN.search(text)
                        info["date_line"] = date.group(0).strip()[:110] if date else None
                        info["stale_markers"] = stale_in(text)
                        if final.split("#")[0].rstrip("/") == (result.get("url") or "").split("#")[0].rstrip("/"):
                            info["note"] = "resolves to the scanned page itself"
                    checked[item["href"]] = info
                if item["href"] in checked:
                    item["check"] = checked[item["href"]]
        report["legal_links"][kind] = items
    report["stale_markers_on_page"] = stale_in(body_text)

    # forms
    forms = []
    for form in parser.forms:
        visible = [field for field in form["fields"] if field["type"] not in ("hidden", "submit", "button", "reset")]
        forms.append({
            "id": form["id"], "method": form["method"], "action": form["action"],
            "action_is_third_party": site_of(urllib.parse.urlsplit(form["action"]).hostname) != own_site,
            "fields": visible,
            "hidden_fields": [field["name"] for field in form["fields"] if field["type"] == "hidden" and field["name"]],
            "prechecked_boxes": [field["name"] or "(unnamed)" for field in visible if field["prechecked"] and field["type"] == "checkbox"],
            "links_to_privacy_inside": any("privacy" in classify_link(link) for link in form["links_inside"]),
            "links_to_terms_inside": any("terms" in classify_link(link) for link in form["links_inside"]),
        })
    report["forms"] = forms
    report["fields_outside_forms"] = [field for field in parser.loose_fields if field["type"] not in ("hidden", "submit", "button", "reset")]
    report["observations"] = observations(report)
    return report


def observations(report):
    """Plain statements for the auditor to verify. Not findings: evidence."""
    notes = []
    risky = [cookie for cookie in report["cookies_on_first_load"] if cookie["category"] in ("analytics", "advertising", "session-recording", "marketing")]
    if risky:
        names = ", ".join(sorted({cookie["name"] for cookie in risky}))
        notes.append(f"CHECK FIRST: the server set non-essential cookies before any consent: {names}.")
    unknown = [cookie["name"] for cookie in report["cookies_on_first_load"] if cookie["category"] == "unknown"]
    if unknown:
        notes.append("Cookies of unknown purpose were set on first load: " + ", ".join(sorted(set(unknown))) + ". Each needs a named purpose in the cookie list.")
    categories = {item["category"] for item in report["signatures"]}
    consent_tool = [item["name"] for item in report["signatures"] if item["category"] in ("consent-tool", "consent-signal")]
    tracking = [item["name"] for item in report["signatures"] if item["category"] in ("analytics", "advertising", "session-recording", "tag-manager", "marketing")]
    if tracking and not consent_tool and not report["scripts_held_until_consent"]:
        notes.append("Tracking code is present (" + ", ".join(tracking) + ") and no consent tool or held-back script was recognised. Confirm in a browser whether it fires before consent.")
    elif tracking:
        notes.append("Tracking code is present (" + ", ".join(tracking) + "). A consent mechanism seems to exist: test in a browser that nothing fires before 'accept' and after 'reject'.")
    if "embed" in categories or "fonts-cdn" in categories:
        embeds = [item["name"] for item in report["signatures"] if item["category"] in ("embed", "fonts-cdn")]
        notes.append("Embeds or remote fonts send the visitor's IP address to another company on load: " + ", ".join(embeds) + ". Each must appear in the privacy policy, or be loaded only after a click, or be hosted locally.")
    for kind, label in (("privacy", "privacy policy"), ("terms", "terms"), ("legal-notice", "legal notice or company details page"), ("cookies", "cookie information")):
        items = report["legal_links"].get(kind) or []
        if not items:
            notes.append(f"No link to a {label} was found in the HTML. It may be rendered by JavaScript, sit in the footer as plain company details, or be missing: look at the live page.")
            continue
        if not any(item["in_footer"] for item in items):
            notes.append(f"A {label} link exists but not inside a recognised footer element.")
        for item in items:
            check = item.get("check") or {}
            if check.get("error") or (check.get("status") and check["status"] >= 400):
                notes.append(f"The {label} link {item['href']} does not answer properly (status {check.get('status')}, {check.get('error') or 'error page'}).")
            elif check.get("words") is not None and check["words"] < 150 and not check.get("note"):
                notes.append(f"The {label} page {item['href']} has only {check['words']} words in its HTML: empty, a stub or rendered by JavaScript.")
            if check.get("words") and not check.get("date_line") and not check.get("note") and kind in ("privacy", "terms"):
                notes.append(f"No 'last updated' or version line was recognised in {item['href']}.")
            for marker in check.get("stale_markers") or []:
                notes.append(f"Dated wording in {item['href']}: {marker['marker']}. {marker['why']}")
    for marker in report.get("stale_markers_on_page") or []:
        notes.append(f"Dated wording on the scanned page: {marker['marker']}. {marker['why']}")
    for index, form in enumerate(report["forms"], 1):
        personal = [field for field in form["fields"] if field["type"] in ("email", "tel", "text", "textarea", "password", "date", "file")]
        label = form["id"] or f"#{index}"
        if form["prechecked_boxes"]:
            notes.append(f"Form {label} has boxes ticked in advance: {', '.join(form['prechecked_boxes'])}. A pre-ticked box is not valid consent (GDPR recital 32, CJEU C-673/17).")
        if personal and not form["links_to_privacy_inside"]:
            notes.append(f"Form {label} collects personal data and has no privacy link inside the form element. Check that the notice is visible next to it.")
        if form["action_is_third_party"]:
            notes.append(f"Form {label} posts to another company's server: {urllib.parse.urlsplit(form['action']).hostname}. That company is a recipient to name in the policy.")
    if report.get("same_site_scripts_not_read"):
        notes.append(f"{report['same_site_scripts_not_read']} same-site scripts were not read (limit reached). Raise --max-follow to cover them.")
    if not report["page"].get("https"):
        notes.append("The page was served without HTTPS.")
    return notes


def render(report):
    out = []
    add = out.append
    add(f"SITE SCAN  {report['requested']}")
    add(f"{report['tool']}, {report['scanned_at']}")
    add("")
    if report.get("fatal"):
        add(f"Could not read the page: {report['fatal']}")
        return "\n".join(out)
    page = report["page"]
    add(f"Final URL: {page['url']}  (HTTP {page['status']}, lang={page.get('lang')}, {page.get('visible_words')} words of text)")
    for hop in page.get("chain") or []:
        add(f"  redirect {hop['status']}: {hop['from']} -> {hop['to']}")
    if page.get("title"):
        add(f"Title: {page['title']}")
    if page.get("generator"):
        add(f"Built with: {page['generator']}")
    for warning in report.get("warnings") or []:
        add(f"WARNING: {warning}")

    add("")
    add("1. COOKIES SET BY THE SERVER ON FIRST LOAD (before any consent)")
    if not report["cookies_on_first_load"]:
        add("   none in HTTP headers. Cookies written by JavaScript are not visible to this scan.")
    for cookie in report["cookies_on_first_load"]:
        add(f"   {cookie['name']}  [{cookie['category']}] {cookie['guess']}; domain {cookie['domain']}; lifetime {cookie['lifetime']}; {' '.join(cookie['flags']) or 'no flags'}")

    add("")
    add("2. THIRD-PARTY HOSTS REFERENCED IN THE HTML")
    if not report["third_party_hosts"]:
        add("   none")
    for host in report["third_party_hosts"]:
        note = "  (hint, lazy or held back only)" if host["only_hint_or_lazy"] else ""
        add(f"   {host['host']}  [{', '.join(host['kinds'])}]{note}")

    add("")
    add("3. KNOWN SIGNATURES (code present, not proof that it fired)")
    if not report["signatures"]:
        add("   none recognised")
    for item in report["signatures"]:
        add(f"   {item['category']:<18} {item['name']}  (matched '{item['matched']}' in {item['where']})")
    add(f"   scripts marked as held until consent: {report['scripts_held_until_consent']}")
    add(f"   same-site scripts read: {len(report['scripts_fetched'])}, not read: {report['same_site_scripts_not_read']}")

    add("")
    add("4. LEGAL LINKS")
    for kind, items in report["legal_links"].items():
        if not items:
            add(f"   {kind:<20} not found in the HTML")
            continue
        for item in items:
            check = item.get("check")
            state = "not checked"
            if check:
                state = f"HTTP {check.get('status')}" if not check.get("error") else f"FAILED {check['error']}"
                if check.get("words") is not None:
                    state += f", {check['words']} words"
                if check.get("date_line"):
                    state += f", date line: \"{check['date_line']}\""
                if check.get("note"):
                    state += f", {check['note']}"
            add(f"   {kind:<20} {'footer' if item['in_footer'] else 'body  '}  {item['href']}  [{state}]")

    add("")
    add("5. FORMS AND FIELDS")
    if not report["forms"] and not report["fields_outside_forms"]:
        add("   none in the HTML")
    for index, form in enumerate(report["forms"], 1):
        where = "THIRD PARTY " if form["action_is_third_party"] else ""
        add(f"   form {form['id'] or '#' + str(index)}: {form['method'].upper()} {where}{form['action']}")
        for field in form["fields"]:
            extras = [word for word, on in (("required", field["required"]), ("PRE-TICKED", field["prechecked"])) if on]
            add(f"      {field['type']:<10} {field['name'] or '(no name)'} {' '.join(extras)}".rstrip())
        if form["hidden_fields"]:
            add(f"      hidden: {', '.join(form['hidden_fields'][:12])}")
        add(f"      privacy link inside form: {'yes' if form['links_to_privacy_inside'] else 'no'}; terms link inside form: {'yes' if form['links_to_terms_inside'] else 'no'}")
    if report["fields_outside_forms"]:
        add("   fields outside any form element:")
        for field in report["fields_outside_forms"]:
            add(f"      {field['type']:<10} {field['name'] or '(no name)'}")

    add("")
    add("6. TO VERIFY (evidence for the audit, not conclusions)")
    if not report["observations"]:
        add("   nothing stood out in the raw HTML. That is not a clean bill of health: see the limits.")
    for note in report["observations"]:
        add(f"   - {note}")

    add("")
    add("LIMITS OF THIS SCAN")
    for limit in report["limits"]:
        add(f"   - {limit}")
    return "\n".join(out)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Report what a page you own does before consent: server-set cookies, third-party hosts, tracker "
                    "signatures, legal links and forms. GET requests only, no JavaScript, standard library only.",
        epilog="Scan only sites you own or are asked to audit. A clean report is not proof of compliance: "
               "this tool cannot see anything that JavaScript does in the browser.",
    )
    parser.add_argument("url", help="page to scan, for example https://example.com/signup")
    parser.add_argument("--json", action="store_true", help="print the full report as JSON")
    parser.add_argument("--no-follow", action="store_true", help="read only the page itself: no legal pages, no same-site scripts")
    parser.add_argument("--max-follow", type=int, default=12, help="upper limit of same-site scripts read, and separately of legal pages read (default 12 each)")
    parser.add_argument("--timeout", type=float, default=20, help="seconds per request (default 20)")
    parser.add_argument("--delay", type=float, default=0.4, help="pause between requests in seconds (default 0.4)")
    parser.add_argument("--user-agent", default=USER_AGENT, help="User-Agent header to send (default: a generic one)")
    parser.add_argument("--version", action="version", version=VERSION)
    args = parser.parse_args(argv)
    report = scan(args.url, timeout=args.timeout, user_agent=args.user_agent, follow=not args.no_follow,
                  max_follow=max(0, args.max_follow), delay=max(0.0, args.delay))
    print(json.dumps(report, indent=2, ensure_ascii=False) if args.json else render(report))
    return 2 if report.get("fatal") else 0


if __name__ == "__main__":
    sys.exit(main())
