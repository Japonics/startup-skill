#!/usr/bin/env python3
"""Check a domain's email DNS records and explain each finding in plain words.

Checks MX, SPF, DKIM (selectors you name, plus common ones), DMARC and,
on request, MTA-STS with TLS reporting and BIMI. For every problem it
prints the record to add or change.

How it asks DNS
  1. `dig`, if it is installed (your machine's own resolver is used).
  2. Otherwise DNS over HTTPS: a public resolver's JSON API
     (Cloudflare https://cloudflare-dns.com/dns-query, or Google
     https://dns.google/resolve with --doh google).
  Only the names being looked up are sent. With --mta-sts the script also
  fetches https://mta-sts.<domain>/.well-known/mta-sts.txt from the domain.
  Nothing is written to disk and nothing is changed in DNS.

Limits
  DKIM selectors cannot be listed from outside. A selector that is not
  found proves nothing: read the real one from a sent message
  ("Show original", header DKIM-Signature, tag s=) and pass it with -s.
  The script reads records. It does not send mail, so it cannot tell you
  whether a message passes: send a test and read Authentication-Results.

Python 3.8+, standard library only.
"""
import argparse
import base64
import json
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request

COMMON_SELECTORS = [
    "google", "selector1", "selector2", "default", "dkim", "mail", "smtp",
    "k1", "k2", "k3", "s1", "s2", "key1", "zoho", "zmail",
    "protonmail", "protonmail2", "protonmail3", "fm1", "fm2", "fm3",
    "resend", "mandrill", "mailjet", "mte1", "mte2", "cf2024-1",
]

MX_PROVIDERS = [
    ("google.com", "Google Workspace", "include:_spf.google.com"),
    ("googlemail.com", "Google Workspace", "include:_spf.google.com"),
    ("outlook.com", "Microsoft 365", "include:spf.protection.outlook.com"),
    ("zoho.eu", "Zoho Mail (EU)", "include:zohomail.eu"),
    ("zoho.com", "Zoho Mail", "include:zohomail.com"),
    ("protonmail.ch", "Proton Mail", "include:_spf.protonmail.ch"),
    ("messagingengine.com", "Fastmail", "include:spf.messagingengine.com"),
    ("mx.cloudflare.net", "Cloudflare Email Routing (receive only)",
     "include:_spf.mx.cloudflare.net"),
    ("ovh.net", "OVHcloud", "include:mx.ovh.com"),
]

DOH = {
    "cloudflare": "https://cloudflare-dns.com/dns-query",
    "google": "https://dns.google/resolve",
}
TYPE_NUM = {"A": 1, "CNAME": 5, "MX": 15, "TXT": 16, "AAAA": 28}
LOOKUP_LIMIT = 10  # RFC 7208 section 4.6.4
VOID_LIMIT = 2


class DnsError(Exception):
    pass


class Resolver:
    def __init__(self, mode, doh, timeout):
        self.timeout = timeout
        self.doh_url = DOH[doh]
        self.cache = {}
        if mode == "auto":
            mode = "dig" if shutil.which("dig") else "doh"
        if mode == "dig" and not shutil.which("dig"):
            raise DnsError("dig was requested but is not installed")
        self.mode = mode

    def describe(self):
        if self.mode == "dig":
            return "dig (this machine's resolver)"
        return "DNS over HTTPS, " + self.doh_url

    def query(self, name, rtype):
        """Return the list of record values of `rtype` for `name` (may be empty)."""
        key = (name.lower().rstrip("."), rtype)
        if key not in self.cache:
            fn = self._dig if self.mode == "dig" else self._doh
            self.cache[key] = fn(key[0], rtype)
        return self.cache[key]

    def _dig(self, name, rtype):
        cmd = ["dig", "+noall", "+answer", "+time=%d" % self.timeout,
               "+tries=2", name, rtype]
        try:
            out = subprocess.run(cmd, capture_output=True, text=True,
                                 timeout=self.timeout * 3 + 5)
        except (subprocess.TimeoutExpired, OSError) as exc:
            raise DnsError("dig failed for %s %s: %s" % (name, rtype, exc))
        if out.returncode != 0:
            raise DnsError("dig failed for %s %s: %s"
                           % (name, rtype, (out.stderr or out.stdout).strip()))
        values = []
        for line in out.stdout.splitlines():
            if not line.strip() or line.startswith(";"):
                continue
            parts = line.split(None, 4)
            if len(parts) == 5 and parts[3].upper() == rtype:
                values.append(_clean(parts[4], rtype))
        return values

    def _doh(self, name, rtype):
        url = self.doh_url + "?" + urllib.parse.urlencode(
            {"name": name, "type": rtype})
        req = urllib.request.Request(url, headers={
            "Accept": "application/dns-json",
            "User-Agent": "dns_check.py"})
        try:
            with urllib.request.urlopen(req, timeout=self.timeout + 5) as resp:
                data = json.loads(resp.read().decode("utf-8", "replace"))
        except (urllib.error.URLError, OSError, ValueError) as exc:
            raise DnsError("DNS over HTTPS failed for %s %s: %s"
                           % (name, rtype, exc))
        if data.get("Status") not in (0, 3):  # 0 NOERROR, 3 NXDOMAIN
            raise DnsError("resolver returned status %s for %s %s"
                           % (data.get("Status"), name, rtype))
        want = TYPE_NUM[rtype]
        return [_clean(str(a.get("data", "")), rtype)
                for a in data.get("Answer", []) if a.get("type") == want]


def _clean(data, rtype):
    data = data.strip()
    if rtype == "TXT":
        # A TXT value is one or more quoted strings; they are joined without spaces.
        parts = re.findall(r'"((?:[^"\\]|\\.)*)"', data)
        if parts:
            data = "".join(parts)
        return data.replace('\\"', '"').replace("\\;", ";")
    return data.rstrip(".").lower() if rtype in ("CNAME",) else data


class Report:
    def __init__(self, domain):
        self.domain = domain
        self.sections = []

    def section(self, title):
        self.sections.append({"title": title, "findings": []})

    def add(self, level, text, fix=None):
        """level: ok, info, warn, fail."""
        self.sections[-1]["findings"].append(
            {"level": level, "text": text, "fix": fix})

    def worst(self):
        levels = [f["level"] for s in self.sections for f in s["findings"]]
        return "fail" if "fail" in levels else "warn" if "warn" in levels else "ok"

    def text(self):
        tag = {"ok": "[ OK ]", "info": "[INFO]", "warn": "[WARN]", "fail": "[FAIL]"}
        lines = []
        for sec in self.sections:
            lines += ["", sec["title"], "-" * len(sec["title"])]
            for f in sec["findings"]:
                lines.append("%s %s" % (tag[f["level"]], f["text"]))
                if f["fix"]:
                    for row in f["fix"].splitlines():
                        lines.append("       " + row)
        return "\n".join(lines).lstrip("\n")


def tags(record):
    """Parse 'k=v; k=v' into a dict with lower-case keys."""
    out = {}
    for part in record.split(";"):
        if "=" in part:
            k, v = part.split("=", 1)
            out[k.strip().lower()] = v.strip()
    return out


# ---------------------------------------------------------------- MX

def check_mx(res, rep):
    rep.section("MX: where mail for the domain is delivered")
    raw = res.query(rep.domain, "MX")
    hosts = []
    for r in raw:
        bits = r.split()
        if len(bits) == 2:
            hosts.append((int(bits[0]) if bits[0].isdigit() else 0,
                          bits[1].rstrip(".").lower()))
    hosts.sort()
    if not hosts and any(r.lower().split() == ["v=spf1", "-all"]
                         for r in spf_records(res, rep.domain)):
        rep.add("info", "No MX record and SPF says \"v=spf1 -all\": the domain is set "
                "up as one that neither receives nor sends mail. Correct for a "
                "spare domain that only redirects to your main one.")
        return None
    if not hosts:
        rep.add("fail", "No MX record. Nobody can send mail to addresses at %s."
                % rep.domain,
                "Add the MX records your mail service shows in its setup page.\n"
                "Example for Google Workspace:  %s.  MX  1  smtp.google.com."
                % rep.domain)
        return None
    if len(hosts) == 1 and hosts[0][1] in ("", "."):
        rep.add("info", "Null MX (\"0 .\"): the domain declares that it accepts no mail. "
                "Fine for a domain that only redirects; wrong if you expect replies.")
        return None
    provider = None
    for _, host in hosts:
        for suffix, name, inc in MX_PROVIDERS:
            if host == suffix or host.endswith("." + suffix):
                provider = (name, inc)
    rep.add("ok", "Mail goes to: " + ", ".join("%s (priority %d)" % (h, p)
                                               for p, h in hosts))
    names = {name for _, host in hosts for suffix, name, _ in MX_PROVIDERS
             if host == suffix or host.endswith("." + suffix)}
    if len(names) > 1:
        rep.add("warn", "The MX records point to more than one mail service (%s). "
                "Two sets at once lose messages: keep only the service you use."
                % ", ".join(sorted(names)))
    elif provider:
        rep.add("info", "This looks like %s." % provider[0])
    return provider


# ---------------------------------------------------------------- SPF

def spf_records(res, name):
    return [t for t in res.query(name, "TXT")
            if t.lower() == "v=spf1" or t.lower().startswith("v=spf1 ")]


def count_spf(res, name, state, depth=0):
    """Count the DNS lookups an SPF check of `name` causes (RFC 7208 4.6.4)."""
    if depth > 10 or name in state["seen"]:
        state["problems"].append("include loop or very deep nesting at " + name)
        return
    state["seen"].add(name)
    recs = spf_records(res, name)
    if len(recs) != 1:
        state["void"] += 1
        state["problems"].append(
            "%s has %d SPF records (an include must point to exactly one)"
            % (name, len(recs)))
        return
    for term in recs[0].split()[1:]:
        t = term.lower().lstrip("+-~?")
        if t.startswith("include:") or t.startswith("redirect="):
            state["lookups"] += 1
            state["tree"].append("  " * depth + term)
            target = re.split("[:=]", term, 1)[1]
            if "%" in target:
                state["problems"].append("macro in %s was not followed" % term)
                continue
            count_spf(res, target.rstrip("."), state, depth + 1)
        elif t == "a" or t.startswith(("a:", "a/")) or t == "mx" or \
                t.startswith(("mx:", "mx/", "exists:")) or t == "ptr" or \
                t.startswith("ptr:"):
            state["lookups"] += 1
            state["tree"].append("  " * depth + term)


def check_spf(res, rep, provider):
    rep.section("SPF: which servers may send mail for the domain")
    recs = spf_records(res, rep.domain)
    suggested = "v=spf1 %s ~all" % (provider[1] if provider else
                                    "include:<your mail service's entry>")
    if not recs:
        rep.add("fail", "No SPF record. Receivers cannot tell your servers from "
                "anyone else's, and Gmail requires SPF or DKIM from every sender.",
                "Add one TXT record (only one per domain):\n"
                "  Name:  @   (the domain itself)\n  Value: %s\n"
                "List every service that sends as @%s: mailboxes, website form, "
                "newsletter, invoicing." % (suggested, rep.domain))
        return
    if len(recs) > 1:
        rep.add("fail", "%d SPF records found. More than one is an error "
                "(RFC 7208 section 3.2) and SPF then fails for every message."
                % len(recs),
                "Merge them into a single record, for example:\n  v=spf1 %s ~all\n"
                "Found:\n  %s" % (" ".join(sorted({
                    t for r in recs for t in r.split()[1:]
                    if not t.lower().endswith("all")})), "\n  ".join(recs)))
        return
    rec = recs[0]
    rep.add("ok", "One SPF record: " + rec)
    terms = [t.lower() for t in rec.split()[1:]]
    all_terms = [t for t in terms if t.lstrip("+-~?") == "all"]
    has_redirect = any(t.startswith("redirect=") for t in terms)
    if any(t in ("+all", "all") for t in all_terms):
        rep.add("fail", "The record ends with +all: it allows every server in the "
                "world to send as your domain.", "Change the ending to ~all.")
    elif any(t == "?all" for t in all_terms):
        rep.add("warn", "?all means \"no opinion\": receivers treat it as if there "
                "were no SPF.", "Change the ending to ~all.")
    elif not all_terms and not has_redirect:
        rep.add("warn", "No \"all\" at the end, so unknown servers get a neutral "
                "result.", "End the record with ~all.")
    elif "-all" in all_terms:
        rep.add("info", "-all (hard fail). Correct, but a receiver may reject on SPF "
                "alone before DMARC is checked, so a forgotten sender bounces. "
                "~all with DMARC enforcement gives the same protection with less "
                "risk while you are still adding tools.")
    if any(t.lstrip("+-~?").startswith("ptr") for t in terms):
        rep.add("warn", "The ptr mechanism is slow and RFC 7208 says not to publish it.",
                "Remove ptr and list the sender with include: or ip4:.")
    state = {"lookups": 0, "void": 0, "seen": set(), "problems": [], "tree": []}
    try:
        count_spf(res, rep.domain, state)
    except DnsError as exc:
        rep.add("warn", "Could not follow every include: %s" % exc)
    n = state["lookups"]
    detail = "\n".join(state["tree"]) if state["tree"] else None
    if n > LOOKUP_LIMIT:
        rep.add("fail", "SPF needs %d DNS lookups; the limit is %d. Over the limit "
                "the whole record counts as broken." % (n, LOOKUP_LIMIT),
                "Remove senders you no longer use. Lookups counted:\n" + detail)
    elif n >= 8:
        rep.add("warn", "SPF uses %d of %d allowed DNS lookups. One more tool may "
                "break it." % (n, LOOKUP_LIMIT), detail)
    else:
        rep.add("ok", "SPF uses %d of %d allowed DNS lookups." % (n, LOOKUP_LIMIT))
    for p in state["problems"]:
        rep.add("warn", "SPF include problem: " + p)
    if state["void"] > VOID_LIMIT:
        rep.add("fail", "More than %d includes lead nowhere; receivers may treat the "
                "record as broken." % VOID_LIMIT)


# ---------------------------------------------------------------- DKIM

def rsa_bits(p_value):
    """Size of an RSA public key from its base64 DER, or None."""
    try:
        der = base64.b64decode(p_value + "=" * (-len(p_value) % 4))
    except (ValueError, TypeError):
        return None
    for bits, low, high in ((512, 60, 110), (1024, 130, 190), (2048, 260, 330),
                            (3072, 390, 460), (4096, 520, 600)):
        if low <= len(der) <= high:
            return bits
    return None


def check_dkim(res, rep, selectors, use_common):
    rep.section("DKIM: the signature that proves a message was not altered")
    todo = list(dict.fromkeys(selectors + (COMMON_SELECTORS if use_common else [])))
    found = 0
    if not todo:
        rep.add("info", "No selectors to check. Pass one with -s, or drop "
                "--no-common-selectors to try the usual names.")
        return
    probe = res.query("zz-no-such-selector-7f3a._domainkey." + rep.domain, "TXT")
    if probe:
        rep.add("info", "Every selector name answers with the same record (%s). "
                "That is a wildcard, usually an empty key published on purpose by "
                "a domain that sends no mail. Only selectors given with -s are "
                "checked." % probe[0][:60])
        todo = selectors
        if not todo:
            return
    for sel in todo:
        name = "%s._domainkey.%s" % (sel, rep.domain)
        txt = [t for t in res.query(name, "TXT")
               if "p=" in t.replace(" ", "") or t.lower().startswith("v=dkim1")]
        if not txt:
            if sel in selectors:
                rep.add("fail", "No DKIM key at %s." % name,
                        "Generate the key in the mail service's panel and add the "
                        "TXT (or CNAME) record it shows, at name %s._domainkey. "
                        "Then switch signing on in the panel." % sel)
            continue
        found += 1
        if len(txt) > 1:
            rep.add("fail", "%d DKIM records at %s; there must be one." % (len(txt), name))
            continue
        t = tags(txt[0])
        p = t.get("p", "").replace(" ", "")
        ktype = t.get("k", "rsa").lower()
        if not p:
            rep.add("warn", "Selector %s: the key is empty (p=), which means it was "
                    "revoked. Messages signed with it fail." % sel)
        elif ktype == "ed25519":
            rep.add("ok", "Selector %s: Ed25519 key published." % sel)
        else:
            bits = rsa_bits(p)
            if bits and bits < 1024:
                rep.add("fail", "Selector %s: %d-bit RSA key. Gmail needs 1024 bits "
                        "or more." % (sel, bits),
                        "Generate a new 2048-bit key in the mail service's panel.")
            elif bits == 1024:
                rep.add("warn", "Selector %s: 1024-bit RSA key. It is accepted, but "
                        "2048 bits is the recommended size." % sel,
                        "If your DNS host accepts long TXT values, rotate to 2048 bits.")
            elif bits:
                rep.add("ok", "Selector %s: %d-bit RSA key published." % (sel, bits))
            else:
                rep.add("warn", "Selector %s: a record exists but the key could not "
                        "be read. Compare it with the value in the mail panel; a "
                        "truncated paste is the usual cause." % sel)
        if "t" in t and "y" in t["t"].split(":"):
            rep.add("info", "Selector %s is in test mode (t=y). Remove the flag once "
                    "signing works." % sel)
    if not found:
        rep.add("warn" if not selectors else "info",
                "No DKIM key found under the %d selector names tried. This does not "
                "prove DKIM is missing: selectors cannot be listed from outside."
                % len(todo),
                "Send yourself a message, open \"Show original\" (Gmail) or the "
                "message source, find the header DKIM-Signature and its s= tag, "
                "then run:  dns_check.py %s -s <that selector>\n"
                "No DKIM-Signature header with d=%s means signing is off: turn it "
                "on in the mail service's panel." % (rep.domain, rep.domain))


# ---------------------------------------------------------------- DMARC

def dmarc_lookup(res, domain):
    """Record at _dmarc.<domain>, else walk up the parents (RFC 9989 tree walk)."""
    labels = domain.split(".")
    for i in range(0, max(1, len(labels) - 1)):
        name = ".".join(labels[i:])
        recs = [t for t in res.query("_dmarc." + name, "TXT")
                if t.lower().replace(" ", "").startswith("v=dmarc1")]
        if recs:
            return name, recs
    return None, []


def check_dmarc(res, rep, report_addr):
    rep.section("DMARC: what receivers do with fakes, and who gets the reports")
    start = "v=DMARC1; p=none; rua=mailto:%s" % report_addr
    where, recs = dmarc_lookup(res, rep.domain)
    if not recs:
        rep.add("fail", "No DMARC record. Fakes of your domain are not reported to "
                "you, and bulk mail to Gmail, Yahoo and Outlook.com requires DMARC.",
                "After SPF and DKIM have worked for 48 hours, add one TXT record:\n"
                "  Name:  _dmarc\n  Value: %s\n"
                "Use a mailbox made for reports, not a person's inbox." % start)
        return None
    if len(recs) > 1:
        rep.add("fail", "%d DMARC records at _dmarc.%s; receivers ignore all of them."
                % (len(recs), where), "Keep exactly one.")
        return None
    rec = recs[0]
    if where != rep.domain:
        rep.add("info", "No record at _dmarc.%s; the one at _dmarc.%s applies."
                % (rep.domain, where))
    rep.add("ok", "DMARC record: " + rec)
    t = tags(rec)
    policy = t.get("p", "").lower()
    if policy not in ("none", "quarantine", "reject"):
        rep.add("fail", "The p= tag is missing or misspelt; receivers treat the "
                "record as p=none at best.", "Value to use:  " + start)
        policy = "none"
    elif policy == "none":
        rep.add("warn", "p=none: watching mode. Receivers report but do not act, so "
                "fakes are still delivered. Right for the first weeks, not for good.",
                "When a month of reports shows only senders you know, change to:\n"
                "  v=DMARC1; p=quarantine; rua=%s" % t.get("rua", "mailto:" + report_addr))
    elif policy == "quarantine":
        rep.add("ok", "p=quarantine: failing mail goes to spam. Move to p=reject once "
                "a further month of reports stays clean.")
    else:
        rep.add("ok", "p=reject: failing mail is refused. This is full enforcement.")
    if "rua" not in t:
        rep.add("warn", "No rua= address, so you receive no reports and cannot see "
                "who sends as your domain.",
                "Add  rua=mailto:%s  to the record." % report_addr)
    else:
        for addr in t["rua"].split(","):
            m = re.match(r"\s*mailto:[^@]+@([^!\s]+)", addr, re.I)
            if not m:
                rep.add("warn", "rua value \"%s\" is not a mailto: address." % addr.strip())
                continue
            ext = m.group(1).lower().rstrip(".")
            if ext != where and not ext.endswith("." + where):
                auth = "%s._report._dmarc.%s" % (where, ext)
                ok = any(x.lower().replace(" ", "").startswith("v=dmarc1")
                         for x in res.query(auth, "TXT"))
                rep.add("ok" if ok else "warn",
                        "Reports go to another domain (%s); %s." % (
                            ext, "it has published its agreement" if ok else
                            "it has not published the record that accepts them, so "
                            "many receivers will not send reports"),
                        None if ok else "The owner of %s adds a TXT record:\n"
                        "  Name:  %s\n  Value: v=DMARC1" % (ext, auth))
    if "pct" in t:
        rep.add("info" if t["pct"] == "100" else "warn",
                "pct=%s is set. The current DMARC specification (RFC 9989, May 2026) "
                "removed pct because receivers applied it unevenly; some still "
                "honour it." % t["pct"],
                None if t["pct"] == "100" else
                "Do not rely on a percentage. Stay on the lower policy until the "
                "reports are clean, then switch fully.")
    if t.get("sp", "").lower() == "none" and policy != "none":
        rep.add("warn", "sp=none leaves subdomains unprotected while the main domain "
                "is enforced; fakes will move to invented subdomains.",
                "Remove sp=none, or set sp= to the same policy as p=.")
    for k in ("adkim", "aspf"):
        if t.get(k, "r").lower() == "s":
            rep.add("info", "%s=s: strict alignment. Mail sent from a subdomain "
                    "(news.%s) will not align with the main domain." % (k, where))
    return policy


# ---------------------------------------------------------------- extras

def check_mta_sts(res, rep, timeout):
    rep.section("MTA-STS and TLS reports: encrypted delivery to your mailboxes (optional)")
    txt = [t for t in res.query("_mta-sts." + rep.domain, "TXT")
           if t.lower().replace(" ", "").startswith("v=stsv1")]
    if not txt:
        rep.add("info", "No MTA-STS record. Optional: it tells other servers to refuse "
                "unencrypted delivery to you. Worth adding after DMARC is enforced.",
                "Needs a TXT record at _mta-sts (v=STSv1; id=<date>) and a policy file "
                "at https://mta-sts.%s/.well-known/mta-sts.txt (RFC 8461). Start with "
                "mode: testing." % rep.domain)
    else:
        rep.add("ok", "MTA-STS record: " + txt[0])
        url = "https://mta-sts.%s/.well-known/mta-sts.txt" % rep.domain
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "dns_check.py"})
            with urllib.request.urlopen(req, timeout=timeout + 5) as resp:
                body = resp.read(8192).decode("utf-8", "replace")
            fields = {}
            for line in body.splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    fields.setdefault(k.strip().lower(), []).append(v.strip())
            mode = (fields.get("mode") or ["?"])[0]
            level = {"enforce": "ok", "testing": "info"}.get(mode, "warn")
            rep.add(level, "Policy file found: mode %s, mx %s, max_age %s." % (
                mode, ", ".join(fields.get("mx", ["?"])),
                (fields.get("max_age") or ["?"])[0]))
            if mode == "none":
                rep.add("warn", "mode: none switches the policy off.")
        except (urllib.error.URLError, OSError) as exc:
            rep.add("fail", "The TXT record exists but the policy file could not be "
                    "fetched from %s (%s). Senders then ignore MTA-STS." % (url, exc))
    rpt = [t for t in res.query("_smtp._tls." + rep.domain, "TXT")
           if t.lower().replace(" ", "").startswith("v=tlsrptv1")]
    if rpt:
        rep.add("ok", "TLS reporting record: " + rpt[0])
    else:
        rep.add("info", "No TLS reporting record (_smtp._tls). Add it together with "
                "MTA-STS so that delivery failures are reported to you.",
                "  Name:  _smtp._tls\n  Value: v=TLSRPTv1; rua=mailto:tls-reports@%s"
                % rep.domain)


def check_bimi(res, rep, policy):
    rep.section("BIMI: your logo next to messages (optional)")
    txt = [t for t in res.query("default._bimi." + rep.domain, "TXT")
           if t.lower().replace(" ", "").startswith("v=bimi1")]
    if not txt:
        rep.add("info", "No BIMI record. Optional, and it costs money: Gmail shows a "
                "logo only with a mark certificate (VMC or CMC) and DMARC at "
                "quarantine or reject. Not a task for the first year.")
        return
    rep.add("ok", "BIMI record: " + txt[0])
    if policy not in ("quarantine", "reject"):
        rep.add("fail", "BIMI needs DMARC at p=quarantine or p=reject; with the "
                "current policy mailbox providers ignore the logo.")
    t = tags(txt[0])
    if not t.get("a"):
        rep.add("warn", "No certificate (a=) in the record. Gmail does not show a "
                "logo without one.")


# ---------------------------------------------------------------- main

def normalise(domain):
    d = domain.strip().lower()
    d = re.sub(r"^[a-z]+://", "", d).split("/")[0]
    if "@" in d:
        d = d.split("@", 1)[1]
    d = d.rstrip(".")
    if d.startswith("www."):
        d = d[4:]
    try:
        d = d.encode("idna").decode("ascii")
    except UnicodeError:
        pass
    if not re.fullmatch(r"(?=.{1,253}$)([a-z0-9_]([a-z0-9_-]{0,61}[a-z0-9_])?\.)+"
                        r"[a-z0-9-]{2,63}", d):
        raise ValueError("\"%s\" does not look like a domain name" % domain)
    return d


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Check a domain's email DNS records (MX, SPF, DKIM, DMARC; "
                    "optionally MTA-STS and BIMI) and explain what to fix.",
        epilog="Exit status: 0 no failures, 1 at least one [FAIL], 2 could not run. "
               "Read-only: the script changes nothing. See the top of the file for "
               "what is sent where.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter)
    ap.add_argument("domain", help="domain to check, e.g. yourcompany.eu")
    ap.add_argument("-s", "--selector", action="append", default=[],
                    help="DKIM selector to check (repeatable); read it from the s= "
                         "tag of a sent message's DKIM-Signature header")
    ap.add_argument("--no-common-selectors", action="store_true",
                    help="check only the selectors given with -s")
    ap.add_argument("--mta-sts", action="store_true",
                    help="also check MTA-STS and TLS reporting (fetches the policy "
                         "file from the domain over HTTPS)")
    ap.add_argument("--bimi", action="store_true", help="also check BIMI")
    ap.add_argument("--all", action="store_true", help="same as --mta-sts --bimi")
    ap.add_argument("--resolver", choices=["auto", "dig", "doh"], default="auto",
                    help="auto uses dig when installed, otherwise DNS over HTTPS")
    ap.add_argument("--doh", choices=sorted(DOH), default="cloudflare",
                    help="public resolver used for DNS over HTTPS")
    ap.add_argument("--reports-to", default=None, metavar="ADDRESS",
                    help="address to put in suggested DMARC records "
                         "(default: dmarc@<domain>)")
    ap.add_argument("--timeout", type=int, default=4, help="seconds per query")
    ap.add_argument("--json", action="store_true", help="print findings as JSON")
    args = ap.parse_args(argv)

    try:
        domain = normalise(args.domain)
        res = Resolver(args.resolver, args.doh, args.timeout)
    except (ValueError, DnsError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 2
    rep = Report(domain)
    selectors = [s.strip().lower() for s in args.selector if s.strip()]
    try:
        provider = check_mx(res, rep)
        check_spf(res, rep, provider)
        check_dkim(res, rep, selectors, not args.no_common_selectors)
        policy = check_dmarc(res, rep, args.reports_to or "dmarc@" + domain)
        if args.mta_sts or args.all:
            check_mta_sts(res, rep, args.timeout)
        if args.bimi or args.all:
            check_bimi(res, rep, policy)
    except DnsError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps({"domain": domain, "resolver": res.describe(),
                          "result": rep.worst(), "sections": rep.sections}, indent=2))
    else:
        print("Email DNS check for %s" % domain)
        print("Asked: %s\n" % res.describe())
        print(rep.text())
        print("\nResult: %s. DNS shows what is published, not what your mail tools "
              "do: send a test message and read Authentication-Results too."
              % {"ok": "no problems found", "warn": "works, with points to improve",
                 "fail": "at least one record needs fixing"}[rep.worst()])
    return 1 if rep.worst() == "fail" else 0


if __name__ == "__main__":
    sys.exit(main())
