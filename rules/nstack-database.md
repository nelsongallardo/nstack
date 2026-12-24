---
trigger: glob
globs: "**/migrations/**, **/supabase/**, **/prisma/**, **/drizzle/**, **/*.sql"
paths:
  - "**/migrations/**"
  - "**/supabase/**"
  - "**/prisma/**"
  - "**/drizzle/**"
  - "**/*.sql"
---

Before you write or change a migration, schema, query, access policy, or grant in this session, load the `nstack:database` skill with the Skill tool if it is not loaded yet. It holds the user's own rules for database work on any engine.
