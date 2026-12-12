---
name: decision-log
description: "The user's own way to record decisions, assumptions, and open questions as durable entries in the project's docs, linked to the PRs that depend on them. Load for 'document this decision', 'write that down', 'add the assumptions/open questions', or any decision someone will review later."
---

# Decision log

Record a decision, an assumption, or an open question where the team will find it later. An assumption taken during an ordinary task goes in the reply's **Assumptions** list, not here. Write an entry when the user asks, or when a later change will depend on the decision.

**Where:** the project's own place for decisions: a `docs/decisions/` or ADR folder, a docs repo, or an open-questions doc. Check the user's personal rules before writing anywhere outside the repo.

```
### <Decision title>  (decided YYYY-MM-DD)
Decision: <one sentence>
Why: <the reason, with evidence or "assumption">
Alternatives: <rejected, one line each>
Implemented in: <PR links>
Revisit if: <the condition that would change it>
```

```
### <Assumption>  (status: unconfirmed | confirmed by <who> YYYY-MM-DD | rejected)
Assumption: <what we're acting as if were true>
Risk if wrong: <concrete consequence>
Implemented in: <PR links that depend on it>
Ask: <the exact question, and who can answer it>
```

- Label each claim with `investigate`'s tiers: Direct, Supported, Inferred, Speculative, or Unknown.
- Write each open question so the person can answer it without context: one question, the default you're acting on, and the risk. Group questions per person, riskiest first.
- Link every PR that implements a decision or depends on an assumption. When an assumption is confirmed or rejected, update its status and open an issue for each PR that now needs changing.

In the reply, link what you recorded and list the open questions with who each is waiting on.
