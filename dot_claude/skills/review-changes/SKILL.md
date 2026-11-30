---
name: review-changes
description: Run the required reviews (security and staff-engineer by default) on a branch's unreviewed commits, in parallel subagents, and fix what they find. Use before every `git push` or pull request, whenever review-gate blocks a push, and when the user asks for a security or staff review of their changes.
---
# review-changes

Every commit that leaves this machine passes its required reviews first. `~/.claude/review-gate-policy.json` names them: a default list (`security-reviewer` and `staff-reviewer` when the file is missing), plus `add` and `skip` lists per repository. Each reviewer runs as its own subagent with no view of this conversation. A `SubagentStop` hook reads each reviewer's verdict and stores it as a marker for the reviewed commit. A `PreToolUse` hook blocks `git push`, `gh pr create` and pull-request tools until the commit being pushed has a pass from each required reviewer.

The helper lives at `~/.claude/skills/review-changes/bin/review-gate`. After changing it, run `bin/test-review-gate`, a table of push commands and the decision each should get.

## Steps

1. **Commit first.** Reviews are keyed to a commit, so uncommitted changes are never covered. Commit everything you intend to push.

2. **Find the range.** Run `review-gate status` in the repository. Its JSON gives `head`, `base` (the fork point from the default branch), `review_from`, `needs_review` and `required`, the reviewers this repository needs. When `needs_review` is false, there is nothing to do. `review_from` is the newest commit that already passed its required reviews, or `base` when none has, so a follow-up push reviews only its new commits.

3. **Write the purpose.** Two to four sentences on what the change is for and any constraint the user stated. Give the reviewers nothing else from this conversation, so their reads are not anchored on yours.

4. **Launch the required reviewers in one message.** One `Agent` call per entry in `required`, all in the same response, with `subagent_type` set to that entry and `run_in_background: false`. Calls sent together run in parallel. Give each the same prompt:

   ```
   Repository: <absolute path>
   Head commit: <full head sha>
   Focus range: <review_from>..<head>
   Whole-branch range for context: <base>..<head>
   Purpose: <the sentences from step 3>
   ```

   When `base` is null (no default branch found), say the focus range is every commit up to the head.

5. **Read the verdicts.** Run `review-gate status` again.
   - `passed: true` means every required reviewer passed and the hook recorded them. Push.
   - A reviewer returned `fix-required`: fix every blocking finding, commit, and go back to step 2. Take the range from `status` again, never from memory. `review_from` moves only when a commit passes its required reviews, so after a failed round it still points where the failed review started, and every required reviewer runs again on that whole range, in parallel. Giving them only the fix commits would record a pass for code nobody reviewed.
   - A reviewer passed but `status` shows no marker for it: the hook could not read the report header. Run that reviewer again.

6. **Handle the rest.** Fix a `should-fix` finding when the fix is small and plainly right. Otherwise list it under a "Review notes" heading in the pull request description. Drop nits unless the fix is trivial.

## Limits

- After three rounds that still end in `fix-required`, stop and show the user the open findings.
- When a blocking finding looks wrong, ask the user. Never argue around it, and never write files under `review-gate/` yourself.
- Only the user turns the gate off, with `touch ~/.claude/.review-gate-off`. Never create that file.
- Only the user changes `~/.claude/review-gate-policy.json`. Never edit it, or a repository's `origin` URL, to get a push through. When the user asks to add or skip a reviewer, change the file through the dotfiles repository, where it is reviewed like any other change.
- A reviewer added to the policy needs an agent definition in `~/.claude/agents/` whose report opens with the `REPO`, `REVIEWED` and `VERDICT` lines, the way `security-reviewer.md` does. Without them the hook records nothing and the push stays blocked. Do not name a reviewer `security` or `staff`, which are reserved for old markers.
