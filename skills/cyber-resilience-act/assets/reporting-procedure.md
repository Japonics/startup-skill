Status: draft. Not reviewed by a lawyer. Do not publish, sign or file before review.

# Reporting procedure under Art. 14: [company]

One page to use at three in the morning. Print it. Start of the duty: [date in Art. 71(2), read on (page) on (day)].

## Ready before anything happens

| Item | Value | Checked on |
|---|---|---|
| Decides, stand-in | [name, phone], [name, phone] | |
| Main establishment, coordinating CSIRT | [country, CSIRT], because [where security decisions are taken] | |
| EU Login with second factor (personal accounts; register the company on the platform only when you notify) | [person 1], [person 2] | |
| Platform | https://portal.cra-srp.enisa.europa.eu/ | |
| CSIRT contact if the platform is down | | |
| Lawyer, insurer, main customers with notice clauses | | |
| Product list with versions and countries | [file] | |
| Way to reach all users | [in app, email, status page] | |

## Step 1. Write down the time

Learned of it: [date, hour, time zone], from [source]. A first check follows at once, not on the next working day.

## Step 2. Two questions

**A. Exploited vulnerability?** Is there reliable evidence that someone used a vulnerability contained in our product, in a system without the owner's permission?

**B. Severe incident?** Did, or can, an incident harm the product's ability to protect sensitive or important data or functions, or bring malicious code into the product or users' systems? Think of the server part, build and update path.

- Reasonably certain of A or B: aware since [date, hour]. Go on.
- Neither: record why, next look at [time]. Handle as a normal vulnerability.
- Unsure and it cannot be cleared in a few hours: call the lawyer, and lean towards the early warning. It may be short.

## Step 3. Clock

| Report | Due | Filed at | By |
|---|---|---|---|
| Early warning | aware + 24 h = | | |
| Notification (from awareness, whatever the counter on the platform shows) | aware + 72 h = | | |
| Final, exploited vulnerability | fix or workaround available + 14 days = | | |
| Final, severe incident | 72 h notification + 1 month = | | |
| GDPR, personal data affected | 72 h, separate authority | | |
| Customers under contract | [hours] | | |

`incident-and-breach-response` has a script that computes these.

## Step 4. Texts

**Early warning.** Product [name, versions]. [Actively exploited vulnerability | severe incident]. Aware since [time]. Available in [member states]. Suspected cause: [unlawful or malicious act: yes, no, unknown]. Details follow.

**Notification.** What the product does. Nature of the vulnerability and of the exploit, or of the incident. First assessment: how many users, what harm. What we did. What users can do now. How sensitive this information is: [level, reason]. No customer names, no working exploit unless asked.

**Final report.** Full description, severity and impact. Cause. Who exploited it, if known. The update or measure, version and date. What stays open.

**Users.** "On [date] we learned of a security problem in [product, versions]. [What can happen to you.] Please [action] now. [What we have done.] Questions: [address read by people]. We will write again by [date]." Check with the CSIRT if you want to hold it back.

## Step 5. After

Keep all confirmations and screenshots. Check the final report date in two calendars. Within two weeks: cause, what we change in the product, in the risk assessment and on this page.

Exercise: once a year, invented case, stopwatch, without filing anything on the real platform.
