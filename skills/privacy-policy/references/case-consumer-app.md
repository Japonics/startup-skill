# Reference case: consumer app

Anonymous. Put together in our own words from reading several public policies of consumer apps used in Europe: outdoor and fitness, wellbeing, second-hand trade, media. No company is named, linked or hinted at, and no text is taken from any of them. Periods are examples to test against your own system. Not reviewed by a lawyer.

## The product in this case

A mobile app with a website. People open an account themselves, fill in a profile, record activities with location, follow each other, and can buy a subscription through an app store or on the web. The app asks for notifications, location, camera and, for some features, readings from a watch.

## What decides the quality of this policy

The reader is a private person on a phone who wants to know three things: who can see me, where does my location or body data go, and how do I get out. The law adds the device: reading or storing anything on a phone that the requested feature does not need requires consent under national e-privacy rules, whatever the GDPR basis is.

**Stop check.** A product whose purpose is health, sexuality, or children goes to a lawyer before any drafting (see SKILL.md). This case covers health readings only as an optional extra that stays small, and that part also goes on the lawyer's list.

## Processing situations

| Situation | Data | Purpose | Legal basis | Retention logic | Recipients |
|---|---|---|---|---|---|
| Opening an account | email or phone, user name, password hash, or id from a sign-in button; age or year of birth only if there is an age limit to enforce | run the account | Art. 6(1)(b) | until deletion, then [n] days | hosting, email or SMS provider, sign-in provider (separate controller for its own account) |
| Optional profile details | photo, bio, interests | show them to others as chosen | Art. 6(1)(b), if it is the feature the person uses; consent if it is an extra purpose | until the person removes them | other users, per setting |
| Recording an activity with location | position, time, device readings | the feature itself | Art. 6(1)(b); device permission is a technical switch, not legal consent | until the person deletes the activity; live position: [n] days | hosting, map provider |
| Health readings from a watch (optional) | heart rate, calories | show them during the activity | Art. 6(1)(a) with explicit consent, Art. 9(2)(a) | on the device only, or a stated period | none, if it stays on the device |
| Followers, comments, reviews, reports about others | content, relations, reports | community and safety | Art. 6(1)(b) for the feature; Art. 6(1)(f) for moderation; Art. 6(1)(c) where platform law orders it | with the content; reports for [n] months | other users, moderators |
| Finding friends through the address book | phone numbers of people who are not users | match contacts | the user's choice opens the feature, but the contacts did not choose: test Art. 6(1)(f), match on the device or by short-lived hashes | delete right after matching | none beyond hosting |
| Buying a subscription | order id, status, country; the store or payment provider holds the card data | deliver the purchase, keep accounts | Art. 6(1)(b), Art. 6(1)(c) | tax and accounting law | app store or payment provider (separate controllers) |
| Push notifications | device token, choice of topics | reminders the person asked for | Art. 6(1)(b) for service messages; consent for marketing pushes | until switched off or the token expires | operating system's push service |
| Crash and performance reports | device model, OS, stack trace, user id if attached | repair faults | Art. 6(1)(f); check the device-storage rule for the SDK | [n] days | crash tool |
| Product analytics and advertising measurement | app instance id, advertising id, events | improve the app; measure campaigns | consent, Art. 6(1)(a), with the national device rule and the platform's tracking prompt | tool setting | analytics and ad networks, sometimes joint controllers |
| Fraud and account safety | device signals, login attempts, IP address | keep accounts safe | Art. 6(1)(f) | [n] days; longer for a proven case | security provider |
| Public statistics or heatmaps | activity data, aggregated | show popular places | Art. 6(1)(f) with an opt-out and a minimum group size | source data as above; the aggregate has no names | the public |

## What good policies do

- Explain each feature with its data in one place: what is read, whether it leaves the phone, who sees it, how to switch it off.
- Answer visibility in a small table: what the public, followers and nobody can see, with the default. Art. 25(2) requires that data is not shown to an unlimited number of people unless the person acts.
- Say what is not collected where people would suspect it: exact location outside recording, contacts, microphone.
- Separate the phone's permission dialogue from legal consent, and tell what still works after "no".
- Keep health readings away from advertising and analytics, in the product and in the text.
- List the SDKs in the app as recipients. Each one is a company that receives data.
- Give purpose, basis and period together per feature, so nobody has to combine three sections.
- Offer deletion inside the app, and say what happens to content other users can see (messages, reviews). Apple expects shared content to go too unless a law requires keeping it: compare with `app-store-launch` before you promise to keep it under "[deleted user]".

## What weak policies do

- One row called "improving our services" that holds analytics, profiling, advertising and recommendations.
- Optional profile data based on "legitimate interest in personalisation" with no way to object.
- "We share data with partners" while the app contains several advertising SDKs.
- Copying "you must be at least 13" from US practice. The age for a child's consent in Europe is 13 to 16 depending on the country (Art. 8).
- Declaring in the app store that no data is collected while a crash or attribution SDK sends identifiers.
- Two contradictory statements about the same transfer, left over from different years.
- Silence about people who are in the data without using the app: contacts, emergency contacts, people in photos.

## Model wording

> **When you record [an activity].** While recording is on, the app reads your position every [interval] and saves the route to your account. We need it for the feature you started (Art. 6(1)(b) GDPR). It stops when you press stop. We do not read your position at other times. The route stays until you delete it.

> **Who can see it.** New [activities] are visible to [nobody but you] until you change that. You can choose [followers / everyone] for each one. We hide the first and last [n] metres.

> **Heart rate from your watch.** Only if you agree, the app shows your heart rate during [an activity]. It is health data, so we ask for your explicit consent (Art. 9(2)(a) GDPR). The reading stays on your device: we do not receive it and nobody uses it for advertising. Switch it off under [path]. Everything else keeps working.

> **Deleting your account.** [Path in the app]. Your profile, [activities] and photos are deleted within [n] days and leave our backups within [n] more. [What happens to messages, reviews and posts others can see: deleted, or kept without your name, and why.] A subscription bought in an app store is cancelled there: deleting the account does not stop it.

## Questions the inventory must answer for this type

1. Which SDKs are in the build, and what does each send before any choice is made?
2. What is the default visibility of a new profile, post and activity?
3. Which permissions does the app ask for, at which moment, and what happens after "no"?
4. Does the app-store data declaration match the policy line by line?
5. Can a child plausibly use it? What happens when one does?
