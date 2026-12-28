# Owner keeps the PR until it's live

Use this variant when a delegate should own its change from "PR open" all the way to production: queues of tickets, long-running programs, anything the user wants to hear about only at approval and at "it's live". For one-off delegations, the coordinator landing the PR (`land`) is still simpler.

## Who does what

| Phase | Owner (the delegate) | Coordinator | User |
|---|---|---|---|
| Draft + agent review | Opens the PR as a draft; addresses the fresh reviewer's findings, one push per batch | Starts a fresh reviewer per head | — |
| Verify | After review passes, runs it on the real surface (`verify`), puts the results in the PR's `## Verification`, reports `verified`; or reports `verify-blocked` with why, what it tried, what would make it possible | Checks the evidence is a real run, not tests or a trace; only then marks the PR ready (`gh pr ready`) and tells the user. On `verify-blocked`, does all it can, then raises it to the user | Helps unblock verification |
| Review | Fixes CI (`debug`), addresses comments (`address-review`), one push per batch | Reads reports | Reviews or not |
| Approved | Reports once, names the approver; keeps handling new comments | Notifies the user: "approved, ready to merge" | Merges (default; the owner never merges unless the user granted it) |
| Deploying | Follows the rollout (`land`, `follow` mode) with the project's deploy-status tool | Moves the tracker to its "deploying" state | — |
| Live | Reports with evidence, stops its loop | Verifies the deploy itself, notifies, closes the tracker item, finishes cleanup and removes the merged branch | — |
| Rollout failed | Reports with evidence, never reverts or redeploys | Notifies the user | Decides |
| PR closed unmerged | Reports, stops | Notifies | — |

Nothing is done, complete, or ready for review until verification has passed: a reviewer's PASS means "go verify". The PR stays a draft until then.

At merge, run [the coordinator's cleanup steps](../SKILL.md#6-clean-up-each-unit) for finished resources, including the reviewer split. Keep what the owner needs to follow the rollout and repeat cleanup when that work ends.

## The owner's loop

The owner runs a self-paced loop in its own session (the harness's loop command if it has one, otherwise a re-check on each turn). Each tick it finds its phase and acts. Pace about 15 minutes while CI, a fresh comment, or a rollout is moving, and about 30 while waiting for a reviewer.

Rebases go onto trunk only when drift breaks the build or conflicts, with `--force-with-lease=<branch>:<last pushed sha>`. If the owner pushes after an approval, it says so in the report, because the approval may be dismissed.

Replies to review comments follow the repo's rules. Where they don't settle it, reply to bot reviewers after fixing, and list human comments (with what changed) in the report for the user to answer.

## The report

The report is one file per unit, overwritten in place, and written **only when the phase or something the user must know changes**. The coordinator watches the directory, so a write is a wake-up.

```
STATUS: pr-opened | updated | verified | verify-blocked | approved | merged | deployed | deploy-failed | blocked | closed
head SHA, PR
what changed since the last report
evidence: the command or tool and its real output (tests, CI, delivery status)
comments for the user to reply to
assumptions: each with its evidence and what changes if it's wrong
```

## Recovering a dead owner

If GitHub shows a phase the reports don't (merged, but no `merged` report), the owner died. Start a fresh owner in the same workspace with a consolidated brief: the original brief, later directives, the last report, and "you are in phase N".
