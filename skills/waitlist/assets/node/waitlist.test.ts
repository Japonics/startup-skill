/**
 * Tests for the reference waitlist handler.
 *
 * Node 23.6 or later runs TypeScript files directly:
 *   node --test waitlist.test.ts
 * Node 22.6 to 23.5:
 *   node --experimental-strip-types --test waitlist.test.ts
 * Older Node, or a project with its own runner: compile with tsc, or move the
 * cases into Vitest or Jest; they use only assert and node:test.
 */
import assert from "node:assert/strict";
import { beforeEach, test } from "node:test";
import {
  CONFIRM_TTL, MemoryStore, PENDING_DELETE_AFTER, PROOF_RETENTION, RATE_MAX_PER_IP,
  RATE_WINDOW, RESEND_AFTER, RETENTION, createWaitlist, referrerHost,
} from "./waitlist.ts";

let t = 0;
let store: MemoryStore;
let wl: ReturnType<typeof createWaitlist>;

const tokenOf = (url?: string) => (url ?? "").split("t=")[1];
const signup = (over: Record<string, unknown> = {}) =>
  wl.subscribe({
    email: "Ada@Example.test", answer: "A paper diary", consentWaitlist: true,
    utmSource: "newsletter-x", ip: "203.0.113.7",
    referrer: "https://forum.example.org/thread/1?x=secret", ownHost: "example.test",
    ...over,
  });
const row = async (key = "ada@example.test") => store.findByEmailKey(key);

beforeEach(() => {
  t = 1_800_000_000;
  store = new MemoryStore();
  wl = createWaitlist({
    store, secret: Buffer.alloc(32, "k"), baseUrl: "https://example.test/",
    consentVersion: "2026-12-24.v1", now: () => t,
  });
});

test("sign-up is pending and sends only a confirmation", async () => {
  const r = await signup();
  assert.equal(r.ok, true);
  assert.equal(r.email?.template, "confirmation");
  assert.equal((await row())?.status, "pending");
  assert.match(r.email?.confirmUrl ?? "", /^https:\/\/example\.test\/waitlist\/confirm\?t=/);
});

test("consent is required and the newsletter is separate", async () => {
  assert.equal((await signup({ consentWaitlist: false })).code, "consent_required");
  assert.equal(await row(), null);
  await signup();
  assert.equal((await row())?.newsletter, false);
});

test("invalid email is rejected", async () => {
  for (const bad of ["", "nope", "a@b", "a b@c.de", "a@b..de"]) {
    assert.equal((await signup({ email: bad })).code, "invalid_email", bad);
  }
});

test("trap field answers like success and stores nothing", async () => {
  const r = await signup({ website: "http://spam.example" });
  assert.equal(r.ok, true);
  assert.equal(r.email, undefined);
  assert.equal(await row(), null);
});

test("source keeps only the referrer host", async () => {
  await signup();
  const r = await row();
  assert.equal(r?.utmSource, "newsletter-x");
  assert.equal(r?.referrerHost, "forum.example.org");
  assert.equal(referrerHost("https://example.test/page", "example.test"), null);
  assert.equal(referrerHost("not a url"), null);
});

test("same answer for a new and a confirmed address, and no second email", async () => {
  const first = await signup();
  await wl.confirm(tokenOf(first.email?.confirmUrl));
  const again = await signup();
  assert.deepEqual([again.ok, again.code], [first.ok, first.code]);
  assert.equal(again.email, undefined);
});

test("a pending address is not mailed again at once", async () => {
  await signup();
  assert.equal((await signup()).email, undefined);
  t += RESEND_AFTER + 1;
  assert.ok((await signup()).email);
});

test("rate limit per IP address", async () => {
  for (let i = 0; i < RATE_MAX_PER_IP; i++) {
    assert.equal((await signup({ email: `p${i}@example.test` })).ok, true);
  }
  assert.equal((await signup({ email: "more@example.test" })).code, "rate_limited");
  t += RATE_WINDOW + 1;
  assert.equal((await signup({ email: "more@example.test" })).ok, true);
});

test("the GET check does not confirm", async () => {
  const token = tokenOf((await signup()).email?.confirmUrl);
  assert.equal(await wl.checkConfirmToken(token), true);
  assert.equal((await row())?.status, "pending");
});

test("confirm once, then harmless", async () => {
  const token = tokenOf((await signup()).email?.confirmUrl);
  const r = await wl.confirm(token, "203.0.113.7");
  assert.equal(r.code, "confirmed");
  assert.equal(r.email?.template, "welcome");
  const second = await wl.confirm(token);
  assert.equal(second.code, "already_confirmed");
  assert.equal(second.email, undefined);
});

test("expired, forged and wrong-purpose tokens fail", async () => {
  const r = await signup();
  const token = tokenOf(r.email?.confirmUrl);
  assert.equal((await wl.confirm(token.slice(0, -2) + "xx")).code, "invalid_or_expired");
  assert.equal((await wl.confirm(tokenOf(r.email?.unsubscribeUrl))).code, "invalid_or_expired");
  assert.equal((await wl.confirm("garbage")).code, "invalid_or_expired");
  t += CONFIRM_TTL + 1;
  assert.equal((await wl.confirm(token)).code, "invalid_or_expired");
  assert.equal((await row())?.status, "pending");
});

test("a newer link replaces the older one", async () => {
  const older = tokenOf((await signup()).email?.confirmUrl);
  t += RESEND_AFTER + 1;
  const newer = tokenOf((await signup()).email?.confirmUrl);
  assert.equal((await wl.confirm(older)).code, "invalid_or_expired");
  assert.equal((await wl.confirm(newer)).code, "confirmed");
});

test("consent log records version, time and IP address", async () => {
  const token = tokenOf((await signup({ consentNewsletter: true })).email?.confirmUrl);
  await wl.confirm(token, "198.51.100.9");
  assert.deepEqual(store.events.map((e) => [e.event, e.purpose]), [
    ["requested", "waitlist"], ["requested", "newsletter"],
    ["confirmed", "waitlist"], ["confirmed", "newsletter"],
  ]);
  assert.ok(store.events.every((e) => e.version === "2026-12-24.v1" && e.at === t));
  assert.equal(store.events[2].ip, "198.51.100.9");
});

test("withdrawing the newsletter keeps the waitlist", async () => {
  const r = await signup({ consentNewsletter: true });
  await wl.confirm(tokenOf(r.email?.confirmUrl));
  assert.equal((await wl.unsubscribe(tokenOf(r.email?.unsubscribeUrl), "newsletter")).ok, true);
  const s = await row();
  assert.deepEqual([s?.waitlist, s?.newsletter], [true, false]);
});

test("withdrawing all deletes the entry, keeps proof, and is idempotent", async () => {
  const r = await signup();
  await wl.confirm(tokenOf(r.email?.confirmUrl));
  const unsub = tokenOf(r.email?.unsubscribeUrl);
  t += 400 * 24 * 3600; // the link in an old email still works
  assert.equal((await wl.unsubscribe(unsub)).ok, true);
  assert.equal(await row(), null);
  assert.deepEqual(store.events.map((e) => e.event), ["requested", "confirmed", "withdrawn"]);
  assert.equal((await wl.unsubscribe(unsub)).ok, true);
  assert.equal((await wl.unsubscribe("forged.1.0..x")).ok, false);
});

test("purge deletes unconfirmed sign-ups after the limit", async () => {
  await signup();
  const c = await signup({ email: "c@example.test" });
  await wl.confirm(tokenOf(c.email?.confirmUrl));
  t += PENDING_DELETE_AFTER + 1;
  assert.equal((await wl.purge()).unconfirmedDeleted, 1);
  assert.equal((await row("c@example.test"))?.status, "confirmed");
});

test("purge ends old entries, then drops old proof", async () => {
  await wl.confirm(tokenOf((await signup()).email?.confirmUrl));
  t += RETENTION + 1;
  assert.equal((await wl.purge()).expiredDeleted, 1);
  assert.equal(await row(), null);
  assert.ok(store.events.length > 0);
  t += PROOF_RETENTION + 1;
  await wl.purge();
  assert.equal(store.events.length, 0);
});

test("a short secret is refused", () => {
  assert.throws(() => createWaitlist({
    store, secret: Buffer.alloc(8), baseUrl: "https://example.test", consentVersion: "v1",
  }));
});
