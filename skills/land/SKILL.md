---
name: land
description: "The user's own procedure for PR status, CI failures, merging, release, and confirming deploy and migrations shipped. Load for 'check on PR X', 'get it green', 'merge', 'land', 'watch the release', 'is it deployed', or after any merge."
---

# Land

A merge command is not a merge, and a merge is not a release. Read the real state back after every step.

The request sets where you stop:

- "Check on X": step 1, then report.
- "Get it green": steps 1 to 4, and stop at merge-ready. Never merge.
- "Merge it", "land the stack", "ship it": all steps. Only a request like these authorizes merging.
- The user merged it (`follow` mode): steps 6 and 7 only.

For coordinated work, run `coordinate` step 6 after each confirmed merge, including in follow mode, and again when rollout work ends.

Production deploys, production migrations, and promotions wait for the user's go-ahead, unless they granted it for this run. A missing approval is something you wait for, not a blocker to fix.

1. **Read the status.** Run `gh pr view <n> --json state,isDraft,mergeable,mergeStateStatus,reviewDecision,headRefOid,baseRefName` and `gh pr checks <n>`. The first blocker in this order wins:
   1. A conflict. Report it to the PR's owner, and say that trunk may have new callers of code the PR deletes or moves.
   2. An unresolved review thread, from any author (`address-review`).
   3. A failing check. `ACTION_REQUIRED` and unknown conclusions count as failing. `BLOCKED` with passing checks is a wait for approval.
   4. The merge gate: draft, `CHANGES_REQUESTED`, or closed.

   Pending checks mean wait. For a stack, read every PR's status before acting, because a conflict anywhere outranks a failing check. Then work on the lowest unmerged PR, and don't fix a PR above it while it is blocked.
2. **Classify a failing check before any rerun.**
   - When the patch caused it, fix it locally and push once (`preflight`).
   - When the cause is unclear, or the check also fails on the base branch, run the same check on the base and on the branch under the same conditions. A failure in untouched code can come from a changed caller, dependency, or configuration. Recommend a rebase only when evidence ties the failure to the stale base: `git merge-base --is-ancestor origin/main <head>` shows ancestry, not cause.
   - When it looks like a flake or infrastructure, read `gh run view <id> --log-failed`, then run `gh run rerun <id>` once. An identical second failure is not a flake.
3. **Check that the review verdict covers this head.** A verdict covers one head SHA. When the head changed after the review, compare `git diff <base>...<sha> | git patch-id --stable` for the old and new heads, each against its own base.
   - When the patch-id changed, get the delta re-reviewed (`review`).
   - When it is unchanged, rerun the checks that trunk's changes to callers, dependencies, or configuration could affect.
   - Arm `gh pr merge --auto` only when the verdict covers the current head, because auto-merge merges whatever head is ready.
4. **Decide on a rebase now, at merge time, and not earlier.** Fetch trunk and check what it changed:
   - A conflict, a file changed on both sides, or a change to which checks run: rebase, push with `git push --force-with-lease`, and wait for CI. When the only file changed on both sides is the lockfile and a frozen install passes on the merge result, don't rebase.
   - A caller or dependency of the patch: run the patch's checks locally on the merge result, and merge when they pass.
   - Anything else: merge as is.
5. **Merge, then read it back.** Run `gh pr merge <n> --squash`, then `gh pr view <n> --json state,mergedAt,baseRefName`. A PR has landed only when it reads merged with the default branch as its base. A queued or auto-merge request is not a merge. When a merge stalls, find out why before changing anything. Merge a stack bottom-up, one PR at a time. After each merge, retarget the child with `gh pr edit <child> --base main`, run `git rebase --onto origin/main <old-parent-tip>`, and push with `git push --force-with-lease`. Then repeat steps 3 and 4 for the child. A child whose base is still its parent's branch merges into that branch, not into the default branch.
6. **Confirm it shipped.** Use the repo's own release pipeline:
   - Watch the release run for the merge SHA until it finishes (`gh run list --branch main --limit 5`).
   - Confirm the migrations applied in the target environment, from the applied list or the release job's log. Ordering rules are in `database`.
   - Confirm the production deployment for the merge SHA is ready, and read its runtime errors for a few minutes.
   - When a read-only request is safe, send one to the changed behavior in production (`verify`).
7. **Close the loop.** Tick the linked issues' checklist items this PR satisfied, each with a SHA, a run, or a link (`issues`). Record new decisions with `decision-log`. In the reply, give each PR's state, verdict, and merge SHA, what shipped and how you confirmed it, the issues you updated, and what waits on the user.
