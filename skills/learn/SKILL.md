---
name: learn
description: "The user's own procedure for turning repeated mistakes into structure (types, lint, scripts) and skill edits. Load for 'reflect', 'learn from this', 'remember this', 'don't do this again', 'you keep doing X', or after the user corrects the same thing twice."
---

# Learn

**A mistake earns a fix once it has happened twice.** A fix written from one bad session overfits that session.

1. **Find the lesson.** Read the session, recent commits, reverts, review comments, and the user's corrections. Look for:
   - the rule behind the incident, stated as "when X, do Y";
   - a command, path, or flag the agent had to work out again, and any context the user pasted that the agent could have fetched;
   - a result that held only by luck, such as a check that was self-reported or a second-order effect nobody looked at.
2. **Fix it at the first level in this list that works.**
   1. Code structure. Give state one owner and each task one supported way. Delete the old ways and dead code, because an agent copies the nearest example.
   2. A type that makes the bad state impossible to write.
   3. A lint, script, or CI check whose error message names the fix. If the pattern is already common, fail only when a change adds more.
   4. A test, only when `tests` allows one: very complex logic, or a business rule that must always hold.
   5. A written rule, last. Nothing fails when an agent skips prose, so write one only for a judgment call.
3. **Put a written rule in the narrowest home:**
   - a fact about one repo goes in that repo's AGENTS.md;
   - a personal preference goes in the user's global instructions;
   - how to work goes in the nstack skill that should have caught the mistake;
   - a rule true everywhere goes in `core.md`.

   If the guidance was already there and ignored, fix the skill's `description` or the rule's placement, not its content.
4. **Prove each new check fails on the past mistake.** Restore the bad code or replay the bad input, and watch the check fail.
5. **Drop a candidate** that won't be true in six months, or that doesn't change what a future agent does.
6. **Propose, then wait for the user's approval of each row:**
   - an Accepted table (Problem | Proposal | Where), one sentence per cell;
   - a Rejected list with a reason each: one-off, already covered, or not durable;
   - a Backlog of structural fixes too big for now, each filed as an issue.
7. **Apply the approved rows.** For a change to an nstack skill over about 10 lines, open a PR to the nstack repo. Link the two places the mistake happened, and follow that repo's CONTRIBUTING.md and AGENTS.md.

When a rule's mistake can no longer happen, delete the rule.
