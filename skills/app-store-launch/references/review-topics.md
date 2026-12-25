# What the reviewers look for

Load this for step 4. Apple numbers point to the [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/), read on 2026-12-25 (last updated 16 October 2026 by Apple's note). Google pages are linked. Both change: open the item before you quote it to the founder.

Go through sections 1 to 3 for every app. From section 4 on, only what applies.

## 1. The app is finished (2.1)

Apple says that more than 40 percent of unresolved problems fall under this point ([App Review](https://developer.apple.com/distribute/app-review/)). Check on a phone that never saw the app:

- It starts, does its main task and does not crash, on the newest system, without a network, on an iPad if it can be installed there.
- The server is live for the reviewer, also from the United States and over IPv6.
- No test data, no "coming soon", no dead buttons, no empty first screen.
- A demo account with content, that does not expire and needs no code from a phone. All roles, all paid parts. Google asks for the same: working access, in English, reusable, not limited by place ([sign-in details](https://support.google.com/googleplay/android-developer/answer/15748846)).
- In-app purchases are complete, visible and in the same submission.
- Contact and support address work (1.5).
- Hidden or new features are named in the review notes (2.3.1). Hiding something from a reviewer can end the account.

## 2. More than a website (4.2, 4.3)

See `app-or-web.md`. The scan reports a server address in Capacitor. Also refused: copies of others' ideas or icons (4.1), several near-identical apps (4.3), names and icons of other brands (5.2).

## 3. Accounts and data (5.1.1, 5.1.2)

- **No forced account.** If the core works without one, let people use it without (5.1.1(v)).
- **Social sign-in needs an equal alternative (4.8).** It takes only name and email, lets people hide the email from everyone, and does not collect interactions for advertising without consent. Sign in with Apple does that. An own email login that shows you the address does not meet the second point by itself: argue it only with a real hide option. Exceptions: own accounts only; school or company accounts; government or electronic ID; client of one specific service; alternative marketplace.
- **Delete the account in the app.** Apple's [own page](https://developer.apple.com/help/app-review/guideline-reference/5-1-1-account-deletion) and Google's [policy](https://support.google.com/googleplay/android-developer/answer/13327111) together:

| | Apple | Google |
|---|---|---|
| Where | In the app, easy to find. May open the exact web page that finishes it | In the app **and** a web page for people without the app |
| What | The whole account and its data, content shared with others included, unless law says keep | The account and linked data. Freezing or hiding is not deleting |
| Friction | Password again is fine. Phone call, email or chat is not, except in highly regulated fields | A few plain steps |
| Say | How long it takes, and confirm when done. That a store subscription goes on until cancelled, with a link | What is kept, why and how long |
| Also | Guest and automatic accounts. Withdraw the Sign in with Apple token | Answer the deletion questions in the Data safety form |

  Deleting posts that others can see surprises many founders. If the plan is to show "deleted user" next to old posts, that conflicts with Apple's page: ask whether a law requires keeping them, otherwise remove them. Correct the privacy policy to say what really happens. Text: `assets/account-deletion-page.md`.
- **Privacy policy** linked in the store and in the app (5.1.1(i)).
- **Purpose texts and permissions:** `privacy-forms.md`.

## 4. AI inside the app

- **Before the first personal data goes to an AI company:** say where it goes, name third-party AI, get explicit permission (5.1.2(i)). A line in the privacy policy is not enough. Google applies its User Data policy to AI integrations too ([policy](https://support.google.com/googleplay/android-developer/answer/10144311)). A workable screen: what is sent, to which company, what for, "Allow" and "Not now", and a way to change it later. Without permission, the rest of the app goes on working.
- **Reporting.** Google: people can report or flag offensive AI output without leaving the app ([AI-generated content](https://support.google.com/googleplay/android-developer/answer/13985936)). Apple puts apps that create content with AI next to user content (1.2): filter, report, block, contact.
- **Chatbots and mini apps** follow 4.7: you answer for all of it, with age limits.
- **Images of real people,** sexual content, "undress" features: refused, and often a crime. Do not help build them.
- Duties by law (telling people they talk to a machine, marking made-up media): `ai-act-check`.

## 5. People post, chat or meet

Apple 1.2 and Google's [user content policy](https://support.google.com/googleplay/android-developer/answer/9876937): terms accepted before posting, a filter, reporting of content and people, blocking, a quick reaction, a public contact. Random or anonymous chat gets extra suspicion. Dating and social apps at Google need published [standards against child abuse](https://support.google.com/googleplay/android-developer/answer/14747720) and a named contact.

A moderator must exist. Ask who reads reports on Sunday. The law adds notice and action and reasons for removal, for every size of company: `terms-of-service`, platform duties.

## 6. Children

Load `law-and-countries.md` section 2. In short: Apple's Kids category allows no third-party analytics or advertising with narrow exceptions, no links out or purchases without a parental gate (1.3, 5.1.4), and cannot be undone after approval. Google's [Families policy](https://support.google.com/googleplay/android-developer/answer/9893335) starts as soon as children are one of the audiences. Never call a general app "for kids" (2.3.8).

## 7. Health and medical

- Apple 1.4.1: show data and method behind accuracy claims, tell people to ask a doctor, send the approval if there is one. Measuring blood pressure, temperature, sugar or oxygen with the phone's sensors alone is refused. Dose calculators only from approved bodies (1.4.2).
- Health data: no advertising, no data mining, nothing personal in iCloud (5.1.3).
- Google: **every** developer fills the health declaration, and apps that are not a medical device say so ([health policy](https://support.google.com/googleplay/android-developer/answer/16679511)).
- Whether it **is** a medical device is a legal question that no store sentence settles: `regulated-product-check`. If it might be, stop here.

## 8. Money, crypto, gambling, VPN

| Field | Apple | Google |
|---|---|---|
| Trading, investment, loans | From the licensed institution (3.2.1(viii)). No binary options. Loan limits in 3.2.2(ix) | [Financial features declaration](https://support.google.com/googleplay/android-developer/answer/9876821) for every app with a financial feature, organisation account, no binary options |
| Crypto | 3.1.5: wallets from organisations, exchanges with a licence where offered, no mining on the phone, no coins for tasks | Same declaration. Read the current country rules |
| Gambling | 5.3: licence in each place, only there, free app, no store billing | [Policy](https://support.google.com/googleplay/android-developer/answer/9877032): application and licence |
| VPN | 5.4: organisation, system interface, a screen on data before use, no sale of data | [Declaration](https://support.google.com/googleplay/android-developer/answer/12564964), text in the listing |

A store approval is no licence. First `regulated-product-check`, then the store.

## 9. Notifications

Push may not be required to use the app, carries no sensitive data, and **marketing needs an own opt-in in the app plus an opt-out** (4.5.4). The system's permission is not consent to marketing: `consent-and-forms`, special cases. Ask after the person has seen why, not at first start.

## 10. Recording, background, advertising

- Recording the screen or activity, session replay included: explicit consent and a visible sign (2.5.14). Mask inputs. Best: leave replay out of the app.
- Background modes only for their purpose (2.5.4). Google wants a [declaration with a video](https://support.google.com/googleplay/android-developer/answer/13392821) for foreground services.
- Ads fit the age rating, can be closed, and can be reported (2.5.18).

## 11. Ratings

Only the system's rating prompt. No own "do you like it?" filter that sends happy people to the store, no reward, no bought reviews (5.6.1, 5.6.3, 3.2.2(x); [Google](https://support.google.com/googleplay/android-developer/answer/9898684)). Law: `honest-marketing`.
