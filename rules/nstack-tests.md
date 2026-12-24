---
trigger: glob
globs: "**/*.test.*, **/*.spec.*, **/test/**, **/tests/**, **/__tests__/**, **/test_*.py, **/*_test.py"
paths:
  - "**/*.test.*"
  - "**/*.spec.*"
  - "**/test/**"
  - "**/tests/**"
  - "**/__tests__/**"
  - "**/test_*.py"
  - "**/*_test.py"
---

Before you write or change a test in this session, load the `nstack:tests` skill with the Skill tool if it is not loaded yet. It holds the user's own rules for which tests to write and how.
