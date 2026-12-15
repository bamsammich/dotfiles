# Phase 5: Debate rounds

Load this file at the start of Phase 5. The roles, panel and inputs are in `SKILL.md`.

**Files.** Keep the debate in one folder of session scratch space. Each file in the table is written for the user to review, so keep every one a table with one row per item.

| File | Holds |
|---|---|
| `rebuttal-list.md` | Facts you checked, as F-a, F-b, and so on, each with its source. Then: Item, Authors, Concerns, Proposed change, Evidence and caveats. |
| `round1-<seat>.md` | One file per proposer: Item, Vote, Reason or evidence, Question for the authors. |
| `round2-threads.md` | New facts. Then: Item, Authors, Round 1 votes, Objections and questions for the authors, and the authors' answer. |
| `round3-ballot.md` | New facts. Then: Item, Authors, Final text. |
| `round3-votes.md` | Item, one column per seat, ACCEPT count, Result with the reason for any REJECT. |

## Step 1: Rebuttals

Send each proposer the Rebuttal message from `references/templates.md`, with the design, requirements, can't-miss list and evidence packet.

Then build `rebuttal-list.md`.

1. Merge changes that two proposers raised on their own into one item, listing both as authors.
2. Number the items X1, X2, and so on.
3. Check against the source every fact an item rests on that you can check. Record each as an F-id. An item whose central fact is false stays on the list with the F-id beside it, and its author may withdraw it in round 1.
4. Strike an item that would leave an in-scope requirement uncovered or would contradict a requirement, citing the R#.

## Step 2: Round 1

Send every proposer the list. Each votes on every item it did not write:

| Vote | Meaning |
|---|---|
| ACCEPT | Take the item as written. |
| REFUTE | Reject it. Evidence is required. |
| AMEND | Take it only with a stated change. |

Any vote may carry a question for the item's authors. An author may withdraw or amend its own items.

## Step 3: Round 2

Write `round2-threads.md`. Answer a question yourself, as a new F-id, when the source settles it. Send each author the rows of its own items. The author concedes, amends or defends, with evidence, and its answer becomes the item's final text.

- A withdrawn item leaves the ballot unless another proposer takes it over as its author in this round.
- An amendment that changes an item's mechanism becomes a new item, authored by the proposer who wrote the amendment.
- When the authors of one item write different final texts, both go on the ballot, as X1-a and X1-b.

## Step 4: Round 3

Send every proposer the ballot. Each votes ACCEPT or REJECT on every item, its own included, with a one-line reason, and names its preferred form of any split item.

An item passes when more than half the panel accepts it. When both forms of a split item pass, the form with more ACCEPT votes wins, and a tie goes to the form more proposers preferred.

## Step 5: Check the passed list

1. **Minority objections.** Check each REJECT reason on a passed item against the source. When one holds, write the fix the item needs beside it.
2. **User requirements outrank votes.** A passed item that contradicts a requirement the user confirmed, or added during the debate, is struck whatever its vote.
3. **Conflicts.** When two passed items conflict, the one with more ACCEPT votes wins. On a tie, ask the user.

## Step 6: Apply

Apply every passed item, with its Step 5 fix, then run the Phase 4 Step 7 re-gate. The panel's vote is the decision, so nothing waits for the user. Record each struck or withdrawn item with its reason.

The user sees the tally with the design at Deliver: passed items as a table of Item, Votes and Change, the Step 5 fixes, and the struck and withdrawn items. The user may reverse any applied item. A reversal counts as a requirement change, and the reversed design is verified as Phase 6 verifies any change.

