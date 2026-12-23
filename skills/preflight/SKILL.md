---
name: preflight
description: "The user's own pre-push procedure: run what CI runs locally (CI costs money), prove the change, shape commits, write the PR body. Load before every git push, before opening a PR, after CI fails, and for 'is this ready'."
---

# Preflight

Every push restarts paid checks. Find failures locally and push once.

1. **Run what CI runs, locally.** If the repo has a local-CI command (`make ci`, a `ci:local` script, a section in AGENTS.md or CONTRIBUTING.md), run it. Otherwise read `.github/workflows/*.yml` and run the same steps in the same order: install with the lockfile frozen, then lint, typecheck, test, build, and any drift check. Skip only a step that needs secrets or infrastructure that exist only in CI, and list each skipped step.
2. **Regenerate generated artifacts.** Run the generator, then confirm `git status` shows no change.
3. **When a step fails, fix it and rerun from that step.** Never push to see what CI says. Keep git hooks on. Never pass `--no-verify`.
4. **Prove the change.** Passing checks don't show that the change works. If this head hasn't been through `verify`, run `verify` now.
5. **Run `cleanup`** once, before opening the PR or pushing straight to the default branch.
6. **Shape the commits.** Commit freely while working. Before opening the PR, rebase into small, ordered commits that each pass their checks.
   - Title: `type(scope): subject`. Imperative, no trailing period. Name the real symbol when one carries the change.
   - The body explains why. It doesn't restate the subject.
   - Stage named files only. Never run `git add -A` in a tree with scratch files.
7. **Open the PR** from a branch off the default branch, as a **draft** until `verify` has passed on its head and the results are in the body; then mark it ready (`gh pr ready`). When an agent review or another gate comes first, it stays a draft through that too. Never mark it ready on review or green CI alone. Before reporting the PR to the user, run `verify` on the real service and start the review by another model yourself. Don't offer either as a next step. Ask first only if a check would write to production or needs access you don't have. When the branch holds unrelated work, move this change to a fresh worktree first. Prefer several narrow PRs to one large PR. A PR that depends on another targets that PR's branch: `gh pr create --base <parent>`.
8. **When pushing again after review or a CI failure, put every known fix in one push.** `land` decides the cause of a CI failure and when to rebase.

## PR body

Write the body for a reviewer who has the diff and one minute. Keep it under 40 lines, because it becomes the squash commit. Use these sections in this order. Drop an empty section, except `## Scope`.

- `## Why`: 1 to 3 sentences, opening with the user's goal. No SHAs and no "based on main" preamble.
- `## What changed`: 1 to 3 bullets. Name both sides of a rename.
- `## Scope`: always present. What the PR covers and what it deliberately leaves out.
- `## Tradeoffs`: only rejected alternatives a reviewer would ask about.
- `## Blast radius`: who or what the change touches, and why that's safe.
- `## Verification`: always present once verified. Each real run and its outcome: how it ran, the request or command (no personal ids or tokens), old vs new values (a small table is fine), and `Not verified:` what wasn't. For perf, one `before → after`. No section, no ready-for-review.

Add a screenshot or video only when it proves a claim.

In the reply, give each step that ran locally and its result, each skipped step and why, the `verify` result, and the PR link.
