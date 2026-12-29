# Privacy forms, permissions and libraries

Load this for step 5. The forms are statements to the public under the founder's name. They must match three things: what the app sends, the data map, the privacy policy. Open the linked page before you use a point, and note page and day in the report.

## 1. Order of work

1. Data map first (`data-map-and-vendors`). No map: make a short one from the scan, one row per library and per field a person fills.
2. Run the scan. Its table on libraries is a first guess.
3. For each library open the maker's page on store privacy forms and note the settings used in this app. Google explains how to choose and check [libraries](https://support.google.com/googleplay/android-developer/answer/13326895).
4. Check with a recording. Run the release build through a proxy for ten minutes: start, refuse everything, sign up, core task, delete. List the hosts. Each host has a row in the map or gets removed.
5. Fill `assets/privacy-forms-worksheet.md`: one row per data type, both forms side by side, with the row number of the map.
6. Compare with the privacy policy. Any difference is a blocker. If the policy is wrong: `privacy-policy`.

## 2. The two forms ask different questions

| | Apple [privacy details](https://developer.apple.com/app-store/app-privacy-details/) | Google [Data safety](https://support.google.com/googleplay/android-developer/answer/10787469) |
|---|---|---|
| "Collect" | Sent off the phone and kept longer than needed to answer the request | Sent off the phone, by libraries and by web views you control too |
| Handled in memory only | Not collected | You still answer it in the form as ephemeral. It is not shown |
| Stays on the phone | Not collected | Not declared |
| End-to-end encrypted | No clear exception found: read the page | Not declared, if nobody but sender and receiver can read it |
| Sharing | Third-party partners' collection counts as yours | Asked separately. Not sharing: processors, legal duty, a transfer the person starts or expects, or agrees to after a clear notice, anonymous data |
| Identity | Linked or not. Personal data in the legal sense is linked | Pseudonyms count as collected |
| Tracking | Asked for each type | Not asked. Advertising ID has its own declaration |
| Optional | An exception with several conditions that must all be met. Rare | Asked for each type: required or optional |
| Security | Not asked | Encrypted in transit? Way to ask for deletion? |
| Who must fill | Every app | Every app beyond the internal test track, even with no data |

Usual mistakes:

- "We collect nothing", with a crash tool, a log-in or server logs that keep the device or the user ID.
- Leaving out what people type: support chats, prompts to an AI, photos.
- Location "approximate" although exact coordinates are sent. Apple counts three or more decimals as precise.
- Card details: not collected only if they are typed at the payment company and never reach you. Purchase history usually is.
- Answers for iOS copied to Android. The libraries differ.
- Forgetting old versions: Google's form covers all versions that are still active.

Neither form replaces a privacy policy, a legal basis or consent.

## 3. Purpose texts and permissions

**Apple** wants for each protected resource one sentence in the languages of the app: which feature, what for, an example ([guide](https://developer.apple.com/help/app-review/guideline-reference/5-1-1-purpose-strings)).

| Refused | Works |
|---|---|
| "This app needs the camera." | "The camera scans the label on your medicine box so that you do not have to type the name." |
| "For a better experience." | "Your location shows repair shops near you, for example when your bike breaks down on a trip." |

If a library refers to a resource that you do not use, remove the module. If that is impossible, write a true text.

**Google** has a list of [permissions that need a reason or a declaration](https://support.google.com/googleplay/android-developer/answer/16558241). The scan names them with the way out. The usual answer is: use the system's picker and delete the permission.

- **Prominent disclosure:** if the app takes data that people would not expect, show a screen in the app before the system's question: what, what for, with whom, and an active yes ([user data](https://support.google.com/googleplay/android-developer/answer/10144311)).
- Ask when the person uses the feature, not at start. A refusal does not block the rest.
- Permission of the phone is **not consent under data protection law**. The French authority says so in its [recommendations for apps](https://www.cnil.fr/en/mobile-applications-cnil-publishes-its-recommendations-better-privacy-protection). Where consent is the basis, ask for both.

## 4. Privacy manifest (Apple)

A file `PrivacyInfo.xcprivacy` in the app target ([format](https://developer.apple.com/documentation/bundleresources/privacy-manifest-files)):

| Key | Content |
|---|---|
| `NSPrivacyTracking` | true only with tracking in Apple's sense |
| `NSPrivacyTrackingDomains` | hosts used for tracking. Requests to them fail until the person agrees |
| `NSPrivacyCollectedDataTypes` | data types, linked, tracking, purposes |
| `NSPrivacyAccessedAPITypes` | APIs with a required reason, and the code of the reason |

APIs with a required reason: file dates, time since start, free disk space, active keyboards, user defaults ([list](https://developer.apple.com/documentation/bundleresources/describing-use-of-required-reason-api)). Uploads without reasons are not accepted. Take the code whose text is true for the app. Do not copy the file of another project.

- Frequently used libraries on Apple's [list](https://developer.apple.com/support/third-party-SDK-requirements/) must bring their own manifest and signature. Flutter, Capacitor, Cordova, Hermes and most Firebase and Meta parts are on it. Update old versions.
- Xcode makes a privacy report from an archive: compare it with the worksheet.
- **Expo:** put it in the app configuration. Apple does not read every manifest of static libraries, so their reasons must be repeated in the app's file ([Expo guide](https://docs.expo.dev/guides/apple-privacy/)).
- **Capacitor:** plug-ins for files and preferences may need entries in the app's file ([guide](https://capacitorjs.com/docs/ios/privacy-manifest)).

## 5. Tracking

Apple's meaning is narrow and strict: linking data from your app with data of **other companies** for advertising or measuring it, or passing it to data brokers ([page](https://developer.apple.com/support/user-privacy-and-data-use/)). A library that does this for itself counts too, also if you only wanted a log-in. Then:

- the system's question is needed, with its text, before any tracking;
- no reward, no locked app for a no, and no replacement such as a hashed email or a fingerprint of the phone. Fingerprinting is forbidden with or without permission;
- in the EU Apple offers a different form of the question, and in some countries only that one. Read the page for system versions and countries.

Best answer for a first release: no advertising libraries. Measure with analytics that does not pass data on.

**Two layers, both needed in Europe.** Reading or storing anything on the phone that the requested service does not strictly need requires consent under Art. 5(3) of [Directive 2002/58/EC](https://eur-lex.europa.eu/eli/dir/2002/58/oj), as each country has put it into law. That holds for libraries in apps just as for cookies, and Apple's question does not replace it. So:

1. Libraries for analytics, advertising and replay start only after a yes. Many start by themselves: switch automatic start off in the settings.
2. "No" is as easy as "yes", and the choice can be changed in the settings.
3. Order: own consent screen, then Apple's question only if tracking is planned and the person said yes.
4. National exceptions for simple audience measurement differ: `cookie-consent`, `web-analytics`.
5. Crash reports: strictly needed or not is disputed. Mark the decision as an assumption for the lawyer.

## 6. When the forms change

Apple's answers can be changed without a new version. Google reviews the form with the app. Change both, the manifest and the policy in the same release. Keep dated copies of the answers: a customer, a buyer of the company or an authority may ask what you said and when.
