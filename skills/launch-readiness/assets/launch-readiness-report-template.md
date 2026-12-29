Status: draft. Not reviewed by a security specialist or a lawyer. Do not show it outside the company as proof before review.

# Launch readiness report: <product>

Date: <YYYY-MM-DD> · Prepared by: <who, with which tools> · Valid until the next large change.

**Inspected directly:** <repository at commit ..., staging site ..., dashboards shown by the founder>
**Based on the founder's word:** <...>
**Not checked, and why:** <...>

## Decision

**<No-go | Go with conditions | Go>**

<Two or three sentences. For "go with conditions": each condition, the person, the date.>

## What is launching

- What goes live, for whom, when: <...>
- Data it will hold: <kinds; sensitive data yes or no>
- Worst realistic outcome for that data: <...>
- Stack: <builder or framework, database, hosting, sign-in, payments, AI model>
- Countries of the company and of the users: <...>

## Findings

### Blockers (fix before any real user)

**B1. <title>**
- Where: <file and line, address, or setting>
- What a stranger could do: <...>
- Reproduce: <steps>
- Fix: <...>
- Check the fix: <...>
- Reference: <OWASP Top 10:2025 category, ASVS requirement, or article of law>

### Fix within 30 days

**M1. <title>** <same fields>

### Can wait

- <one line each>

No secret values and no real personal data appear in this report.

## Coverage

| Area | How it was checked | Result |
|---|---|---|
| Secrets in files and git history | `repo_scan.py --history` on <date>, then by reading | |
| Access control: routes and server actions | inventory of <n> routes, each read | |
| Access control: tables and buckets | <n> tables, policies listed | |
| Two-account test | <who, when, on which environment> | |
| Sign-in, recovery, sessions | | |
| Payments and paid access | | |
| Input, uploads, output | | |
| Dependencies and licences | | |
| Errors, logs, limits | | |
| Live site basics | `site_check.py` on <date> | |
| Accounts and administrators | see `accounts.md` | |
| Backups and restore | see `restore-drill.md` | |
| Rollback and off switch | | |
| Monitoring and alerts | | |
| Incident page | see `incident-page.md` | |
| Dependence and exit plan | see `exit-plan-<service>.md` | |

## Scorecard

Cookbook tool `ai-code-before-launch`: <score and verdict>. Answers supported by evidence: <...>. Answered "no" because unproven: <...>.

## What the law asks

| Rule | Applies? (known, assumed, unknown) | What we have | Gap |
|---|---|---|---|
| GDPR Art. 32, security of processing | | | |
| GDPR Art. 33, breach notification within 72 hours and breach register | | | |
| NIS2 Directive (EU) 2022/2555 | | | |
| Cyber Resilience Act, Regulation (EU) 2024/2847 (start of the reporting duties and of the main duties read in Art. 71(2) on <date>) | | | |
| <United Kingdom or other national rules> | | | |

This is general information, not legal advice. Questions for a lawyer: <...>

## Who needs to see this

- <experienced developer or security reviewer: scope, see `review-request.md`>
- <lawyer: question, what to bring>

## Next check

After <event or date>: repeat the two-account test and the repository scan. Restore drill due <date>.
