# Notes for the reviewer

In English. Apple's field is limited in bytes, see `listing_check.py --limits`. Put the user name and password only into the fields of the console, never into this file or a repository.

## Text

> **What the app does.** [App] helps [whom] to [main task]. It is made by [company, country].
>
> **How to test.** Sign in with the demo account in the sign-in fields. It has sample data and all paid features. No code by text message is needed. The account does not expire.
> 1. Open [tab]. You see [ ].
> 2. Tap [ ]. [Result].
> 3. For [feature that needs hardware or a place] see this video: [link].
>
> **Account deletion.** [Settings, Account, Delete account]. It deletes [ ] at once and [ ] within [n] days.
>
> **Purchases.** [Product names] are on [screen]. [They unlock digital features and use in-app purchase.] / [The app sells no digital content. Payments are for (physical service), guideline 3.1.3(e).] / [Organisations buy by contract, guideline 3.1.3(c).]
>
> **Permissions.** Location: [ ]. Camera: [ ]. Background mode [location]: starts when the user taps [ ], stops when [ ].
>
> **AI.** Texts typed in [screen] go to [company] after the user allows it on the screen shown before first use. "Report this answer" is under each answer.
>
> **User content.** Report and block: [path]. A person reads reports [when].
>
> **Sign-in.** [Google and Apple.] / [Only our own accounts, so 4.8 does not apply.]
>
> **New in this version.** [ ]
>
> Contact during review: [name, phone with country code, email], [hours and time zone].

Take out what does not apply. Never leave out a feature that the reviewer could miss.

## Demo account checklist

- [ ] Works after a clean install, today, from another country
- [ ] No text code, no company network, no expiry. A second account for each other role
- [ ] Invented content, enough to see each screen. No real customer data
- [ ] Paid features open. Deleting it does not break the review: keep a spare
- [ ] Same details in both consoles: App review information (Apple), App access (Google)
- [ ] An alarm if its log-in fails, as long as a version is under review
- [ ] Password changed after approval, unless the store needs it later
