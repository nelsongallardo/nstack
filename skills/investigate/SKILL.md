---
name: investigate
description: "The user's own procedure for how/why questions: code anchors, evidence categories, labeled claims, no code changes. Load for how/why questions about code and its history: 'how does X work', 'why is it built this way', 'why this number', 'when did this change', 'are we sure', or before changing unfamiliar code. For 'why is production doing X', use troubleshoot."
---

# Investigate

Change no code. The output is an answer with citations. For a problem in a running system, load `troubleshoot` instead.

When the user embeds a guess ("I assume it's for performance?"), treat it as a lead to check, not a conclusion to confirm.

## How does it work

Trace the code, then answer in this order: an overview someone can stop after, how it works, where things live, gotchas. Write real `file:function` references: "`UserService` calls `AuthClient.refresh()`", not "the service delegates to the client".

## Why is it this way

1. **Anchor on the code's history first.** Run `git blame -L <start>,<end> <file>`, `git log --follow -p -- <file>`, and `git log -S '<exact string>'`. Read each commit body, and each PR's body and review comments (`gh pr view <n> --comments`). Grep the tests that name the symbol: they hold the edge cases that motivated a change.
2. **Search every evidence category.** For each one you skip, write the reason.
   - Source control and PR reviews. Always.
   - The issue tracker. Parent issues carry the why.
   - The decision records in the project's docs (`decision-log`).
   - Specs and long-form docs. Where a doc disagrees with the code, report the difference as a finding.
   - Logs, metrics, and error tracking. When a measured value from just before the PR matches a threshold constant, the number came from data.
3. **When the target is defensive** (a null check, retry, timeout, rate limit, or flag), search for the incident behind it: reverts, re-applies, and "add defensive check" commits.
4. **Quote, don't summarize.** One verbatim quote with a precise citation beats a paragraph of summary. A diff shows what changed, not why: "limit 50→100" is not a reason. Evidence about Y doesn't answer a question about X.

## Label every claim

Each claim sits in exactly one tier:

| Tier | Phrasing |
|---|---|
| **Direct** | Someone wrote the reason down. "This exists because X." Cite it. |
| **Supported** | Several indirect items agree. "The evidence points strongly to X: …" |
| **Inferred** | "Given A and B, C seems likely because D." |
| **Speculative** | "One possibility is X, but we have no direct evidence." |
| **Unknown** | "We searched A and B, scanned the 6 PRs that touched this file, and grepped for the threshold. None surfaced a rationale." |

- Write "because", "was designed to", "fixes", or "the team decided" only next to a citation. Never write them for an inference.
- Never cite code as evidence of its own intent. A consistent pattern may be copy-paste.
- When sources contradict each other, show both.
- An empty search is a finding. Report what you searched. Don't fill the gap with a guess: the user will act on it.

## Why-answer format

- **What we found**: Direct and Supported claims, each cited.
- **What we can infer**: Inferred claims, with the reasoning.
- **Competing hypotheses**: evidence for and against each.
- **What we don't know**, and who would likely know.
- **Sources consulted**: one line per category, including "not searched: <reason>".

When the question precedes a change, end with a **Preserve / Change / Avoid / Risk** list for that change.
