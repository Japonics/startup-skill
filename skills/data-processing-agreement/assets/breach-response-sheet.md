Status: draft. Not reviewed by a lawyer. Do not publish, sign or file before review.

# Personal data breach: response sheet

For a breach that is happening, use the skill `incident-and-breach-response`: it has the clock, the triage and the notices. This sheet is the short version for the contract file.

Keep this where it can be reached when systems are down. Review every six months. Last review: [date].

## People

| Role | Name | Phone | Deputy |
|---|---|---|---|
| Decides whether to notify the authority and people | [...] | [...] | [...] |
| Technical lead: contains and investigates | [...] | [...] | [...] |
| Speaks to customers | [...] | [...] | [...] |
| Lawyer | [...] | [...] | |

Authority: [name]. Breach form: [URL]. Our role decides who notifies: as controller we notify the authority; as processor we notify our customers.

## The first hours

1. **Write down the time** you became reasonably certain that personal data was affected. The 72 hours (Art. 33(1)) and our promise to customers ([n] hours) run from here.
2. **Contain**: revoke keys and sessions, block the access path, preserve logs. Do not wipe evidence.
3. **Establish**: what data, whose (ours or which customers'), how many people and records, for how long, is it still going on.
4. **Classify**: confidentiality, integrity or availability. Was the data encrypted and are the keys safe?
5. **Decide** (the named person): risk to people unlikely, likely, or high. Write the reasons.
6. **Notify**:
   - customers whose data we process: within [n] hours, with what is known (template below), then updates;
   - the authority, for data we control: within 72 hours unless risk is unlikely; in phases if facts are missing;
   - individuals, for data we control: without undue delay if the risk is high.
7. **Log it** whatever the decision (Art. 33(5)).

Call the lawyer at step 3 if special categories, children, financial data or more than a handful of people are involved.

## Notice to a customer (we are the processor)

> Subject: Security incident affecting your data in [service]
>
> On [date, time, time zone] we became aware of [what happened, in one or two plain sentences].
> Data concerned: [categories]. People concerned: [categories and approximate number, or "being established"].
> What we have done: [containment]. What we are doing next: [...].
> What you may need to do: as controller you assess whether to notify your authority and the people concerned. We will send what we learn as we learn it; next update by [time].
> Contact: [name, email, phone].

## Log

| # | Became aware (date, time) | What happened | Our role | Data and people affected | Risk assessment and reasons | Notified: who, when | Measures | Closed |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |
