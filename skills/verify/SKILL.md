---
name: verify
description: "The user's own procedure for proving a change works before calling it done: start the service and curl it, open the browser for web, run the real command, then compare with production or the base branch to show the exact difference. Load after every code change, including a refactor or rename that should change nothing, before saying 'done', 'fixed', or 'it works', before committing, and for 'does it work', 'did you try it', 'make sure it works', 'verify it'. This step replaces most tests."
---

# Verify

Every code change gets run and observed before you call it done, including a refactor. Compiling, type checks, a passing test suite, and reading the diff are not verification. This step is why `tests` says "almost never write a test".

1. **State what should change** as something you can observe, plus one thing that must stay the same.
2. **Run it on the surface its users hit**, in an instance you started from this branch:
   - backend: start the service locally and send the real request with `curl`;
   - web: open the running app in a browser and walk the flow (`verify-ui`);
   - CLI or script: run the real command;
   - worker, cron job, or webhook: trigger it with a real payload and read back the effect;
   - migration or SQL: apply it to a disposable database and read the rows back.
3. **Compare with the version before.** Send the same input to production (read-only requests only), or else to the base branch run locally from `git worktree add <dir> origin/main`. If the diff shows the expected change and nothing else, the change is verified. An unexpected difference is a finding. No difference means the change didn't take effect.
   For a refactor, rename, or port, the expected difference is none: record the old output first, and the new output must match it exactly, bugs included. Fix those bugs in a separate change.
4. **Send one input that should fail** and confirm it fails the way you expect.

If you can't run part of it, say which part you didn't watch. Never offer "tests pass" in its place.

**Can't verify at all?** Then the change isn't done. Don't call it done, fixed, complete, or ready, and don't mark its PR ready for review. Say why it can't be verified, what you tried, and what would make it possible (access, a test account, a preview instance, data), and raise it to the user, or to your coordinator if you're a delegate, so you can solve it together. Keep looking for a way meanwhile: a local instance, a scratch fixture shaped like the real input, a read-only production request.

**Record it in the PR.** Put the results in the PR description's `## Verification` section: how you ran it, the request or command (no personal ids, tokens, or account data), the old vs new values (a small table works well), and a `Not verified:` line. A reviewer should be able to repeat it.

In the reply, give the command you ran, what the old version returned, what the new version returns, and anything not verified.
