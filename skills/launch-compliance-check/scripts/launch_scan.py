#!/usr/bin/env python3
"""Pre-fills the go/no-go sheet from your own website or from local HTML files.

    launch_scan.py https://www.example.com --own-site
    launch_scan.py https://www.example.com https://www.example.com/pricing --own-site --situation b2c
    launch_scan.py --html ./dist --situation waitlist
    launch_scan.py --html index.html --json
    launch_scan.py --matrix

It reads the pages you name and, on a live site, up to --follow legal pages they link to on the same
host, plus /.well-known/security.txt. Only GET requests, no form is ever submitted, no script is run,
no cookie is sent back. Cookie names are printed, values never are.

It looks for: links to legal documents in several languages, hints of company data, forms and
pre-ticked boxes, hosts of other companies, cookies set by the first response, review markup,
placeholder text, a link to the former EU dispute platform, claims and numbers to verify.

What it writes in the status column:
    fail?    something that looks wrong. Open the page and confirm it.
    n/a?     the area does not apply to the situation you named. Confirm the situation.
    unknown  everything else. The evidence column says what was seen and what to ask.
It never writes "pass": only a person or an agent that has read the page can.

Run it only against a site that is yours: --own-site is your confirmation. Standard library only.
"""
import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

AGENT = "launch-compliance-scan/1.0"
MAX_BYTES = 2_000_000
MAX_FILES = 60

# id, area, skill that owns it
AREAS = [
    ("L01", "Company identity and contact data", "launch-compliance-check"),
    ("L02", "Privacy policy", "privacy-policy"),
    ("L03", "Cookies, storage and banner", "cookie-consent"),
    ("L04", "Required consents", "consent-and-forms"),
    ("L05", "Forms", "consent-and-forms"),
    ("L06", "Terms", "terms-of-service"),
    ("L07", "Withdrawal, returns, refunds, complaints", "returns-and-refunds"),
    ("L08", "Checkout and prices", "payments-europe"),
    ("L09", "Analytics", "web-analytics"),
    ("L10", "Only needed data, and where it goes", "data-map-and-vendors"),
    ("L11", "Plug-ins and embeds of other services", "data-map-and-vendors"),
    ("L12", "Reviews and testimonials", "honest-marketing"),
    ("L13", "Promises", "honest-marketing"),
    ("L14", "Numbers", "honest-marketing"),
    ("L15", "Accessibility", "accessibility-check"),
    ("L16", "AI disclosure", "ai-act-check"),
    ("L17", "Email authentication", "domain-and-email"),
    ("L18", "Rights to images, fonts, text and code", "ip-and-open-source"),
    ("L19", "Children", "privacy-policy"),
    ("L20", "Regulated activity", "regulated-product-check"),
    ("L21", "Security contact and basics", "launch-readiness"),
    ("L22", "Local rules", "launch-compliance-check"),
]
SITUATIONS = {
    "landing": "landing page, no data collected", "waitlist": "waitlist or contact form",
    "b2b": "B2B SaaS or API", "b2c": "B2C subscription", "shop": "online shop",
    "marketplace": "marketplace or platform", "ai": "AI product (layer)", "app": "mobile app (layer)",
}
# B blocks the launch if it fails, T the same but only if its trigger is met, 30 fix within 30 days, - not applicable.
# The same table is in references/scope-matrix.md.
MATRIX = {
    #      landing waitl  b2b   b2c   shop  market ai    app
    "L01": ("B", "B", "B", "B", "B", "B", "B", "B"),
    "L02": ("T", "B", "B", "B", "B", "B", "B", "B"),
    "L03": ("T", "T", "T", "T", "T", "T", "T", "T"),
    "L04": ("-", "B", "B", "B", "B", "B", "B", "B"),
    "L05": ("-", "B", "B", "B", "B", "B", "B", "B"),
    "L06": ("-", "-", "B", "B", "B", "B", "B", "B"),
    "L07": ("-", "-", "T", "B", "B", "B", "T", "T"),
    "L08": ("T", "T", "B", "B", "B", "B", "T", "T"),
    "L09": ("T", "T", "T", "T", "T", "T", "T", "T"),
    "L10": ("-", "30", "B", "B", "B", "B", "B", "B"),
    "L11": ("T", "T", "T", "T", "T", "T", "T", "T"),
    "L12": ("T", "T", "T", "T", "T", "T", "T", "T"),
    "L13": ("B", "B", "B", "B", "B", "B", "B", "B"),
    "L14": ("T", "T", "T", "T", "T", "T", "T", "T"),
    "L15": ("30", "30", "30", "T", "T", "T", "30", "T"),
    "L16": ("T", "T", "T", "T", "T", "T", "B", "T"),
    "L17": ("30", "B", "B", "B", "B", "B", "B", "B"),
    "L18": ("B", "B", "B", "B", "B", "B", "B", "B"),
    "L19": ("T", "T", "T", "T", "T", "T", "T", "T"),
    "L20": ("T", "T", "B", "B", "B", "B", "B", "B"),
    "L21": ("30", "30", "B", "B", "B", "B", "B", "B"),
    "L22": ("B", "B", "B", "B", "B", "B", "B", "B"),
}

LEGAL_LINKS = {
    "privacy": r"privacy|datenschutz|prywatno|confidentialit|donn[ée]es[- ]personnelles|privaatsus|isikuandme|\brodo\b|\bgdpr\b|persoonsgegevens",
    "terms": r"\bterms\b|regulamin|\bagb\b|gesch[aä]ftsbedingungen|nutzungsbedingungen|\bcg[uv]\b|conditions[- ]g[ée]n[ée]rales|algemene[- ]voorwaarden|kasutustingimus|m[uü][uü]gitingimus|warunki[- ](korzystania|umowy|og[oó]lne)",
    "cookies": r"cookie|ciasteczk|k[uü]psis",
    "imprint": r"impressum|\bimprint\b|mentions[- ]l[ée]gales|legal[- ]notice|anbieterkennzeichnung|bedrijfsgegevens|dane[- ]firmy|company[- ]details",
    "returns": r"\breturns\b|returns?[- ]policy|refund|withdraw|zwrot|odst[aą]pieni|widerruf|r[uü]ckgabe|r[ée]tractation|rembours|\bretour|herroep|tagasta|taganem|money[- ]back",
    "cancel": r"k[uü]ndig|r[ée]silier|cancel[- ](my[- ])?(subscription|contract|plan)|opzeg|wypowied[zź]|anuluj[- ]subskryp",
    "contact": r"\bcontact|kontakt|nous[- ]contacter",
    "complaints": r"complaint|reklamac|beschwerde|r[ée]clamation|m[ée]diateur|m[ée]diation|klacht|kaebus|schlichtung",
    "accessibility": r"accessibilit|barrierefrei|dost[eę]pno[sś]|toegankelijk|ligip[aä][aä]setav",
}
COMPANY = [
    ("legal form", r"\b(sp\.\s?z\s?o\.\s?o\.|S\.A\.|P\.S\.A\.|GmbH|UG \(haftungsbeschr|AG\b|SAS\b|SASU\b|SARL\b|B\.?V\.|N\.V\.|O[ÜU]\b|Ltd\b|Limited\b|LLP\b|S\.r\.l\.|S\.L\.|ApS\b|AB\b|Oy\b)"),
    ("register or tax number (pl)", r"\b(KRS|NIP|REGON)\b[\s:]*[\d\- ]{9,14}"),
    ("register number (de)", r"\bHR[AB]\s?\d{2,}"),
    ("register number (fr)", r"\b(RCS\b|SIREN\b|SIRET\b)"),
    ("register number (nl)", r"\bK[vV]K\b[^\d\n]{0,20}\d{8}\b"),
    ("register number (ee)", r"\b(registrikood|registry code)\b[^\d\n]{0,10}\d{8}\b"),
    ("register number (uk)", r"\bcompany (registration )?(number|no\.?)[^\w\n]{0,4}(SC|NI|OC)?\d{6,8}\b"),
    ("VAT number", r"\b(VAT|USt-?Id|TVA|BTW|KMKR|KMKNR|NIP UE)[^\n]{0,25}?\b[A-Z]{2}[A-Z0-9]{8,12}\b"),
    ("postal address", r"\b\d{2}-\d{3} [A-ZŁŚŻŹĆÓ]|\b\d{4} ?[A-Z]{2} [A-Z][a-z]|\b\d{5} [A-ZÄÖÜÉ][a-zäöüéè]+|\b[A-Z]{1,2}\d[A-Z\d]? \d[A-Z]{2}\b"),
    ("email address", r"[\w.+-]+@[\w-]+\.[\w.-]+"),
    ("phone number", r"(?<![\w.])\+\d{2,3}[\s\d().-]{7,16}\d"),
]
PLACEHOLDER = (r"lorem ipsum|dolor sit amet|\[(your |company|name|address|insert|firma|nazwa|adres|firmenname|nom)[^\]\n]{0,40}\]|"
               r"\{\{[^}\n]{1,40}\}\}|\bTODO\b|\bTBD\b|\bXXX+\b|your company (name|ltd|inc)|\bJohn Doe\b|\bMax Mustermann\b|"
               r"\b(company|yourdomain|domain)@|@(example|yourdomain|domain)\.(com|org)\b|\b(123[- ]?456[- ]?789|000000000)\b")
CLAIMS = (r"100\s?%[^.\n]{0,40}|\bguarantee[ds]?\b[^.\n]{0,40}|\bgwaran[^\s.]{2,8}[^.\n]{0,30}|\bgarantiert[^.\n]{0,30}|"
          r"\b(number one|no\. ?1|#1|nr ?1|leader in|market leader|lider)\b[^.\n]{0,40}|"
          r"\b(GDPR|RODO|DSGVO|HIPAA|SOC ?2|ISO ?27001|AI Act)[- ](compliant|certified|ready|zgodn\w+|konform)[^.\n]{0,20}|"
          r"\b(unlimited|forever free|free forever|risk[- ]free|bank[- ]grade|military[- ]grade|never fails?|zero risk)\b[^.\n]{0,30}")
NUMBERS = (r"(?<![\w.,])\d[\d.,  ]*(?:k|K|M|\+|\s?%|\s?mln|\s?tys\.?)?\+?\s+(?:happy |zadowolonych |zufriedene )?"
           r"(?:customers|users|companies|teams|clients|downloads|founders|businesses|reviews|klient\w+|u[żz]ytkownik\w+|firm\b|kund\w+|nutzer\w*|"
           r"unternehmen|utilisateurs|entreprises|klanten|gebruikers|bedrijven|klien[td]\w+|kasutaja\w*)")
SCARCITY = r"only \d+ (left|spots|places|seats)|offer ends|last chance|ostatnie \d* ?(sztuk|miejsc)|zosta[łl]o tylko|nur noch \d+|plus que \d+|nog maar \d+"
AI_WORDS = r"\b(AI|artificial intelligence|sztuczn\w+ inteligencj\w+|KI|k[üu]nstliche\w? intelligenz|intelligence artificielle|kunstmatige intelligentie|tehisintellekt|chatbot|GPT|LLM)\b"
CHILD_WORDS = r"\b(kids|children|pupils|teens?|under 1[0-8]|dzieci\w*|uczni\w+|kinder\w*|sch[üu]ler\w*|enfants?|kinderen|leerlingen|lapse[dt]|[õo]pilas\w+)\b"
PRICE = r"(€|£|\bEUR|\bPLN|\bGBP)\s?\d[\d.,]*|\d[\d.,]*\s?(€|£|zł|PLN|EUR|GBP)(?!\w)"
VAT_NOTE = r"\b(incl|excl|inkl|exkl|zzgl|plus|bez|z|z doliczonym|inclusief|exclusief|hors|toutes)\b\.?[^\n]{0,20}\b(VAT|tax(es)?|USt|MwSt|Umsatzsteuer|TVA|btw)\b|\b(TTC|HT|netto|brutto)\b"
BUY = r"\b(buy|order|subscribe|pay|checkout|purchase|kup|kupuj|zamawiam|zam[oó]w|subskryb\w+|kaufen|bestell\w+|abonnieren|acheter|commander|payer|s'abonner|kopen|bestellen|afrekenen|osta|telli|maksa)\b"
OBLIGATION = r"obligation (to|de|d')|obowi[aą]zkiem zap[lł]aty|zahlungspflichtig|paiement|betaalplicht|maksekohustus|order and pay|pay now|kupuj[eę] i p[lł]ac[eę]|jetzt kaufen|kaufen"

VENDORS = [
    ("analytics", r"google-analytics|googletagmanager|analytics\.google|matomo\.cloud|plausible\.io|usefathom|simpleanalytics|posthog|mixpanel|amplitude|segment\.(com|io)|heap|clarity\.ms|hotjar|fullstory|mouseflow|smartlook|umami"),
    ("advertising", r"facebook\.net|doubleclick|googleadservices|googlesyndication|licdn|ads\.linkedin|tiktok|ads-twitter|bat\.bing|criteo|taboola|outbrain|pinimg|sc-static"),
    ("chat", r"intercom|crisp\.chat|tawk\.to|zdassets|drift|tidio|livechatinc"),
    ("video or map", r"youtube|ytimg|vimeo|maps\.google|google\.com/maps|openstreetmap|loom\.com"),
    ("form, booking or CRM", r"typeform|tally\.so|calendly|cal\.com|hubspot|hsforms|hs-scripts|mailchimp|list-manage|mailerlite|getresponse|brevo|sendinblue|airtable"),
    ("fonts", r"fonts\.(googleapis|gstatic)|typekit|fontawesome"),
    ("captcha", r"recaptcha|hcaptcha|challenges\.cloudflare"),
    ("payment", r"stripe|paypal|adyen|mollie|przelewy24|klarna|paddle|payu|tpay"),
    ("reviews", r"trustpilot|trustmary|senja|testimonial\.to|feefo|trustedshops|opineo|kiyoh"),
    ("consent tool", r"cookiebot|onetrust|cookielaw|usercentrics|iubenda|cookieyes|osano|klaro"),
    ("error monitoring", r"sentry|bugsnag"),
    ("CDN", r"jsdelivr|unpkg|cdnjs|cloudfront|cloudflare"),
]
TRACKER_COOKIE = r"^(_ga|_gid|_gat|_gcl_|_fbp|_fbc|IDE$|NID$|_hj|_uet|_clck|_clsk|MUID|_ttp|li_|lidc|bcookie|hubspotutk|__hstc|_pk_|mp_|ajs_|ph_|VISITOR_INFO|YSC$)"
CONSENT_WORDS = r"consent|agree|accept|newsletter|marketing|zgod|akcept|zapozna|einwillig|zustimm|stimme|j'accepte|consens|akkoord|toestemming|n[õo]ustu|updates|offers"


class Page(HTMLParser):
    def __init__(self, name):
        super().__init__(convert_charrefs=True)
        self.name, self.lang, self.title = name, "", ""
        self.links, self.forms, self.boxes, self.buttons, self.resources, self.ld = [], [], [], [], [], []
        self.text, self.labels, self.stack = [], {}, []
        self.form = self.link = self.button = self.label = self.script = None
        self.scripts = self.review_attr = 0
        self.imgs = self.no_alt = 0

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag == "html":
            self.lang = a.get("lang", "")
        elif tag == "a":
            self.link = [a.get("href", ""), a.get("aria-label", "") + a.get("title", "")]
        elif tag == "form":
            self.form = {"page": self.name, "action": a.get("action", ""), "method": a.get("method", "get").lower(), "fields": []}
            self.forms.append(self.form)
        elif tag in ("input", "textarea", "select"):
            kind = a.get("type", "text").lower() if tag == "input" else tag
            field = {"name": a.get("name") or a.get("id") or a.get("placeholder", ""), "type": kind, "id": a.get("id", ""),
                     "required": "required" in a, "checked": "checked" in a, "label": a.get("aria-label", "")}
            if kind in ("submit", "button"):
                self.buttons.append(a.get("value", ""))
            elif kind != "hidden":
                if self.form is not None:
                    self.form["fields"].append(field)
                else:
                    self.forms.append({"page": self.name, "action": "(outside a form element)", "method": "", "fields": [field]})
                if kind in ("checkbox", "radio"):
                    field["parent_label"] = self.label
                    self.boxes.append(field)
        elif tag == "button":
            self.button = []
            if a.get("role") == "checkbox" and a.get("aria-checked") == "true":
                self.boxes.append({"name": a.get("name", a.get("id", "button")), "type": "checkbox", "id": a.get("id", ""),
                                   "required": False, "checked": True, "label": a.get("aria-label", ""), "parent_label": self.label})
        elif tag == "label":
            self.label = {"for": a.get("for", ""), "text": ""}
        elif tag == "script":
            self.scripts += 1
            self.script = [a.get("type", ""), ""]
        elif tag == "title":
            self.stack.append("title")
        if tag == "img":
            self.imgs += 1
            self.no_alt += "alt" not in a
        if re.search(r"schema\.org/(Aggregate)?(Rating|Review)", a.get("itemtype", ""), re.I) or a.get("itemprop") in ("review", "aggregateRating"):
            self.review_attr += 1
        source = a.get("src") or a.get("data-src") or (a.get("href") if tag == "link" and a.get("rel", "").lower() in
                                                      ("stylesheet", "preload", "preconnect", "modulepreload") else "")
        if source and tag in ("script", "iframe", "img", "link", "video", "source", "embed"):
            self.resources.append((tag, source))
        if tag == "style":
            self.stack.append("style")
        if tag in ("p", "div", "li", "br", "tr", "section", "h1", "h2", "h3", "footer", "span", "td"):
            self.text.append("\n" if tag != "span" else " ")

    def handle_endtag(self, tag):
        if tag == "a" and self.link:
            self.links.append((self.link[0], " ".join(self.link[1].split())))
            self.link = None
        elif tag == "form":
            self.form = None
        elif tag == "button" and self.button is not None:
            self.buttons.append(" ".join("".join(self.button).split()))
            self.button = None
        elif tag == "label" and self.label:
            self.labels[self.label["for"]] = " ".join(self.label["text"].split())
            self.label = None
        elif tag == "script" and self.script:
            if "ld+json" in self.script[0]:
                self.ld.append(self.script[1])
            self.script = None
        elif tag in ("title", "style") and self.stack:
            self.stack.pop()

    def handle_data(self, data):
        if self.script is not None:
            self.script[1] += data
            return
        if self.stack:
            if self.stack[-1] == "title":
                self.title += data
            return
        if self.link is not None:
            self.link[1] += data
        if self.button is not None:
            self.button.append(data)
        if self.label is not None:
            self.label["text"] += data
        self.text.append(data)

    def body(self):
        return re.sub(r"[ \t\xa0]+", " ", "".join(self.text))

    def label_of(self, box):
        parent = box.get("parent_label")
        return " ".join((box["label"] or self.labels.get(box["id"], "") or (parent["text"] if parent else "") or box["name"]).split())


def host_of(url):
    return (urllib.parse.urlsplit(url).hostname or "").lower()


def same_site(a, b):
    strip = lambda h: h[4:] if h.startswith("www.") else h
    return strip(a) == strip(b) or strip(a).endswith("." + strip(b)) or strip(b).endswith("." + strip(a))


class SameSiteRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, request, fp, code, message, headers, target):
        if not same_site(host_of(request.full_url), host_of(target)):
            raise urllib.error.URLError(f"redirects to another site ({host_of(target)}), not followed")
        return super().redirect_request(request, fp, code, message, headers, target)


def fetch(url, limit=MAX_BYTES):
    """Returns (text, cookie names, final url, status) or an error string."""
    request = urllib.request.Request(url, headers={"User-Agent": AGENT, "Accept": "text/html,text/plain,*/*;q=0.5"})
    try:
        with urllib.request.build_opener(SameSiteRedirect()).open(request, timeout=15) as response:
            charset = response.headers.get_content_charset() or "utf-8"
            names = [value.split("=", 1)[0].strip() for value in response.headers.get_all("Set-Cookie") or []]
            try:
                text = response.read(limit).decode(charset, "replace")
            except LookupError:
                return f"unknown character set {charset}"
            return text, names, response.geturl(), response.status
    except urllib.error.HTTPError as error:
        return f"answered {error.code}"
    except (OSError, ValueError) as error:
        return f"{getattr(error, 'reason', error)}"


def parse(name, text):
    page = Page(name)
    page.feed(text)
    page.close()
    return page


def legal_kinds(href, text):
    if href.startswith(("mailto:", "tel:", "javascript:")):
        return []
    path = urllib.parse.unquote(urllib.parse.urlsplit(href).path + "#" + urllib.parse.urlsplit(href).fragment)
    probe = (path.replace("_", "-") + " " + text).lower()
    return [kind for kind, pattern in LEGAL_LINKS.items() if re.search(pattern, probe, re.I)]


def collect(args):
    pages, cookies, notes, security = [], {}, [], None
    for target in args.html or []:
        path = Path(target)
        files = [path] if path.is_file() else sorted(p for p in path.rglob("*.htm*") if "node_modules" not in p.parts)
        if not files:
            notes.append(f"{target}: no HTML file found")
        if len(files) > MAX_FILES:
            notes.append(f"{target}: {len(files)} files, only the first {MAX_FILES} were read")
        for file in files[:MAX_FILES]:
            pages.append(parse(str(file), file.read_text(encoding="utf-8", errors="replace")[:MAX_BYTES]))
    seen, queue, followed = set(), [(url, False) for url in args.url], 0
    while queue:
        url, extra = queue.pop(0)
        url = urllib.parse.urldefrag(url)[0]
        if url in seen:
            continue
        if extra:
            if followed >= args.follow:
                notes.append(f"{url}: linked but not opened (limit --follow {args.follow})")
                seen.add(url)
                continue
            followed += 1
        seen.add(url)
        result = fetch(url)
        if isinstance(result, str):
            notes.append(f"{url}: could not be read ({result})")
            continue
        text, names, final, _ = result
        page = parse(final, text)
        page.legal_page = extra
        pages.append(page)
        for name in names:
            cookies.setdefault(name, final)
        if urllib.parse.urlsplit(final).scheme != "https":
            notes.append(f"{final}: served without https")
        if not extra:
            for href, label in page.links:
                target = urllib.parse.urljoin(final, href)
                if legal_kinds(href, label) and target.startswith("http") and same_site(host_of(target), host_of(final)):
                    queue.append((target, True))
    if args.url:
        parts = urllib.parse.urlsplit(args.url[0])
        result = fetch(f"{parts.scheme}://{parts.netloc}/.well-known/security.txt", 4096)
        security = not isinstance(result, str) and "contact:" in result[0].lower() and "<html" not in result[0].lower()
    return pages, cookies, notes, security


def found(pattern, text, limit=4):
    out = []
    for match in re.finditer(pattern, text, re.I):
        snippet = " ".join(match.group(0).split())
        if snippet and snippet not in out:
            out.append(snippet[:70])
        if len(out) >= limit:
            break
    return out


def analyse(pages, cookies, security, live):
    text = "\n".join(page.body() for page in pages)
    main = [page for page in pages if not getattr(page, "legal_page", False)]
    main_text = "\n".join(page.body() for page in main)
    rendered = [page.name for page in main if page.scripts and len(page.body().split()) < 15]
    rows = {key: ["unknown", []] for key, _, _ in AREAS}

    def say(key, message, fail=False):
        rows[key][1].append(message)
        if fail and not rendered:
            rows[key][0] = "fail?"
        elif fail:
            rows[key][1][-1] += " (the page is built by a script, so this may be a gap in the scan)"

    links = {}
    for page in pages:
        for href, label in page.links:
            for kind in legal_kinds(href, label):
                links.setdefault(kind, []).append(label or href)
    documents = {kind: sorted(set(names))[:2] for kind, names in links.items()}
    has = lambda kind: kind in documents
    listed = lambda kind: "link found: " + ", ".join(f'"{name[:40]}"' for name in documents[kind])

    forms = [form for page in pages for form in page.forms if form["fields"]]
    personal = [form for form in forms if any(re.search(r"mail|name|phone|tel|imi[eę]|nazw|adres|address|message|textarea|password", f["name"] + " " + f["type"], re.I)
                                             for f in form["fields"])]
    hosts, own = {}, {host_of(page.name) for page in pages if page.name.startswith("http")}
    for page in pages:
        for tag, source in page.resources:
            host = host_of("https:" + source if source.startswith("//") else source)
            if host and not any(same_site(host, mine) for mine in own):
                hosts.setdefault(host, set()).add(tag)
    vendors = {}
    for page in pages:
        for tag, source in page.resources:
            for kind, pattern in VENDORS:
                full = "https:" + source if source.startswith("//") else source
                if full.startswith("http") and re.search(pattern, host_of(full) + urllib.parse.urlsplit(full).path[:8], re.I) and host_of(full) in hosts:
                    vendors.setdefault(kind, set()).add(host_of(full))
    kinds = lambda *names: sorted(h for name in names for h in vendors.get(name, ()))

    # L01, L22
    data = [(label, found(pattern, text, 1)) for label, pattern in COMPANY]
    seen = [f"{label}: {hit[0]}" for label, hit in data if hit]
    say("L01", "seen: " + "; ".join(seen) if seen else "no company name form, register number, address or email recognised", not seen)
    numbers = [label for label, hit in data if hit and "number" in label and "phone" not in label]
    if seen and not numbers:
        say("L01", "no register or VAT number recognised. Compare with the register extract")
    say("L01", listed("imprint") if has("imprint") else "no imprint or legal notice link: required in Germany and France")
    say("L22", "page languages: " + (", ".join(sorted({page.lang for page in pages if page.lang})) or "none declared") + ". Ask which countries are targeted")
    if re.search(r"ec\.europa\.eu/(consumers/)?odr", " ".join(href for page in pages for href, _ in page.links) + text, re.I):
        say("L22", "link to the EU online dispute platform, which no longer exists (Regulation (EU) 2024/3228): remove it", True)
        say("L07", "names the former EU online dispute platform", True)

    # L02 to L06
    if has("privacy"):
        say("L02", listed("privacy") + ". Read it against what the site does")
    else:
        say("L02", "no link to a privacy policy" + (" although a form asks for personal data" if personal else ""), bool(personal))
    trackers = [name for name in cookies if re.search(TRACKER_COOKIE, name, re.I)]
    if cookies:
        say("L03", "cookies set by the first response: " + ", ".join(sorted(cookies)) + (". Looks like tracking: " + ", ".join(trackers) if trackers else ""), bool(trackers))
    else:
        say("L03", "no cookie in the first response. Scripts can still set some: record a HAR file" if live else "local files: cookies cannot be seen")
    say("L03", listed("cookies") if has("cookies") else "no cookie policy or settings link")
    if kinds("consent tool"):
        say("L03", "consent tool: " + ", ".join(kinds("consent tool")))
    loaded = kinds("analytics", "advertising")
    if loaded:
        say("L03", "statistics or advertising hosts are in the page source before any choice: " + ", ".join(loaded) + ". Test whether they wait for consent")
    ticked = [(page.name, page.label_of(box)) for page in pages for box in page.boxes if box["checked"] and box["type"] == "checkbox"]
    for name, label in ticked:
        say("L05", f'pre-ticked box "{label[:70]}" on {name}', True)
        if re.search(CONSENT_WORDS, label, re.I):
            say("L04", f'pre-ticked consent "{label[:70]}": not valid consent (GDPR recital 32)', True)
    if forms:
        for form in forms[:8]:
            say("L05", "form: " + ", ".join((f["name"] or f["type"])[:25] + ("*" if f["required"] else "") for f in form["fields"][:12]))
            if form["action"].startswith("http://"):
                say("L05", "this form sends data without https", True)
        count = max(len(form["fields"]) for form in forms)
        say("L10", f"{len(forms)} form(s), the longest with {count} visible fields. For each field ask what stops working without it")
        boxes = [page.label_of(box) for page in pages for box in page.boxes if box["type"] == "checkbox" and not box["checked"]]
        say("L04", "unticked boxes: " + ("; ".join(f'"{b[:50]}"' for b in boxes[:5]) if boxes else "none. Ask whether any form also leads to marketing"))
    else:
        say("L05", "no form in the page source. Ask about embedded and pop-up forms")
        say("L10", "no form seen. Ask what the product itself collects")
        say("L04", "no form seen")
    if has("terms"):
        say("L06", listed("terms"))
    else:
        password = any(f["type"] == "password" for form in forms for f in form["fields"])
        say("L06", "no link to terms" + (" although people can create an account or sign in" if password else ""), password)

    # L07, L08
    prices, buys = found(PRICE, main_text, 4), []
    for page in main:
        buys += [b for b in page.buttons if b and re.search(BUY, b, re.I)]
    buys = sorted(set(buys))[:5]
    for kind, label in (("returns", "withdrawal or returns"), ("cancel", "cancel a contract"), ("complaints", "complaints")):
        say("L07", f"{label}: " + (listed(kind) if has(kind) else "no link"))
    say("L08", "prices on the page: " + ", ".join(prices) + (". Tax wording near them: seen" if re.search(f"(?:{PRICE})" + r"[^\n]{0,60}(?:" + VAT_NOTE + ")", main_text, re.I) else ". No wording on tax seen next to them") if prices else "no price seen")
    if buys:
        weak = [b for b in buys if not re.search(OBLIGATION, b, re.I)]
        say("L08", "purchase buttons: " + ", ".join(f'"{b[:40]}"' for b in buys) + (". If one of these is the final order button for consumers, it must say that ordering means paying" if weak else ""))
    if kinds("payment"):
        say("L08", "payment provider: " + ", ".join(kinds("payment")))

    # L09 to L14
    say("L09", "tools: " + ", ".join(kinds("analytics")) if kinds("analytics") else "no known analytics host in the source. Ask about server-side or self-hosted tools")
    others = {kind: names for kind, names in vendors.items()}
    if hosts:
        named = {h for names in others.values() for h in names}
        parts = [f"{kind}: {', '.join(sorted(names))}" for kind, names in sorted(others.items())]
        rest = sorted(set(hosts) - named)
        if rest:
            parts.append("other: " + ", ".join(rest[:12]))
        say("L11", "; ".join(parts) + ". Each receives at least the visitor's IP address")
        say("L10", "check that each host under L11 is in the privacy policy")
    else:
        say("L11", "no host of another company in the source")
    markup = sum(page.review_attr for page in pages) + sum(bool(re.search(r'"@type"\s*:\s*"(AggregateRating|Review)"', block)) for page in pages for block in page.ld)
    review_text = found(r"testimonial|what (our )?(customers|clients|users) say|★{3,}|opinie (klient|u[żz]ytkownik)\w*|kundenstimmen|avis clients|klantbeoordeling\w*|\b[45][.,]\d ?/ ?5\b", main_text, 3)
    if markup:
        say("L12", f"rating or review markup in {markup} place(s). Ask for the source of every rating")
    if review_text or kinds("reviews"):
        say("L12", "reviews shown: " + ", ".join(review_text + kinds("reviews")) + ". Ask who wrote each one and where the permission is")
    if not rows["L12"][1]:
        say("L12", "no review seen")
    for key, pattern, label in (("L13", CLAIMS, "claims to support or delete"), ("L14", NUMBERS, "numbers to prove")):
        hits = found(pattern, main_text, 6)
        say(key, f"{label}: " + "; ".join(f'"{h}"' for h in hits) if hits else "none recognised. Read the page yourself")
    if found(SCARCITY, main_text):
        say("L13", "scarcity or countdown wording: " + "; ".join(f'"{h}"' for h in found(SCARCITY, main_text)) + ". True only if it really runs out")
    for page in pages:
        hits = found(PLACEHOLDER, page.body(), 5)
        if hits:
            place = "L02" if getattr(page, "legal_page", False) else "L01"
            say(place, f"placeholder text on {page.name}: " + "; ".join(f'"{h}"' for h in hits), True)

    # L15 to L21
    images, missing = sum(p.imgs for p in pages), sum(p.no_alt for p in pages)
    undeclared = sum(not p.lang for p in pages)
    say("L15", f"{missing} of {images} images without an alt attribute, {undeclared} of {len(pages)} pages without a language. A full check is separate"
        + ("; " + listed("accessibility") if has("accessibility") else ""))
    hits = found(AI_WORDS, main_text, 3)
    say("L16", ("mentions: " + ", ".join(hits) if hits else "no mention of AI") + (". Chat widget: " + ", ".join(kinds("chat")) if kinds("chat") else "") + ". Ask whether people talk to a machine or see generated content")
    say("L17", "not visible in a page. Check SPF, DKIM and DMARC for the sending domain")
    say("L18", f"{images} images" + (", fonts from " + ", ".join(kinds("fonts")) if kinds("fonts") else "") + ". Ask for the licence of each image, font, template and library")
    hits = found(CHILD_WORDS, main_text, 3)
    say("L19", "mentions: " + ", ".join(hits) + ". Ask whether under-18s use it" if hits else "no mention of children. Ask anyway")
    say("L20", "cannot be scanned: money, health, food, credit, jobs, insurance, education")
    if security is None:
        say("L21", "local files: /.well-known/security.txt not checked")
    else:
        say("L21", "security.txt with a contact" if security else "no security.txt. Optional: is there another address for reporting a weakness?")
    return rows, rendered


def level(area, situations):
    order = {"B": 3, "T": 2, "30": 1, "-": 0}
    keys = list(SITUATIONS)
    return max((MATRIX[area][keys.index(s)] for s in situations), key=order.get)


def show_matrix():
    print("| Id | Area | " + " | ".join(SITUATIONS) + " |\n|---|---|" + "---|" * len(SITUATIONS))
    for key, area, _ in AREAS:
        print(f"| {key} | {area} | " + " | ".join(MATRIX[key]) + " |")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("url", nargs="*", help="pages of your own site, with https://")
    parser.add_argument("--own-site", action="store_true", help="confirm that the site is yours")
    parser.add_argument("--html", action="append", metavar="PATH", help="an HTML file or a folder of them, instead of or next to addresses")
    parser.add_argument("--situation", default="", help="comma-separated: " + ", ".join(SITUATIONS))
    parser.add_argument("--follow", type=int, default=6, help="how many linked legal pages to open (default 6)")
    parser.add_argument("--json", action="store_true", help="print JSON")
    parser.add_argument("--matrix", action="store_true", help="print which area applies to which situation, and stop")
    args = parser.parse_args()
    if args.matrix:
        return show_matrix()
    if not args.url and not args.html:
        parser.error("give at least one address or --html PATH")
    if args.url and not args.own_site:
        parser.error("add --own-site to confirm that this is your own site. Do not run this against anyone else's.")
    for url in args.url:
        if not re.match(r"https?://[^/\s]+", url):
            parser.error(f"{url}: give the full address, starting with https://")
    for path in args.html or []:
        if not Path(path).exists():
            parser.error(f"{path}: no such file or folder")
    situations = [s.strip() for s in args.situation.split(",") if s.strip()]
    if set(situations) - set(SITUATIONS):
        parser.error("unknown situation. Use: " + ", ".join(SITUATIONS))
    pages, cookies, notes, security = collect(args)
    if not pages:
        print("Nothing could be read.\n" + "\n".join(notes), file=sys.stderr)
        sys.exit(1)
    rows, rendered = analyse(pages, cookies, security, bool(args.url))
    if rendered:
        notes.append("built by a script, so the scan saw little: " + ", ".join(rendered) + ". Save the rendered page from the browser and use --html")
    result = []
    for key, area, skill in AREAS:
        status, evidence = rows[key]
        weight = level(key, situations) if situations else "?"
        if weight == "-" and status != "fail?":
            status = "n/a?"
        result.append({"id": key, "area": area, "level": weight, "status": status, "evidence": evidence, "skill": skill})
    if args.json:
        print(json.dumps({"pages": [page.name for page in pages], "situation": situations, "rows": result, "notes": notes}, indent=2, ensure_ascii=False))
        return
    clean = lambda value: value.replace("|", "\\|").replace("\n", " ")
    print("# Go/no-go sheet, pre-filled by a scan\n\nStatus: draft. Not reviewed by a lawyer. Do not publish, sign or file before review.\n")
    print("Pages read: " + ", ".join(page.name for page in pages))
    print("Situation: " + (", ".join(SITUATIONS[s] for s in situations) or "not given, so the level is open"))
    print("\n| Id | Area | Level | Status | Evidence from the scan | Owner | Fix | Skill |\n|---|---|---|---|---|---|---|---|")
    for row in result:
        print(f"| {row['id']} | {row['area']} | {row['level']} | {row['status']} | {clean('. '.join(row['evidence']))} | | | `{row['skill']}` |")
    print("\nLevel: B blocks the launch, T blocks it if the trigger is met, 30 fix within 30 days, - not applicable.")
    print("The scan never writes \"pass\". Read each page, ask the founder, then set the status.")
    for note in notes:
        print(f"Note: {clean(note)}")


if __name__ == "__main__":
    main()
