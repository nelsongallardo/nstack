# A second model's review

Another model can expose an assumption you missed. Its agreement does not verify a finding. A failure you can reproduce does.

1. Create a throwaway worktree at the head SHA, so the other model can run repros without touching the real checkout. A worktree doesn't carry uncommitted changes. When the scope includes them, copy them in: `git diff HEAD | git -C <worktree> apply`.
2. Run the other model non-interactively in that worktree, in the background, with writes limited to the worktree. Give it this prompt: "Read `<absolute path to the review SKILL.md>` and review as it says. Scope: `<base>..<head sha>`. Intent: `<restatement>`. Do not edit tracked files. Write the report to `<out.md>`."
3. Merge the two reports yourself:
   - When both models found the same root cause, mark the finding `Found by: both`. Rank it by severity and evidence, not by the agreement.
   - When only one model found it, rerun its evidence yourself. Don't drop it because the other model missed it.
   - When a critical finding is still unverified, send the other model one follow-up: "Try to reproduce this: `<scenario>`. Report the command and output, or why it can't happen." The answer moves the finding to verified or to Cleared.
4. Remove the worktree.

If the second model fails or times out, report without it and say so on the `Reviewers` line.
