#!/usr/bin/env python3
"""Lists what a website stores on, or reads from, a visitor's device, from evidence you give it.

Inputs (any combination):
  --har FILE            a HAR recording made BEFORE any choice in the banner
  --after-reject FILE   a HAR recorded after clicking "Reject all"
  --after-accept FILE   a HAR recorded after clicking "Accept all"
  --source PATH         a folder or file with the site's HTML, JS or templates
  --url URL             download this one page and scan its HTML (the only network use)

Output: cookies set, third-party hosts contacted, known trackers and storage calls, each with a
suggested category, and (with the three recordings) candidate findings: entries that seem to need
consent but were present before a choice or after rejection.

The categories are suggestions from name patterns. A person confirms each one. Cookie VALUES are
never printed or written. Standard library only. Nothing is sent anywhere, except the single GET
request that --url asks for.

    storage_audit.py --source ./site
    storage_audit.py --har before.har --site example.eu
    storage_audit.py --har before.har --after-reject reject.har --after-accept accept.har --site example.eu
    storage_audit.py --url https://example.eu --format json
"""
import argparse
import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from urllib.parse import urlparse

NECESSARY, STATISTICS, MARKETING, RECORDING, EMBED, SUPPORT, INFRA, UNKNOWN = (
    "necessary?", "statistics", "marketing", "session recording", "embedded content",
    "chat or support", "infrastructure", "unclassified")
NEEDS_CONSENT = {STATISTICS, MARKETING, RECORDING, EMBED, SUPPORT}

# (pattern on the host name, service, category)
HOSTS = [
    (r"(^|\.)google-analytics\.com$|(^|\.)analytics\.google\.com$", "Google Analytics", STATISTICS),
    (r"(^|\.)googletagmanager\.com$", "Google Tag Manager (loads other tags)", STATISTICS),
    (r"(^|\.)doubleclick\.net$|(^|\.)googleadservices\.com$|(^|\.)googlesyndication\.com$|(^|\.)adservice\.google\.",
     "Google advertising", MARKETING),
    (r"(^|\.)facebook\.net$|(^|\.)facebook\.com$|(^|\.)fbcdn\.net$", "Meta pixel or plugin", MARKETING),
    (r"(^|\.)licdn\.com$|(^|\.)ads\.linkedin\.com$|px\.ads\.linkedin\.com$", "LinkedIn Insight Tag", MARKETING),
    (r"(^|\.)tiktok\.com$|analytics\.tiktok\.com$", "TikTok pixel", MARKETING),
    (r"(^|\.)ads-twitter\.com$|(^|\.)t\.co$|analytics\.twitter\.com$", "X (Twitter) ads", MARKETING),
    (r"(^|\.)bing\.com$|bat\.bing\.com$", "Microsoft Ads", MARKETING),
    (r"(^|\.)clarity\.ms$", "Microsoft Clarity", RECORDING),
    (r"(^|\.)pinterest\.com$|(^|\.)pinimg\.com$", "Pinterest tag", MARKETING),
    (r"(^|\.)snapchat\.com$|sc-static\.net$", "Snap pixel", MARKETING),
    (r"(^|\.)criteo\.(com|net)$|(^|\.)taboola\.com$|(^|\.)outbrain\.com$|(^|\.)adnxs\.com$", "Ad network", MARKETING),
    (r"(^|\.)hotjar\.(com|io)$", "Hotjar", RECORDING),
    (r"(^|\.)fullstory\.com$|(^|\.)mouseflow\.com$|(^|\.)smartlook\.com$|(^|\.)logrocket\.(com|io)$",
     "Session recording", RECORDING),
    (r"(^|\.)mixpanel\.com$|(^|\.)amplitude\.com$|(^|\.)segment\.(com|io)$|(^|\.)heap(analytics)?\.(com|io)$",
     "Product analytics", STATISTICS),
    (r"(^|\.)posthog\.com$|(^|\.)i\.posthog\.com$", "PostHog", STATISTICS),
    (r"(^|\.)plausible\.io$|(^|\.)simpleanalyticscdn\.com$|(^|\.)usefathom\.com$|(^|\.)pirsch\.io$|(^|\.)goatcounter\.com$",
     "Statistics tool that says it stores nothing on the device: test and check the country", STATISTICS),
    (r"(^|\.)matomo\.cloud$", "Matomo Cloud", STATISTICS),
    (r"(^|\.)hs-scripts\.com$|(^|\.)hs-analytics\.net$|(^|\.)hubspot\.com$|(^|\.)hsforms\.(com|net)$",
     "HubSpot tracking or forms", MARKETING),
    (r"(^|\.)intercom\.io$|(^|\.)intercomcdn\.com$|(^|\.)crisp\.chat$|(^|\.)tawk\.to$|(^|\.)zdassets\.com$|(^|\.)drift\.com$|(^|\.)tidio\.co$",
     "Chat widget", SUPPORT),
    (r"(^|\.)youtube\.com$|(^|\.)youtube-nocookie\.com$|(^|\.)ytimg\.com$|(^|\.)vimeo\.com$|(^|\.)vimeocdn\.com$",
     "Embedded video", EMBED),
    (r"maps\.google(apis)?\.com$|maps\.gstatic\.com$", "Google Maps embed", EMBED),
    (r"(^|\.)twitter\.com$|platform\.x\.com$|(^|\.)instagram\.com$|(^|\.)typeform\.com$|(^|\.)calendly\.com$",
     "Embedded third-party widget", EMBED),
    (r"(^|\.)recaptcha\.net$|www\.google\.com$|(^|\.)gstatic\.com$", "Google reCAPTCHA or static files", UNKNOWN),
    (r"(^|\.)hcaptcha\.com$|challenges\.cloudflare\.com$", "CAPTCHA", NECESSARY),
    (r"fonts\.googleapis\.com$|fonts\.gstatic\.com$|use\.typekit\.net$", "Web fonts (sends the IP address to the host)", INFRA),
    (r"(^|\.)cloudflare\.com$|cdnjs\.cloudflare\.com$|(^|\.)jsdelivr\.net$|(^|\.)unpkg\.com$|(^|\.)cloudfront\.net$",
     "CDN", INFRA),
    (r"(^|\.)stripe\.com$|(^|\.)stripe\.network$|(^|\.)paypal\.com$|(^|\.)adyen\.com$|(^|\.)mollie\.com$|(^|\.)przelewy24\.pl$|(^|\.)klarna\.com$",
     "Payment provider (necessary on the checkout step only)", NECESSARY),
    (r"(^|\.)sentry\.io$|(^|\.)bugsnag\.com$", "Error monitoring", UNKNOWN),
    (r"(^|\.)cookiebot\.com$|(^|\.)onetrust\.com$|(^|\.)cookielaw\.org$|(^|\.)usercentrics\.eu$|(^|\.)iubenda\.com$|(^|\.)cookieyes\.com$|(^|\.)osano\.com$|(^|\.)klaro\.org$",
     "Consent tool", NECESSARY),
]

# (pattern on the cookie or storage key name, what it usually is, category)
NAMES = [
    (r"^_ga($|_)|^_gid$|^_gat", "Google Analytics", STATISTICS),
    (r"^_gcl_|^_gac_|^IDE$|^test_cookie$|^NID$|^DSID$|^__gads$|^__gpi$", "Google advertising", MARKETING),
    (r"^_fbp$|^_fbc$|^fr$", "Meta pixel", MARKETING),
    (r"^li_|^lidc$|^bcookie$|^bscookie$|^UserMatchHistory$|^AnalyticsSyncHistory$|^li_sugr$", "LinkedIn", MARKETING),
    (r"^_ttp$|^_tt_enable_cookie$|^ttwid$", "TikTok", MARKETING),
    (r"^_uet(sid|vid)$|^MUID$", "Microsoft Ads", MARKETING),
    (r"^_clck$|^_clsk$|^CLID$", "Microsoft Clarity", RECORDING),
    (r"^_pin_unauth$|^_pinterest_", "Pinterest", MARKETING),
    (r"^_hj", "Hotjar", RECORDING),
    (r"^mp_.*_mixpanel$|^amplitude_id|^AMP_|^ajs_(anonymous|user)_id$|^ph_.*_posthog$", "Product analytics", STATISTICS),
    (r"^_pk_(id|ses|ref)", "Matomo", STATISTICS),
    (r"^hubspotutk$|^__hs(tc|sc|src)$|^__hs_", "HubSpot", MARKETING),
    (r"^intercom-|^crisp-client|^tawk|^__zlcmid$|^drift", "Chat widget", SUPPORT),
    (r"^VISITOR_INFO1_LIVE$|^YSC$|^vuid$|^yt-remote", "Embedded video", EMBED),
    (r"^(PHPSESSID|JSESSIONID|ASP\.NET_SessionId|connect\.sid|sessionid|session|_session_id|sid)$|sess(ion)?(_id)?$",
     "Session", NECESSARY),
    (r"csrf|xsrf|^__Host-|^__Secure-.*(csrf|session)", "Security or session", NECESSARY),
    (r"^(lang|language|locale|currency|i18n|NEXT_LOCALE|theme)", "Preference", NECESSARY),
    (r"cart|basket|checkout", "Cart", NECESSARY),
    (r"consent|cookie(_|-)?(choice|notice|law|control|yes)|^CookieConsent$|^OptanonConsent$|^OptanonAlertBoxClosed$|^euconsent|^cc_cookie$|^klaro$|^uc_",
     "Record of the consent choice", NECESSARY),
    (r"^__cf_bm$|^cf_clearance$|^_cfuvid$|^AWSALB|^AWSELB|^SERVERID$|^__cfruid$", "Load balancing or bot protection", NECESSARY),
    (r"^__stripe_(mid|sid)$|^m$", "Payment fraud prevention", NECESSARY),
]

SNIPPETS = [
    (r"gtag\(\s*['\"]config['\"]|googletagmanager\.com/gtag/js|google-analytics\.com/(analytics|ga)\.js", "Google tag (Analytics or Ads)", STATISTICS),
    (r"googletagmanager\.com/gtm\.js|GTM-[A-Z0-9]{4,}", "Google Tag Manager container", STATISTICS),
    (r"gtag\(\s*['\"]consent['\"]\s*,\s*['\"]default['\"]", "Consent Mode default command (check it says denied)", NECESSARY),
    (r"fbq\(\s*['\"]init['\"]|connect\.facebook\.net", "Meta pixel", MARKETING),
    (r"snap\.licdn\.com|_linkedin_partner_id", "LinkedIn Insight Tag", MARKETING),
    (r"analytics\.tiktok\.com|ttq\.load", "TikTok pixel", MARKETING),
    (r"static\.hotjar\.com|hj\(\s*['\"]", "Hotjar", RECORDING),
    (r"clarity\.ms/tag|clarity\(\s*['\"]", "Microsoft Clarity", RECORDING),
    (r"plausible\.io/js|data-domain=", "Plausible-style script", STATISTICS),
    (r"posthog\.init|mixpanel\.init|amplitude\.init|analytics\.load\(", "Product analytics", STATISTICS),
    (r"js\.hs-scripts\.com|_hsq", "HubSpot tracking", MARKETING),
    (r"widget\.intercom\.io|client\.crisp\.chat|embed\.tawk\.to|js\.driftt\.com", "Chat widget", SUPPORT),
    (r"<iframe[^>]+(youtube(-nocookie)?\.com|player\.vimeo\.com)", "Embedded video iframe", EMBED),
    (r"<iframe[^>]+google\.com/maps", "Embedded Google Map", EMBED),
    (r"fonts\.googleapis\.com", "Google Fonts loaded from Google", INFRA),
    (r"google\.com/recaptcha|recaptcha/api\.js", "Google reCAPTCHA", UNKNOWN),
    (r"FingerprintJS|fpjs|fingerprint2", "Fingerprinting library", MARKETING),
    (r"document\.cookie\s*=", "Script writes a cookie (document.cookie)", UNKNOWN),
    (r"localStorage\.setItem|localStorage\[", "Script writes localStorage", UNKNOWN),
    (r"sessionStorage\.setItem", "Script writes sessionStorage", UNKNOWN),
    (r"indexedDB\.open", "Script opens IndexedDB", UNKNOWN),
]

TEXT_EXTENSIONS = {".html", ".htm", ".js", ".jsx", ".ts", ".tsx", ".vue", ".svelte", ".astro", ".php", ".erb",
                   ".cshtml", ".razor", ".liquid", ".njk", ".hbs", ".ejs", ".twig", ".mdx", ".py", ".rb"}
SKIP_DIRS = {"node_modules", ".git", "dist-info", "__pycache__", ".venv", "venv", "vendor", ".next/cache", "bin", "obj"}
MULTI_PART_SUFFIXES = {"co.uk", "org.uk", "com.pl", "net.pl", "org.pl", "com.au", "co.jp", "com.br", "co.nz"}


def registrable(host):
    """A rough registrable domain: good enough to tell first party from third party."""
    parts = host.lower().strip(".").split(".")
    if len(parts) <= 2:
        return ".".join(parts)
    if ".".join(parts[-2:]) in MULTI_PART_SUFFIXES:
        return ".".join(parts[-3:])
    return ".".join(parts[-2:])


def classify_host(host):
    for pattern, service, category in HOSTS:
        if re.search(pattern, host, re.I):
            return service, category
    return "", UNKNOWN


def classify_name(name):
    for pattern, what, category in NAMES:
        if re.search(pattern, name, re.I):
            return what, category
    return "", UNKNOWN


def lifetime(cookie, seen_at):
    """Lifetime in whole days from a HAR cookie object or a Set-Cookie header, without its value."""
    expires = cookie.get("expires")
    if cookie.get("maxAge") not in (None, ""):
        try:
            return max(0, int(float(cookie["maxAge"])) // 86400), "max-age"
        except (TypeError, ValueError):
            pass
    if not expires:
        return None, "session"
    try:
        when = datetime.fromisoformat(str(expires).replace("Z", "+00:00"))
    except ValueError:
        try:
            when = parsedate_to_datetime(str(expires))
        except (TypeError, ValueError):
            return None, "unreadable"
    if when.tzinfo is None:
        when = when.replace(tzinfo=timezone.utc)
    return max(0, (when - seen_at).days), "expires"


def parse_set_cookie(header):
    first, _, rest = header.partition(";")
    name = first.split("=", 1)[0].strip()
    cookie = {"name": name}
    for part in rest.split(";"):
        key, _, value = part.strip().partition("=")
        key = key.lower()
        if key == "expires":
            cookie["expires"] = value
        elif key == "max-age":
            cookie["maxAge"] = value
        elif key == "domain":
            cookie["domain"] = value
    return cookie


def read_har(path, site):
    with open(path, encoding="utf-8", errors="replace") as handle:
        data = json.load(handle)
    entries = data.get("log", {}).get("entries", [])
    if not entries:
        raise SystemExit(f"{path}: no entries. Is this a HAR file saved with 'Save all as HAR'?")
    if not site:
        site = registrable(urlparse(entries[0]["request"]["url"]).hostname or "")
    cookies, hosts = {}, {}
    for entry in entries:
        url = urlparse(entry["request"]["url"])
        host = (url.hostname or "").lower()
        if not host:
            continue
        third = registrable(host) != site
        try:
            seen_at = datetime.fromisoformat(entry.get("startedDateTime", "").replace("Z", "+00:00"))
        except ValueError:
            seen_at = datetime.now(timezone.utc)
        if third:
            service, category = classify_host(host)
            record = hosts.setdefault(host, {"host": host, "service": service, "category": category, "requests": 0})
            record["requests"] += 1
        response = entry.get("response", {})
        found = list(response.get("cookies") or [])
        if not found:
            for header in response.get("headers") or []:
                if header.get("name", "").lower() == "set-cookie":
                    found += [parse_set_cookie(line) for line in header.get("value", "").split("\n") if line.strip()]
        for cookie in found:
            name = cookie.get("name", "")
            if not name:
                continue
            what, category = classify_name(name)
            if category == UNKNOWN and third:
                what, category = classify_host(host)
            days, how = lifetime(cookie, seen_at)
            cookies.setdefault((name, registrable(cookie.get("domain") or host)), {
                "name": name, "set_by": host, "party": "third" if third else "first",
                "lifetime_days": days, "lifetime_note": how, "looks_like": what, "category": category,
                "seen_on": url.path or "/"})
        for cookie in entry["request"].get("cookies") or []:
            name = cookie.get("name", "")
            if name and third:
                what, category = classify_name(name)
                if category == UNKNOWN:
                    what, category = classify_host(host)
                cookies.setdefault((name, registrable(host)), {
                    "name": name, "set_by": host, "party": "third", "lifetime_days": None,
                    "lifetime_note": "sent with the request, set earlier", "looks_like": what,
                    "category": category, "seen_on": url.path or "/"})
    return {"site": site, "requests": len(entries), "cookies": sorted(cookies.values(), key=lambda c: (c["party"], c["name"])),
            "third_party_hosts": sorted(hosts.values(), key=lambda h: (h["category"], h["host"]))}


def scan_text(text, label, site):
    hits = []
    for pattern, what, category in SNIPPETS:
        match = re.search(pattern, text, re.I)
        if match:
            line = text[:match.start()].count("\n") + 1
            hits.append({"where": f"{label}:{line}", "what": what, "category": category})
    for host in sorted(set(re.findall(r"(?:src|href|action)\s*=\s*[\"'](?:https?:)?//([a-z0-9.-]+\.[a-z]{2,})", text, re.I))):
        host = host.lower()
        if site and registrable(host) == site:
            continue
        service, category = classify_host(host)
        if service or category != UNKNOWN:
            hits.append({"where": label, "what": f"{service} ({host})", "category": category})
        else:
            hits.append({"where": label, "what": f"third-party host {host}", "category": UNKNOWN})
    return hits


def scan_source(path, site):
    files = []
    if os.path.isfile(path):
        files = [path]
    else:
        for root, dirs, names in os.walk(path):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
            for name in names:
                if os.path.splitext(name)[1].lower() in TEXT_EXTENSIONS:
                    files.append(os.path.join(root, name))
    hits, seen = [], set()
    for file in sorted(files)[:5000]:
        try:
            if os.path.getsize(file) > 3_000_000:
                continue
            with open(file, encoding="utf-8", errors="replace") as handle:
                text = handle.read()
        except OSError:
            continue
        for hit in scan_text(text, os.path.relpath(file, path if os.path.isdir(path) else os.path.dirname(path) or "."), site):
            key = (hit["what"], hit["where"].split(":")[0])
            if key not in seen:
                seen.add(key)
                hits.append(hit)
    return {"files_scanned": len(files), "hits": hits}


def fetch(url):
    if not re.match(r"https?://", url):
        raise SystemExit("--url needs a full address starting with http:// or https://")
    request = urllib.request.Request(url, headers={"User-Agent": "storage-audit/1.0 (cookie inventory script)"})
    with urllib.request.urlopen(request, timeout=20) as response:
        body = response.read(3_000_000).decode("utf-8", errors="replace")
        set_cookies = response.headers.get_all("Set-Cookie") or []
    host = urlparse(url).hostname or ""
    now = datetime.now(timezone.utc)
    cookies = []
    for header in set_cookies:
        cookie = parse_set_cookie(header)
        what, category = classify_name(cookie["name"])
        days, how = lifetime(cookie, now)
        cookies.append({"name": cookie["name"], "set_by": host, "party": "first", "lifetime_days": days,
                        "lifetime_note": how, "looks_like": what, "category": category, "seen_on": urlparse(url).path or "/"})
    return body, cookies


def findings(before, reject, accept):
    """Entries that look like they need consent but appear before a choice or after rejection."""
    result = []
    for label, state in (("before any choice", before), ("after reject", reject)):
        if not state:
            continue
        for cookie in state["cookies"]:
            if cookie["category"] in NEEDS_CONSENT:
                result.append({"state": label, "kind": "cookie", "name": cookie["name"], "set_by": cookie["set_by"],
                               "category": cookie["category"], "looks_like": cookie["looks_like"]})
        for host in state["third_party_hosts"]:
            if host["category"] in NEEDS_CONSENT:
                result.append({"state": label, "kind": "request", "name": host["host"], "set_by": host["host"],
                               "category": host["category"], "looks_like": host["service"]})
    notes = []
    if accept and before:
        before_names = {c["name"] for c in before["cookies"]}
        new = [c for c in accept["cookies"] if c["name"] not in before_names]
        notes.append(f"{len(new)} cookie(s) appear only after accept: check that each is in the cookie policy.")
        if not new and not any(h["category"] in NEEDS_CONSENT for h in accept["third_party_hosts"]):
            notes.append("Nothing new after accept: either the site needs no banner, or the banner switches nothing on.")
    return result, notes


def days_text(cookie):
    if cookie["lifetime_days"] is None:
        return cookie["lifetime_note"]
    return f"{cookie['lifetime_days']} days"


def markdown(report):
    out = ["# Storage and access scan", "",
           "Categories are suggestions from name patterns. Confirm each one. Values are not shown.", ""]
    for label, state in report["recordings"].items():
        out += [f"## Recording: {label}", "", f"Site treated as first party: `{state['site']}`. Requests: {state['requests']}.", "",
                "### Cookies", ""]
        if state["cookies"]:
            out += ["| Name | Set by | Party | Lifetime | Looks like | Suggested category |", "|---|---|---|---|---|---|"]
            out += [f"| `{c['name']}` | {c['set_by']} | {c['party']} | {days_text(c)} | {c['looks_like'] or 'look it up'} | {c['category']} |"
                    for c in state["cookies"]]
        else:
            out.append("None seen in this recording. Storage written by scripts is not in a HAR: check the browser's storage tab.")
        out += ["", "### Third-party hosts contacted", ""]
        if state["third_party_hosts"]:
            out += ["| Host | Requests | Known as | Suggested category |", "|---|---|---|---|"]
            out += [f"| {h['host']} | {h['requests']} | {h['service'] or 'look it up'} | {h['category']} |" for h in state["third_party_hosts"]]
        else:
            out.append("None.")
        out.append("")
    if report.get("source"):
        out += ["## Source scan", "", f"Files scanned: {report['source']['files_scanned']}.", ""]
        if report["source"]["hits"]:
            out += ["| Where | What | Suggested category |", "|---|---|---|"]
            out += [f"| {h['where']} | {h['what']} | {h['category']} |" for h in report["source"]["hits"]]
        else:
            out.append("No known tracker snippet, third-party host or storage call found. Scripts loaded at run time are not visible here.")
        out.append("")
    if "findings" in report:
        out += ["## Candidate findings", ""]
        if report["findings"]:
            out += ["| State | Kind | Name | From | Category | Looks like |", "|---|---|---|---|---|---|"]
            out += [f"| {f['state']} | {f['kind']} | `{f['name']}` | {f['set_by']} | {f['category']} | {f['looks_like'] or 'look it up'} |"
                    for f in report["findings"]]
        else:
            out.append("No entry that the pattern list marks as needing consent was seen before a choice or after rejection.")
        out += [""] + [f"- {note}" for note in report.get("notes", [])] + [""]
    out += ["## Not covered by this scan", "",
            "- Storage written by scripts at run time (localStorage, sessionStorage, IndexedDB): read the browser's storage tab.",
            "- Fingerprinting, server-side tagging, anything behind a login, mobile app SDKs.",
            "- Whether an entry is strictly necessary: that is a judgement, see references/what-counts-and-what-is-exempt.md.", ""]
    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--har", help="HAR recorded before any choice in the banner")
    parser.add_argument("--after-reject", help="HAR recorded after clicking reject")
    parser.add_argument("--after-accept", help="HAR recorded after clicking accept")
    parser.add_argument("--source", help="folder or file with the site's HTML, JS or templates")
    parser.add_argument("--url", help="download this one page and scan its HTML and Set-Cookie headers")
    parser.add_argument("--site", help="the site's own domain, e.g. example.eu (default: taken from the first request)")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    parser.add_argument("--out", help="write the report to this file instead of the screen")
    args = parser.parse_args()
    if not any([args.har, args.after_reject, args.after_accept, args.source, args.url]):
        parser.error("give at least one of --har, --after-reject, --after-accept, --source, --url")

    site = registrable(args.site) if args.site else (registrable(urlparse(args.url).hostname or "") if args.url else "")
    report = {"generated": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), "recordings": {}}
    states = {}
    for label, path in (("before any choice", args.har), ("after reject", args.after_reject), ("after accept", args.after_accept)):
        if path:
            try:
                states[label] = read_har(path, site)
            except (OSError, ValueError, KeyError) as error:
                raise SystemExit(f"{path}: cannot read this as a HAR file ({error})")
            site = site or states[label]["site"]
            report["recordings"][label] = states[label]
    if args.source:
        if not os.path.exists(args.source):
            raise SystemExit(f"{args.source}: no such file or folder")
        report["source"] = scan_source(args.source, site)
    if args.url:
        try:
            body, cookies = fetch(args.url)
        except Exception as error:  # network errors of many kinds: report and stop
            raise SystemExit(f"could not download {args.url}: {error}")
        hits = scan_text(body, args.url, site)
        source = report.setdefault("source", {"files_scanned": 0, "hits": []})
        source["files_scanned"] += 1
        source["hits"] += hits
        report["recordings"]["first response of --url (no scripts run)"] = {
            "site": site, "requests": 1, "cookies": cookies, "third_party_hosts": []}
    if states.get("before any choice") or states.get("after reject"):
        report["findings"], report["notes"] = findings(states.get("before any choice"), states.get("after reject"),
                                                       states.get("after accept"))
    text = json.dumps(report, indent=2, ensure_ascii=False) if args.format == "json" else markdown(report)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
        print(f"written to {args.out}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
