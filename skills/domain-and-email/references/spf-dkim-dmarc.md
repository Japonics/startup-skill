# SPF, DKIM and DMARC: from nothing to enforcement

Based on [RFC 7208](https://www.rfc-editor.org/rfc/rfc7208.html) (SPF), [RFC 9989](https://www.rfc-editor.org/rfc/rfc9989.html) (DMARC) and Google's Workspace setup pages. The top of each RFC page says whether a newer one replaces it.

## Contents

1. What each record does
2. List the senders first
3. SPF, step by step
4. DKIM, step by step
5. DMARC, step by step
6. Alignment: the part most guides skip
7. From watching to enforcement
8. Reading the reports
9. Subdomains and domains that send nothing
10. What changed in the DMARC specification
11. After enforcement: MTA-STS, TLS reports, BIMI
12. Failures and their usual cause

## 1. What each record does

| Record | In plain words | Where it lives |
|---|---|---|
| SPF | A list of servers allowed to send for the domain | One TXT record at the domain itself |
| DKIM | A signature on each message, checked against a public key in DNS, showing who signed and that nothing changed on the way | A TXT (or CNAME) record at `<selector>._domainkey.<domain>`, one per sending service |
| DMARC | An instruction to receivers: what to do when neither SPF nor DKIM vouches for the address in "From", and where to send reports | One TXT record at `_dmarc.<domain>` |

SPF and DKIM each prove something about a domain. DMARC ties that proof to the address the reader sees. Without DMARC, a message can pass SPF for one domain and show another in "From".

None of the three decides the inbox. They decide whether the receiver believes who sent the message. Content, complaints and sending history decide the rest.

## 2. List the senders first

Every service that sends with the company's domain in "From" must be covered. Ask and write the list into the plan:

| Kind | Examples | What it needs |
|---|---|---|
| Mailboxes | Google Workspace, Microsoft 365, Zoho | An SPF entry and a DKIM key from the admin panel |
| Website form | The site builder, a form service, the site's own server | Either sends through the mail service, or needs its own entries |
| Newsletter and waitlist | A mailing tool | Domain verification in the tool: its DKIM records, often its own return-path subdomain |
| Transactional email | The product, a service such as a mail API | The same: verified domain, DKIM, usually a subdomain |
| Invoicing, CRM, help desk, calendar booking | Each tool that "sends as you" | Its help page names the SPF entry and DKIM records |

Each tool's help pages give its own `include` entry and DKIM records. Do not copy entries from a blog post: providers change them. For Google Workspace the SPF entry is `include:_spf.google.com` (cookbook, Google's setup page).

A tool that is not on the list is the usual cause of the failure six months later.

## 3. SPF, step by step

1. **Look for an existing record.** `dns_check.py` shows it. If one exists, edit it. Two SPF records on one domain are an error and SPF then fails for every message (RFC 7208, 3.2 and 4.5).
2. **Write one record**: `v=spf1`, then one entry per sender, then the ending.

   ```text
   Type:  TXT
   Name:  @            (the domain itself; some panels want the field empty)
   Value: v=spf1 include:_spf.google.com include:<newsletter tool's entry> ~all
   ```

3. **Choose the ending.**
   - `~all` (soft fail): servers not on the list are suspect. Start here.
   - `-all` (fail): servers not on the list are refused. Correct in principle, but a receiver may reject on SPF alone, before DMARC is evaluated, and such messages never appear in DMARC reports (RFC 9989, 7.1). While tools are still being added, that hides mistakes.
   - `?all` (neutral) is treated like having no SPF. `+all` allows the whole world. Never use either.
4. **Count the lookups.** A check may cause at most 10 DNS lookups. `include`, `a`, `mx`, `ptr`, `exists` and `redirect` count, including those nested inside other companies' includes; `ip4`, `ip6` and `all` do not. Over the limit, the result is a permanent error and the record stops working (RFC 7208, 4.6.4). More than two lookups that return nothing can have the same effect. The checker counts them.
5. **Leave out `ptr`.** The standard says not to publish it.
6. **Mind the length.** One string in a TXT record holds at most 255 characters; longer values are split into several quoted strings that are joined without spaces. Most DNS panels do this themselves. If a long record fails, a missing space at the join is the usual cause.

When the limit is reached: remove tools that are no longer used; move a noisy sender to a subdomain with its own SPF record; replace an `a` or `mx` entry with the explicit `ip4`. Avoid "SPF flattening" services at this stage: they add a dependency to fix a problem that removing one unused tool solves.

## 4. DKIM, step by step

1. **Generate the key in the mail service's panel.** In Google Workspace: Admin console, Apps, Google Workspace, Gmail, Authenticate email. Choose 2048 bits if the DNS host accepts it, 1024 otherwise. The default selector is `google`. The key may only become available 24 to 72 hours after Gmail was switched on.
2. **Add the record** exactly as shown:

   ```text
   Type:  TXT
   Name:  google._domainkey
   Value: v=DKIM1; k=rsa; p=<the long key>
   ```

   Some services give CNAME records that point to keys they host. Add them as CNAME, not TXT.
3. **Wait** until the record is visible. DNS changes can take up to 48 hours.
4. **Switch signing on.** In Google this is "Start authentication". Many people add the record and stop here; nothing is signed until the switch is on.
5. **Repeat for every sender on the list.** Each service has its own selector and its own key. They do not conflict.
6. **Verify with a real message** to another mailbox (not to yourself): in "Show original", Authentication-Results should say `dkim=pass` with `header.d=` your domain.

Gmail accepts keys of 1024 bits or more and recommends 2048 (Google sender guidelines). A key pasted with a line break or cut off at 255 characters is the most common DKIM fault; the checker reports a key it cannot read.

A selector is only a name for a key. It lets a domain hold several keys at once, one per service, and replace one without touching the others. Selectors cannot be listed from outside, so a checker can only try names it is given or guesses.

## 5. DMARC, step by step

1. **Wait 48 hours** after SPF and DKIM work (Google's own advice).
2. **Create the report mailbox**: `dmarc@<domain>`, a group or a mailbox of its own, not a person's inbox. Reports come daily from every large receiver.
3. **Add the record in watching mode:**

   ```text
   Type:  TXT
   Name:  _dmarc
   Value: v=DMARC1; p=none; rua=mailto:dmarc@yourcompany.eu
   ```

   `v` comes first and `p` second.
4. **If reports go to an address at another domain** (a report-reading service), that domain must publish a record saying it accepts them: `<your domain>._report._dmarc.<their domain>` with the value `v=DMARC1`. Services do this for their customers; the checker verifies it.
5. **Check** with the script, then send test messages and read "Show original": SPF, DKIM and DMARC should each say PASS.

Tags worth knowing:

| Tag | Meaning | Advice |
|---|---|---|
| `p` | Policy for the domain: `none`, `quarantine`, `reject` | Start at `none`, end at `reject` |
| `sp` | Policy for existing subdomains | Leave out, so subdomains inherit `p`. `sp=none` next to an enforced `p` leaves a door open |
| `np` | Policy for subdomains that do not exist (new in RFC 9989) | `np=reject` is safe once `p` is enforced: nobody legitimate sends from a name that does not exist |
| `rua` | Where aggregate reports go | Always set it |
| `ruf` | Where failure reports with message details go | Leave out: few receivers send them and they can contain personal data |
| `adkim`, `aspf` | Alignment: `r` relaxed (default) or `s` strict | Leave relaxed unless subdomains are run by someone you do not control |
| `pct` | Share of mail the policy applies to | Removed in RFC 9989. Do not add it |
| `t` | Test mode (`t=y`), new in RFC 9989 | Optional signal that the policy is being tried; not needed for the plan below |

## 6. Alignment: the part most guides skip

DMARC passes when at least one of these holds:

- SPF passes **and** the domain it passed for (the envelope sender, also called return-path or MAIL FROM) matches the domain in "From"; or
- DKIM passes **and** the signing domain (`d=` in the signature) matches the domain in "From".

"Matches" with relaxed alignment means the same organisational domain, so `mail.yourcompany.eu` aligns with `yourcompany.eu`. With strict alignment it must be identical.

Why this matters in practice: a newsletter or invoicing tool, out of the box, sends with its own return-path and signs with its own domain. SPF passes for the tool, DKIM passes for the tool, and DMARC still fails for you, because neither matches your "From". This is why every such tool asks you to "verify your domain": the records it gives you make its signature carry your domain.

So for each sender on the list, the question is not "is it in SPF" but "does it sign with our domain". DKIM alignment is the one to rely on: it survives forwarding, and RFC 9989 says a domain at `p=reject` must not rely on SPF alone.

## 7. From watching to enforcement

| Step | Record | Move on when |
|---|---|---|
| 1. Watch | `p=none; rua=...` | A month of reports shows that every source sending real mail passes with alignment, and you recognise every source. Send rarely? Wait until the reports cover at least a few hundred messages from each tool |
| 2. Quarantine | `p=quarantine; rua=...` | A further month with no legitimate mail in the failures. Tell the team to report anything a customer says landed in spam |
| 3. Reject | `p=reject; rua=...` | This is the end state. Keep reading reports monthly |

A month at each step is this skill's suggestion, and it matches RFC 9989's own advice to publish `p=none` for at least a month and `p=quarantine` for a similar period before `p=reject` (section 7.4). Google's page still describes raising a percentage with `pct`; follow the standard, not the percentage.

Do not set `p=reject` on the first day. A tool without a signature yet will have its invoices or confirmations refused, and with `-all` in SPF you may not even see it in the reports.

**One honest caveat about `p=reject`.** RFC 9989 says domains whose users post to mailing lists should not publish `p=reject`, because lists re-send messages in ways that break the signature. For a startup whose people write to customers and whose tools send notifications, `p=reject` is the right goal. If the team is active on old-style technical mailing lists from company addresses, stop at `p=quarantine` or let those people post from a subdomain.

Each change of policy goes into `startup/decisions.md` with the date and the evidence (which reports, which period).

## 8. Reading the reports

Aggregate reports are XML files, one per receiver per day. They contain counts, not message contents: which IP address sent how many messages claiming your domain, and whether SPF and DKIM passed and aligned.

A free report reader turns them into a table. Choosing one is the founder's decision: it will see the sending pattern of the company, so read its terms and where it stores data. With little mail, opening the XML by hand once a week is workable.

You are looking for three things:

1. **Your own tools failing.** A known service with `dkim=fail` or no alignment: finish its domain verification.
2. **Senders you do not recognise that pass.** Somebody in the team connected a tool. Add it to the list.
3. **Senders you do not recognise that fail.** Either a forgotten tool or someone faking the domain. A handful from unknown networks is normal background and is what enforcement will stop.

Forwarded mail shows up as SPF failures from servers you do not know, with DKIM still passing. That is expected and harmless when DKIM aligns.

## 9. Subdomains and domains that send nothing

**Send bulk mail from a subdomain.** `news.yourcompany.eu` for the newsletter, `mail.` or `notify.` for the product. Complaints about a newsletter then weigh less on the mail people write by hand. Each sending subdomain gets its own SPF record and DKIM keys in the tool; DMARC is inherited from the main domain unless the subdomain has its own record.

**Protect the domains that send no mail.** The spare domain that only redirects can be faked too. Give it three records:

```text
@            TXT   v=spf1 -all
_dmarc       TXT   v=DMARC1; p=reject
@            MX    0 .          (null MX: "accepts no mail")
```

Here `-all` and immediate `p=reject` are right, because nothing legitimate is sent.

## 10. What changed in the DMARC specification

The IETF published RFC 9989 (the protocol), RFC 9990 (aggregate reports) and RFC 9991 (failure reports). They replace RFC 7489, which many guides still quote. Existing records still begin `v=DMARC1` and the new tags were added without changing what old records mean. What a founder needs from it:

- **`pct` is gone**, along with `rf` and `ri`. The reason given: receivers applied percentages unevenly, except at 0 and 100. Older guides, and perhaps a provider's own setup page, still recommend `pct`. A record that carries `pct=100` does no harm; a plan that depends on `pct=25` does not work as intended.
- **`t=y`** marks a policy as being tested (the successor of `pct=0`).
- **`np`** sets a policy for subdomains that do not exist.
- **Finding the organisational domain** now works by walking up the DNS tree instead of consulting the Public Suffix List. Nothing to do for an ordinary domain.
- **The advice on rollout and on mailing lists** in section 7 above comes from this document.

## 11. After enforcement: MTA-STS, TLS reports, BIMI

None of these is needed in the first months. The checker reports on them with `--mta-sts` and `--bimi`.

- **MTA-STS** (RFC 8461) tells other servers to deliver to you only over an authenticated encrypted connection. It needs a TXT record at `_mta-sts` (`v=STSv1; id=<a value you change with each policy change>`) and a policy file served over HTTPS at `https://mta-sts.<domain>/.well-known/mta-sts.txt` with `version`, `mode` (`testing`, then `enforce`), the `mx` hosts and `max_age`. Start in `testing`.
- **TLS reports**: a TXT record at `_smtp._tls` with `v=TLSRPTv1; rua=mailto:...` asks senders to report delivery problems caused by encryption.
- **BIMI** shows the logo next to messages. Gmail requires DMARC at `quarantine` or `reject`, a logo in the SVG Tiny PS format and a mark certificate from a certificate authority: a Verified Mark Certificate needs a registered trade mark, a Common Mark Certificate does not (Google Workspace, BIMI setup). It costs money every year. Leave it until the brand and the trade mark exist.

## 12. Failures and their usual cause

| What the founder sees | Usual cause | Fix |
|---|---|---|
| "Our offers land in spam at Gmail" | No DKIM signing, or no SPF | Run the checker; finish steps 3 and 4 |
| SPF says PASS, DMARC says FAIL | No alignment: the tool sends with its own return-path and signature | Verify the domain in the tool so it signs with yours |
| It worked, then a new tool was added and SPF broke | More than 10 lookups, or a second SPF record was created | Merge into one record; remove unused entries |
| DKIM record is there, messages are not signed | Signing was never switched on | "Start authentication" or the tool's equivalent |
| DKIM fails only for some messages | Two services share a selector name, or a key was cut when pasted | Compare the record with the panel character by character |
| Mail to Outlook.com returns 550 5.7.515 | The domain sends in volume without passing SPF, DKIM and DMARC | See `bulk-sender-rules.md` |
| Invoices bounce after moving to `p=reject` | The invoicing tool was not on the list | Go back to `quarantine`, verify the domain in the tool, wait a month |
| No reports arrive | No `rua`, or the report address is at another domain without its authorisation record | Checker shows both |
| Records pass, mail still goes to spam | Content, complaints, a new domain with no history, or a list without consent | Not a DNS problem. Send less, to people who asked, and look at the complaint rate |
