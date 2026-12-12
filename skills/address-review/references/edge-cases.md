# Classification edge cases

**Default to fix.** These comments have proven consistently real:

- Findings in code that reimplements native browser behavior (sticky clones, forwarded wheel or touch events, mask hit-testing, observer vs React state timing).

**Don't widen a deliberately narrow condition.** "Retry the fallback on any error" is wrong when the fallback exists for one case, such as `ENOENT` meaning "binary not installed". Widening it hides the real error behind the fallback's error. Do fix a missed case in the same category, such as `EACCES`.

**Already fixed later in this PR.** Before dismissing on that ground, confirm the guard runs before the side effect it protects.

**Third review pass on the same PR.** Lean toward dismissing patterns that `dismissal-patterns.md` documents as noise. Never do that for security, auth, billing, data, or migration comments.

**Stacked PRs.** Fix in the lowest PR that owns the code, never at the tip. If the owning PR already merged, make a new PR on top.
