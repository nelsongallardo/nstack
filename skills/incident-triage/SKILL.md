---
name: incident-triage
description: "The user's own procedure for on-call incident triage: a one-glance verdict (impact, status, tested cause, one action, who to escalate to), a per-rotation config for tools and ownership, read-only until the user says yes. Load when the user got paged, pastes an alert or incident link or ID from a paging, monitoring, or error-tracking tool, says 'triage', 'oncall', 'is this real', 'what's on fire', or asks for a pre-shift 'brief', end-of-shift 'summary', 'handoff', a 'drill', or to record a 'pattern'."
---

# Incident triage

The reader may have just been woken up. In one glance they need: is this real, how bad, what do I do now, and who do I wake up. You investigate. The user decides anything that changes production.

**Read-only until the user says yes.** For a rollback, deploy, restart, scaling change, flag change, merge, incident-state change, or message to people: prepare the exact command or draft, show it, and wait for an explicit yes. Never call an incident fixed without a metric that shows recovery.

## Triage a page

1. **Load the rotation config.** It holds everything specific to the team: coverage, tools, ownership, escalation, runbooks, channels, the notes location, and house rules. Look in this order:
   - a path the user gives, or one their instructions name;
   - `ONCALL.md` or `.oncall/config.md` in the repo;
   - `~/.config/oncall/*.md`. When there are several, pick by the alert's service, or ask once.

   House rules in the config win over this skill. When no config exists, don't block a live page on setup: triage with the tools that are connected, say in one line that no config was found, and afterwards offer to write one from [references/config-template.md](references/config-template.md).
2. **Sweep the read-only sources in one parallel batch**, then follow what looks anomalous. Answer:
   - **Is it ours right now?** Service, owner, severity, and whether this shift covers it. When the shift doesn't cover it, say so on the first line and recommend ack-and-defer, unless user impact is visible.
   - **Is it real, and how big?** Whether it is still firing, the service's key signals (errors, latency, saturation, traffic) against normal, the trend, and who is affected.
   - **Seen before?** Read the pattern notes and the runbook for this alert. Confirm a matching pattern against live data before relying on it.
   - **Bigger than this service?** Other firing alerts, upstream dependencies, the cloud provider's status. When many things are red at once, name the shared cause instead of triaging one leaf.
   - **What changed near the start time?** Deploys, config and flag changes, traffic shifts, infrastructure events.
3. **Test the cause before naming it.** A change near the start time is a hypothesis. Compare it with the last good state, and check that the errors begin at the change and in the paths it touched. When you can't test it, write "unknown, testing X" with low confidence.
4. **Give the verdict within a few minutes**, even when something is still unknown, and keep digging after. Lead with this block and put nothing above it. When the config defines its own verdict format, use that one.

   ```
   🚨 <service> (<severity/tier>, <owner>) — <alert in plain words>
   Impact:   <who/what is affected, how much; "none visible" is a valid answer>
   Status:   <still firing? trend: rising / flat / recovering>
   Cause:    <tested hypothesis, or "unknown — testing <X>"> — confidence <low|med|high> — evidence: <1 line>
   Do now:   <ONE action: wait & watch N min | roll back <change> | follow runbook step X | escalate>
   Escalate: <who to page + where>
   Runbook:  <link, or "none found">
   ```

   When a known pattern matched, say so in `Cause:`. After the block, add at most five bullets of the strongest evidence. End with a question only when it asks for a write action.
5. **Record it.** When the config sets a notes location, append a timestamped entry to the incident note. Read [references/notes-format.md](references/notes-format.md) before writing a note or a pattern. Without a notes location, keep the timeline in the conversation and offer it at handoff.
6. **Hand the "why" to `troubleshoot`.** When the user pastes logs or a trace, asks why, says "dig", or the alert resolved but errors continue, load `troubleshoot` without asking and pass along what you gathered. The read-only rule still applies.

## Shift modes

Run one when the user asks for it. Skip any part the config gives no source for.

- **Brief** (before a shift): what is firing, open incidents and handovers, recent risky changes to the most critical services, provider incidents, and a table of covered services with owner, runbook, and escalation. Write it to the notes location and reply in about five lines.
- **Summary** (end of a shift): each page with time, service, verdict, action, and outcome; what is still open; and each place the runbook was missing, wrong, or outdated. Draft a team message. Offer a doc change for each runbook gap.
- **Handoff**: what happened, the current state, and what the next shift should watch, ready to paste into the team channel. Update the pattern for the alert.
- **Drill**: pick a recent resolved page and present it as if it had fired now, with the outcome hidden. Let the user drive with only the data up to the alert time, then reveal the outcome and compare. Offer to record the lesson as a pattern.
- **"pattern: …"**: update the pattern file right away.
