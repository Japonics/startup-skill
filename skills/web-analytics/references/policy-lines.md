# Lines for the privacy policy and the cookie policy

Load this in workflow step 6. These are drafts to adapt, written in English. Translate them into the language of the policy. They have not been reviewed by a lawyer. Before use, put the line "Status: draft. Not reviewed by a lawyer. Do not publish, sign or file before review." on top of the insert. Fill every bracket from the plan. If a bracket cannot be filled, the setup is not finished.

GDPR Art. 13 asks, among other things, for the purposes and legal basis (13(1)(c)), the legitimate interest relied on (13(1)(d)), the recipients (13(1)(e)), transfers outside the EEA (13(1)(f)), the storage period (13(2)(a)) and the rights, including the right to object (13(2)(b)). Each draft covers those points for analytics only. The rest of the policy is the job of `privacy-policy`.

## A. Cookieless tool (path A)

**Privacy policy, section on statistics**

> **Website statistics.** We count visits to this website to understand which pages are read and where visitors come from, so that we can improve the site. We use [tool], provided by [legal entity and country, as named in its contract], which acts as our processor.
>
> The tool does not use cookies and stores nothing on your device. For each page view it processes the page address, the referring site, the browser and operating system type, the device type and an approximate location (country, region, city). To count unique visits within one day it briefly processes your IP address and browser identifier to create an identifier that changes every 24 hours. According to the provider, IP addresses are not stored and visitors cannot be recognised from one day to the next or across websites.
>
> Legal basis: our legitimate interest in knowing how the website is used and improving it (GDPR Art. 6(1)(f)). You can object at any time by writing to [address]. [Add if offered: You can also exclude your browser from the statistics by (method).]
>
> The data is stored [in the European Union] and kept [period, or "in aggregated form, without identifiers, for as long as we run the website"]. It is not used for advertising and not combined with other data about you.

**Cookie policy or cookie table**

> Statistics: [tool, provider]. No cookies or similar technologies are used for statistics on this website.

Check before using: that the provider's current data policy still says what the draft says, that your configuration matches it (no custom properties with personal data), and that the country of your visitors does not ask for more.

## B. Cookie-based tool with consent (path B), for example Google Analytics 4

**Privacy policy, section on statistics**

> **Website statistics (with your consent).** If you agree in the cookie settings, we use [Google Analytics 4], provided by [Google Ireland Limited], to measure how the website is used [and to assess our advertising on Google]. The tool sets cookies on your device ([names, for example _ga and _ga_<id>]) that contain a random identifier and recognise your browser on later visits.
>
> Data processed: pages viewed, time and duration of visits, the referring site, approximate location, device and browser data, and interactions such as clicks on [the main button] and forms sent. [State the settings chosen: Google signals off, granular location and device data off.]
>
> Legal basis: your consent (GDPR Art. 6(1)(a)) and, for the cookies, [the national provision implementing Art. 5(3) of Directive 2002/58/EC, for example Art. 399 of the Polish Electronic Communications Law or § 25(1) TDDDG]. You can withdraw consent at any time in the [cookie settings link]. Withdrawal does not affect processing before it.
>
> Recipient and transfers: Google Ireland Limited acts as our processor. Data may be processed by Google LLC in the United States, which is certified under the EU-US Data Privacy Framework (Commission Implementing Decision (EU) 2023/1795). [Confirm the certification on the framework's list on the day you publish.]
>
> Retention: event and user data is deleted after [period set in the tool]. Cookies expire after [period shown in your browser test].

**Cookie table row**

| Name | Provider | Purpose | Type | Expires | Needs consent |
|---|---|---|---|---|---|
| [_ga] | [Google] | distinguishes visitors for statistics | first-party cookie | [from your browser test] | yes |
| [_ga_<id>] | [Google] | keeps the session state for statistics | first-party cookie | [from your browser test] | yes |

Take names and lifetimes from your own browser test, not from this table. They change.

## C. Product analytics inside the app

> **Product analytics.** When you use [product], we record events such as [signing up, creating a first (object), paying] to understand where the product is hard to use and to improve it. We use [tool], provided by [legal entity named in your contract], hosted in [city, country].
>
> [Variant 1, cookieless:] Events are counted without cookies and without an identifier stored in your browser, and are not linked to your account.
> [Variant 2, linked to the account:] Events are linked to your account identifier so that we can see, for example, whether a new user completes setup. We do not record what you type into fields.
>
> Legal basis: [our legitimate interest in improving the product (Art. 6(1)(f)); you can object by (method)] [or: your consent (Art. 6(1)(a)), which you can withdraw in (settings)].
>
> [If session replay is on:] With your consent we record sessions to see where the interface causes problems. Text and form fields are masked before the recording leaves your browser.
>
> Retention: [period]. Recipients: [provider] as our processor.

The choice between legitimate interests and consent for variant 2 depends on what is stored on the device and on the product. Leave both options marked and send the question to a lawyer if the product handles health, financial or children's data.

## D. United Kingdom statistics exception

When relying on PECR Schedule A1 para 5 for UK visitors, the information and the objection route are conditions of the exception, not courtesy. Add:

> We store and read a small amount of information on your device for one purpose only: to collect statistics about how this website is used so that we can improve it. We do not share it except with [provider], which helps us produce the statistics. You can object at any time, free of charge, by [one-click link or setting].

Put the objection control where it can be found from every page, for example in the footer.

## E. France, CNIL exemption

When relying on CNIL's exemption, state that the measurement is for the site's own audience statistics only, that the data is anonymous and not combined with other data, the tracker lifetime (13 months at most recommended), the retention (25 months at most recommended), and how to object. Keep a short note in `startup/legal/` listing how the configuration meets each condition.

## Where the lines go

- Privacy policy: in the section that lists purposes, next to "contact form" and "newsletter".
- Cookie policy or table: one row per stored item, or the single sentence in draft A.
- Record of processing (GDPR Art. 30), if the founder keeps one: one entry, "website statistics".
- Processor list: add the provider.

After inserting, run `legal-docs-audit` or reread the whole policy once: an old sentence such as "we use Google Analytics" left in another section contradicts the new one.
