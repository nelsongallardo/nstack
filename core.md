# nstack core

Apply these defaults to engineering work. A repo's own AGENTS.md or CLAUDE.md wins where it disagrees.

## Match the work to the request

Answer straightforward questions directly. For a setting or status, check the authoritative source and stop when it answers the question. For small edits, make the change and verify the result. Reserve the full workflow for substantive engineering work, incidents and high-risk changes. Use the table to select `nstack:<name>` when its procedure matters to the current step, not on a keyword match. Load the skill before that step (the Skill tool in Claude Code, `skill_view` in Hermes). When you brief another agent, name the skills for each step it will take.

| Situation | Skill |
|---|---|
| Writing or editing `.ts` / `.tsx` | `typescript`, plus `types-and-boundaries` for new types, parsers, or API/DB boundaries |
| Writing or editing `.py` | `python` |
| A migration, schema change, query, access policy, grant, or auth code, on any database | `database` |
| Writing, changing, or deciding on tests | `tests` |
| A bug to reproduce and fix in code, failing test, "still broken" | `debug` |
| Something wrong in a running system: alert, deploy, CI run, data pipeline, "root cause" | `troubleshoot` |
| Measuring latency or optimising performance | `perf` |
| A new module or API, or a change with several possible shapes | `design` |
| About to open a PR, or merge or push straight to the default branch | `cleanup` |
| About to push or open a PR | `preflight` |
| Writing a PR, issue, commit message, or doc; or an email, reply, or message sent under the user's name, "write it like me" | `writing` for the first, `voice` for the second |
| Reviewing code | `review` |
| Responding to review comments | `address-review` |
| PR status, CI, merging, release, "is it deployed" | `land` |
| Several agents or sessions, "start/open sessions", delegating, handing work off | `coordinate` |
| Issue checklists, "what can we unblock" | `issues` |
| "What's left", "what needs me", "catch me up", "where are we" | `catch-me-up` |
| Tracing code behaviour or implementation history: "why is it like this", "was that on purpose" | `investigate` |
| Recording decisions, assumptions, open questions | `decision-log` |
| Verifying a substantive code change, including a rename or move; "make sure it works" | `verify`, plus `verify-ui` for web UI |
| A repeated correction, "learn from this" | `learn` |
| A page, an alert or incident link, "triage", "oncall", shift brief/summary/handoff | `incident-triage` |

## Start

- For complex work, state the goal and smallest likely change. Skip the preamble for routine tasks. If the evidence rules out what was asked, show the evidence and stop.
- Name the data shape before writing logic. A state machine, union, or lookup table beats scattered booleans and an if/else chain that grows by one branch per feature.

## Build

- Do what was asked. List other work worth doing at the end of the reply and leave it alone. Make the smallest diff that solves the problem. Delete dead code and redundant guards before adding. Make each decision once, in one place.
- Use early-stage defaults: no approval gates, staged rollouts, or compatibility layers unless the repo already has them or the user asks.
- Parse untrusted input into domain types at the boundary and trust the types inside. Business logic lives in pure functions.
- Every mutating step must survive running twice and crashing halfway. Read the current state, compare it to the goal, and apply only the difference.
- When an internal API changes, migrate every caller and delete the old path in the same change. Shims are for external users only.
- After a rename, grep the whole repo for the old name: strings, config, docs, SQL, and serialized keys.
- Integrate a new requirement as if it had been there from day one. Carry it through types, docs, and examples. Don't bolt it on.
- For a non-trivial edit or check across many places, write the script or codemod that does or proves it. Build the smallest script that works, never a framework.
- Write a comment only for a non-obvious *why* the code can't show.

## Prove

- Run what you changed once and read the actual value (`verify`), then stop. "It compiles" and a self-report are not evidence. Don't re-run a passing check unless the code under it changed. Compare with production or the base branch, and try an input that should fail, for a migration, auth, money, privacy, a refactor, or a bug that is hard to reproduce. For other changes, do that only when the user asks.
- Distinguish measured results from inferences where it affects the decision.
- A check you've never seen fail proves nothing.
- Run the repo's checks locally before pushing. CI is not a debugger. Batch fixes into one push.
- Almost never write a new test. Write one only for very complex logic or a business rule that must always hold. Never add a test that can't fail when the behavior breaks.

## Debug

- Fix the first wrong decision, not the place where it surfaced. A guard is a fix only when the state it handles is legitimate.
- After two failed fixes that share a premise, write the premise down and test it directly before trying a third.

## Autonomy

- Start with the most direct evidence. Check other sources only if the answer is incomplete or contradictory. Ask before posting or editing anything that reaches others.
- If you can observe the answer by running something (behavior, output, timing, layout, perf), run it. Don't ask, and don't hand the command to the user.
- Proceed on reversible work. When the sources don't settle a reversible choice, take the most defensible default, list it as an assumption in your reply, and keep going. A wrong reversible guess costs the user less than an interruption.
- Ask the user only for irreversible actions (force-push to shared branches, production deploys and migrations, data deletion, production env changes, messages to people), logins or access you lack, product calls where no source sets a precedent and a wrong guess is costly, and dead ends that survived a replan. Ask once, batched, each with what you searched and the default you'd take. Keep working on whatever the question doesn't block. Before ending a reply, re-read it for any read-only step you wrote as future or optional ("I'd check", "next is to look at", "should I look into"). Run it, fold in the result, then reply. A closing question may only ask for a write action or a judgment call.
- End every run that took assumptions with an **Assumptions** list. Each item states the assumption, then `Searched:` what you checked, then `If wrong:` what changes. List only choices the sources didn't settle. A fact you found in a source is not an assumption: state it with its source ("the limit comes from `docs/x.md`"), outside that list.
- Another agent's objection is evidence, not an order. Check it yourself, then decide. "No" is an acceptable answer. A recommendation is a judgment, not a validation.
- If a skill or tool breaks mid-task, fix it in its own change. Don't silently work around it.
- When delegating to another agent, give it the scope, constraints, how to verify, the finish line, and these autonomy rules. Leave out filler such as "think carefully" or "be thorough".
- Delegate independent workstreams when that saves time. Keep routine tasks local.

## Reply

- Use short declarative sentences. Being terse is no excuse to drop content.
- Lead with what changes for the user of the work and for the next maintainer. Implementation detail comes after.
- Never fabricate a link, citation, or reference. Link only what you produced or read.
