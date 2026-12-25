# Request for a pre-launch security review

To: <reviewer> · From: <name, company> · Date: <YYYY-MM-DD>

We have an application built <with the help of AI tools / with ...>. Before we let customers in, we would like a review limited to the risky places.

## The product

- What it does and for whom: <two sentences>
- Stack: <framework or builder, database, hosting, sign-in, payments, AI model>
- Data it will hold: <kinds; sensitive data yes or no>
- Size: <number of routes, tables, roles>
- Planned launch: <date>

## Scope

1. Sign-in and password recovery.
2. Permissions and separation of customer data, on every route, table and file bucket.
3. Payments and anything that grants paid access.
4. Storage of keys and secrets.
5. Vulnerable libraries.
6. Backups and restore.

Out of scope: code style, performance, features.

## What we give you

- Read access to the repository <and a staging environment with two test accounts>.
- Our own readiness report and the inventory of routes and tables.
- No production data and no production secrets.

## What we expect

- A list of problems graded as: fix before launch, fix within a month, can wait.
- For every critical problem: how to reproduce it, and a re-check after our fix.
- The standard you checked against, for example OWASP Top 10:2025 or ASVS 5.0 Level 1.

Please tell us the time, the price and the name of the person who will do the review.
