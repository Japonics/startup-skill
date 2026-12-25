# The first hours, by situation

Load this in step 2 of the live mode. Find the situation, give the founder its first three actions, then work down. Every action goes into the log with a time.

## The order that holds for all of them

1. **Name one person who decides.** With two founders: one contains, one writes the log and talks to people. Alone: contain first, then write five lines.
2. **Save the evidence that disappears.** Logs with short retention, open sessions, the message from the attacker, the list of who has access. A screenshot with the clock visible takes ten seconds.
3. **Contain, in the way that destroys least.** Revoke, disable, block, isolate. Do not delete, reinstall or restore yet.
4. **Write the time of awareness.** When did somebody in the company become reasonably certain that data or the service was compromised? That moment starts the legal clocks.
5. **Call the people who need lead time:** the lawyer, the insurer (many policies want a call before you hire anyone), the provider's security contact.
6. **Then investigate:** which data, whose, how many, since when, is it over.

Save evidence before containing only if it takes a minute. When data is flowing out right now, containment comes first.

**Move the conversation out of the compromised system.** If mail or chat may be read by the attacker, use phone calls and a fresh group elsewhere. Do not announce there that you noticed.

## What not to do

| Do not | Because |
|---|---|
| Delete the leaked file, the commit, the infected machine or the account at once | you lose the proof of what was reachable and since when |
| Restore a backup over the damaged system | it overwrites the traces, and an old hole comes back with the old data |
| Switch an infected computer off as a reflex | traces in memory disappear. The French assistance service advises to disconnect the network instead, and to stop the machine only while encryption is still running, if possible by hibernation |
| Log in with an administrator account on a compromised machine | the attacker may be collecting exactly that |
| Write to the attacker, threaten or pay | see `references/ransomware-and-crime.md` |
| Test the leak by downloading other people's data yourself | you create a second access and more copies. Use two test accounts |
| Paste logs with personal data or keys into an AI tool | that can be a second leak. Remove names, tokens and addresses first |

## A key or password in a repository, chat or screenshot

1. **Revoke or rotate the key at the provider now.** GitHub says the same: revoke first. Deleting the file, or making the repository private, does not help, because copies exist.
2. If stopping the key stops the product: create a new key, deploy it, then revoke the old one, in minutes, not days. If there are signs of abuse, revoke at once and accept the downtime.
3. Open the provider's access log for the whole time since the key was first exposed, not since you noticed. Look for unknown addresses, new users, new keys, large downloads, cost jumps.
4. What could the key reach? If personal data: treat it as a possible breach and go to the risk assessment. No sign of use in complete logs is evidence. No logs is not.
5. History: after rotation, rewriting is usually not needed. It is needed when the repository contains data that cannot be rotated, such as personal data.

## The order for rotating secrets

Work from the top, because each level can reset the ones below it. Change them from a clean device.

1. Email and identity provider of the administrators: password, second factor, all sessions ended, forwarding rules and connected apps checked
2. Domain registrar and DNS
3. Cloud and hosting root accounts, then all other cloud users and keys
4. Repository, CI/CD and package registry: tokens, deploy keys, runner secrets, webhooks
5. Password manager, if its account or a device with it was touched
6. Database users, storage keys, encryption keys (plan re-encryption, do not only swap the key)
7. Payment provider, mail sender, AI provider, analytics: keys and webhook secrets
8. The product's own secrets: session signing key (this logs everyone out), OAuth client secrets, service tokens
9. Customers' API keys and passwords, together with the message to them

After each step look for doors the attacker left open: new administrators, new keys, new forwarding rules, new OAuth grants, new scheduled jobs.

## An email or file went to the wrong person

1. Recall it if the system can, and stop the rest of the batch.
2. Write to the recipient at once: sent by mistake, please do not read or pass on, delete it and confirm in writing. To several people: BCC, or you leak again.
3. Save the message, the list of recipients and the replies.
4. Which data, how many people, who received it? One known business partner who confirms deletion is a different case from fifty strangers. EDPB examples 13 to 16 cover this.
5. Addresses in CC instead of BCC: the breach is the list. What membership reveals decides the risk: a newsletter about cycling is not a patient group.

## A lost or stolen laptop or phone

1. Lock and wipe remotely if you can, after noting its last contact. End its sessions in every account.
2. Was the disk encrypted, was the device switched off or only asleep, was the password strong? A device in standby may be readable.
3. What was on it that exists nowhere else? A lost only copy is a breach of availability even when encrypted.
4. Theft: report to the police and keep the number, the insurer asks for it.

Encrypted, key safe, copy exists: usually record only (EDPB example 10). Not encrypted: usually authority and people (example 11).

## Data deleted or overwritten

1. Stop everything that writes: jobs, deployments, the person who is trying to repair it.
2. Copy the current state before restoring. Restore into a new place, compare, then switch.
3. Ask the provider about snapshots and point-in-time recovery now: they expire.
4. How long will people be without data they need, and what is lost for good? Loss counts as a breach (Art. 4(12)). So does being out of reach for a time, if people feel it.

## A break-in: mailbox, cloud, admin panel

1. End all sessions, then change the password and the second factor, then remove unknown devices, apps and forwarding rules. A new password alone leaves sessions alive.
2. Export the sign-in and audit logs for the longest period available. Some plans keep only days.
3. For a mailbox: what is in it? Years of attachments with contracts, IDs and salaries. Search it by keyword, estimate the people. EDPB example 18 ends with telling everybody concerned.
4. Check payments and changed bank details, and warn customers of false invoices if someone could write as you.
5. If the product was entered: which records did this access reach. Without logs, assume all that it could reach.

## Ransomware

Load `references/ransomware-and-crime.md`. First three actions: disconnect affected machines and the backups from the network, keep them running, photograph the message.

## A vendor reports a breach

1. Note when the vendor's message arrived and when somebody read it. In principle you are aware once your processor has told you (EDPB Guidelines 9/2022, para 44), so your 72 hours run even if the vendor says "we are still investigating".
2. Answer the same day with questions: which of our data, which period, how many people, encrypted or not, over or not, what do we do on our side, when is the next update, who is the contact.
3. Do your own part: rotate the keys the vendor held, end its access, look for abuse on your side.
4. You notify, not the vendor, for data you control. If you are yourself a processor, pass it to your customers today.
5. Copy the promises of the vendor contract into the log. Claims come later.

The same questions when you learn of it from the news: you are not aware yet, but you must ask now. A short investigation is allowed, waiting is not.

## The AI feature showed one customer's data to another

1. **Switch the feature off** or cut it back to one tenant at a time. A prompt change is not a fix: the model must not receive other tenants' data at all.
2. Save the conversation, the retrieved documents, the tool calls, the cache keys and the version. Limit who can open them.
3. Find the path: retrieval index without a tenant filter, shared cache, shared conversation memory, a tool with an administrator key, data in the training or fine-tuning set, prompt injection by a document.
4. Search the stored conversations of the whole period for the same pattern. One reported case is rarely the only one. If you do not store them, say so: unknown counts as unknown.
5. Whose data was shown, to whom, was it copied? In a business product the data belongs to your customers, so you are the processor and they hear from you now, both the one whose data was shown and, separately, the one who saw it and must delete it.
6. If the AI provider trained on or kept the data, that is a second question: `data-processing-agreement` (references/ai-tools-and-customer-data.md) and `ai-act-check`.

An answer that is invented is not a leak. Check whether the text matches a real record before you tell anybody whose data it is.

## A stranger reports a hole

Thank them the same day, confirm the hole with test accounts, close it, and ask in writing what they opened, what they kept and that they delete it. Good faith or not, their access to real personal data is an access: assess it. A demand for money for silence is extortion: police and lawyer.

## An employee or contractor took data

Cut the access, export the logs, change shared secrets. Do not search a private device or a private mailbox: a lawyer for employment law first. The EDPB's example 8 (a leaver copied customer contacts): the authority is told, the customers need not be, but it can be wise.
