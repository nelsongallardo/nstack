---
name: database
description: "The user's own rules for database work on any engine or host: which environment a command hits, migration ordering against what is already applied, access rules and grants, queries and transactions, server-side auth. Load before writing or reviewing any migration, schema change, query, access policy, grant, seed, or auth code, and before deploying a database change."
---

# Database

These rules apply to any database. First find out what this repo uses: the engine, the host, the migration tool, the role names, and the auth library. Use the repo's own commands and names, and never add a tool the repo doesn't use. The repo's AGENTS.md and migration docs win over this file.

## Environments

- Know which database a command hits before running it: local, preview, or production. Print the target first. Never point a local script at production.
- Use the repo's documented local setup. Never install a database server without checking that setup first.
- Production migrations, grants, and data changes wait for the user's go-ahead, unless they granted it for this run.

## Migrations

- **Never edit a migration that has been applied anywhere.** Write a new one.
- **Ordering:** a new migration must sort after everything already applied in every environment it will reach. Check the applied list before merging. When parallel branches add migrations, rename the unapplied ones.
- Make each migration safe to run twice: create if missing, drop if present, upsert backfills by natural key.
- Keep data changes separate from schema changes. A destructive step ships in a later migration than the code that stops using what it removes.
- Release order: the schema first, then the code that needs it. Code still running during the deploy must work against the new schema.
- On a big table, avoid long locks: add the column nullable, backfill in batches, then add the constraint. Build indexes without blocking writes when the engine allows it.
- Apply the migration to a fresh local database and to a realistic seed, then read the affected rows back (`verify`).

## Access

- Every table or collection that holds user data has an access rule for each operation (read, insert, update, delete), enforced in the database when the engine supports it.
- A rule takes the caller from the verified session, never from a value the client sends.
- Grants are part of the security model. Give each role the minimum. A broad grant with a weak rule fails open.
- A key or role that bypasses access rules never reaches a browser, a client bundle, or a log.
- A function that runs with its owner's rights checks the caller inside and is granted narrowly.
- Test each rule as the role it applies to: try one allowed and one forbidden read or write. A rule you never saw deny proves nothing.

## Queries and transactions

- Match the ID type exactly, and cast parameters explicitly in raw queries.
- Normalize emails (trimmed, lower case) when storing and when comparing.
- Store timestamps with their time zone.
- Give each transaction a timeout, and never hold one open across an HTTP call or other external I/O.

## Auth on the server

- Server code verifies the session with the auth provider before trusting it. Reading the cookie alone is not verification.
- Sign-out runs on the server and clears client stores.
