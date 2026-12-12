# Reading a captured profile, trace, or heap snapshot

- The artifact is a fixed dataset. Read it, don't re-run it.
- Make it queryable before reading: dump it into sqlite, one row per sample, frame, or node.
- A frame with no source mapping is not yet a diagnosis. Resolve the symbols or say they're missing.
- Without a paired before/after capture, call the result "the strongest hypothesis the artifact supports", not a confirmed cause.
- Map the finding to the file, symbol, and line that allocates or schedules. Diagnose only unless asked to fix.
