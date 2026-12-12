# Generate and maintain a per-repo `verify-<app>` skill

A `verify-<app>` skill records the exact launch, check, drive, evidence, and stop commands for one repo, so the next run doesn't rediscover them.

## Generate it

Read the repo for the answers. Ask the user only what the code can't answer.

1. Find out:
   - which apps exist and on which ports;
   - how the app runs locally from an empty data directory, migrations and seed included;
   - what can drive it: existing end-to-end specs first, otherwise a browser-automation session;
   - what shows a side effect: the database or an API;
   - how to isolate a run: a data directory or schema per run.
2. Write `verify-<app>/SKILL.md` in the repo's skills directory. Give it the five steps of `verify-ui` with this repo's exact commands, plus a **Helpers** section for any script it ships.
3. Write a feature map in `features/` next to it:
   - `README.md`: the preconditions for every run (a fresh data directory, and never an instance this run didn't start) and an index of the feature files.
   - One file per user-facing feature. Start with the 3 to 5 most used. Each file has an H1 and one paragraph, then exactly four H2s:
     - `Sub-features`: a short ID for each.
     - `How to get to it (user POV)`: every entry point.
     - `Driving it`: starts with `Preconditions:`, then one line per step as action, exact command, observable result.
     - `Gotchas`.
   - Record the feature ID and the entry point with every evidence file. Never report an entry point you skipped as verified through a different one.
   - If the seed data lacks a precondition, the step fails and the gap goes in `Gotchas`. Never weaken a step to make it pass.
4. Run the new skill once before handing it over: launch, check, drive one feature, capture, stop, and confirm the evidence files are still there. A skill that was never run is a draft.

## Update it after the app changes

1. Drive every feature in the map, one after another. Reading the source doesn't replace this pass, even when the source looks unchanged.
2. Sort each difference you find:
   - the map is wrong: fix the map;
   - a helper or command is broken: fix it and drive the feature again;
   - the product regressed: report it. Never edit the map to match a regression.
3. Report exactly one outcome: **clean**, **changed** (one PR that edits only the skill's directory), or **blocked** (with the exact blocker).
