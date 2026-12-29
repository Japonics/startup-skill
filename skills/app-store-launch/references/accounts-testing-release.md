# Accounts, tests, release and what comes after

Numbers of testers, days and minimum levels are store rules that change and are left out here. Open the linked page before you use a point, and note page and day in the report.

## 1. Which account

| | Person | Organisation |
|---|---|---|
| Apple | Natural persons and sole traders. The **personal legal name** is shown as seller | A legal entity. Needs a D-U-N-S number, authority to sign, a work email and a public website on the organisation's domain. No trade names or branches ([enrolment](https://developer.apple.com/programs/enroll/)) |
| Google | Legal name, country, email public. Full address too if you earn money in the app | Legal name, D-U-N-S number, address, email, phone public. Website needed ([account types](https://support.google.com/googleplay/android-developer/answer/13634885), [public data](https://support.google.com/googleplay/android-developer/answer/13628312)) |
| New Google accounts | **Test phase before production**, see section 3 | Not subject to it |
| Forbidden for persons | Apple: apps in highly regulated fields or with sensitive data come from the legal entity that offers the service (5.1.1(ix)). VPN apps too (5.4) | Google: financial products, health and medical apps, VPN and government apps need an organisation account |

Recommendation: if a company exists or will exist within weeks, open organisation accounts in its name. Moving an app later is possible but costs time and contracts. If the company does not exist yet: `company-formation`.

Steps that take calendar time, so start them on day one:

1. **D-U-N-S number.** Free for this purpose. Look first whether the company already has one. Name and address must match the register exactly ([Apple's page](https://developer.apple.com/help/account/membership/D-U-N-S/)). Allow days at Apple, up to weeks at Google.
2. **Identity check** of the person who signs, with documents. Two-factor sign-in on a phone the founder controls.
3. **Bank and tax details** and the paid-apps agreement, before the first purchase can be tested.
4. **EU trader status** at both stores: `law-and-countries.md`, section 1.
5. **Roles.** The founder is the account holder. Agencies get a role with an end date. Nobody shares a password.

**Android outside Play too.** Google now verifies the identity behind Android apps on certified devices, whatever the way they are installed. It starts country by country: the list is on the [page](https://developer.android.com/developer-verification). Apps on Play are mostly registered automatically: look at the Play Console home page.

## 2. Build requirements

- **Apple:** a current Xcode and system kit is required for uploads. Read the number on [upcoming requirements](https://developer.apple.com/support/upcoming-requirements/).
- **Google:** a minimum target API level for new apps and updates, and a lower one for existing apps to stay visible on new phones. Read it on the [target level page](https://support.google.com/googleplay/android-developer/answer/11926878), and all dates on the [deadlines page](https://support.google.com/googleplay/android-developer/table/12921780). Then run the scan with `--android-target`.
- **Signing.** Use the store's key service at Google and keep the upload key with a second person. Never the debug key.
- **Encryption questions at Apple.** The key `ITSAppUsesNonExemptEncryption` answers them once. Work it out:
  1. Only the system's own encryption and HTTPS? Usually exempt, so `NO`.
  2. A standard algorithm in your own library, outside the system? Follow the questionnaire: documents may be needed, and **for France a declaration** ([documentation table](https://developer.apple.com/help/app-store-connect/reference/app-information/export-compliance-documentation-for-encryption)).
  3. Own or unpublished algorithm, or encryption as the product (messenger, VPN, vault)? A lawyer for export control, before the upload. Apple puts liability for a wrong exemption on you ([overview](https://developer.apple.com/help/app-store-connect/manage-app-information/overview-of-export-compliance/)). EU export rules on dual-use goods are a separate question for the same lawyer.

## 3. Tests

| Stage | Apple | Google |
|---|---|---|
| Own team | TestFlight internal, up to 100 people | Internal test, up to 100 people, ready in minutes |
| Outside people | TestFlight external, up to 10,000. The first build of a version is reviewed. A build lives 90 days | Closed test by list, then open test |
| Gate | none | **Newer personal accounts:** a closed test with a minimum number of people who stay opted in for a minimum number of days without a break, then an application with questions. Read both numbers and which accounts are covered ([rule](https://support.google.com/googleplay/android-developer/answer/14151465)) |

For the gate: ask many more people than the minimum, because some leave and the count must not fall below the limit. Choose people from the target group, not a paid tester service: the application asks what you learned and changed. Write down each piece of feedback and the change.

Testers' emails are personal data. Say what they are for and delete the list afterwards. Apple 2.2 forbids paying testers in TestFlight.

**Test on real phones:** the oldest supported system and a current one, small screen, largest text size, screen reader, no network, slow network, each permission refused, phone language of each market, clean install, update from the previous version, purchase, restore, cancel, account deletion.

Google runs automatic tests on uploads and shows a [pre-launch report](https://support.google.com/googleplay/android-developer/answer/9842757). Read crashes and accessibility findings before you send the build.

## 4. Release plan

1. **Back-end first.** The server serves the new and the old version before the app goes out.
2. **Submit with manual release** at Apple and managed publishing at Google, so that approval and launch are two events. Never announce a date that depends on a review. Plan for one refusal.
3. **First version:** nobody can phase it. Google's staged rollout is only for updates. Use the test tracks or few countries as the brake.
4. **Updates in steps.** Apple's phased release runs 7 days for automatic updates. Everyone can still fetch the update by hand ([page](https://developer.apple.com/help/app-store-connect/update-your-app/release-a-version-update-in-phases/)). Google: you choose the percentage and raise it yourself ([page](https://support.google.com/googleplay/android-developer/answer/6346149)). Hold each step at least a day and look at crashes, support and reviews.
5. **Not on a Friday,** and not before the store's holiday period without asking whether review runs.

## 5. There is no undo

An installed version stays installed. Say this before the first release.

| | What you can do | What you cannot |
|---|---|---|
| Apple | Pause the phased release. Send a fixed build with a higher number. Ask for a faster review in a true emergency. Take the app off sale | Bring people back to the old version |
| Google | Halt a staged rollout. Halt a full release: new people then get the previous full version ([page](https://support.google.com/googleplay/android-developer/answer/16285429)). Not for the first release of a track, nor if the earlier one breaks a policy | Downgrade people who already updated |

So build the brakes into the product: switches on the server for each new feature, a server that tolerates old versions, a message "please update" for broken versions, and database changes that the old version survives. Taking an app off sale does not remove it from phones.

Updating script code without a review (Expo, Capacitor and similar): Apple 2.5.2 bars downloaded code that changes what the app does. Google does not let an app update itself outside Play, and exempts interpreted code only as far as it cannot break its policies ([page](https://support.google.com/googleplay/android-developer/answer/16559646)). Rule: repairs yes, new features and new data collection no.

## 6. After the release

- **Crashes:** a crash tool or the stores' own reports. Decide who looks, when, and at which level the rollout stops. High crash and freeze rates make an app less visible on Play: read the current levels at [Android vitals](https://support.google.com/googleplay/android-developer/answer/9844486). A crash tool is a recipient of data: put it on the data map.
- **Reviews:** answer the ones with a problem, politely, without personal data. Details in `listing-and-ratings.md`.
- **Mail from the stores:** goes to an inbox that two people read. Missed deadlines remove apps.
- **Yearly:** membership, target level, system kit, certificates, declarations, privacy answers, company address in both consoles.
- **New library or new data field:** privacy forms and policy change in the same release. Make it a line in the release checklist.
- **Incident:** a hole in an app cannot be patched on phones that do not update. Plan in `incident-and-breach-response`, duties for products with digital elements in `cyber-resilience-act`.
