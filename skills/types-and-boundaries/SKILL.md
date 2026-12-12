---
name: types-and-boundaries
description: "The user's own rules for types and data modeling: parse at boundaries, identity from the session, branded IDs, unions and state machines, idempotent operations, concurrency. Load when adding or changing types, parsers, API or DB boundaries, workers, webhooks, or state logic."
---

# Types and boundaries

Make the compiler reject impossible states, mixed-up primitives, and unhandled variants. The `typescript` and `python` skills give the syntax for each rule.

**Strengthen a type only where the loose one already forces a lie today:** a non-null assertion, a cast, or a "should never happen" throw. Otherwise keep the simplest type that covers every value. A lone string that can't be confused with anything stays a string.

## Boundaries

- **Parse at every boundary.** One parse function per boundary turns raw input into a named domain type, using a schema parser. Boundaries are HTTP and RPC payloads, webhooks, queue messages, CLI args, config files, environment variables, persisted JSON, and database rows.
- **Untyped maps stop at the parse.** Inside, never validate again. If you need a null check for something the boundary guarantees, fix the parse.
- **Wire input ignores unknown fields**, so older clients keep working. **Config rejects unknown fields**, so a typo fails at startup.
- **Derive the type from whatever owns the shape:** the database schema, the API spec, or the schema parser's definition. Never hand-write a parallel type. When the type is generated, CI regenerates it and fails on a diff.
- **Identity comes from the verified session, never from the request.** A request may carry target IDs, an organization selection, or an email. None of them proves who the caller is or what role they hold. Authorize the caller against the requested target on the server for every operation, including reads.
- **Brand IDs that can be mixed up.** When two arguments share a primitive type but mean different things (`userId` and `orgId`), give each its own type. Create a branded value only inside a parse function that verifies it.

## Domain data

- **Use a state machine instead of booleans:** one status field with a table of allowed transitions. A second boolean that must stay in step with the first is the sign you need one.
- **Use a union with a tag field instead of a bag of optional fields.** Each variant carries only the fields that exist in that state.
- **Handle every variant.** A switch over a union has no silent default. Adding a variant must fail the type check at each switch.
- **Use a lookup table instead of the same branch repeated across files.** A feature that adds one more branch to an if/else chain is the sign you need one.
- **Build shapes that can't hold the illegal value:** a non-empty list as head plus tail, a range as a start plus a validated duration. When no such shape is cheap, return an optional and let the caller handle it.
- Keep plain code when the shape is clear, local, and unlikely to grow. Skip an abstraction that removes no branch, duplicated rule, or invalid state.

## Idempotent operations

These apply to every migration, worker, webhook handler, scheduled job, and seed script.

- Derive each step from the state that exists, never from what the previous run meant to do.
- Write with an upsert on a natural key, or create only when absent. Store a dedupe key for each webhook delivery and skip one you've seen.
- Write a file to a temp path, then rename it into place.
- Ask three questions: does it run twice in a row, does it survive a crash at each step, and does it reach the same end state? If an answer depends on what the last run left behind, add a step that reconciles it.

## Concurrency

- Ask what happens when another actor changes the same data at the same time. If the answer isn't "nothing", give each writer its own key, row, or file, and merge at read time.
- When one shared writer is required, serialize it. Prefer, in order: a single-writer queue, sequential phases, an atomic compare-and-swap, a row lock. Reach for a lock last.
- Give every database transaction a statement timeout and an idle-in-transaction timeout.
