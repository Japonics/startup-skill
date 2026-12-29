"""Waitlist with double opt-in: a framework-neutral reference handler.

Python 3.8+, standard library only (sqlite3 as the example store).

What it does
  subscribe()    stores a pending sign-up and returns the confirmation email to send
  confirm()      turns a pending sign-up into a confirmed one (call on POST only)
  unsubscribe()  withdraws one consent or all; works from a signed link, no login
  purge()        deletes unconfirmed sign-ups after a few days and old entries
                 after the retention limit; run it daily

What it does not do
  It does not send email and it is not a web server. Wire the four functions
  into your framework's routes and your mail provider; see references/build.md.
  It is a reference to adapt and review, not a library to install unread.

Design notes
  - Nothing is sent to an address until its owner confirms, except one
    confirmation email. A repeated sign-up for a pending address re-sends it
    at most once per RESEND_AFTER.
  - The answer to a sign-up never reveals whether an address is already on
    the list (same result either way).
  - Tokens are HMAC-SHA256 signed. The confirmation token expires and is
    single use (its nonce is stored hashed and cleared on use). The
    unsubscribe token does not expire, because old emails must keep working.
  - Proof of consent lives in consent_log: what was agreed (text version),
    when and from which IP address. It outlives the sign-up for a limited
    time so the company can show that it wrote with consent.
  - Source of the sign-up comes from the request itself (UTM parameters of
    the page address, referrer host). No cookie, no stored identifier.
"""
import base64
import hashlib
import hmac
import re
import secrets
import sqlite3
import time
from dataclasses import dataclass
from typing import Optional
from urllib.parse import urlparse

# ----------------------------------------------------------------- settings

CONFIRM_TTL = 7 * 24 * 3600        # confirmation link valid for 7 days
PENDING_DELETE_AFTER = 7 * 24 * 3600   # unconfirmed sign-ups deleted after 7 days
RETENTION = 365 * 24 * 3600        # confirmed entries kept at most 12 months
PROOF_RETENTION = 3 * 365 * 24 * 3600  # consent log kept this long after the end;
                                   # choose with a lawyer (limitation periods differ)
RESEND_AFTER = 10 * 60             # re-send a confirmation at most every 10 minutes
RATE_WINDOW = 3600
RATE_MAX_PER_IP = 5                # sign-up attempts per IP address per hour
MAX_ANSWER = 1000
MAX_FIELD = 200

SCHEMA = """
CREATE TABLE IF NOT EXISTS signups (
  id            INTEGER PRIMARY KEY,
  email         TEXT NOT NULL,
  email_key     TEXT NOT NULL UNIQUE,     -- lower-cased, for lookups
  answer        TEXT,                     -- the one qualifying question
  status        TEXT NOT NULL,            -- pending | confirmed
  waitlist      INTEGER NOT NULL DEFAULT 1,
  newsletter    INTEGER NOT NULL DEFAULT 0,   -- separate, optional consent
  locale        TEXT,
  utm_source    TEXT, utm_medium TEXT, utm_campaign TEXT,
  referrer_host TEXT, landing_path TEXT,
  nonce_hash    TEXT,                     -- hash of the confirmation nonce
  created_at    INTEGER NOT NULL,
  confirm_sent_at INTEGER,
  confirmed_at  INTEGER
);
CREATE TABLE IF NOT EXISTS consent_log (
  id        INTEGER PRIMARY KEY,
  email     TEXT NOT NULL,
  event     TEXT NOT NULL,   -- requested | confirmed | withdrawn
  purpose   TEXT NOT NULL,   -- waitlist | newsletter
  version   TEXT NOT NULL,   -- version of the consent text shown
  at        INTEGER NOT NULL,
  ip        TEXT
);
CREATE INDEX IF NOT EXISTS consent_log_email ON consent_log(email);
CREATE TABLE IF NOT EXISTS rate (
  key TEXT NOT NULL, at INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS rate_key ON rate(key, at);
"""

EMAIL_RE = re.compile(r"^[^@\s]{1,64}@[^@\s.]+(\.[^@\s.]+)+$")


@dataclass
class Result:
    ok: bool
    code: str                 # machine-readable outcome
    email_to_send: Optional[dict] = None   # {"to", "template", "confirm_url", "unsubscribe_url"}


# ------------------------------------------------------------------- tokens

def _b64(raw: bytes) -> str:
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode()


def _sign(secret: bytes, payload: str) -> str:
    return _b64(hmac.new(secret, payload.encode(), hashlib.sha256).digest())


def make_token(secret: bytes, purpose: str, signup_id: int,
               expires_at: int = 0, nonce: str = "") -> str:
    """purpose.id.expiry.nonce.signature; expiry 0 means it does not expire."""
    payload = "%s.%d.%d.%s" % (purpose, signup_id, expires_at, nonce)
    return payload + "." + _sign(secret, payload)


def read_token(secret: bytes, token: str, purpose: str, now: int):
    """Return (signup_id, nonce) or None if forged, expired or of another purpose."""
    parts = (token or "").split(".")
    if len(parts) != 5:
        return None
    payload = ".".join(parts[:4])
    if not hmac.compare_digest(_sign(secret, payload), parts[4]):
        return None
    if parts[0] != purpose or not parts[1].isdigit() or not parts[2].isdigit():
        return None
    if int(parts[2]) and int(parts[2]) < now:
        return None
    return int(parts[1]), parts[3]


def _hash(value: str) -> str:
    return hashlib.sha256(value.encode()).hexdigest()


# ------------------------------------------------------------------ helpers

def _clean(value, limit=MAX_FIELD):
    if value is None:
        return None
    value = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", str(value)).strip()
    return value[:limit] or None


def referrer_host(referrer: Optional[str], own_host: Optional[str]) -> Optional[str]:
    """Keep only the host of the referring page, and drop our own."""
    if not referrer:
        return None
    host = (urlparse(referrer).hostname or "").lower()
    if not host or (own_host and host == own_host.lower()):
        return None
    return host[:MAX_FIELD]


def _log(db, email, event, purpose, version, now, ip):
    db.execute("INSERT INTO consent_log(email,event,purpose,version,at,ip) "
               "VALUES (?,?,?,?,?,?)", (email, event, purpose, version, now, ip))


def _rate_ok(db, key, now, limit):
    db.execute("DELETE FROM rate WHERE at < ?", (now - RATE_WINDOW,))
    n = db.execute("SELECT COUNT(*) FROM rate WHERE key = ?", (key,)).fetchone()[0]
    if n >= limit:
        return False
    db.execute("INSERT INTO rate(key, at) VALUES (?, ?)", (key, now))
    return True


class Waitlist:
    def __init__(self, db: sqlite3.Connection, secret: bytes, base_url: str,
                 consent_version: str, clock=time.time):
        if len(secret) < 32:
            raise ValueError("secret must be at least 32 random bytes")
        self.db, self.secret = db, secret
        self.base_url = base_url.rstrip("/")
        self.consent_version = consent_version
        self.clock = clock
        db.executescript(SCHEMA)

    def _now(self):
        return int(self.clock())

    def _urls(self, signup_id, nonce, now):
        confirm = make_token(self.secret, "confirm", signup_id, now + CONFIRM_TTL, nonce)
        unsub = make_token(self.secret, "unsub", signup_id)
        return (self.base_url + "/waitlist/confirm?t=" + confirm,
                self.base_url + "/waitlist/unsubscribe?t=" + unsub)

    # -------------------------------------------------------------- subscribe

    def subscribe(self, form: dict, ip: Optional[str] = None,
                  referrer: Optional[str] = None, own_host: Optional[str] = None) -> Result:
        """form: email, answer, consent_waitlist, consent_newsletter, website (trap),
        locale, utm_source, utm_medium, utm_campaign, landing_path."""
        now = self._now()
        if _clean(form.get("website")):          # the trap field: people never see it
            return Result(True, "accepted")       # answer as if it worked
        email = _clean(form.get("email"), 254)
        if not email or not EMAIL_RE.match(email):
            return Result(False, "invalid_email")
        if form.get("consent_waitlist") not in ("on", "1", "true", True):
            return Result(False, "consent_required")
        if ip and not _rate_ok(self.db, "ip:" + ip, now, RATE_MAX_PER_IP):
            self.db.commit()
            return Result(False, "rate_limited")
        newsletter = 1 if form.get("consent_newsletter") in ("on", "1", "true", True) else 0
        key = email.lower()
        row = self.db.execute(
            "SELECT id, status, confirm_sent_at FROM signups WHERE email_key = ?",
            (key,)).fetchone()

        if row and row[1] == "confirmed":
            # Already on the list. Same answer as for a new address, no email:
            # the form must not reveal who is on the list.
            self.db.commit()
            return Result(True, "accepted")
        nonce = secrets.token_urlsafe(18)
        if row:
            if row[2] and now - row[2] < RESEND_AFTER:
                self.db.commit()
                return Result(True, "accepted")
            signup_id = row[0]
            self.db.execute(
                "UPDATE signups SET nonce_hash=?, confirm_sent_at=?, newsletter=?, "
                "answer=COALESCE(?, answer) WHERE id=?",
                (_hash(nonce), now, newsletter, _clean(form.get("answer"), MAX_ANSWER),
                 signup_id))
        else:
            cur = self.db.execute(
                "INSERT INTO signups(email,email_key,answer,status,newsletter,locale,"
                "utm_source,utm_medium,utm_campaign,referrer_host,landing_path,"
                "nonce_hash,created_at,confirm_sent_at) "
                "VALUES (?,?,?,'pending',?,?,?,?,?,?,?,?,?,?)",
                (email, key, _clean(form.get("answer"), MAX_ANSWER), newsletter,
                 _clean(form.get("locale"), 10), _clean(form.get("utm_source")),
                 _clean(form.get("utm_medium")), _clean(form.get("utm_campaign")),
                 referrer_host(referrer, own_host), _clean(form.get("landing_path")),
                 _hash(nonce), now, now))
            signup_id = cur.lastrowid
        _log(self.db, email, "requested", "waitlist", self.consent_version, now, ip)
        if newsletter:
            _log(self.db, email, "requested", "newsletter", self.consent_version, now, ip)
        self.db.commit()
        confirm_url, unsub_url = self._urls(signup_id, nonce, now)
        return Result(True, "accepted", {
            "to": email, "template": "confirmation",
            "confirm_url": confirm_url, "unsubscribe_url": unsub_url})

    # ---------------------------------------------------------------- confirm

    def check_confirm_token(self, token: str) -> bool:
        """For the GET request: is the link good? Changes nothing, so mail scanners
        that open links cannot confirm for anyone."""
        got = read_token(self.secret, token, "confirm", self._now())
        if not got:
            return False
        row = self.db.execute("SELECT status, nonce_hash FROM signups WHERE id=?",
                              (got[0],)).fetchone()
        return bool(row) and (row[0] == "confirmed" or row[1] == _hash(got[1]))

    def confirm(self, token: str, ip: Optional[str] = None) -> Result:
        """Call only from the POST that the button on the confirmation page sends."""
        now = self._now()
        got = read_token(self.secret, token, "confirm", now)
        if not got:
            return Result(False, "invalid_or_expired")
        signup_id, nonce = got
        row = self.db.execute(
            "SELECT email, status, nonce_hash, newsletter FROM signups WHERE id=?",
            (signup_id,)).fetchone()
        if not row:
            return Result(False, "invalid_or_expired")
        email, status, nonce_hash, newsletter = row
        if status == "confirmed":
            return Result(True, "already_confirmed")      # a second click is harmless
        if not nonce_hash or not hmac.compare_digest(nonce_hash, _hash(nonce)):
            return Result(False, "invalid_or_expired")    # an older link, replaced
        self.db.execute("UPDATE signups SET status='confirmed', confirmed_at=?, "
                        "nonce_hash=NULL WHERE id=?", (now, signup_id))
        _log(self.db, email, "confirmed", "waitlist", self.consent_version, now, ip)
        if newsletter:
            _log(self.db, email, "confirmed", "newsletter", self.consent_version, now, ip)
        self.db.commit()
        return Result(True, "confirmed", {
            "to": email, "template": "welcome",
            "unsubscribe_url": self.base_url + "/waitlist/unsubscribe?t="
            + make_token(self.secret, "unsub", signup_id)})

    # ------------------------------------------------------------ unsubscribe

    def unsubscribe(self, token: str, purpose: str = "all",
                    ip: Optional[str] = None) -> Result:
        """purpose: 'waitlist', 'newsletter' or 'all'. Safe to call twice.
        Serves both the link in the email body (after a button press) and the
        one-click POST of the List-Unsubscribe header (RFC 8058)."""
        now = self._now()
        got = read_token(self.secret, token, "unsub", now)
        if not got or purpose not in ("waitlist", "newsletter", "all"):
            return Result(False, "invalid")
        row = self.db.execute(
            "SELECT email, waitlist, newsletter FROM signups WHERE id=?",
            (got[0],)).fetchone()
        if not row:
            return Result(True, "unsubscribed")           # already gone
        email, waitlist, newsletter = row
        if purpose in ("waitlist", "all") and waitlist:
            waitlist = 0
            _log(self.db, email, "withdrawn", "waitlist", self.consent_version, now, ip)
        if purpose in ("newsletter", "all") and newsletter:
            newsletter = 0
            _log(self.db, email, "withdrawn", "newsletter", self.consent_version, now, ip)
        if not waitlist and not newsletter:
            # No consent left: delete the entry with its answer and source.
            # Only the consent log remains, as proof, until purge() removes it.
            self.db.execute("DELETE FROM signups WHERE id=?", (got[0],))
        else:
            self.db.execute("UPDATE signups SET waitlist=?, newsletter=? WHERE id=?",
                            (waitlist, newsletter, got[0]))
        self.db.commit()
        return Result(True, "unsubscribed")

    # ------------------------------------------------------------------ purge

    def purge(self) -> dict:
        """Run once a day. Returns what was removed, for the job's log."""
        now = self._now()
        out = {}
        cur = self.db.execute(
            "DELETE FROM signups WHERE status='pending' AND created_at < ?",
            (now - PENDING_DELETE_AFTER,))
        out["unconfirmed_deleted"] = cur.rowcount
        old = self.db.execute(
            "SELECT id, email, waitlist, newsletter FROM signups "
            "WHERE status='confirmed' AND confirmed_at < ?", (now - RETENTION,)).fetchall()
        for signup_id, email, waitlist, newsletter in old:
            for purpose, on in (("waitlist", waitlist), ("newsletter", newsletter)):
                if on:
                    _log(self.db, email, "withdrawn", purpose, "retention-limit", now, None)
            self.db.execute("DELETE FROM signups WHERE id=?", (signup_id,))
        out["expired_deleted"] = len(old)
        # Drop proof whose retention has passed: no live sign-up, last event old enough.
        cur = self.db.execute(
            "DELETE FROM consent_log WHERE lower(email) IN ("
            " SELECT lower(email) FROM consent_log GROUP BY lower(email) HAVING MAX(at) < ?)"
            " AND lower(email) NOT IN (SELECT email_key FROM signups)",
            (now - PROOF_RETENTION,))
        out["proof_deleted"] = cur.rowcount
        self.db.execute("DELETE FROM rate WHERE at < ?", (now - RATE_WINDOW,))
        self.db.commit()
        return out

    # ---------------------------------------------------------------- reports

    def export_person(self, email: str) -> dict:
        """Everything held about one address, for an access request (GDPR Art. 15)."""
        key = email.strip().lower()
        self.db.row_factory = sqlite3.Row
        try:
            s = self.db.execute("SELECT * FROM signups WHERE email_key=?", (key,)).fetchone()
            log = self.db.execute("SELECT event,purpose,version,at,ip FROM consent_log "
                                  "WHERE lower(email)=? ORDER BY at", (key,)).fetchall()
        finally:
            self.db.row_factory = None
        signup = dict(s) if s else None
        if signup:
            signup.pop("nonce_hash", None)
        return {"signup": signup, "consent_log": [dict(r) for r in log]}

    def numbers(self) -> dict:
        """Counts for the weekly reading. No personal data."""
        q = lambda sql: self.db.execute(sql).fetchone()[0]
        sources = self.db.execute(
            "SELECT COALESCE(utm_source, referrer_host, 'direct'), COUNT(*) FROM signups "
            "WHERE status='confirmed' GROUP BY 1 ORDER BY 2 DESC").fetchall()
        return {
            "pending": q("SELECT COUNT(*) FROM signups WHERE status='pending'"),
            "confirmed": q("SELECT COUNT(*) FROM signups WHERE status='confirmed'"),
            "with_answer": q("SELECT COUNT(*) FROM signups WHERE status='confirmed' "
                             "AND answer IS NOT NULL"),
            "newsletter": q("SELECT COUNT(*) FROM signups WHERE status='confirmed' "
                            "AND newsletter=1"),
            "sources": dict(sources),
        }
