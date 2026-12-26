---
name: verify-ui
description: "The user's own procedure for proving web changes in the real app in a browser, and for generating a per-repo verify-<app> skill. Load before claiming a UI change works, to reproduce a frontend bug, or for 'check it in the browser' and 'show me it works'."
---

# Verify UI

This skill is the web half of `verify`. `verify` says what to prove and what to compare it with. These steps cover only how to drive a web app in a browser.

If the repo has a `verify-<app>` skill, follow it instead of steps 1 to 5.

1. **Launch** the app with the repo's own dev command. Wait until the changed page renders with its data. A port that answers is not ready: migrations or seed scripts may still be running.
2. **Check the instance is yours** before driving it:
   - the process you started owns the port;
   - it serves this branch's build;
   - the seed data the flow needs is present;
   - you are past the login page.

   If the port belongs to an instance you didn't start, launch your own on another port. Never drive the user's instance.
3. **Drive the changed flow through the real UI** in a fresh browser-automation session with no saved profile. Find elements by role and accessible name, not by CSS selector. Click and type as a user would. Never call internal setters or test-only endpoints, and never force the symptom by editing state.
   For failure UI with a Retry action, exercise both outcomes: keep the dependency unavailable for one retry, then have it recover for another. Trigger the failure through an isolated fixture or controlled response, not by editing live page state. Click Retry through the UI; assert both that the primary action works again and that the old error disappears and stays gone past any fallback delay. If the product hides unwanted content, check the first rendered frame as well as the settled page; the content can flash before the final assertion. Label fixture results separately from signed-in or production verification.
4. **Capture evidence** after each action, not only at the end:
   - a screenshot that shows which app and page it is;
   - for visual or layout changes, a matching before screenshot from the base branch or production at the same route, state, and viewport width (or note why no before shot exists, such as a brand-new screen);
   - for every write, the stored value read back through a second, read-only view: an API request or a database query.

   Save the files under a gitignored `artifacts/<feature>/`. When reproducing a bug, an expected dialog, loading state, or setup step is not the bug.
5. **Stop what you started**, by process ID and never by process name. Keep the evidence files.

To generate or update a per-repo `verify-<app>` skill, read [references/per-repo-skill.md](references/per-repo-skill.md). Offer to generate one when the repo will see repeated UI work.
