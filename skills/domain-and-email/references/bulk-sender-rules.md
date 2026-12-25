# What Google, Yahoo and Microsoft require from senders

Written in December 2026. These are the mailbox providers' own rules, not law. They change without notice: before a first large send, open the three pages in Sources again and follow what they say, not this file.

## Contents

1. Who is a bulk sender
2. The requirements side by side
3. What this means for a startup
4. One-click unsubscribe
5. Complaint rates
6. Warming up a new domain
7. European mailbox providers
8. Law is a separate question

## 1. Who is a bulk sender

Google and Microsoft each publish a number of messages a day above which stricter rules apply. Yahoo publishes none. All three look at mail sent to their consumer mailboxes: gmail.com and googlemail.com; Yahoo's own; outlook.com, hotmail.com and live.com.

Historical figure, December 2026, not current: more than 5,000 messages a day at Google and Microsoft. Read the current one on their pages.

Google's page does not say how the messages are counted or whether the status ends when volume drops. Treat the status as permanent once reached, and count everything sent from the main domain and its subdomains together, because that is the cautious reading.

## 2. The requirements side by side

| Requirement | Google, all senders | Google, bulk | Yahoo, all | Yahoo, bulk | Microsoft, high volume |
|---|---|---|---|---|---|
| SPF or DKIM | Yes | | Yes | | |
| SPF and DKIM | | Yes | | Yes | Both must pass |
| DMARC record | | Yes, `p=none` is enough | | Yes, at least `p=none`, and it must pass | Yes, at least `p=none` |
| "From" aligned with SPF or DKIM | | Yes | | Yes | Yes, preferably both |
| Valid forward and reverse DNS for sending IPs | Yes | Yes | Yes | Yes | |
| TLS for transmission | Yes | Yes | | | |
| Message format per RFC 5322 | Yes | Yes | Yes (5321 and 5322) | Yes | |
| Spam complaints below the published rate | Yes | Yes | Yes | Yes | |
| One-click unsubscribe in marketing and subscribed mail | | Yes | | Yes | Recommended: a working, visible unsubscribe link |
| A deadline for honouring unsubscribes | | | | Yes, in days | |

Details worth knowing:

- **Google** publishes two complaint rates, one to stay under and a higher one never to reach (measured in its Postmaster Tools), sets a minimum DKIM key length and recommends 2048 bits, and wants only one address in "From".
- **Yahoo** counts the complaint rate against mail delivered to the inbox, strongly recommends a `rua` address, and accepts a `mailto:` unsubscribe while preferring the HTTPS POST method.
- **Microsoft** sends non-compliant high-volume mail to Junk and has announced rejection, with the error `550 5.7.515 Access denied, sending domain ... does not meet the required authentication level`. It also asks for a "From" or "Reply-To" that can receive replies, list hygiene and honest subject lines. Check on its page whether rejection has started.

## 3. What this means for a startup

A company with forty waitlist confirmations a week is nowhere near these thresholds. Three reasons to meet the bulk rules from the first day anyway:

1. The "all senders" rows already apply: SPF or DKIM, and a complaint rate below the published one.
2. Providers judge a domain by its history, and a new domain has none. A first send of several thousand messages from a domain with no records and no history is the classic way into the spam folder.
3. Meeting them costs an hour now and a week of lost mail later.

So the minimum for any company that will ever send a newsletter or product email:

- SPF, DKIM with alignment, and DMARC at `p=none` or stricter, checked with `dns_check.py`.
- The newsletter and product mail go out through a mailing or transactional service with the domain verified in it, from a subdomain.
- Every non-personal message has a visible unsubscribe link and the one-click headers.
- Unsubscribes take effect at once.
- "From" is an address that receives replies.

## 4. One-click unsubscribe

Two headers on each marketing or subscription message (RFC 8058):

```text
List-Unsubscribe: <https://yourcompany.eu/unsubscribe?t=OPAQUE_TOKEN>
List-Unsubscribe-Post: List-Unsubscribe=One-Click
```

What the standard asks of the sender:

- The URL is HTTPS and carries everything needed to identify the recipient and the list, as a token that is hard to forge.
- The server unsubscribes on an HTTP POST with the body `List-Unsubscribe=One-Click`. The request arrives without cookies or login, and no further click may be needed.
- Do not answer the POST with a redirect.
- Both headers are covered by the DKIM signature.

A plain GET on that URL should show a page with a confirm button and change nothing, because mail scanners open links in headers and bodies; the POST design exists to avoid unsubscribing people by accident. Mailing tools add these headers themselves once the domain is verified. If the product sends its own mail, the `waitlist` skill's reference handlers show the pattern.

A link in the body is still required: the header is for the mail program's button, the link is for the reader.

## 5. Complaint rates

The tolerated rate is a few complaints in a thousand delivered messages (historical figure, December 2026, not current: 0.3% as the upper line at Google and Yahoo). With a list of 200, one person pressing "spam" is 0.5%. Small lists therefore swing wildly; what protects a small sender is who is on the list:

- Only people who asked, with a confirmed address (double opt-in).
- The first message arrives within days of signing up and says why they are getting it.
- Unsubscribing is one click and visible without scrolling to grey small print.
- People who have not opened or clicked for a long time are asked once whether to stay, then removed.

Google's Postmaster Tools shows the rate for a verified domain once there is enough volume. Below that, watch replies and unsubscribes.

## 6. Warming up a new domain

There is no official schedule. The principle from the providers' pages is consistency: volume that grows steadily, to people who engage. In practice:

- Send personal, one-to-one mail from the new domain for the first weeks. Replies are the strongest good signal.
- Send the first newsletter to the most recent and most engaged part of the list, not to everyone.
- Do not jump from a few dozen a day to several thousand. If a launch needs that, spread it over days, or accept that a share will go to spam and say so in the plan.
- Never send to a bought or scraped list. Besides the law, the complaint rate will mark the domain for months.

## 7. European mailbox providers

Customers in Europe do not all use Gmail and Outlook. GMX and Web.de in Germany, Orange and Free in France, WP, Onet and Interia in Poland, Seznam in Czechia, KPN and Ziggo in the Netherlands each run their own filters and publish their own postmaster pages, some with stricter views on DKIM and on bulk mail. Their requirements were not opened for this skill. When a meaningful share of the list uses one of them, find that provider's postmaster page and test with a mailbox there: it costs nothing and is the only way to see the result.

## 8. Law is a separate question

Meeting these rules makes mail deliverable, not lawful. In the EU and the UK, marketing email to individuals needs prior consent, with a narrow exception for existing customers, and each message must identify the sender and offer a way to stop (Directive 2002/58/EC, Art. 13, and national laws). The `waitlist` skill covers consent, double opt-in and proof.

## Sources

- Google: Email sender guidelines, https://support.google.com/a/answer/81126
- Yahoo: Sender best practices, https://senders.yahooinc.com/best-practices/
- Microsoft: Outlook's new requirements for high-volume senders (2025), https://techcommunity.microsoft.com/blog/microsoftdefenderforoffice365blog/strengthening-email-ecosystem-outlook%E2%80%99s-new-requirements-for-high%E2%80%90volume-senders/4399730
- RFC 8058: Signaling One-Click Functionality for List Email Headers, https://www.rfc-editor.org/rfc/rfc8058.html
