# The store page, search and ratings

Load this for step 8. Open the linked page before you use a point, and note page and day in the report. Lengths are in `scripts/listing_limits.json` with source and date. Do not recite them from memory.

## 1. What each field does

| Field | Apple | Google |
|---|---|---|
| Name or title | Searched. The word people look for next to the brand | Searched |
| Subtitle or short description | Searched. The benefit in few words, not the name again | Shown first. One sentence: who, what |
| Keywords | A hidden field, counted in bytes: letters with accents take two | None. Write naturally |
| Description | Apple does not name it among the search fields. Decides the last doubt | Used by the store: keep natural, no lists of words |
| Promotional text | No effect on search. Can change without a version | None |
| What's new | What changed for the user | same |

Apple names what counts for search: name, subtitle, keywords, category, and what people do ([page](https://developer.apple.com/app-store/search/)). No one outside knows the weights. Do not promise a rank.

## 2. Words

1. Collect ten phrases from interviews, support mail and store suggestions. Not from the founder's head.
2. Each phrase once, across name, subtitle and keywords. Singular is enough at Apple. No category names, no "app", no spaces after commas.
3. **Never:** other people's brands, names of persons, "best", "number one", prices, "free" in names, words that do not fit. At Google also no emojis, no capitals for effect, no praise without a source ([metadata](https://support.google.com/googleplay/android-developer/answer/9898842)). At Apple no names of other platforms (2.3.10).
4. Write each language natively. A Polish list of words is not a translated English one. Read by a native speaker before it goes out.
5. Run `listing_check.py`.

## 3. Description that holds up

Order: what it does for whom (first two lines are seen without a tap); the main task in three to five sentences; what costs money and how it renews; what it needs (account, network, device); what it does not do, if people expect it; contact, terms, privacy.

Every sentence must be true today, for the version submitted. For numbers, comparisons, "secure", "AI", health and green claims: `honest-marketing`. If something needs a purchase, say it (2.3.2).

## 4. Pictures

- The app in use with real screens (2.3.3), not only a title page. The first picture shows the main task.
- Invented people and data in the pictures, never those of customers.
- Everything shown must exist in the version. Paid parts are marked.
- Suitable for all ages, whatever the app's rating (2.3.8).
- Text on pictures short, large, translated. Rights for fonts, photos and device frames: `ip-and-open-source`.
- Sizes and number: read the current lists of [Apple](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications/) and [Google](https://support.google.com/googleplay/android-developer/answer/9866151).

## 5. Ratings and reviews

| Allowed | Not allowed |
|---|---|
| The system's rating prompt after a finished task | A prompt at start, after an error, or in the middle of a task |
| A link "Rate in the store" in the settings | A question first ("Do you like it?") that sends only happy people on |
| Asking all users the same way | Rewards, credits, unlocked functions for a review |
| Answering reviews with facts | Bought, swapped or written by the team, friends or an AI |

Apple shows the prompt at most three times in 365 days ([page](https://developer.apple.com/app-store/ratings-and-reviews/)), Google has a quota that it does not publish and says not to tie the prompt to a button ([page](https://developer.android.com/guide/playcore/in-app-review)). So never design a screen that depends on it.

False reviews are also banned by law, not only by the stores: Annex I of Directive 2005/29/EC, see `honest-marketing`. If a founder asks for them, refuse and offer the plan below.

**Honest plan for the first 30 days:** ask each pilot user personally whether they would write what they think, without a wish for stars and without a gift; prompt after the third finished task; answer every review with a problem within two working days; fix the top complaint, say so in the next version's notes.

Answer to a bad review: thank, name the problem in their words, say what happens and when, give an address. No personal data, no order numbers, no argument.

## 6. Measuring

Watch: page views, installs, first finished task, return after a week. By source. Installs alone say little. The consoles show the first two without a library in the app. Change one thing at a time. Both stores have tests for store pages: useful only with many visitors, otherwise the difference is chance.
