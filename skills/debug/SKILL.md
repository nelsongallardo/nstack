---
name: debug
description: "The user's own debugging procedure: recorded state first, reproduce on the user's surface, runtime evidence, fix at the root, what to do after two failed fixes. Load for a bug to reproduce and fix in code: a wrong result, error, failing test, leak, flaky behavior, 'still broken', or a stack trace from code you're changing. For a problem in a running system (alert, deploy, CI run, data pipeline), start with troubleshoot."
---

# Debug

Ship only lines that trace to runtime evidence. A fix that "might help" is a hypothesis, not a fix. When evidence refutes a hypothesis, revert everything it motivated.

1. **Read what the system already recorded** before forming a theory: logs, database rows, queues, state files, deploy and CI logs. Never delete sessions, clear overrides, or toggle settings to hide a symptom you can't explain.
2. **Reproduce it yourself on the surface the user hit**: the same endpoint, page, command, or job. If it won't fire, synthesize the trigger or add instrumentation until it does. Script the repro when that is cheap, and run it before the fix.
3. **Narrow with runtime evidence.**
   - Seed hypotheses from the code's history: `git log -S '<symbol>'`, `git log -L :<fn>:<file>`, recent `fix:` commits in the area.
   - Binary-search: take the split that cuts the most remaining problem space, observe, eliminate.
   - Instrument the running process (a debugger, a profiler, temporary structured logs) instead of theorizing from source.
   - Confirm the surviving mechanism at runtime before you design the fix.
4. **Fix at the root.** Ask "why" until the answer is a wrong decision in the code, not a consequence of an earlier one, and fix it there. Guards, retries, swallowed errors, and clamped values hide bugs: a guard is a fix only when the state it handles is legitimate. Then grep for siblings of the same mistake.
5. **Rerun the original repro on the same surface** (`verify`). An inconclusive result, or a check on a different surface, is not a pass. Keep the repro as a test only when `tests` says the logic earns one.

## When fixes keep failing

After two failed fixes in one direction, or repeated corrections from the user, stop stacking fixes. Write down the premise the failed fixes share, find an observation that would come out differently if it were false, and make that observation.

When the user rejects a diagnosis, stop repeating it and look for the conflicting evidence. The user is authoritative about intent. Technical causality still needs verification.

For a profile, trace, or heap snapshot someone captured, read [references/captured-artifacts.md](references/captured-artifacts.md).

## Reply

Give the root cause with its evidence, the fix, the failing-then-passing repro output verbatim, what you ruled out, and any always-on signal (a log field, metric, or error code) that would have shown the cause at first look.
