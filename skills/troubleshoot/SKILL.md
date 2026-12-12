---
name: troubleshoot
description: "The user's own procedure for problems in running systems: intake from a link, where to start by problem type, a cited root-cause chain, and a note to park and resume. Load when something is wrong in production, a deploy, CI, or a data pipeline: the user pastes an alert, dashboard, CI run, deploy, ticket or chat-thread link, or a production log line, and asks what's wrong or why; says 'troubleshoot', 'root cause', 'dig'; or says 'resume', 'park', 'close' or 'pattern:' about an investigation. Also the root-cause step after incident-triage."
---

# Troubleshoot

Find what is wrong in a running system and why, with evidence that holds up in an incident review. This is read-only. You diagnose, and the user decides anything that changes production.

- When the cause is in code, load `debug` to reproduce and narrow it. Fix it only when the user asks.
- For "why was it built this way", load `investigate`. Label every claim with its tiers: Direct, Supported, Inferred, Speculative, Unknown.
- For a page that needs a verdict first, load `incident-triage`. It hands the root-cause step back to this skill.

## Intake and first report

1. Find the project's setup. Tools, ownership, and the notes location are in the project's agent instructions, in `ONCALL.md` or `.oncall/config.md` in the repo, or in `~/.config/oncall/*.md`. Say in one line which sources you couldn't reach.
2. Read the input: a link, pasted logs, or text. When resuming, read the note and continue from its "Next step". Otherwise, when the project has a notes location, start a note (format below).
3. Read the known-issue notes for the component (patterns, runbooks, past incidents). They say where to look first. They are not the answer.
4. Classify the problem and start there. When the evidence points to another type, reclassify and say so.
   - **service**: error and latency breakdowns, log patterns, traces, recent deploys and config changes, dependency health.
   - **deploy**: the failing stage and its logs, canary metrics, whether the old version still serves, whether the same change failed elsewhere.
   - **ci**: the failing step's log, whether the base branch fails too, flakiness history, what the change touched.
   - **data**: job status and logs, late or wrong upstream inputs, downstream consumers and their deadlines.
5. Report what you know before going deep. Follow the block with at most six evidence bullets, each with a link.

```
🔍 <slug> · <type> · <component or area>
Symptom:  <what is wrong, since when>
Cause:    <best current hypothesis> · confidence low|med|high · evidence: <1 line>
Next:     <ONE next step, mine or theirs>
Owner:    <who should act>
```

## Root cause

1. **Start from what the user brought.** Measure the pasted error or trace: the count over a stated window, the first occurrence, whether it is still happening, and the affected slice (region, client, endpoint, tenant, version). A low aggregate error ratio doesn't make the user's evidence noise.
2. **Trace from trigger to failure, one cited hop at a time.** Cite one of these per hop: a `file:line` you opened, a log query, a metric, or a config. Look up what is upstream instead of assuming it.
3. **Explain why it started then.** Line a change up against the first occurrence, and check that the change touches the failing path.
4. **Stop** when every hop is Direct or Supported, when you reach a source you can't read (name it and its owner), or when another hop wouldn't change the conclusion or who acts. Don't ask whether to continue before that.
5. Propose a fix only when asked. Otherwise give it at most one line under "Open".

```
🔬 Root cause · <component> · <problem in plain words>
Count:    <N over window, first seen, still happening?, affected slice>
Source:   <who/what triggers it> — evidence: <link or query>
Chain:    1) <hop> → 2) <hop, with file:line / query> → … (one hop per line)
Trigger:  <what changed and when> — <tier>
Open:     <what's unproven and which source would settle it>
```

## Anything that changes production

For a rollback, deploy, rerun, scaling change, flag change, ticket transition, or message: prepare the exact step, show it, and wait for an explicit yes. A message stays a draft until the user says send. Call the problem fixed only when a metric shows it.

## Note and commands

Write the note to `issues/<YYYY-MM-DD>-<slug>.md` under the notes location. Frontmatter: `type`, `status` (open | parked | closed). Sections: `## Symptom`, `## Hypotheses` (✅ confirmed, or ❌ ruled out and why), `## Evidence`, `## Next step` (one line), `## Timeline` (`- HH:MM <what>`), `## Outcome`. Update it after each meaningful step, so a fresh agent can resume without redoing work.

- `park`: write enough state to resume from the note alone. Set `status: parked`.
- `close`: fill Outcome (cause, fix, follow-ups) and set `status: closed`. Offer a reply draft for the thread or ticket, and a `pattern:` when the lesson will recur.
- `pattern: <lesson>`: append to `patterns/<component>.md` under `## <symptom>`, with the verdict, the signal to check, and the date. Record only what happened.
