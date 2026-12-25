# Audit method: the three-state test

An audit answers one question with evidence: what does the site store or read on a visitor's device, and when? It is a test of behaviour, not of the banner's wording. This method extends the 10-minute check in the cookbook article.

## Contents

1. What you need
2. Recording a HAR file
3. The three states
4. Reading the scanner's output
5. What the scanner cannot see
6. Findings: severity and wording
7. Usual fixes
8. When to repeat

## 1. What you need

- A browser with developer tools (Chrome, Edge or Firefox), in a fresh profile or a private window, with extensions off. Ad blockers hide exactly what you are looking for.
- The list of page types to test. At least: home page, a content page, a page with a form, a page with an embed, the checkout or sign-up, and the page where the banner's settings open.
- A location that matches the audience. If the site behaves differently by country, test from the stricter one or say that you could not.

## 2. Recording a HAR file

A HAR file is the browser's log of every request a page made, with the cookies sent and set.

1. Open a private window. Open developer tools (F12), tab "Network". Tick "Preserve log" and "Disable cache".
2. Load the page. Do not touch the banner.
3. Wait 20 seconds, scroll to the bottom, wait 10 more. Some tags fire late or on scroll.
4. Right-click the request list and choose "Save all as HAR with content", or use the download icon.
5. Name it `before.har`. Close the window so the next state starts clean.

Safety: record logged out. A HAR holds cookie values and anything typed into forms. Do not send it to anyone outside the company, do not commit it to a repository, and delete it after the audit. The scanner prints names only.

Also note what the "Application" tab (Chrome) or "Storage" tab (Firefox) shows under Cookies, Local storage, Session storage and IndexedDB. A HAR does not record storage written by scripts, so this manual look is part of the test.

## 3. The three states

| State | What you do | What must be true |
|---|---|---|
| 1. Before any choice | Load the pages, do not click the banner | Only transmission and strictly necessary entries. No request to an advertising or analytics host, unless that tool is covered by a documented national exemption |
| 2. After "Reject all" | New private window, click reject, load the same pages, reload once | Same as state 1, plus the record of the choice. The banner does not come back on the next page |
| 3. After "Accept all" | New private window, click accept, load the same pages | Now, and only now, the consent entries appear. Each one is in the cookie policy |

Two more checks that take two minutes:

- **Withdraw.** In state 3, open the settings link, switch everything off, reload. The consent entries the site set itself are gone or no longer read, and the third-party requests have stopped.
- **Partial choice.** Accept statistics only. No advertising host is contacted.

If there is no banner because the founder chose to have none, run state 1 only. The result must be clean.

## 4. Reading the scanner's output

`scripts/storage_audit.py` prints, per input:

- **Cookies set**, with the host that set them, whether that host is first or third party to `--site`, lifetime where the header gave one, and a suggested category from its built-in pattern list.
- **Third-party hosts contacted**, with a label where the host is a known analytics, advertising, session recording, chat, embed, font or CDN service.
- **Storage calls and tracker snippets in source** (with `--source` or `--url`): `document.cookie`, `localStorage`, `sessionStorage`, `indexedDB`, and known tag snippets.
- **Comparison** (when given `--after-reject` and `--after-accept`): entries present before a choice or after rejection that its pattern list marks as needing consent. These are the candidate findings.

The category it suggests is a starting point from name patterns. Confirm each against `what-counts-and-what-is-exempt.md` and the vendor's documentation, and overwrite it in the table when the evidence says otherwise. An entry it does not recognise is printed as "unclassified": look it up, do not drop it.

## 5. What the scanner cannot see

- Storage written by scripts (localStorage and the rest) at run time. Read it from the browser's storage tab.
- Fingerprinting. Look for requests to fingerprinting services and for scripts that read canvas, audio or font lists. If the founder uses a fraud or bot service, ask the vendor in writing what it reads.
- Anything behind a login, unless the recording was made logged in, which this method advises against. Test the logged-in area by hand.
- Server-side tagging. If the site forwards events from its own server to an advertising platform, nothing shows in the browser. Ask the founder or developer whether a server-side tag manager or a conversions API is in use. If yes, the events sent must follow the same consent state: this is a finding to check in code, and a point for the lawyer.
- Mobile apps. Use the platform's privacy report and the SDK list in the build files.

Say in the audit which of these were not covered.

## 6. Findings: severity and wording

| Severity | Meaning | Examples |
|---|---|---|
| High | A consent entry is set or a tracker is contacted before a choice or after refusal; no way to refuse; sensitive audience | Advertising pixel fires on load. Analytics cookie present in state 2 |
| Medium | Consent is collected but is weak | Reject only on the second layer. Pre-ticked switches. No settings link. Policy missing providers that are present |
| Low | Hygiene | Policy lists providers that are not present. Lifetimes in the policy do not match. Banner text in one language only |

Write each finding the same way, so a developer can act on it without a meeting:

- **Seen:** cookie `_fbp` set by `connect.facebook.net` script on `/pricing`, in state 1 (before any choice), 24 December 2026, Chrome.
- **Rule:** national cookie rule of the markets served; consent needed for advertising.
- **Why it matters:** the banner's refusal has no effect on this tag.
- **Fix:** move the pixel into the consent tool's "marketing" group, or remove it until ads run.
- **Who:** developer. **Retest:** state 1 and 2 on `/pricing`.

Never write "the site is compliant". Write "no findings in this test" with the date, the browser, the pages and the states covered.

## 7. Usual fixes

| Finding | Fix |
|---|---|
| Tag pasted in the page head | Remove it from the template; load it from the consent tool or tag manager, tied to the right purpose |
| Tag manager fires on "All pages" | Add a consent condition to every trigger; set Consent Mode defaults to denied before the container loads |
| Embed sets cookies on load | Click-to-load placeholder; for YouTube also use the privacy-enhanced domain, and still gate it, because that domain can set storage once the player runs |
| Fonts from a third-party host | Self-host the font files |
| Chat widget loads everywhere | Load it when the visitor clicks "Chat", or gate it behind a "support" purpose |
| No reject on the first layer | Add it, same styling as accept |
| Choice not remembered | Store the choice first-party; check the cookie's path and domain cover all subdomains in use |
| Different banner per subdomain | One consent tool configuration for the whole registered domain |
| Policy out of date | Regenerate it from the table after each scan |

## 8. When to repeat

- After adding or updating any plugin, tag, embed, payment method or chat tool.
- After a redesign or a change of site builder or hosting.
- Before every paid advertising campaign, because that is when pixels get added in a hurry.
- At least every six months. Put the date in `startup/legal/cookies/audit.md`.
