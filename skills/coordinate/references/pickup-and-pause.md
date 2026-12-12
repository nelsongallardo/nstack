# Picking up and pausing work

## Picking up someone else's work

Read what the prior session left; don't redo it. Get the branch, `git log` and `git diff` against base, the report files, the decision log, and the last messages of the transcript (the harness's transcript files, parsed in a subagent). Those records are authoritative for what was done. Re-prove only the end result, on the real artifact.

## Pausing safely

Pause only on an explicit request. Finish or back out of the current step, start nothing new, and stop nested agents. Commit all edits as one `wip:` commit, noting in the body if the tree is broken. Write a resume note: intent, current step, what's verified, next steps, key files, gotchas.
