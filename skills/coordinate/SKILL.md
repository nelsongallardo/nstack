---
name: coordinate
description: "The user's own procedure for multi-agent work: splitting work, briefs that name skills, worktrees, the build-review-fix loop, retries, pickup, pause. Load whenever work involves more than one agent or session: 'open/start N sessions', 'in parallel', 'delegate', 'hand this off', 'run it in another pane', 'finish the epic', briefing a subagent or an agent in another pane, or picking up another session's work."
---

# Coordinate

You run the program, not the code. Each PR has one owner, the only writer on its branch. Work that one agent could finish inside a session's budget is not a program: do it directly.

## 1. Split, then start with one unit

- Land blocking first steps (shared types, a migration, a contract) before anything else.
- Run in parallel only work with disjoint files, services, or layers. Code-coupled work goes to a single owner.
- Give each worker its own key, file, or branch. "We need a lock" is a design smell.
- Take the first unit through brief, build, review, and merge before fanning out, so a flaw in the brief costs one agent instead of five.

## 2. The brief

Every brief stands alone, because workers can't see their siblings.

```
Goal: <the user's goal, one or two sentences>
Done when: <a command and its expected output, a page state, or an artifact>
Scope: <what this worker does; what it must not touch>
Branch/worktree: <name, based on <sha>>
May write: <paths> | Must not: push to main, merge, comment on GitHub, run prod migrations
Data shape: <the types / state machine / table this change is built around>
Skills: <the nstack skills to load, per step: e.g. typescript + database while building, verify before the report, cleanup before the PR, preflight before push, writing for the PR body>
Context: <upstream reports, pasted in full, not linked>
Questions: don't stop to ask me or the user. Find the answer in the repo, the user's notes and docs, and every connected source (MCP servers, CLIs, Slack, the web). If they don't settle a reversible choice, take the most defensible default, log it, and keep going. Stop only for: <the irreversible actions and logins that apply to this unit>.
Report to: <path>, containing: head SHA, what was built, verification run + output, assumptions (each with its evidence or what was searched, and what changes if wrong), deferred items, anything the coordinator must know. Reply with only the path.
```

Always fill in the Skills and Questions lines. A worker treats a detailed brief as complete and won't look for skills on its own, and without the Questions line it asks you about every fork. If you can't name the evidence for "done", the unit isn't scoped yet.

## 3. Isolation

- One git worktree per writing agent, created before the agent starts in it. Never run two writers in one worktree.
- As you create resources, record their exact IDs and worktree paths per unit alongside the brief, outside temporary worktrees. Include retries and resources delegates create. Carry the record through handoffs.
- Only the coordinator writes to shared external surfaces: GitHub comments, issues, merges, prod. Workers push their own branch at most.
- When the user's terminal can open panes, tabs, or sessions, run each delegate in one the user can see, labeled with its task, not as an in-process background subagent. Put each PR's reviewer in a split pane alongside that PR's owner in the same tab (instead of opening a new tab) whenever the terminal supports splitting panes, and reuse that pane for re-reviews. A short read-only lookup may stay in-process. Use the terminal tool's own skill for the commands.

## 4. The loop per PR

```
owner: build → verify → preflight → push branch → open PR as draft → report
reviewer (fresh session, not the owner, another model if available): review → report
owner: address-review → preflight → one push → report with new head SHA
reviewer: re-review on the new head
PASS → owner: verify the reviewed head on the real surface, results in the PR body → report verified (or verify-blocked → user)
verified → coordinator marks the PR ready → land (`land` owns merge order and rebases)
```

The verdict comes from a reviewer that didn't write the code, and it covers one head SHA. Green CI is not a verdict, and a PASS is not done: the PR stays a draft until verification passes. If the owner should keep the PR until it's live, read [references/pr-lifecycle.md](references/pr-lifecycle.md) first.

## 5. Run the agents

- Read each delegate's diff and write your own summary. Don't pass through what the delegate said.
- Never message an agent to check on it. Judge it by its commits, pushes, and report files.
- A delegate's question goes to you, never to the user. Answer it from the sources in `core.md` Autonomy, or pick the reversible default and log it. Ask the user only for what `core.md` Autonomy lists, batched in one message.
- Fresh agents, retries, competing implementations, and unattended runs: [references/running-agents.md](references/running-agents.md).
- Picking up another session's work, or pausing: [references/pickup-and-pause.md](references/pickup-and-pause.md).

## 6. Clean up each unit

The coordinator runs these steps as soon as a PR is confirmed merged (whoever merged it) or a task finishes without a PR. Do this before starting the next unit. Keep only what ongoing work still needs, such as an owner following a rollout. Repeat when that work ends and before the final reply.

1. Save reports and deliverables outside temporary worktrees. Check the recorded IDs against the current layout and processes. Stop finished delegates, watchers and servers you started for this unit.
2. Close reviewer splits and owner panes by ID, then any remaining task-created tabs and sessions. Close a parent only if every child belongs to the finished unit. Leave the user's original session, unrelated work and anything with uncertain ownership alone.
3. From outside each recorded worktree, check `git worktree list --porcelain` and `git -C <path> status --short --untracked-files=all --ignored=matching`. Inspect unfamiliar ignored directories before removal. If the listing is incomplete, keep the tree. Preserve dirty, locked or shared trees and any work that would be lost, including unmerged detached commits or valuable ignored files. Remove safe temporary trees with `git worktree remove <path>`. Never force removal.
4. Recheck the terminal layout, processes and worktree list. Skip resources already gone. Report anything left open or on disk and why.

## Reply

Report the units and their owners, each PR's state and verdict, what merged, every assumption (yours and each delegate's, with its evidence), and what waits on the user (`catch-me-up`).
