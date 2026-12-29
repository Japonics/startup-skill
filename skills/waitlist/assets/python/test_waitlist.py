"""Tests for the reference waitlist handler.

Run from this folder:  python3 -m unittest -v
"""
import sqlite3
import unittest

import waitlist as w


class Clock:
    def __init__(self):
        self.t = 1_800_000_000

    def __call__(self):
        return self.t


def token_of(url):
    return url.split("t=", 1)[1]


class WaitlistTest(unittest.TestCase):
    def setUp(self):
        self.clock = Clock()
        self.db = sqlite3.connect(":memory:")
        self.wl = w.Waitlist(self.db, b"k" * 32, "https://example.test", "2026-12-24.v1",
                             clock=self.clock)
        self.form = {"email": "Ada@Example.test", "answer": "A paper diary",
                     "consent_waitlist": "on", "utm_source": "newsletter-x"}

    def signup(self, **over):
        form = dict(self.form, **over)
        return self.wl.subscribe(form, ip="203.0.113.7",
                                 referrer="https://forum.example.org/thread/1?x=secret",
                                 own_host="example.test")

    def status(self, email="ada@example.test"):
        row = self.db.execute("SELECT status FROM signups WHERE email_key=?",
                              (email,)).fetchone()
        return row[0] if row else None

    # ---- sign-up

    def test_signup_is_pending_and_sends_only_a_confirmation(self):
        r = self.signup()
        self.assertTrue(r.ok)
        self.assertEqual(r.email_to_send["template"], "confirmation")
        self.assertEqual(self.status(), "pending")

    def test_consent_is_required_and_newsletter_is_separate(self):
        self.assertEqual(self.signup(consent_waitlist="").code, "consent_required")
        self.assertIsNone(self.status())
        self.signup()
        self.assertEqual(self.db.execute("SELECT newsletter FROM signups").fetchone()[0], 0)

    def test_invalid_email_is_rejected(self):
        for bad in ("", "nope", "a@b", "a b@c.de", "a@b..de"):
            self.assertEqual(self.signup(email=bad).code, "invalid_email", bad)

    def test_trap_field_is_answered_like_success_but_stores_nothing(self):
        r = self.signup(website="http://spam.example")
        self.assertTrue(r.ok)
        self.assertIsNone(r.email_to_send)
        self.assertIsNone(self.status())

    def test_source_keeps_only_the_referrer_host(self):
        self.signup()
        row = self.db.execute("SELECT utm_source, referrer_host FROM signups").fetchone()
        self.assertEqual(row, ("newsletter-x", "forum.example.org"))
        self.assertIsNone(w.referrer_host("https://example.test/page", "example.test"))

    def test_same_answer_for_new_and_confirmed_address(self):
        first = self.signup()
        self.wl.confirm(token_of(first.email_to_send["confirm_url"]))
        again = self.signup()
        self.assertEqual((again.ok, again.code), (first.ok, first.code))
        self.assertIsNone(again.email_to_send)       # and no second email

    def test_pending_address_is_not_mailed_again_at_once(self):
        self.signup()
        self.assertIsNone(self.signup().email_to_send)
        self.clock.t += w.RESEND_AFTER + 1
        self.assertIsNotNone(self.signup().email_to_send)

    def test_rate_limit_per_ip(self):
        for i in range(w.RATE_MAX_PER_IP):
            self.assertTrue(self.signup(email="p%d@example.test" % i).ok)
        self.assertEqual(self.signup(email="one-more@example.test").code, "rate_limited")
        self.clock.t += w.RATE_WINDOW + 1
        self.assertTrue(self.signup(email="one-more@example.test").ok)

    # ---- confirmation

    def test_get_check_does_not_confirm(self):
        t = token_of(self.signup().email_to_send["confirm_url"])
        self.assertTrue(self.wl.check_confirm_token(t))
        self.assertEqual(self.status(), "pending")

    def test_confirm_once_then_harmless(self):
        t = token_of(self.signup().email_to_send["confirm_url"])
        r = self.wl.confirm(t, ip="203.0.113.7")
        self.assertEqual(r.code, "confirmed")
        self.assertEqual(r.email_to_send["template"], "welcome")
        self.assertEqual(self.wl.confirm(t).code, "already_confirmed")
        self.assertIsNone(self.wl.confirm(t).email_to_send)

    def test_expired_forged_and_wrong_purpose_tokens_fail(self):
        r = self.signup()
        t = token_of(r.email_to_send["confirm_url"])
        unsub = token_of(r.email_to_send["unsubscribe_url"])
        self.assertEqual(self.wl.confirm(t[:-2] + "xx").code, "invalid_or_expired")
        self.assertEqual(self.wl.confirm(unsub).code, "invalid_or_expired")
        self.assertEqual(self.wl.confirm("garbage").code, "invalid_or_expired")
        self.clock.t += w.CONFIRM_TTL + 1
        self.assertEqual(self.wl.confirm(t).code, "invalid_or_expired")
        self.assertEqual(self.status(), "pending")

    def test_a_newer_link_replaces_the_older_one(self):
        old = token_of(self.signup().email_to_send["confirm_url"])
        self.clock.t += w.RESEND_AFTER + 1
        new = token_of(self.signup().email_to_send["confirm_url"])
        self.assertEqual(self.wl.confirm(old).code, "invalid_or_expired")
        self.assertEqual(self.wl.confirm(new).code, "confirmed")

    def test_token_for_another_secret_fails(self):
        t = token_of(self.signup().email_to_send["confirm_url"])
        other = w.Waitlist(self.db, b"z" * 32, "https://example.test", "v1", clock=self.clock)
        self.assertEqual(other.confirm(t).code, "invalid_or_expired")

    # ---- proof of consent

    def test_consent_log_records_version_time_and_ip(self):
        t = token_of(self.signup(consent_newsletter="on").email_to_send["confirm_url"])
        self.wl.confirm(t, ip="198.51.100.9")
        rows = self.db.execute("SELECT event, purpose, version, at, ip FROM consent_log "
                               "ORDER BY id").fetchall()
        self.assertEqual([(r[0], r[1]) for r in rows],
                         [("requested", "waitlist"), ("requested", "newsletter"),
                          ("confirmed", "waitlist"), ("confirmed", "newsletter")])
        self.assertTrue(all(r[2] == "2026-12-24.v1" and r[3] == self.clock.t for r in rows))
        self.assertEqual(rows[2][4], "198.51.100.9")

    # ---- unsubscribe

    def test_withdraw_newsletter_only_keeps_the_waitlist(self):
        r = self.signup(consent_newsletter="on")
        self.wl.confirm(token_of(r.email_to_send["confirm_url"]))
        unsub = token_of(r.email_to_send["unsubscribe_url"])
        self.assertTrue(self.wl.unsubscribe(unsub, "newsletter").ok)
        self.assertEqual(self.db.execute("SELECT waitlist, newsletter FROM signups")
                         .fetchone(), (1, 0))

    def test_withdraw_all_deletes_entry_keeps_proof_and_is_idempotent(self):
        r = self.signup()
        self.wl.confirm(token_of(r.email_to_send["confirm_url"]))
        unsub = token_of(r.email_to_send["unsubscribe_url"])
        self.clock.t += 400 * 24 * 3600      # the link in an old email still works
        self.assertTrue(self.wl.unsubscribe(unsub).ok)
        self.assertIsNone(self.status())
        events = [e for (e,) in self.db.execute("SELECT event FROM consent_log")]
        self.assertEqual(events, ["requested", "confirmed", "withdrawn"])
        self.assertTrue(self.wl.unsubscribe(unsub).ok)
        self.assertFalse(self.wl.unsubscribe("forged.1.0..x").ok)

    def test_unsubscribe_works_before_confirmation(self):
        r = self.signup()
        self.assertTrue(self.wl.unsubscribe(token_of(r.email_to_send["unsubscribe_url"])).ok)
        self.assertIsNone(self.status())

    # ---- retention

    def test_purge_deletes_unconfirmed_after_the_limit(self):
        self.signup()
        self.signup(email="kept@example.test")
        self.wl.confirm(token_of(
            self.wl.subscribe(dict(self.form, email="c@example.test"))
            .email_to_send["confirm_url"]))
        self.clock.t += w.PENDING_DELETE_AFTER + 1
        self.assertEqual(self.wl.purge()["unconfirmed_deleted"], 2)
        self.assertEqual(self.status("c@example.test"), "confirmed")

    def test_purge_ends_old_entries_then_drops_old_proof(self):
        t = token_of(self.signup().email_to_send["confirm_url"])
        self.wl.confirm(t)
        self.clock.t += w.RETENTION + 1
        self.assertEqual(self.wl.purge()["expired_deleted"], 1)
        self.assertIsNone(self.status())
        self.assertGreater(self.db.execute("SELECT COUNT(*) FROM consent_log").fetchone()[0], 0)
        self.clock.t += w.PROOF_RETENTION + 1
        self.wl.purge()
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM consent_log").fetchone()[0], 0)

    def test_purge_treats_the_two_spellings_of_an_address_as_one_person(self):
        old, recent = self.clock.t - w.PROOF_RETENTION - 10, self.clock.t - 5
        w._log(self.db, "Ada@Example.test", "confirmed", "waitlist", "v1", old, None)
        w._log(self.db, "ada@example.test", "withdrawn", "waitlist", "v1", recent, None)
        self.assertEqual(self.wl.purge()["proof_deleted"], 0)
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM consent_log").fetchone()[0], 2)

    # ---- reports

    def test_export_and_numbers(self):
        t = token_of(self.signup().email_to_send["confirm_url"])
        self.wl.confirm(t)
        data = self.wl.export_person("ADA@example.test")
        self.assertEqual(data["signup"]["email"], "Ada@Example.test")
        self.assertNotIn("nonce_hash", data["signup"])
        self.assertEqual(len(data["consent_log"]), 2)
        n = self.wl.numbers()
        self.assertEqual((n["confirmed"], n["with_answer"]), (1, 1))
        self.assertEqual(n["sources"], {"newsletter-x": 1})

    def test_short_secret_is_refused(self):
        with self.assertRaises(ValueError):
            w.Waitlist(self.db, b"short", "https://example.test", "v1")


if __name__ == "__main__":
    unittest.main()
