# Evidence, register, review

Load this for the log during the incident, and in steps 9 and 10.

## The incident log

`assets/incident-log.md`. One line for each fact, action and decision, in the order they happen, with the time and time zone and a name or initials. Rules:

- Write facts and sources: "14:22 login from unknown address, provider audit log, export saved as E-07". Not "we were hacked".
- Guesses are marked: "assumed".
- Never change a line. Correct with a new one.
- Decisions carry their reason and what was known then. Later nobody remembers what you did not know.
- The authority, customers, the insurer and a court may read it. Write so that this is fine. For legal assessments ask the lawyer where they belong: confidentiality of advice differs between countries.

## Evidence

Collect, from what disappears first: running processes and memory if you have a specialist; sessions; short-lived logs of host, proxy, database, storage, identity provider, repository, AI provider; snapshots of disks and database; the email with full headers; screenshots with address bar and clock; configuration before the fix; the list of access rights at that time.

For each piece: number, what it is, from which system, period covered, who took it, when, where it is stored, SHA-256.

```bash
sha256sum evidence/* > evidence/SHA256SUMS        # macOS: shasum -a 256
```

Work on copies. Store them outside the affected systems, encrypted, readable for two people. Extend log retention now: many plans delete after days.

Evidence contains personal data. Collect what the case needs, limit access, set a date to delete. How long to keep: as long as the authority, claims or the insurer may ask. Take the period from the lawyer, write it down, then delete.

Beyond a simple case, when there was an intruder, money, sensitive data or a claim in sight, bring in a forensic specialist before you clean up. Ask the insurer first who is approved.

## The breach register

GDPR Art. 33(5): facts, effects, remedial action, for **every** personal data breach, also the harmless one. Form is free. `assets/breach-register.csv` has the columns the guidelines suggest. One row for one breach, details in its file.

- In the entry for "not notified", give the reasons and evidence in full sentences. That is the row an authority reads first.
- No names of affected people, no secrets.
- Processors keep one too: customers will ask.
- Look through it twice a year. Three wrong attachments are not three small events but one missing control.
- An empty register after two years with customers looks like nobody is looking.

## Assess again

The first decision is made with half the facts. Assess again when: logs arrive, the number changes by much, data appears somewhere, an encryption key turns out to be exposed, a recipient does not confirm deletion, people report misuse. Add a notice in phases or a letter if the result changes. Correct a notice that was too dark as well.

## The review afterwards

Within two weeks, while people remember. `assets/post-mortem.md`. Without blame does not mean without consequences for the system: it means the question is "what made this the easy thing to do", not "who".

1. Read the timeline together. Fill gaps.
2. Four times matter: started, detected, contained, told. The longest gap is the first thing to work on.
3. Causes, plural: what let it in, what let it reach data, what let it stay unseen. Ask "why" until you reach something you can change on Monday.
4. What went well, what was luck. Luck is the most useful column.
5. At most five actions, each with one owner, a date and a proof that it is done. Prefer a control that works without attention over a reminder: a scanner that blocks keys beats "be careful with keys".
6. Look for the same pattern elsewhere in the product.
7. Check after 30 and 90 days. An action nobody did is a finding in the next case.
8. Tell customers what changed if you promised it.

Update the incident plan, the record of processing, the data protection impact assessment if there is one, the vendor register, and the answers you give in `security-questionnaire`.
