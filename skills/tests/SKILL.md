---
name: tests
description: "The user's own rules for tests: almost never write one, the two cases that earn a test (very complex logic, a business rule that must always hold), no tautology tests, behavior over implementation, mocks. Load before writing, changing, or reviewing any test, and when deciding whether a change needs tests."
---

# Tests

**Almost never write a new test.** The default for every change is no new test, including features and bug fixes. Proof that the change works comes from `verify`, not from a test.

Write a test only when one of these holds:

- **Very complex logic** that reading doesn't show is right: a parser, a state machine, a pricing calculation.
- **A business rule that must always hold**, where breaking it costs money, data, or trust: "an empty cart never charges".
- **The user asked for one.**

**Never add a tautology test**, one that can't fail when the behavior breaks. It asserts a mock returns what it was told, computes the expected value with the code under test, restates a constant or a type, or only checks that something was called, rendered, or didn't throw. Delete one when you find it in code you're changing.

When a test is warranted:

- Write the fewest that cover distinct failure modes. Usually one.
- Assert what callers can observe, never internals. Don't mock what you can run. Details: [references/writing-a-test.md](references/writing-a-test.md).
- See it fail once, by breaking the behavior or running it against the old code.
- Never weaken an assertion to fit the implementation.

In the reply, say "no test added" and name the `verify` run, or say which of the three reasons applies.
