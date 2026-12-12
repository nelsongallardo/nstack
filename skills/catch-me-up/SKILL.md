---
name: catch-me-up
description: "The user's own format for catching them up: what changed, and every decision waiting on them, answerable from the reply alone. Load for 'what's left', 'what needs me', 'what do I need to answer', 'repeat the questions', 'catch me up', 'where are we', 'status', 'recall my work on X', or 'say that simpler'."
---

# Catch me up

Assume the user remembers their last message and nothing after it. Notifications, subagent results, and other sessions' reports are not their messages. This turn is read-only.

## 1. Check the live state

Before writing, check every PR, CI run, deploy, issue, and agent this work touched (`gh pr view`, `gh pr checks`, the agents' report files). Check each number you show against its source. When a check corrects an earlier claim, say so.

## 2. Find the action items

An action item is a call only the user can make: a product choice, an approval, an irreversible action, a login, or access you lack.

- Include items raised before their last message that are still waiting.
- Work you can do yourself is not an action item. Neither is a question a source can answer, or a reversible choice. Do the work, look the answer up, or take the default and list it under Assumptions.
- Never make up a call to fill the reply.
- Never cut items to stay short. Don't put a count in place of the list, or a link in place of an item. The reply alone must be enough to decide.

## 3. Write the reply

1. **One sentence** naming what's waiting on the user, or "nothing is waiting on you".
2. **What happened**, under ~100 words. One bullet per thing the user asked for, with its state, phrased the way you'd say it out loud: "Search was slow from a missing index; fixed and merged", not "Search review: done". Never mark something done that still waits on the user.
3. **Action items**, riskiest first, about 30 words each:
   - The call, plus your pick.
   - What must happen first, or can't be undone.
   - The risk, even when it's low ("Low risk: only the colors change").
   - Phrase each as a question they can answer in one line. Never ask for a shorthand token to type back.
4. **Assumptions** still unconfirmed, riskiest first: what was assumed, and what changes if it's wrong. These are not questions. The user reads them and corrects one only if it's wrong.

Say "the tests pass", not "CI is green". Leave out hashes, paths, commands, and build numbers unless the user needs one to act. Call each PR or branch by a name the user would know.

When the user says "say that simpler", restate the last message shorter and without jargon, the way one person talks to another.

## Across sessions ("recall my work on X")

1. State the scope back first: window (default 7 days), topic, repo. Never quietly turn "all" into "recent".
2. Search each agent's session transcripts for the topic, newest first. Read them in subagents, so raw transcripts stay out of the main thread. Also search issues, PRs, and the project's decision records (`decision-log`).
3. Reply with:
   - **Capsule**: 5 bullets at most.
   - **Threads**, each tagged with exactly one of `[merged #N]`, `[open PR #N]`, `[in flight <branch>]`, `[verified, uncommitted]`, `[reverted #N]`, `[planned, not started]`. Cut detail before cutting threads.
   - **Problems**, including reverted fixes, so the next attempt starts where the last one failed.
   - **Next move**: one, concrete.
