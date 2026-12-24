---
trigger: glob
globs: "**/*.ts, **/*.tsx, **/*.mts, **/*.cts"
paths:
  - "**/*.ts"
  - "**/*.tsx"
  - "**/*.mts"
  - "**/*.cts"
---

Before you edit TypeScript in this session, load the `nstack:typescript` skill with the Skill tool if it is not loaded yet. Also load `nstack:types-and-boundaries` when you add types, parsers, or API/DB boundaries. These skills hold the user's own rules; general TypeScript knowledge does not replace them. After the edit, load `nstack:verify` before you report the change, even for a rename or a move.
