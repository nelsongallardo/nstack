---
name: verify
description: "The user's own procedure for proving a change works before calling it done: start the service and curl it, open the browser for web, or run the real command, once, and compare with production or the base branch when the change is risky. Load after every code change, including a refactor or rename that should change nothing, before saying 'done', 'fixed', or 'it works', before committing, and for 'does it work', 'did you try it', 'make sure it works', 'verify it'. This step replaces most tests."
---

# Verify

Every code change gets run and observed once before you call it done, including a refactor. Match the depth to the risk:

- **Small change:** steps 1 and 2, then stop.
- **Risky change:** all four steps. A change is risky when it touches a migration, auth, money, or privacy, when it is a refactor, rename, or port, or when it fixes a bug that is hard to reproduce.

Don't re-run a passing check unless the code under it changed. Compiling, type checks, a passing test suite, and reading the diff are not verification. This step is why `tests` says "almost never write a test".

1. **State what should change** as something you can observe, plus one thing that must stay the same.
2. **Run it on the surface its users hit**, in an instance you started from this branch:
   - backend: start the service locally and send the real request with `curl`;
   - web: open the running app in a browser, walk the flow, and capture before and after screenshots when the change alters what users see (`verify-ui`);
   - CLI or script: run the real command;
   - worker, cron job, or webhook: trigger it with a real payload and read back the effect;
   - migration or SQL: apply it to a disposable database and read the rows back.
3. **Risky change: compare with the version before.** Send the same input to production (read-only requests only), or else to the base branch run locally from `git worktree add <dir> origin/main`. If the diff shows the expected change and nothing else, the change is verified. An unexpected difference is a finding. No difference means the change didn't take effect.
   For a refactor, rename, or port, the expected difference is none: record the old output first, and the new output must match it exactly, bugs included. Fix those bugs in a separate change.
4. **Risky change: send one input that should fail** and confirm it fails the way you expect.

If you can't run part of it, say which part you didn't watch. Never offer "tests pass" in its place.

**Can't verify at all?** Then the change isn't done. Don't call it done, fixed, complete, or ready, and don't mark its PR ready for review. Say why it can't be verified, what you tried, and what would make it possible (access, a test account, a preview instance, data), and raise it to the user, or to your coordinator if you're a delegate, so you can solve it together. Keep looking for a way meanwhile: a local instance, a scratch fixture shaped like the real input, a read-only production request.

**Record it in the PR.** Put the results in the PR description's `## Verification` section: how you ran it, the request or command (no personal ids, tokens, or account data), the old vs new values when you compared them (a small table works well), before and after screenshots of the same screen, state, and viewport for visual or UI changes (or why no before shot exists, such as a brand-new screen), and a `Not verified:` line. A reviewer should be able to repeat it.

In the reply, give the command you ran, what it returned, what the old version returned if you compared, before and after screenshots when the change is visual, and anything not verified.
