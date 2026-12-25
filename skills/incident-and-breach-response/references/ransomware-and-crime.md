# Ransomware, extortion and the insurer

Load this when files are encrypted, when somebody demands money for data or silence, or when there is a crime or an insurance policy.

## First actions

1. Disconnect affected machines from the network, Wi-Fi included. Disconnect the backups too, before they are reached.
2. Leave infected machines on. If encryption is visibly still running, hibernate or stop them: saving the rest outweighs the memory traces.
3. Do not start machines that were off.
4. Photograph the ransom note. Keep it, a few encrypted files and all logs.
5. Phone, not company mail: co-founder, provider or IT partner, insurer, lawyer.
6. Check from a clean device whether cloud storage, repository and mail are reached as well. Rotate in the order of `references/first-hours.md`.
7. Was data copied before it was encrypted? Look for large outgoing traffic. Today that is common, so without logs assume yes. It decides between EDPB examples 1, 2 and 4.

The clock runs: loss of access to personal data is already a breach of availability.

## Paying

The skill does not advise paying and does not help negotiate. The French assistance service and the No More Ransom project, backed by Europol and the Dutch police, advise against it, and the UK government says it does not condone it. Reasons to put before the founders:

- There is no guarantee of a key, of a working key, or that copies are deleted. The breach remains a breach either way, and the notices are due all the same.
- **Sanctions.** Making funds available, directly or indirectly, to a listed person is prohibited, also to those listed for cyber-attacks: Regulation (EU) 2019/796, Art. 3(2), and other sanctions lists. You usually do not know who receives the money. In the UK, OFSI guidance says that a payment to a designated person can bring civil and criminal penalties for the victim and for those who help it pay. Early reporting to the authorities and cooperation count in your favour there. The UK has also been developing rules on ransom payments: check their state.
- National law can add criminal, tax and director's liability questions.

**If anybody considers paying: stop. No contact and no payment before a lawyer with sanctions experience, the insurer and the police have been heard.** Write down who decided and on what basis. Never delete that record.

Before that question comes up: check https://www.nomoreransom.org for a free decryption tool, test the backups in an isolated place, and work out what is really missing.

## Recovery

1. The way in is found and closed, or everything is built anew.
2. Copies of the affected systems are kept for the investigation. File the police complaint before reinstalling.
3. Restore the newest backup from **before** the intrusion, not before the encryption: the attacker was often inside for weeks.
4. Restore into a clean environment with new credentials, check, then connect. Most important service first.
5. Watch logs closely for the next weeks.

## Threats to publish

A demand for money or a job in exchange for silence, often dressed as a "bug bounty", is not a bounty when it comes with a deadline and a sample of your data. Do not promise anything. Save the messages with headers. Assess the breach from the sample: it proves access. If data is published: note the address and time, do not spread the link, ask the host to remove it, tell the people concerned.

An honest researcher shows the hole, asks for nothing or for your stated reward, and waits. Answer quickly and politely.

## False invoices and changed bank details

1. Call your own bank and the receiving bank at once and ask for a recall.
2. Police report, with payment details.
3. Warn customers through a second channel: the correct account, and that you never change it by email.
4. Then treat it as a mailbox break-in: what else was read.

## The insurer

Look today for: cyber insurance, business liability, legal protection, and cover inside other policies. Then:

- **Report at once**, in writing, with the policy number, even when the facts are thin. Late notice can cost the cover.
- Ask before you hire: some policies pay only for approved lawyers and forensic firms, and some have a 24-hour line that is the best help you can get.
- Do not admit liability to anybody and do not settle without the insurer.
- Keep invoices and hours, including your own.
- **France:** payment under a cyber policy depends on a complaint to the police, gendarmerie or prosecutor within 72 hours of the victim knowing of the attack (Loi 2023-22, Art. 5; Code des assurances, Art. L. 12-10-1). It covers attacks without personal data too. Commentators disagree about the exact start, so file early.
- A security questionnaire filled in too kindly when buying the policy can be a problem now. Tell the lawyer.

## Working with the police

Bring: one page with the timeline, amounts, addresses of the attacker, copies of logs with checksums, the ransom note. Give copies. Ask for the case number and one contact. Ask whether they want you to hold back a message to the affected people, and if so, have it in writing with an end date.

The police do not repair systems and rarely recover money. The report still matters: for the insurer, for the authority's view of you, and because attackers are sometimes caught with the keys.
