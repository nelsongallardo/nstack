---
name: cleanup
description: "The user's own cleanup pass on a finished branch: comments, suppressions, impossible-state guards, dead paths, debug logs, unrelated edits. Load once before opening a PR, and before merging or pushing straight to the default branch (main or master). Not needed for each commit. Also load when the user says 'clean this up' or 'deslop'."
---

# Cleanup

Run this once per branch: before opening a PR, or before merging or pushing straight to the default branch. Don't run it for every commit.

Scope is the branch diff against its merge base, plus uncommitted changes. Run it from a fresh context: spawn a subagent that reports and edits nothing, then apply the fixes you accept. An author defends its own comments.

Remove:

- **Comments**, unless one is a license header, a public API doc comment, `// prettier-ignore`, an issue link for a constraint the code can't express, or an explanation of behavior forced by an external dependency or protocol. When unsure, delete.
- **Comments that explain our own surprising code.** Delete the comment and flag the symbol for a rename, a type, or an extraction that makes the behavior obvious.
- **Constraint comments** ("must run before X"). Encode the constraint as a type, a runtime check, or a lint, then delete the comment. If you don't encode it now, report it as open.
- **Suppressions** (`eslint-disable`, `@ts-ignore`, `@ts-expect-error`, `# type: ignore`, `# noqa`). Fix the code instead. Keep one only when its rule is faulty or style-only.
- **Guards for states that can't happen.** Fix the producer or the type, then delete the guard.
- **Dead code**: compatibility paths, unused exports, feature flags that are fully on, commented-out code.
- **Debug leftovers**: `console.log`, `print`, TODOs with no issue link.
- **try/catch that swallows errors.** Let the error reach the boundary that handles it.
- **Unrelated edits**: drive-by formatting and renames. Move them to their own commit or drop them.
- **Tautology tests** and tests the change didn't need (`tests`).

Never add a symptom guard while cleaning.

Report the files touched, the number of deletions, each flagged symbol, each open constraint, and what you skipped and why.
