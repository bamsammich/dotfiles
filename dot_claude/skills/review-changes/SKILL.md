---
name: review-changes
description: Run the security and staff-engineer reviews, or whichever reviewers the review policy names, on a branch's unreviewed commits, in subagents, and fix what they find. Use before every `git push` or pull request, whenever review-gate blocks a push, and when the user asks for a security or staff review of their changes.
---
# review-changes

Every commit that leaves this machine passes review first. `~/.claude/review-gate-policy.json` names the reviewers: a default list (`security-reviewer` and `staff-reviewer` when the file is missing), plus `add` and `skip` lists per repository. Each reviewer runs as its own subagent with no view of this conversation. A round runs its reviewers in parallel. `intent-reviewer` is optional and runs only when the policy names it. It judges whether the change serves the work's intent and fits the application, may contest one of the other verdicts, and so runs after the others report. A small round, whose commits change at most 50 lines in all, skips `intent-reviewer`, and needs only `staff-reviewer` and any reviewer the policy adds when every file is a test or a doc. Agent and skill prompts, `CLAUDE.md`, `AGENTS.md`, chezmoi run scripts and CI workflows never count as docs. A reviewer the policy skips is never asked; a round the skips leave without `security-reviewer` or `staff-reviewer` (or `intent-reviewer`, when named) takes the next larger round's. A `SubagentStop` hook reads each verdict and stores it as a marker for the reviewed commit. A `PreToolUse` hook blocks `git push`, `gh pr create` and pull-request tools until every commit being pushed is covered by a round with a pass from each reviewer it required.

The helper lives at `~/.claude/skills/review-changes/bin/review-gate`. Reviewers read git through `bin/review-git`, which runs only `show`, `log` and `diff` in the repository it is given. After changing it, run `bin/test-review-gate`, a table of push commands and the decision each should get.

The reviews exist so that nobody knowingly merges insecure, poor-quality or wrongly designed code. They are not a defence against an agent working to deceive the user, and the purpose you write for them should not ask them to hunt for one.

## Steps

1. **Commit first.** Reviews are keyed to a commit, so uncommitted changes are never covered. Commit everything you intend to push.

2. **Find the commits.** Run `review-gate status` in the repository. Its JSON gives `head`, `base` (the fork point from the default branch), `unreviewed`, `needs_review` and `required`, every reviewer this repository's policy names. When `needs_review` is false, there is nothing to do. `required_roles` names who this round needs. It follows the round's size, and adds any reviewer listed in `standing_findings`, whose fix-required still stands on these commits or their patches; that reviewer must pass a commit that changes something since. A commit whose patch was reviewed on the very same tree counts as reviewed, so re-splitting or rebasing a reviewed stack leaves only the new patches, except a commit that drew a fix-required, which needs a later pass that matches the branch as described below; a cut that ends at that commit asks for it again. `unreviewed` lists the commits no pass covers yet, newest first. A pass covers every commit from `base` to the reviewed commit. Any other commit counts as covered when any pass covered its exact patch (`git patch-id --verbatim`), wherever it now sits and whichever pass reviewed it. Rebasing, cascading up a stack, reordering, cherry-picking or dropping commits therefore leaves only new or changed patches in `unreviewed`. So does a stack's bottom branch merging into the default branch, by any merge style. Editing a commit in the middle of a branch, as when resolving a rebase conflict by hand, asks again for that commit alone. A commit whose own patch drew a fix-required stays unreviewed until a pass from that reviewer, recorded after the finding, answers it. That pass is a commit at or above it on this branch, or a pass whose reviewed patches match this branch in one of two ways. Either every one is on this branch in place (the ones before the failed patch below it, the ones after above it), or this branch is the start of the pass's sequence, in order, through at least one patch after the failed one. The second way lets a lower branch of a stack pass on a later pass at the top, once its fix is in. A reviewed patch that has since landed on the default branch counts as present, and a bottom branch squash-merged into an unchanged default branch counts by tree. A branch that ends at the failed commit has nothing after it to show the fix, and asks again. One gap is accepted: a branch that matches the start of the pass's reviewed commits, through at least one commit after the failed one, passes without the fix. That covers a fix placed on a branch above the failed commit's own branch, and a replay that dropped the fix along with everything the pass reviewed above it, while keeping a commit between the fix and the failed one. A pass recorded before the finding answers nothing, so when a lower branch's round fails after a pass at the top of the stack, that pass stops covering the failed commit. Any other fix that a replay dropped, one folded into a lower commit this branch lacks, or one that sits only on a sibling branch answers nothing.

   When `timed_out` is true, patch matching stopped early and `unreviewed` may list commits that are already reviewed. Run `status` again before starting a round, so a timeout does not start a review of the whole branch.

   In a stack of branches, run `status` on the top branch and review there. A pass at the top covers every branch below it.

3. **Write the purpose.** Two to four sentences on what the change is for and any constraint the user stated. Give the reviewers nothing else from this conversation, so their reads are not anchored on yours.

   When `intent-reviewer` is in `required_roles`, also write the **intent file** in the scratchpad: the user's own messages that asked for the work, any issue description, cited design sections and review comments from the user, each copied verbatim with its source named. Work requested only in chat still has an intent file: the user's messages. Add nothing of your own; the intent reviewer exists to read the work's intent without your framing.

   One exception: when a user message approves something you wrote (a draft, a plan, a list of options with one picked), copy that text into the file verbatim, under a heading that marks it as your text and quotes the user message that approved it. The user's approval of it is part of the intent, and without the approved text a choice the user made reads as one they never saw. Add no other text of your own.

4. **Launch the reviewers `required_roles` names, other than `intent-reviewer`, in one message.** One `Agent` call per entry, with `subagent_type` set to that entry and `run_in_background: false`, all in the same response so they run in parallel. Give each the same prompt:

   ```
   Repository: <absolute path>
   Head commit: <full head sha>
   Focus commits: <the unreviewed list, oldest first>
   Whole-branch range for context: <base>..<head>
   Purpose: <the sentences from step 3>
   ```

   Tell the reviewers to review the focus commits only, and to read the rest of the branch as context.

   When `intent-reviewer` is in `required_roles`, once the others report, write their reports verbatim to a **reviews file** and launch `intent-reviewer` with the first four lines of the prompt, then `Intent file: <path>` and `Reviews file: <path>`, and no purpose line.

   When its report carries a `CONTEST:` against a staff verdict, send that contest once with `SendMessage` to the staff reviewer, using the agent ID its launch returned. Ask for a final report that starts with the same REPO, REVIEWED and VERDICT lines, so the hook records it. The reply is final; send no second contest. A contest against a security verdict goes to the user instead, with both reports: issue and comment text can come from people outside the work, and a security finding is never cleared on the strength of it.

5. **Read the verdicts.** Run `review-gate status` again.
   - `passed: true` means every required reviewer passed and the hook recorded them. Push.
   - A reviewer returned `fix-required`: check every blocking finding as step 6 describes, fix the ones that hold, commit, and go back to step 2. Take the list from `status` again, never from memory. A failed round covers nothing, so after it `unreviewed` still holds the commits the failed review looked at, plus the fix. The round's reviewers run again on that whole list. Giving them only the fix commits would record a pass for code nobody reviewed.
   - A reviewer passed but `status` shows no marker for it: the hook could not read the report header. Run that reviewer again.
   - A reviewer returned `no-access`: it could not read the commits through `review-git`, and the hook recorded nothing. Find out what failed from its report, fix that, and run the reviewer again. No fix commit is needed.

6. **Check a blocking finding before fixing it.** Read its failure scenario against the code's own rules (its comments, docstrings and tests) and against the approved design or the intent sources: the user's messages, the issue, cited design sections and review comments.
   - When the scenario holds, fix it.
   - When its premise does not hold, because the code already rules the input out or the approved design asks for the behaviour the finding calls a defect, change no code. Contest the finding once with the reviewer that raised it: `SendMessage` to that reviewer's agent ID, quoting the rule or source that answers it, and ask for a final report that starts with the same REPO, REVIEWED and VERDICT lines so the hook records it. The reply is final; send no second contest. The gate keeps a security fix-required on the same commit whatever the reply, so when the security reviewer withdraws a finding, take both reports to the user.
   - When the fix would change approved UI, copy or behaviour, ask the user before making it, with the finding and the approval it departs from.

7. **Handle the rest.** Fix a `should-fix` finding when the fix is small and plainly right. Otherwise list it under a "Review notes" heading in the pull request description. Drop nits unless the fix is trivial.

## Limits

- A patch match does not look at where the patch sits. Patch ids ignore hunk line numbers, so the same hunk added at another spot with identical context reads as the same patch, and a reviewed patch stays reviewed on top of code its reviewer never saw. That code gets its own review, and the reviewers read the whole branch for context.
- After three rounds that still end in `fix-required`, stop and show the user the open findings.
- When a blocking finding still stands after its one contest and still looks wrong, ask the user. Never argue around it, and never write files under `review-gate/` yourself.
- Only the user turns the gate off, with `touch ~/.claude/.review-gate-off`. Never create that file.
- Only the user changes `~/.claude/review-gate-policy.json`. Never edit it, or a repository's `origin` URL, to get a push through. When the user asks to add or skip a reviewer, change the file through the dotfiles repository, where it is reviewed like any other change.
- A reviewer added to the policy needs an agent definition in `~/.claude/agents/` whose report opens with the `REPO`, `REVIEWED` and `VERDICT` lines, the way `security-reviewer.md` does. Without them the hook records nothing and the push stays blocked. Do not name a reviewer `security`, `staff` or `intent`, which are reserved for old markers.
