# Re-review on a new head

Use this when you are given a prior report and a new head SHA.

1. **Compare the patches.** Run `git diff <base>...<sha> | git patch-id --stable` for the old head and the new head, each against its own base.
   - When the IDs match, the patch is unchanged and its findings carry over. Inspect what changed between the old base and the new base for affected callers, dependencies, configuration, and contracts, and rerun the affected checks.
   - When the IDs differ, review the changed part of the patch.
2. **Recheck each prior finding.** Rerun its evidence command at the new head. Mark it **resolved**, **partly resolved** (say what is left), or **not resolved**.
3. **Review the fix code hardest.** A fix can introduce its own bug. The finding rules and the drop list in SKILL.md apply.
4. **Report no new finding on unchanged code**, unless a change to the patch or the base makes the failure reachable.
5. **Use the same report template**, with a "Prior findings" section first and the new head SHA in the first line.
