---
trigger: glob
globs: "**/*.py, **/pyproject.toml"
paths:
  - "**/*.py"
  - "**/pyproject.toml"
---

Before you edit Python in this session, load the `nstack:python` skill with the Skill tool if it is not loaded yet. It holds the user's own Python rules; general knowledge does not replace them. After the edit, load `nstack:verify` before you report the change, even for a rename or a move.
