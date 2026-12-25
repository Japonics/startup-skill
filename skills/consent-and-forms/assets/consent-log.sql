-- Status: draft. Not reviewed by a lawyer. Do not use in production before review by a developer and a lawyer.
--
-- Consent log. Runs on PostgreSQL and SQLite.
-- Idea: texts are versioned, events are only ever added, the current state is a view.
-- Keep the terms of service and the consumer's withdrawal requests in the ORDER record, not here.

-- 1. What people were shown. Never edit a row that was used: add a new version.
CREATE TABLE consent_text (
  text_id        TEXT PRIMARY KEY,              -- 'C1-en-v1'
  purpose        TEXT NOT NULL,                 -- 'newsletter', 'calls', 'partner:acme', 'ai_training'
  channel        TEXT NOT NULL CHECK (channel IN ('email', 'sms', 'phone', 'push', 'none')),
  language       TEXT NOT NULL,                 -- 'en', 'pl'
  wording        TEXT NOT NULL,                 -- the full sentence, as displayed
  notice_version TEXT NOT NULL,                 -- version of the privacy policy linked next to it
  form_picture   TEXT,                          -- where the picture of the form is kept
  valid_from     TEXT NOT NULL,                 -- ISO 8601, UTC
  max_days       INTEGER                        -- set where a rule limits it, e.g. calls in France
);

-- 2. What happened. Append only: no UPDATE, no DELETE except by the retention job.
CREATE TABLE consent_event (
  event_id     TEXT PRIMARY KEY,                -- random id
  subject_id   TEXT NOT NULL,                   -- your internal id. Not the address in clear
  text_id      TEXT NOT NULL REFERENCES consent_text (text_id),
  action       TEXT NOT NULL CHECK (action IN
                 ('requested', 'given', 'refused', 'withdrawn', 'objected', 'expired')),
  method       TEXT NOT NULL CHECK (method IN
                 ('checkbox', 'single_purpose_form', 'double_opt_in', 'setting', 'spoken',
                  'written', 'unsubscribe_link', 'support', 'import', 'job')),
  happened_at  TEXT NOT NULL,                   -- ISO 8601, UTC
  source       TEXT NOT NULL,                   -- form id and page without parameters, or app version
  evidence_ref TEXT                             -- id of the confirmation email, recording or file
);
CREATE INDEX consent_event_subject ON consent_event (subject_id, happened_at);

-- 'requested' = the form was sent, the double opt-in link not yet confirmed. It is NOT consent.
-- 'refused'   = an explicit no to a question. An empty optional box is not an event.
-- 'given'     = the person confirmed (or ticked, where double opt-in is not used).

-- 3. The state now, per person, purpose and channel: the latest event decides.
CREATE VIEW consent_current AS
SELECT subject_id, purpose, channel, action, text_id, happened_at, max_days
FROM (
  SELECT e.subject_id, t.purpose, t.channel, e.action, e.text_id, e.happened_at, t.max_days,
         ROW_NUMBER() OVER (
           PARTITION BY e.subject_id, t.purpose, t.channel
           ORDER BY e.happened_at DESC,
                    -- same second: the "no" wins
                    CASE WHEN e.action IN ('withdrawn', 'objected', 'expired', 'refused') THEN 0 ELSE 1 END,
                    e.event_id DESC
         ) AS position
  FROM consent_event e
  JOIN consent_text t ON t.text_id = e.text_id
  WHERE e.action <> 'requested'                 -- a second sign-up attempt does not undo a consent
) latest
WHERE position = 1;

-- 4. People who said no. Survives deletion of everything else. Check before every import and every send.
CREATE TABLE suppression (
  address_hmac TEXT NOT NULL,                   -- HMAC-SHA-256 of the trimmed, lower-case address or number
  channel      TEXT NOT NULL CHECK (channel IN ('email', 'sms', 'phone', 'push')),
  added_at     TEXT NOT NULL,
  reason       TEXT NOT NULL CHECK (reason IN ('unsubscribed', 'objected', 'bounced', 'complaint')),
  PRIMARY KEY (address_hmac, channel)
);
-- The key of the HMAC lives outside the database. Without it the hashes cannot be guessed back.

-- Who may get the newsletter today:
--   SELECT subject_id FROM consent_current
--   WHERE purpose = 'newsletter' AND channel = 'email' AND action = 'given';
--   then drop every address found in suppression, and every row older than max_days where max_days is set.
-- A new, freely given consent after an objection removes the suppression row in the same transaction.

-- Proof for one person, newest first:
--   SELECT e.happened_at, e.action, e.method, e.source, t.wording, t.notice_version, e.evidence_ref
--   FROM consent_event e JOIN consent_text t ON t.text_id = e.text_id
--   WHERE e.subject_id = :id ORDER BY e.happened_at DESC;

-- Retention job, daily (periods are yours to set with a lawyer):
--   1. 'requested' without a later 'given' for [7] days: delete the event and the address.
--   2. 'given' past max_days: add an 'expired' event.
--   3. Proof older than [period after the end of the processing]: delete the events.
