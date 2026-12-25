/**
 * Waitlist with double opt-in: a framework-neutral reference handler.
 *
 * Node 20+ (uses node:crypto only). No dependencies. Works in a serverless
 * function, an Express or Hono route, or a Next.js route handler: you pass
 * plain values in and get a plain result out. Storage is behind the Store
 * interface; MemoryStore below is for tests. See references/build.md for the
 * SQL schema and for wiring routes and the mail provider.
 *
 * The same rules as the Python flavour next to it:
 *  - one confirmation email, nothing else until the address is confirmed;
 *  - the answer never reveals whether an address is already on the list;
 *  - the GET of the confirmation link changes nothing, the POST confirms;
 *  - confirmation tokens are signed, expire and are single use;
 *    unsubscribe tokens are signed and do not expire;
 *  - consent is logged with text version, time and IP address, and the log
 *    outlives the sign-up for a limited time as proof;
 *  - the source is read from the request (UTM, referrer host), no cookie.
 *
 * A reference to adapt and review, not a package to install unread.
 */
import { createHash, createHmac, randomBytes, timingSafeEqual } from "node:crypto";

export const CONFIRM_TTL = 7 * 24 * 3600;
export const PENDING_DELETE_AFTER = 7 * 24 * 3600;
export const RETENTION = 365 * 24 * 3600;
/** How long proof of consent is kept after the end. Choose with a lawyer. */
export const PROOF_RETENTION = 3 * 365 * 24 * 3600;
export const RESEND_AFTER = 10 * 60;
export const RATE_WINDOW = 3600;
export const RATE_MAX_PER_IP = 5;
const MAX_ANSWER = 1000;
const MAX_FIELD = 200;

export type Purpose = "waitlist" | "newsletter";

export interface Signup {
  id: number;
  email: string;
  emailKey: string;
  answer: string | null;
  status: "pending" | "confirmed";
  waitlist: boolean;
  newsletter: boolean;
  locale: string | null;
  utmSource: string | null;
  utmMedium: string | null;
  utmCampaign: string | null;
  referrerHost: string | null;
  landingPath: string | null;
  nonceHash: string | null;
  createdAt: number;
  confirmSentAt: number | null;
  confirmedAt: number | null;
}

export interface ConsentEvent {
  email: string;
  event: "requested" | "confirmed" | "withdrawn";
  purpose: Purpose;
  version: string;
  at: number;
  ip: string | null;
}

/** Implement this for your database. Every method may be async. */
export interface Store {
  findByEmailKey(key: string): Promise<Signup | null>;
  findById(id: number): Promise<Signup | null>;
  insert(row: Omit<Signup, "id">): Promise<Signup>;
  update(id: number, patch: Partial<Signup>): Promise<void>;
  remove(id: number): Promise<void>;
  log(event: ConsentEvent): Promise<void>;
  /** Count attempts for `key` since `since`, then record one at `now`. */
  hit(key: string, since: number, now: number): Promise<number>;
  pendingOlderThan(t: number): Promise<Signup[]>;
  confirmedOlderThan(t: number): Promise<Signup[]>;
  /** Delete log rows of addresses with no sign-up whose latest event is older than t. */
  dropProofOlderThan(t: number): Promise<number>;
}

export interface OutgoingEmail {
  to: string;
  template: "confirmation" | "welcome";
  confirmUrl?: string;
  unsubscribeUrl: string;
}

export interface Result {
  ok: boolean;
  code:
    | "accepted" | "invalid_email" | "consent_required" | "rate_limited"
    | "confirmed" | "already_confirmed" | "invalid_or_expired"
    | "unsubscribed" | "invalid";
  email?: OutgoingEmail;
}

export interface SubscribeInput {
  email?: string;
  answer?: string;
  consentWaitlist?: boolean;
  consentNewsletter?: boolean;
  /** The trap field. People never see it; anything in it means a bot. */
  website?: string;
  locale?: string;
  utmSource?: string;
  utmMedium?: string;
  utmCampaign?: string;
  landingPath?: string;
  ip?: string;
  referrer?: string;
  ownHost?: string;
}

// ------------------------------------------------------------------ tokens

const b64 = (buf: Buffer) => buf.toString("base64url");
const sha = (value: string) => createHash("sha256").update(value).digest("hex");
const sign = (secret: Buffer, payload: string) =>
  b64(createHmac("sha256", secret).update(payload).digest());

function same(a: string, b: string): boolean {
  const x = Buffer.from(a);
  const y = Buffer.from(b);
  return x.length === y.length && timingSafeEqual(x, y);
}

/** purpose.id.expiry.nonce.signature; expiry 0 means it does not expire. */
export function makeToken(secret: Buffer, purpose: string, id: number, expiresAt = 0, nonce = ""): string {
  const payload = `${purpose}.${id}.${expiresAt}.${nonce}`;
  return `${payload}.${sign(secret, payload)}`;
}

export function readToken(secret: Buffer, token: string, purpose: string, now: number):
  { id: number; nonce: string } | null {
  const parts = (token ?? "").split(".");
  if (parts.length !== 5) return null;
  const payload = parts.slice(0, 4).join(".");
  if (!same(sign(secret, payload), parts[4])) return null;
  if (parts[0] !== purpose || !/^\d+$/.test(parts[1]) || !/^\d+$/.test(parts[2])) return null;
  const exp = Number(parts[2]);
  if (exp !== 0 && exp < now) return null;
  return { id: Number(parts[1]), nonce: parts[3] };
}

// ----------------------------------------------------------------- helpers

const EMAIL_RE = /^[^@\s]{1,64}@[^@\s.]+(\.[^@\s.]+)+$/;

function clean(value: unknown, limit = MAX_FIELD): string | null {
  if (value === undefined || value === null) return null;
  const s = String(value).replace(/[\x00-\x08\x0b\x0c\x0e-\x1f]/g, "").trim().slice(0, limit);
  return s || null;
}

/** Keep only the host of the referring page, and drop our own. */
export function referrerHost(referrer?: string, ownHost?: string): string | null {
  if (!referrer) return null;
  try {
    const host = new URL(referrer).hostname.toLowerCase();
    if (!host || (ownHost && host === ownHost.toLowerCase())) return null;
    return host.slice(0, MAX_FIELD);
  } catch {
    return null;
  }
}

export interface Options {
  store: Store;
  secret: Buffer;
  baseUrl: string;
  consentVersion: string;
  now?: () => number;
}

export function createWaitlist(opts: Options) {
  if (opts.secret.length < 32) throw new Error("secret must be at least 32 random bytes");
  const { store, secret, consentVersion } = opts;
  const baseUrl = opts.baseUrl.replace(/\/+$/, "");
  const now = () => Math.floor((opts.now ?? (() => Date.now() / 1000))());
  const unsubUrl = (id: number) => `${baseUrl}/waitlist/unsubscribe?t=${makeToken(secret, "unsub", id)}`;
  const log = (email: string, event: ConsentEvent["event"], purpose: Purpose, at: number,
               ip: string | null, version = consentVersion) =>
    store.log({ email, event, purpose, version, at, ip });

  async function subscribe(input: SubscribeInput): Promise<Result> {
    const t = now();
    if (clean(input.website)) return { ok: true, code: "accepted" };
    const email = clean(input.email, 254);
    if (!email || !EMAIL_RE.test(email)) return { ok: false, code: "invalid_email" };
    if (input.consentWaitlist !== true) return { ok: false, code: "consent_required" };
    if (input.ip && (await store.hit(`ip:${input.ip}`, t - RATE_WINDOW, t)) >= RATE_MAX_PER_IP) {
      return { ok: false, code: "rate_limited" };
    }
    const newsletter = input.consentNewsletter === true;
    const key = email.toLowerCase();
    const existing = await store.findByEmailKey(key);
    // Already on the list: same answer as for a new address, and no email.
    if (existing?.status === "confirmed") return { ok: true, code: "accepted" };

    const nonce = b64(randomBytes(18));
    let id: number;
    if (existing) {
      if (existing.confirmSentAt && t - existing.confirmSentAt < RESEND_AFTER) {
        return { ok: true, code: "accepted" };
      }
      id = existing.id;
      await store.update(id, {
        nonceHash: sha(nonce), confirmSentAt: t, newsletter,
        answer: clean(input.answer, MAX_ANSWER) ?? existing.answer,
      });
    } else {
      const row = await store.insert({
        email, emailKey: key, answer: clean(input.answer, MAX_ANSWER), status: "pending",
        waitlist: true, newsletter, locale: clean(input.locale, 10),
        utmSource: clean(input.utmSource), utmMedium: clean(input.utmMedium),
        utmCampaign: clean(input.utmCampaign),
        referrerHost: referrerHost(input.referrer, input.ownHost),
        landingPath: clean(input.landingPath), nonceHash: sha(nonce),
        createdAt: t, confirmSentAt: t, confirmedAt: null,
      });
      id = row.id;
    }
    await log(email, "requested", "waitlist", t, input.ip ?? null);
    if (newsletter) await log(email, "requested", "newsletter", t, input.ip ?? null);
    const confirm = makeToken(secret, "confirm", id, t + CONFIRM_TTL, nonce);
    return {
      ok: true, code: "accepted",
      email: {
        to: email, template: "confirmation",
        confirmUrl: `${baseUrl}/waitlist/confirm?t=${confirm}`, unsubscribeUrl: unsubUrl(id),
      },
    };
  }

  /** For the GET request. Changes nothing, so link scanners cannot confirm. */
  async function checkConfirmToken(token: string): Promise<boolean> {
    const got = readToken(secret, token, "confirm", now());
    if (!got) return false;
    const row = await store.findById(got.id);
    return !!row && (row.status === "confirmed" || row.nonceHash === sha(got.nonce));
  }

  /** Call only from the POST sent by the button on the confirmation page. */
  async function confirm(token: string, ip?: string): Promise<Result> {
    const t = now();
    const got = readToken(secret, token, "confirm", t);
    if (!got) return { ok: false, code: "invalid_or_expired" };
    const row = await store.findById(got.id);
    if (!row) return { ok: false, code: "invalid_or_expired" };
    if (row.status === "confirmed") return { ok: true, code: "already_confirmed" };
    if (!row.nonceHash || !same(row.nonceHash, sha(got.nonce))) {
      return { ok: false, code: "invalid_or_expired" };
    }
    await store.update(row.id, { status: "confirmed", confirmedAt: t, nonceHash: null });
    await log(row.email, "confirmed", "waitlist", t, ip ?? null);
    if (row.newsletter) await log(row.email, "confirmed", "newsletter", t, ip ?? null);
    return {
      ok: true, code: "confirmed",
      email: { to: row.email, template: "welcome", unsubscribeUrl: unsubUrl(row.id) },
    };
  }

  /**
   * Withdraw one consent or all. Safe to call twice. Serves the link in the
   * email body (after a button press) and the one-click POST of the
   * List-Unsubscribe header (RFC 8058).
   */
  async function unsubscribe(token: string, purpose: Purpose | "all" = "all", ip?: string): Promise<Result> {
    const t = now();
    const got = readToken(secret, token, "unsub", t);
    if (!got || !["waitlist", "newsletter", "all"].includes(purpose)) return { ok: false, code: "invalid" };
    const row = await store.findById(got.id);
    if (!row) return { ok: true, code: "unsubscribed" };
    let { waitlist, newsletter } = row;
    if ((purpose === "waitlist" || purpose === "all") && waitlist) {
      waitlist = false;
      await log(row.email, "withdrawn", "waitlist", t, ip ?? null);
    }
    if ((purpose === "newsletter" || purpose === "all") && newsletter) {
      newsletter = false;
      await log(row.email, "withdrawn", "newsletter", t, ip ?? null);
    }
    // No consent left: delete the entry. Only the consent log remains, as proof.
    if (!waitlist && !newsletter) await store.remove(row.id);
    else await store.update(row.id, { waitlist, newsletter });
    return { ok: true, code: "unsubscribed" };
  }

  /** Run once a day. */
  async function purge() {
    const t = now();
    const pending = await store.pendingOlderThan(t - PENDING_DELETE_AFTER);
    for (const row of pending) await store.remove(row.id);
    const old = await store.confirmedOlderThan(t - RETENTION);
    for (const row of old) {
      if (row.waitlist) await log(row.email, "withdrawn", "waitlist", t, null, "retention-limit");
      if (row.newsletter) await log(row.email, "withdrawn", "newsletter", t, null, "retention-limit");
      await store.remove(row.id);
    }
    const proof = await store.dropProofOlderThan(t - PROOF_RETENTION);
    return { unconfirmedDeleted: pending.length, expiredDeleted: old.length, proofDeleted: proof };
  }

  return { subscribe, checkConfirmToken, confirm, unsubscribe, purge };
}

// ------------------------------------------------------- store for tests

/** In-memory Store for tests and local trials. Not for production. */
export class MemoryStore implements Store {
  rows = new Map<number, Signup>();
  events: ConsentEvent[] = [];
  hits: { key: string; at: number }[] = [];
  private next = 1;

  async findByEmailKey(key: string) {
    for (const r of this.rows.values()) if (r.emailKey === key) return { ...r };
    return null;
  }
  async findById(id: number) {
    const r = this.rows.get(id);
    return r ? { ...r } : null;
  }
  async insert(row: Omit<Signup, "id">) {
    const full = { ...row, id: this.next++ };
    this.rows.set(full.id, full);
    return { ...full };
  }
  async update(id: number, patch: Partial<Signup>) {
    const r = this.rows.get(id);
    if (r) this.rows.set(id, { ...r, ...patch });
  }
  async remove(id: number) {
    this.rows.delete(id);
  }
  async log(event: ConsentEvent) {
    this.events.push(event);
  }
  async hit(key: string, since: number, now: number) {
    this.hits = this.hits.filter((h) => h.at >= since);
    const n = this.hits.filter((h) => h.key === key).length;
    this.hits.push({ key, at: now });
    return n;
  }
  async pendingOlderThan(t: number) {
    return [...this.rows.values()].filter((r) => r.status === "pending" && r.createdAt < t);
  }
  async confirmedOlderThan(t: number) {
    return [...this.rows.values()].filter(
      (r) => r.status === "confirmed" && r.confirmedAt !== null && r.confirmedAt < t);
  }
  async dropProofOlderThan(t: number) {
    const live = new Set([...this.rows.values()].map((r) => r.emailKey));
    const latest = new Map<string, number>();
    for (const e of this.events) {
      const k = e.email.toLowerCase();
      latest.set(k, Math.max(latest.get(k) ?? 0, e.at));
    }
    const before = this.events.length;
    this.events = this.events.filter((e) => {
      const k = e.email.toLowerCase();
      return live.has(k) || (latest.get(k) ?? 0) >= t;
    });
    return before - this.events.length;
  }
}
