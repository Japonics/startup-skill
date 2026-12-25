# Security rules of [company]

Status: draft. Not reviewed by a lawyer. Do not send it to customers or bind employees to it before review.
Version: [1.0]. Valid from: [date]. Approved by: [name, role]. Next review: [date, at most a year later].

These rules apply to everybody who works for [company], employees and contractors. They describe what we do today. If a rule cannot be kept, tell [name] before you break it: we change the practice or the rule. Exceptions are written down with a reason and an end date.

Responsible for information security: [name]. Deputy: [name or outside person].

<!-- For the author: delete every line that is not true yet and put it into the gap plan. A lawyer checks the parts that bind employees: monitoring, private devices, consequences. In some countries staff representatives must be involved. -->

## 1. Access

1. Everybody has a personal account. We do not share logins.
2. A second factor is on for email, domain, hosting, repository, database, payments, support and AI services.
3. Passwords are created and kept in [password manager]. Each service has its own.
4. People get only the access their work needs. [Name] gives it and records it in the accounts register.
5. [n] people can reach customer data in production. They look at it only to operate the service, fix a fault or answer the customer's request.
6. Each important account has two administrators, or sealed recovery codes at [place].
7. When somebody leaves, all their access ends on the last working day. [Name] works through the checklist.
8. [Name] checks all access every [three] months.

## 2. Devices and work

1. Computers used for work have disk encryption, automatic updates, a screen lock after [5] minutes and malware protection switched on.
2. Private devices: [not allowed / allowed for email and chat only, with a screen lock].
3. Customer data stays in [systems]. It is not copied to computers, USB sticks, private accounts or chat tools.
4. Customer data does not go into AI services other than those on the list: [list].
5. In public places nobody else can see or hear customer data.
6. A lost or stolen device is reported to [name] at once, day or night.
7. We do not open attachments or links under pressure. A changed bank account or an urgent payment is confirmed by phone on a number we already know.

## 3. Development and changes

1. Code is in [repository]. Changes to sign-in, permissions, payments and customer data are read by a second person. [Sole developer: automated checks and a review by (name) every (quarter).]
2. Keys and passwords are not in the code. A key that may have leaked is replaced first and investigated second.
3. Test systems use invented data.
4. Known critical weaknesses that affect us are fixed or shut off within [n] days, others within [n].
5. Reports about weaknesses go to [address]. We answer within [n] working days.

## 4. Backups and continuity

1. [Database, files] are backed up every [period] and kept for [n] days in [place], separate from production.
2. [Name] restores a backup every [three] months and notes date, duration and result.
3. Our goals are: back within [n] hours, at most [n] hours of data lost.
4. If the main provider fails for longer than [n] hours, we [action], as written in [document].
5. If we end the service, customers get [n] days' notice and can export their data.

## 5. Incidents

1. Anybody who notices something strange reports it to [name] at once. A false alarm is fine. Nobody is punished for reporting.
2. [Name] decides. In absence: [name].
3. First we stop the damage, then we secure traces. We delete nothing.
4. We open a log with the time we became aware.
5. Personal data affected: we call [lawyer] the same day. The authority must be told within 72 hours of awareness unless a risk to people is unlikely, if we are the controller. If we are the processor, we tell the customer without undue delay and at most [n] hours after we become aware.
6. Only [name] speaks to customers, authorities and the press.
7. Within [two] weeks we write down what we change.

## 6. Suppliers

1. Before a service receives customer data, [name] checks: contract on data processing, country, security information, training on data, notice of incidents, way out.
2. All of them are in the register. The list for customers is at [link].
3. We announce a new sub-processor [n] days before it receives data, as our contracts say.
4. We review the [five] most important suppliers every year.

## Confirmation

[Names or number of people] read these rules on [date]. We talk about them once a year.
