#!/usr/bin/env python3
"""Checks a live site you own for the launch basics a browser cannot show you.

Makes at most ten ordinary GET requests, to the address you give and to the one it
redirects to (example.com to www.example.com). It checks
whether http redirects to https, the security headers on the home page, the flags on
cookies, and whether files that must never be public (/.env, /.git/HEAD, /.git/config)
are being served. If the address leads to a different site, that site is not tested. It reads only enough of a response to recognise the file and never
prints its content.

    site_check.py https://app.example.com --own-site
    site_check.py https://app.example.com --own-site --json

Run it only against a site that is yours: --own-site is your confirmation. Standard
library only. It is a first check, not a penetration test.
"""
import argparse
import json
import re
import ssl
import sys
import urllib.error
import urllib.parse
import urllib.request

AGENT = "launch-readiness-site-check/1.0"
EXPOSED = [
    ("/.env", "critical", rb"(?m)^[A-Z][A-Z0-9_]{2,}\s*=", "An environment file is public",
     "Stop serving it now, then replace every secret in it. Assume they were copied."),
    ("/.git/HEAD", "critical", rb"^ref: refs/|^[0-9a-f]{40}\s*$", "The git folder is public",
     "Block access to /.git. The whole source code and its history can be downloaded from it."),
    ("/.git/config", "critical", rb"\[core\]", "The git folder is public",
     "Block access to /.git. The whole source code and its history can be downloaded from it."),
]
HEADERS = [
    ("strict-transport-security", "medium", "No Strict-Transport-Security header",
     "Send it on every https response so browsers refuse to fall back to http."),
    ("content-security-policy", "low", "No Content-Security-Policy header",
     "A policy limits what an injected script can do. Start in report-only mode."),
    ("x-content-type-options", "low", "No X-Content-Type-Options header", "Send 'nosniff'."),
    ("referrer-policy", "low", "No Referrer-Policy header",
     "Send 'strict-origin-when-cross-origin' so full addresses do not leak to other sites."),
]


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *arguments, **keywords):
        return None


def fetch(url, follow=True, limit=4096):
    """Returns (status, headers as a list of (lowercase name, value), first bytes, final url) or an error string."""
    handlers = [] if follow else [NoRedirect()]
    opener = urllib.request.build_opener(*handlers)
    request = urllib.request.Request(url, headers={"User-Agent": AGENT, "Accept": "*/*"})
    try:
        with opener.open(request, timeout=10) as response:
            return (response.status, [(k.lower(), v) for k, v in response.getheaders()], response.read(limit),
                    response.geturl())
    except urllib.error.HTTPError as error:
        return error.code, [(k.lower(), v) for k, v in error.headers.items()], b"", url
    except (urllib.error.URLError, ssl.SSLError, OSError, ValueError) as error:
        return f"{type(error).__name__}: {getattr(error, 'reason', error)}"


def finding(level, kind, detail, fix):
    return {"level": level, "kind": kind, "detail": detail, "fix": fix}


def values(headers, name):
    """All values of a header. A site may send the same header more than once."""
    return [value for key, value in headers if key == name]


def same_site(first, second):
    """True for one host, with or without www, and for a host below the other. Never for a stranger's site."""
    first, second = ((host or "").lower().removeprefix("www.") for host in (first, second))
    return first == second or first.endswith("." + second) or second.endswith("." + first)


def cookie_flags(value):
    """Attributes after the first semicolon, so that a cookie's own name or value cannot look like a flag."""
    flags = {}
    for part in value.split(";")[1:]:
        key, _, content = part.partition("=")
        flags[key.strip().lower()] = content.strip().lower()
    return flags


def check(url):
    findings, notes = [], []
    parts = urllib.parse.urlsplit(url)
    origin = f"{parts.scheme}://{parts.netloc}"
    home = fetch(url)
    if isinstance(home, str):
        return [finding("high", "The site could not be reached", home, "Check the address, the certificate and DNS.")], notes
    status, headers, _, final = home
    names = {name for name, _ in headers}
    notes.append(f"{url} answered {status}" + (f", final address {final}" if final != url else ""))

    if urllib.parse.urlsplit(final).scheme != "https":
        findings.append(finding("high", "The site is served without https", final,
                                "Serve everything over https. Sign-in and forms over http can be read on the way."))
    else:
        plain = fetch(f"http://{parts.netloc}{parts.path or '/'}", follow=False)
        if isinstance(plain, str):
            notes.append("http is closed or unreachable: nothing to redirect.")
        else:
            location = (values(plain[1], "location") or [""])[0]
            if not (300 <= plain[0] < 400 and location.startswith("https://")):
                findings.append(finding("medium", "http does not redirect to https", f"status {plain[0]}",
                                        "Redirect every http request to https."))
        for name, level, kind, fix in HEADERS:
            if name not in names:
                findings.append(finding(level, kind, "", fix))
        policies = " ; ".join(values(headers, "content-security-policy")).lower()
        if "x-frame-options" not in names and "frame-ancestors" not in policies:
            findings.append(finding("low", "The page can be framed by any site", "",
                                    "Send X-Frame-Options: DENY or a frame-ancestors rule, unless embedding is intended."))

    for name, value in headers:
        if name != "set-cookie":
            continue
        cookie = value.split("=", 1)[0].strip()
        flags = cookie_flags(value)
        looks_like_session = bool(re.search(r"sess|auth|token|sid|jwt|login", cookie, re.I))
        missing = [flag for flag, present in (("Secure", "secure" in flags), ("HttpOnly", "httponly" in flags),
                                              ("SameSite", "samesite" in flags)) if not present]
        if flags.get("samesite") == "none" and "secure" not in flags:
            findings.append(finding("medium", f"Cookie '{cookie}' says SameSite=None without Secure", "",
                                    "Browsers reject such a cookie. Add Secure, or use SameSite=Lax if other sites need not send it."))
        if missing:
            findings.append(finding("medium" if looks_like_session else "low",
                                    f"Cookie '{cookie}' is set without {', '.join(missing)}", "",
                                    "Session cookies need Secure, HttpOnly and SameSite. Others need at least Secure."))
    server = " ".join(values(headers, "server") + values(headers, "x-powered-by"))
    if re.search(r"\d+\.\d+", server):
        findings.append(finding("low", "The server announces its software version", server.strip(),
                                "Hide version numbers. They tell an attacker which known holes to try."))

    target = urllib.parse.urlsplit(final)
    origins = [origin]
    if (target.scheme, target.netloc) != (parts.scheme, parts.netloc):
        if same_site(parts.hostname, target.hostname):
            origins.append(f"{target.scheme}://{target.netloc}")
        else:
            notes.append(f"The address leads to another site, {target.netloc}. Its files were not tested. If it is yours, run the check on it too.")
    for base in origins:
        for path, level, signature, kind, fix in EXPOSED:
            result = fetch(base + path, follow=False, limit=2048)
            if not isinstance(result, str) and result[0] == 200 and re.search(signature, result[2]) \
                    and b"<html" not in result[2][:500].lower():
                findings.append(finding(level, kind, f"{base}{path} answers 200 with matching content", fix))
    contact = fetch(origins[-1] + "/.well-known/security.txt", limit=512)
    if isinstance(contact, str) or contact[0] != 200 or b"contact:" not in contact[2].lower():
        notes.append("No /.well-known/security.txt. Optional: it tells researchers where to report a problem.")
    return findings, notes


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("url", help="address of your own site, with http:// or https://")
    parser.add_argument("--own-site", action="store_true", help="confirm that the site is yours to test")
    parser.add_argument("--json", action="store_true", help="print JSON")
    arguments = parser.parse_args()
    if not arguments.own_site:
        parser.error("add --own-site to confirm that this is your own site. Do not run this against anyone else's.")
    if not re.match(r"https?://[^/\s]+", arguments.url):
        parser.error("give the full address, starting with https://")
    findings, notes = check(arguments.url)
    order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
    findings.sort(key=lambda item: order[item["level"]])
    if arguments.json:
        print(json.dumps({"url": arguments.url, "findings": findings, "notes": notes}, indent=2, ensure_ascii=False))
        return
    print(f"# Site check: {arguments.url}\n")
    for item in findings:
        detail = f" ({item['detail']})" if item["detail"] else ""
        print(f"- **{item['level']}**: {item['kind']}{detail}\n  Fix: {item['fix']}")
    if not findings:
        print("Nothing matched. The basics are in place; this says nothing about who can see whose data.")
    print()
    for note in notes:
        print(f"Note: {note}")


if __name__ == "__main__":
    main()
