# Working with an AI app builder

For founders who build the first version themselves with Lovable or a similar tool. Load this in step 7 when the route is a builder or a no-code platform.

Written in December 2026. Product details are examples from Lovable's documentation. Builders change and differ in names and limits, so open the documentation of the one in use before repeating a detail.

## Before the first prompt

1. **Have the one-page scope ready.** The builder fills every gap in a description with a guess, and each wrong guess costs credits to undo.
2. **Open the accounts in the company's name.** The builder workspace, the GitHub organisation, the domain. A prototype built on a private account becomes a transfer problem the day it has users.
3. **Decide the data region now.** In Lovable the region of the built-in backend is chosen when the backend is switched on and cannot be changed later. For customers in the EU choose Europe.
4. **Check the way out.** Code: is there a sync with a repository you own? Data: how do you download the database, the uploaded files and the user accounts? Write the answers into `build-route.md` before building.

## The first prompt

Generate it from the scope, so that the prompt and the scope say the same thing:

```bash
python3 scripts/cookbook_tool.py run app-from-an-ai-builder person="..." problem="..." path="..." data="..." out="..." done="..."
```

What makes it work:

- one user, one path, numbered steps;
- made-up sample data, at least ten items, so that screens are not empty;
- the "not in this version" list written as "do not add";
- a test for "done" that a person can check by clicking;
- a request for a plan and a list of unconfirmed assumptions before any code.

Read the plan. Cross out what you did not order. Then let it build.

## Rules of work

These follow Lovable's own best-practice guide and the cookbook, in our words.

1. **Start with one screen and sample data, no sign-in.** Add the database when data has to survive a refresh or be shared between users. Add sign-in when users need their own data. Add payments when people already complete the path.
2. **One change per prompt.** Say where, what should happen and what must not change. If a prompt needs "and" more than twice, split it.
3. **After every change, click the whole path from the start.** Things that worked break quietly.
4. **Bookmark each version that works.** In Lovable, going back restores the code but not the data in the database.
5. **Use the planning mode for anything larger than a tweak.** It reads the project and proposes a plan before writing code.
6. **Stop repeating a failed fix.** If the same fix fails a third time, ask the tool to find the cause without writing code. Each attempt uses credits.
7. **Keep project instructions up to date.** One page: what the product is, the path, the roles, design guidance, mistakes not to repeat. The tool reads it in every session. After each session add two sentences: what works now, what comes next.
8. **Never paste a key into a prompt as text to keep in code.** A key is a password to another service. Builders have a separate place for secrets. Code that runs in the browser can be read by anyone.
9. **Test as a stranger.** Every button, every form with wrong input, on a phone, in an empty account.

## When a prototype stops being one

The line: the first real person who leaves real data. From then on the founder answers for who can see it, whether a backup exists and what customers are told after an outage.

Before that moment:

- Run the builder's own security scan and fix what it calls critical. Lovable's automatic checks look at database access rules and vulnerable packages, and its deeper checks read the code for sign-in, permissions, private data, keys, user input and payments.
- Do the two-account test by hand: create two users, add data as the first, try to open it as the second and without signing in, and change the identifier in the address by one. If the second user sees the data, the launch waits.
- Pay an experienced developer to review sign-in, permissions and payments. The builder's documentation says plainly that its checks cannot replace a full review and that the owner stays responsible.
- Then run `launch-readiness`. It covers the review, backups, accounts and the plan for a bad day.

Put the trigger and the money for the review into the scope from the start. A review that is "for later" is a review that happens after the first incident.

## What a builder is a poor fit for without a technical person

- Data about health, finances or children.
- Many companies' data side by side in one product.
- Payments with your own billing logic, as opposed to a hosted payment page.
- A system that a customer's daily work depends on.

For these, a builder can still produce the demo. The product needs someone who has built such things before.

## Leaving the builder

Check this once at the start and once before real users.

| What | How it leaves (Lovable as the example; confirm in its documentation) | What to do |
|---|---|---|
| Code | Two-way sync with GitHub, or a download of the codebase, depending on the plan. | Connect the company's GitHub organisation. Do not delete or transfer the repository without reconnecting. |
| Database | Export the database and restore it in your own Supabase or another Postgres host. There is no one-step move. | Try an export while the data is still made up. |
| Uploaded files | Moved separately from the database. | List where files live and how to copy them. |
| User accounts and sign-in | Set up again at the new home. | Expect users to confirm their email or reset a password. |
| Secrets | Entered again by hand. | Keep a list of which services have keys, never the keys themselves. |
| Domain | Stays with whoever registered it. | Register it in the company's name. See `domain-and-email`. |

No-code platforms differ. The cookbook notes that an app built in Bubble cannot be exported as code, so leaving means building again from the description. Decide before starting whether that is acceptable for a test.

## Counting the cost

- The subscription, per month.
- Credits: building uses them, and in Lovable running the backend and AI features of a live app uses them too.
- A domain and email on it.
- The review before real users.
- The founder's evenings.

If the monthly total passes what a freelancer would charge to maintain ordinary code, it is time to compare routes again.

## Worked example (made up)

Two co-founders spend a weekend on an app for booking training rooms. On Monday they show it to four trainers with made-up data. Three ask the same thing: will the venue see that a trainer has cancelled? That feature was not in the plan. They add it before sign-in and payments. Only when two trainers ask "when can I start" do they order a security review and choose the data region for the real backend.
