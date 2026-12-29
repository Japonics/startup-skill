# An app, or stay on the web

Load this first when no app is in the stores yet, or when the app is a website in a frame. Open the linked page before you use a point, and note page and day in the report.

## The question behind the question

Founders say "we need an app" and mean one of five things. Four of them do not need a store.

| What they mean | Usually enough |
|---|---|
| "It must work on a phone" | A website that is good on a phone |
| "An icon on the home screen" | A web app that people add to the home screen |
| "Push messages" | Web Push. On iPhone and iPad it works for web apps added to the home screen, from system version 16.4, after the person taps something ([WebKit](https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/)) |
| "Investors or customers expect one" | Ask three of them what they would do in it that the website cannot do |
| "It must use the phone itself" | An app: background location, Bluetooth, health data, widgets, long work without a network, store billing |

## Reasons that justify an app

Say yes to at least one, with evidence:

- The core task needs something the browser cannot do on both systems. Name it and test the browser first: support changes.
- People do the task several times a week and in places without a network.
- Customers search for it in the store. Look at the real search suggestions, do not guess.
- Buyers in this field require it, and someone said so in an interview.

## What an app costs in work

Tell the founder this list before they decide. No amounts: take current prices from the stores.

- Two accounts with identity checks, a yearly membership at Apple, a test phase at Google for new personal accounts.
- A review before each version, and a date that is not in your hands.
- Privacy forms, declarations, age questionnaires, and answers that must follow each new library.
- A new build when a store raises its minimum system level, even if you change nothing.
- Old versions stay on phones for years: the server must go on serving them.
- A dependency: the store can refuse, remove or close. Write the exit plan with the `platform-dependency` tool: a web version, email addresses collected with a lawful basis, an export of the data.

## Verdict rules

1. **No real user has done the core task on the web yet:** stay on the web. An app makes each change slower. See `mvp-scope`.
2. **Only the home-screen icon or push is missing:** web app first. Set a number that would change the decision.
3. **B2B, used at a desk:** web. A companion app later, if customers ask.
4. **The app is the website in a frame:** do not submit it like this. Apple 4.2 asks for more than a repackaged website and 4.2.2 for more than marketing and links ([guidelines](https://developer.apple.com/app-store/review/guidelines/#4.2)). Google wants stable, useful function ([minimum functionality](https://support.google.com/googleplay/android-developer/answer/9898783)) and does not take a frame around someone else's site ([webviews](https://support.google.com/googleplay/android-developer/answer/9899034)).
5. **A phone feature carries the product:** app. Start with the system most of the first customers have.

## If it is a wrapper and the founder still wants the store

What makes the difference is use, not technology. React Native, Flutter and Capacitor are all accepted. Check:

- Pages, scripts and pictures are inside the app, not loaded from the live site at start.
- It opens and says something useful without a network.
- At least one thing that belongs to the phone and to the core task: scanning, saved content without a network, a reminder set in the app, a widget. A push permission alone is thin.
- Navigation of the system: back gesture, safe areas, keyboard, text size. No cookie banner from the website, no "download our app" bar.
- Links to foreign sites open in the browser.
- The website's payment page does not sell digital content in the app: load `payments-and-subscriptions.md`.

Android has a clean way for your own web app: a [Trusted Web Activity](https://developer.chrome.com/docs/android/trusted-web-activity), which shows your site in full screen after proof that you own the domain. The rules on usefulness still apply. Apple has no such form.

There is no guarantee. Say: "This can be refused under 4.2 even after these changes. If it is, the web version is the plan, not a disaster."

## An app from an AI builder or an agency

- Apple refuses apps made from a template or by an app generation service **unless the provider of the content submits them itself** ([4.2.6](https://developer.apple.com/app-store/review/guidelines/#4.2.6)). So the founder's own developer account, not the builder's or the agency's.
- The founder must own: the store accounts, the bundle ID, the signing keys, the source code, the server. Who owns the code: `ip-and-open-source`.
- Ask the builder for the native project files and run the scan on them. Builders often add libraries, permissions and default texts.
- Builders like to call an AI company or a database straight from the app. A key in an app can be read out. See `launch-readiness` for keys and database rules.
- Many near-identical apps from one builder can fall under spam rules (Apple 4.3, Google's spam policy).
