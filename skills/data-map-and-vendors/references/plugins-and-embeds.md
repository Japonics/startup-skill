# Plug-ins, embeds and SDKs: what leaves on page load

Load in step 4. Any file fetched from another company's server gives that company the visitor's IP address, browser type and time, and often the page address as referrer. It happens before anyone clicks. Whether it also stores something on the device is the question of `cookie-consent`; whether it is needed at all is the question here.

The table shows typical behaviour. Confirm each with a recording of your own page, because vendors and settings change.

| Element | Leaves on load | Also | Lighter alternative, in order |
|---|---|---|---|
| Fonts from a font service | IP address, browser, possibly page | none needed for the text to show | host the files yourself; a system font |
| Script or style from a public CDN | the same | a changed file runs on your page | bundle it; if not possible, an integrity hash |
| Map | the same, plus position or search | may store data | image and link; load on click |
| Video | the same, plus preview image | storage on load or play | own preview image, player on click; own file. YouTube's privacy-enhanced domain only limits use for personalisation, the request still goes to Google. Vimeo's `dnt` parameter reduces tracking but some cookies remain |
| Social button, feed, post | the same, plus the network's cookies if the visitor is logged in | joint controllership | plain link; image of the post with the author's permission |
| Bot check | IP address, browser and connection signals | some set a cookie | hidden trap field, time check, rate limit; then a check without storage, only on the form page |
| Chat widget | the same, on every page | history across pages | contact link; load on click |
| Analytics | the same, plus address with parameters | often an id | server-side counts; self-hosting; strip parameters |
| Tag manager | itself little; whatever it loads, all | anyone with access can add a vendor | remove it if it carries one tag; restrict who can publish |
| Pixel | page, event, id, possibly hashed email | hashed email is still personal data | campaign link with parameters |
| Embedded form or booking page | the same; then every answer | form service keeps a copy | own form; load on click |
| Sign-in button | script contacts the provider on the login page | what comes back depends on the scope | redirect started by a click, no script; Apple's version lets the user hide the email address |
| Avatar by email hash | hash of the user's email, visitor's IP address | the hash can be tied to an address | initials |
| Review or trust widget | the same | storage | a quote as text with a link |
| Checkout script | device signals, often on every page | fraud prevention by the provider | load on the checkout page only, unless the provider's fraud check needs more: then write that down |
| Error tracking | page, browser, IP address, error | session replay if switched on | scrub in the browser before sending, no default personal data, EEA region. Sentry documents hooks for this |

German case to know: the Munich regional court (3 O 17493/20, 20 January 2022) found that a site passing a visitor's dynamic IP address to Google by loading fonts from its servers without consent infringed the visitor's rights, and rejected legitimate interest because the fonts could be used without a connection to Google's servers. One regional court, but the fix takes an hour.

## Click to load, in words

A box of the same size with your own preview image, the name of the company, one sentence ("The map comes from [company]. When you load it, your IP address and this page's address go there.") and a button. Nothing from the vendor before the click: no preview image, no preconnect, no script. A plain link beside it for those who refuse.

## Site builders and CMS plug-ins

Each plug-in is code by another author with access to the site's database. For every active one:

1. Does it send data out? Read its privacy section, then its readme's part on external services. WordPress.org's guidelines forbid contacting external servers without consent, with an exception for plug-ins that are an interface to a service; a plug-in from elsewhere follows no such rule.
2. Does it store data in the site's database: form entries, IP addresses of commenters or failed logins, order history? For how long? Many form plug-ins keep every entry until somebody deletes it.
3. Does it load something on every page, though used on one?
4. Does it hook into the export and erase tools of the CMS?
5. When was it last updated, and who owns it now?

Delete inactive plug-ins, not only deactivate them. Typical finds: a font loaded by the theme, a statistics module inside a "performance" plug-in, a security plug-in that sends IP addresses to its maker, a backup plug-in that copies everything to a personal cloud drive.

Shops: each app installed in a hosted shop sees customers and orders according to the permissions it was given. List the apps, their permissions and their makers. Remove those from past trials.

## Phone apps

- List every software kit in the build files; each can collect on its own from the first start, before your first screen.
- Start analytics, advertising and push kits after the choice, not in the start-up code.
- Ask for a permission when the user taps the function that needs it. The app must work without optional ones.
- The CNIL's recommendations for mobile apps set out who does what among publisher, developer and kit provider: useful for an agency contract.
- The declarations in the app stores and the map must say the same.

## AI features and agents

- The model provider receives the whole prompt, including records and earlier messages the code adds. Print one real request in development and read it.
- A tool the agent calls (search, browser, mail) is a further recipient of what the agent puts into the call.
- Access to a user's mail, calendar or drive: ask for the narrowest scope. Google's user data policy requires requesting only what current features need, not what future ones might, and disclosing the use in the privacy policy.
- Tracing tools and vector stores hold a second copy. Deleting the document must delete the embedding and the trace.
- Storage of requests at the provider depends on the account, endpoint and setting: read its data page, write the date.
