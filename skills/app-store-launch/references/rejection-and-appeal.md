# When the store says no

Load this for "Workflow: a rejection". Open the linked page before you use a point, and note page and day in the report.

## 1. First hour

1. Read the whole message. Copy it without personal data into the file: store, version, date, number of the rule, exact words, pictures, what they tested on.
2. Which kind is it?

| Kind | Sign | What to do |
|---|---|---|
| Question | "We need more information" | Answer it completely. No new build |
| Form or text | Metadata, privacy answers, age, missing link | Correct in the console, reply. Often no new build |
| Bug on their side | Crash, log-in fails, empty page | Reproduce as they describe: clean phone, newest system, iPad, IPv6, from abroad. Fix, new build |
| Rule broken | A number with a feature | Fix, or show why it is not so |
| Business model | Payments, minimum function, spam | A decision by the founder, not a code fix |
| Account | Suspension, "termination", several apps at once | Stop. No new account, no new upload. Section 5 |

3. Open the rule at the source. Compare it with the app honestly. Most first refusals are right.
4. Do not send the same build again and hope. Do not hide the feature for the reviewer: that is far worse than the refusal (2.3.1, 5.6).

## 2. Fix, explain or appeal

- **Fix** if the reviewer is right, or if fixing costs less than two days.
- **Explain** if they missed something: where it is, how to reach it, a short video, the exception with its number.
- **Appeal** only if the app follows the rule and the explanation did not help. Apple: one appeal for each refused submission, with concrete reasons, after answering open questions ([App Review](https://developer.apple.com/distribute/app-review/)). Google: through the link in the message or the [appeal page](https://support.google.com/googleplay/android-developer/answer/9899142). It is reinstated if the decision was wrong, not because you fixed it: then send a new version.
- **Talk:** Apple offers a video appointment with App Review. Prepare three questions.
- **An error fix for an app that is already live** can go through at Apple although another point is open, except for legal or safety points. Ask for it in the reply and fix the point next time.
- **Urgent review:** only for a real emergency such as a security hole or a broken live app. Not for a press date.

## 3. A reply that works

Short, polite, in English, one paragraph for each point: the rule, what we changed or where it is, how to check it in three steps, version and build. No blame, no threat, no "other apps do it too" as the main argument. Another app is no permission. Templates: `assets/rejection-reply-and-appeal.md`.

## 4. The usual ones

| Rule | Usual cause | What helps |
|---|---|---|
| 2.1 | Log-in failed, server asleep, purchases missing | New demo account, always-on server, purchases attached, video |
| 4.2, 4.2.2 | Website in a frame | `app-or-web.md`. Name three things the browser cannot do. Otherwise web app |
| 4.3 | Looks like many others | What is different, in one sentence and on the first screen |
| 4.8 | Social log-in alone | Add an equal option or name the exception |
| 5.1.1(ii) | Vague text for camera or location | Rewrite and translate |
| 5.1.1(v) | No deletion, or by email only. Forced account | Build it. Give the path |
| 5.1.2(i) | Data to an AI company or tracking without a yes | Screen with name, purpose, choice |
| 3.1.1 | Digital goods with own checkout, or a link | `payments-and-subscriptions.md` |
| 3.1.2 | Price or period unclear | New subscription screen, links to terms |
| 1.2 | No reporting or blocking | Build all parts, say who moderates |
| 2.3 | Pictures or text do not match | Correct the page |
| Google: data safety | Form and traffic differ | New recording, compare libraries, correct the form |
| Google: permissions | Photo or location access without need | Picker, delete the permission in the merged manifest |
| Google: test phase | Too few or inactive testers | Run it again with real users and write down what you changed |

## 5. When it threatens the business

Removal of a live app, a closed account, frozen payouts: **lawyer the same day.** Before that: save all messages, contract versions, builds, payout reports. Tell customers how to go on (web version). Do not open a second account in another name: stores link accounts and close both.

Rights in the EU to raise with the lawyer:

- **Reasons.** A hosting service gives a clear and specific statement of reasons when it restricts content or an account (Art. 17 [DSA](https://eur-lex.europa.eu/eli/reg/2022/2065/oj)).
- **Complaint inside the platform,** free of charge, for at least six months after the decision (Art. 20), and an outside settlement body of your choice (Art. 21). Whether refusing a new app before publication falls under these articles is for the lawyer to judge. Apple and Google have forms for it: look in the message.
- **Business users of platforms** have further rights to notice and reasons: `terms-of-service`, platform duties, section on P2B. Check that the regulation still applies in that form.
- **Court** in urgent cases. Terms name a place and a law, which may not be the last word.

UK: the competition authority has accepted commitments of both companies on fair app review ([Apple case](https://www.gov.uk/cma-cases/apples-mobile-platform)). It does not decide single cases for you.

## 6. After approval

Write into `startup/decisions.md`: rule, cause, fix, days lost. Add the check to the release checklist, so that it does not happen again with the next version.
