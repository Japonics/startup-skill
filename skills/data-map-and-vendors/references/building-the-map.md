# Building the data map

Load in step 1 and 2. The map answers seven questions for every field: what, about whom, why, where it comes in, where it is kept, who sees it, when it goes. Privacy policies fail because someone guessed one of these.

## 1. Four sources, in this order

| Source | What it shows | What it misses |
|---|---|---|
| Database schema, migrations, models | every stored column, including the forgotten ones | free text and JSON columns: look at keys, not at values |
| Forms and API inputs | what is asked for, required or optional | hidden fields, address parameters, headers |
| Network recording of real use | what leaves for other companies | server-side sending |
| The founder and the invoices | tools used outside the code | what the founder has forgotten: compare with the company card statement |

Where to look by framework: `schema.prisma`, `drizzle/`, `migrations/`, `models.py`, `app/models/`, `db/schema.rb`, `*.entity.ts`, `supabase/migrations/`, `firestore.rules`, Zod or Pydantic input schemas. In a no-code product: the table view, the form builder's field list, the automation list.

Read schemas and field names. Do not open rows with people in them. If a sample is needed, ask the founder to paste one record with the values replaced.

## 2. Data nobody lists

Go through this list aloud with the founder. Most maps gain five to ten rows here.

- IP address, browser type and time in server, CDN, firewall and authentication logs
- campaign parameters and referrer saved with a sign-up; an email address or a token inside a link, which then travels to analytics and error tracking
- error reports: request body, form contents, user id, breadcrumbs of clicks
- AI features: prompts, attached records, answers, embeddings, traces in an observability tool
- uploads: author names and location inside documents and photographs
- email: a copy of every message in the sending service; opens and clicks; replies in a shared mailbox
- chat notifications and spreadsheets that receive each new sign-up
- support tickets with screenshots of other people's data
- exports on laptops, test databases filled from production, old backups
- consent records, suppression lists, accepted terms
- people who are not users: invited colleagues, contacts in an imported list, people named in documents or messages, reviewers, applicants for a job
- data the product works out: scores, segments, predicted interests. An inference about a person is personal data too
- on the phone: permissions, push token, advertising id, data collected by the software kits inside the app

## 3. Record the network

1. Open a private window, developer tools, Network, "Preserve log". Log out first: a HAR contains cookies and form contents.
2. Load the home page and wait. Everything contacted now is contacted for every visitor before any choice.
3. Accept in the banner, submit a form with invented data, open the page with the map, video, chat and checkout. Record each separately.
4. Save as HAR and run `python3 scripts/vendor_scan.py --har home.har --site example.eu`.
5. Delete the HAR when the work is done. Do not commit it.

For a phone app, the equivalent is a list of the software kits in the build files plus the store's own data declaration: Google Play requires the declaration to cover data collected by third-party kits, so it must match the map.

## 4. Fill the table

One row per field or per small group of fields that share all seven answers. Split a group as soon as one answer differs: an email address used for login and for a newsletter is two rows, because purpose, basis and deletion differ.

- **Why** is one concrete action: "send the invoice", not "improve services". If two people in the company give different answers, write both and settle it.
- **Who sees it** lists roles in the company, other users of the product, and vendors by their register number.
- **Where** names the system and region, not "the cloud".
- **How long** is a period or an event plus what carries it out: job name, setting, or "nobody deletes it", which is the honest answer in most young products.
- **Evidence**: `code` with file and line, `network`, `setting`, `contract`, `founder`, `assumed`. An `assumed` row is a gap.

## 5. Check that the map is whole

- Take one person through the product from first visit to deleted account. Every step touches a row.
- Every table with a person's id appears. Every form input appears. Every vendor in the register receives at least one row, and every row that leaves the company names a vendor.
- Ask: "Someone writes: send me everything you have about me. Which systems do you open?" A system named now that is not on the map is a missing row.
- Ask: "Which of these would you not want to see in a newspaper with your name?" Those rows get the first look in step 3.
