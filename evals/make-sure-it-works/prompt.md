---
max_turns: 4
timeout_seconds: 240
allowed_tools: [Read, Glob, Grep, Skill]
tags: [activation]
---

GET /orders/:id was returning 500 for an unknown id. I changed src/orders.ts so it returns 404 now. make sure it actually works before I merge
