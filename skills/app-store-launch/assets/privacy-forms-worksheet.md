# Privacy answers for both stores: [app], version [x.y.z]

Status: draft. Not reviewed by a lawyer. Do not publish or submit before review.

One row for each kind of data. "Map row" is the number in the data map (`startup/legal/data-map.md` or where the founder keeps it), "Vendor" the row in the vendor register. A row without a map row is not finished: correct the map first.

## 1. Data

| Data, in our words | Map row | Vendor or own server | Leaves the phone? Kept longer than the request? | Apple: type | Apple: linked, tracking, purposes | Google: type | Google: collected, shared, ephemeral | Google: required or optional, purposes | Same in policy? Section |
|---|---|---|---|---|---|---|---|---|---|
| Email for the account | E1 | own server; V1 | yes, yes | Contact Info: Email Address | linked; no; App Functionality | Personal info: Email address | collected; not shared (processor) | required; Account management | yes, 2 |
| Text typed to the assistant | E4 | V3, AI company | yes, [30 days at the vendor] | User Content: Other User Content | linked; no; App Functionality | [Messages or App activity: choose by content] | collected; [shared: check whether V3 is a processor] | optional; App functionality | no: add V3 |
| Crash report | E9 | V5 | yes, yes | Diagnostics: Crash Data | [linked if a user ID is attached] | App info and performance: Crash logs | collected; not shared (processor) | [ ] | |

The three rows are examples. Delete them.

## 2. Libraries

| Library, version, system | What it sends with our settings | Maker's page, date read | Setting changed | Waits for consent? | Own privacy manifest? |
|---|---|---|---|---|---|

## 3. Answers for the whole app

| Question | Answer | Proof |
|---|---|---|
| Apple: tracking in Apple's sense? | | settings of each library |
| Apple: manifest and form say the same? | | Xcode privacy report of [date] |
| Google: all data encrypted in transit? | | recording, no plain http |
| Google: can people ask for deletion? Link | | tested on [date] |
| Google: advertising ID used? Ads? | | merged manifest |
| Google: health, finance, news and other declarations | | |
| Privacy policy opens without log-in, in the app and the store | | |

## 4. Permissions

| Permission or key | Feature | Text shown, per language | Asked when | After "no" | Declaration needed |
|---|---|---|---|---|---|

## 5. Hosts seen in the recording

| Host | Whose | Before a choice was made? | Map row |
|---|---|---|---|

## 6. Differences to settle

| Where | Form says | Policy says | App does | Who corrects what |
|---|---|---|---|---|

## 7. For the lawyer

- Legal basis and consent for each library that reads the phone: [rows]
- AI company as processor or on its own account: [rows]
- [ ]

Answers entered on [date] by [name]. Copy of both forms kept in: [folder].
