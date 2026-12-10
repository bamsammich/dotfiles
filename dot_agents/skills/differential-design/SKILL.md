---
name: "differential-design"
description: Run independent design proposals through a completeness gate, can't-miss review and simplicity tiebreak to choose the simplest complete design, with or without existing code.
---

# Differential design

Several independent proposers each design a solution to the user's problem from a different angle. As the arbiter, you then work through four steps.

1. Disqualify every proposal that leaves an in-scope requirement unaddressed.
2. Eliminate every proposal that carries an unmitigated catastrophic risk.
3. Rank the survivors by countable complexity.
4. Select the winner, or synthesize a design from the pieces.

The proposers then rebut the chosen design and vote on each other's changes, and every change a majority passes is applied. A fresh verifier confirms that every design-level "How?" is answered and that no two parts of the design contradict each other. Gaps the verifier finds go back to the panel, which proposes fixes and votes on them. The user is asked only what agents cannot settle: their preferences, facts about their own setup, and permissions. A problem too large for one panel is split into components, each designed this way, and the components are then integrated and debated as a whole. The user gets the design.

Runs keep no design history, so no past decisions, proposals or judgments carry over.

Generic domain knowledge does persist. Facts about technologies, with public sources, go into the corpus, which is a directory of markdown files by default. Later runs on any project start with those facts instead of researching them again. Facts about the user's own systems are read fresh from the code every run, and are never stored.

The run also reads any documentation-search server it can reach, such as a docsearch server. When the user names such a server as the corpus, the run writes new facts there instead of the directory. The skill never depends on a server.

## Ground rules

- **Completeness is a gate; simplicity is only a tiebreak.** A design that is simple because it skips an in-scope requirement fails. It does not win.
- **Agents decide; the user decides only what is theirs.** The panel and you settle anything evidence or argument can settle. A question goes to the user only when the answer is one of three kinds:
  - their preference;
  - a fact about their own setup that no source holds;
  - their permission.

  Each question names its kind.
- **Not-addressed words.** The following count as "not addressed" anywhere they stand in for a mechanism:
  - "later", "TODO", "TBD", "as needed", "appropriately", "suitable"
  - "handle" with no mechanism named
  - a passive sentence with no actor
- **Isolation.**
  - Until Phase 5, proposers never see each other's output or your leanings.
  - The verifier never sees the proposals.
  - Every subagent prompt states its allowed inputs, and the subagent gets nothing else.
- **Allowed sources.**
  - Use only the repo, corpus directory, documentation-search tools (for example a docsearch server) and web search.
  - Never use email, chat, cloud drives, note apps, calendars, finance, company wikis or ticketing tools.
- **No internal identifiers leave the session.** Unless the user says the project is public, every query sent to a service outside this session uses only generic technology terms. Web search and any corpus not on the user's own machine count as outside services. The same limit applies when the idea has no code. Never include internal names, hostnames, paths or code.
- **No secret values.** Never copy a secret value (credential, token or key) into the evidence or any prompt. Say only where it lives.
- **Only generic facts go in the corpus.** Each rule applies to both kinds of corpus, a directory or a server the user named.
  - Only you write to the corpus.
  - Every line must be a fact about a public technology, with a public URL as its source.
  - Never write anything about the user's own code, systems, employer or project, and never write judgments.
- **Working notes stay internal.** Step results and scores are your working notes. The user sees only the Checkpoint, any question a step allows, the Phase 5 debate files and tally, repair votes, and what Deliver lists.
- **No subagent tool.** If the session cannot launch subagents, play every role yourself:
  - write each proposal in full before starting the next;
  - verify last, working only from the verifier's listed inputs.

  The best status a design can reach this way is **complete (single-context)**. That status means that the proposals were not independent and that the verification was not fresh. Say so in the reply.

## Phase 1: Frame

### 1. Draft requirements

Number the requirements `R1..Rn`. Each one is a single testable statement, tagged **in scope**, or **out of scope** with a one-line reason.

Draw them from what the user said. Then add each item of the default checklist that applies, marked `(checklist)`:

- access and security
- data integrity and migration
- rollback
- observability
- failure handling
- cost
- operational ownership
- testing

Phase 2 may add requirements the evidence implies.

### 2. Can't-miss list

Mark each item **triggered**, or **N/A** with a reason.

- data loss or corruption
- security or privacy exposure
- irreversible step
- impact beyond the changed parts
- cost runaway
- silent wrong results

### 3. Size

Size weighs how much must be satisfied and how much must be built. The size is the highest that any signal in the table reaches. Any triggered can't-miss item forces at least M.

| Signal | S | M | L | XL |
|---|---|---|---|---|
| In-scope requirements, not counting `(checklist)` items | ≤5 | 6–12 | 13–20 | >20 |
| Subsystems the design must define | 1–2 | 3–4 | 5–6 | >6 |
| New places state will live (expected) | 0–1 | 2–3 | 4–5 | >5 |
| Reversibility | easy | costly | irreversible | no XL signal |

**Counting subsystems.** Group the requirements by the part of the design that would own them, such as translation, data storage, visual feedback or user interface. Each group is one subsystem. A concern that every other part depends on counts as its own subsystem. Approval, logging and rollback are typical examples.

Size XL runs Phase 2A, which splits the problem into components before any panel designs the whole.

## Phase 2: Evidence

### Sources

Gather the facts the requirements depend on. Work through these sources in order, skipping any that are unavailable.

1. **The corpus** (see The corpus): the named server if there is one, or else the directory.
2. **Other documentation-search servers.** Query any other such server the session can reach, for the domains the problem touches. Only read from these servers. Their facts use `src: <server>: <document §section>`. Having none is normal. Never stop or ask because one is missing.
3. **The repo**, if there is one. Read it for facts about this system.
   - If the reading would exceed about 20 files, delegate it to up to 2 scout subagents (model `sonnet`), one per area, using the Research template.
4. **The user.** Record what they said, including their intended stack.
5. **Web search.** Use it for whatever remains.

### The corpus

Load `references/corpus.md` before reading the corpus, and again before writing to it at Deliver. It says which corpus to use (a documentation-search server the user named, or a directory), the line format, and the rules for reading, writing and retracting facts.

### Evidence packet

The evidence packet exists only for this run and holds facts only. Anything phrased as "should", "better", "recommend" or "prefer" is a judgment and is left out.

Number each entry, as in this example.

```
E7 | tags: postgres, data | observed | Advisory locks are session-scoped and are lost under transaction-mode pooling. | src: corpus: pgbouncer-docs §features
E8 | tags: auth, data | observed | Sessions are stored in Redis and expire after 24 hours; no refresh path exists. | src: internal/auth/session.go:88
```

| Field | Contents |
|---|---|
| Tags | Topic tags, plus at least one kind tag: `api`, `data`, `ops`, `ci`, `deploy`, `incident`, `security`, `cost`, `stack`, `user-intent`. |
| Confidence | `observed` (read from a source), `inferred` (add `from: E-ids`), `user-stated`, or `unverified` (an old or version-mismatched corpus line, not yet re-checked). An `unverified` entry never backs a claim. |
| Source | A file and line, `corpus: <domain file, document or §section> (<URL>)`, a URL, or `user`. |

### Research template

Scouts in this phase and research in Phase 4 Step 6 use the Research template in `references/templates.md`. Load it before launching either. When you add the returned lines to the packet, renumber them as E-ids, and rewrite each `from: line N` as the matching E-id.

### Checkpoint

1. Add any requirements the evidence implies.
2. Recompute the size.
3. Then, by size:
   - **M, L or XL:** show requirements and scope, can't-miss list, subsystem list, and size with the signal that set it. Wait for confirmation or correction. The user may change the size. If no person is present (scheduled or unattended run), proceed and record the requirements as unconfirmed.
   - **S:** state these in two or three lines and continue.

After this point the requirement list changes only in Phase 4 Step 1, through a `CHALLENGE I#` accepted in Phase 2A, or by a user answer.

## Phase 2A: Decompose (size XL only)

At size XL, load `references/decompose.md` and follow it before Phase 3. One panel cannot hold an XL problem, so the panel proposes and debates a cut into components with an interface contract sheet. Each component then runs Phases 3 to 6 at its own size, cross-cutting components first, and an integration run joins them and is debated.

## Phase 3: Panel and proposals

### Panel size

| Size | Proposers | Word cap per proposal |
|---|---|---|
| S | 3 | 300 + 40 per in-scope requirement |
| M | 4 | 500 + 40 per in-scope requirement |
| L | 5 | 700 + 40 per in-scope requirement |
| XL | Per component, at its own size, then L for integration (Phase 2A) | As for each run's size |

### Lenses

Each proposer gets a lens. A lens has four parts: an objective, an evidence slice, a hard constraint and a default model. Proposals differ in substance, not just in tone, because all four parts vary.

| Lens | Objective | Evidence slice (by kind tag) | Hard constraint | Model |
|---|---|---|---|---|
| Minimal-delta | Fewest changes to what exists | Full packet | No new technology | sonnet |
| Clean-slate | Best design for the requirements alone | `user-intent`, `stack`, `security`, `cost` only | Ignore how the current code does it | opus |
| Buy-not-build | Use an existing product, library or managed service | Full packet; may use web search | As little custom code as possible | sonnet |
| Failure-first | Survives faults and bad deploys | `ops`, `ci`, `deploy`, `incident`, `data` | Every component states its failure behavior | opus |
| State-first | Simplest correct data ownership | `data`, `api` | One writer per data item | opus |
| Operability | Least ongoing toil for whoever runs it | `ops`, `deploy`, `cost` | No recurring manual steps | sonnet |

**Composition rules**

1. **Seat 1:** Minimal-delta. For an idea with no code, Clean-slate takes this seat instead.
2. **Different mechanism:** at least one seat goes to Clean-slate or Buy-not-build.
3. **Remaining seats:** fill them with the lenses whose objective most directly serves the in-scope requirements or a triggered can't-miss item.
4. **Invented lenses:** you may invent a lens when the problem needs one. Give it all four parts.
5. **Empty slice:** if a lens's slice is empty (common for ideas), give it the full packet and tell it to mark what it assumes as UNVERIFIED.
6. **Models:** if a default model is unavailable, use the closest available one. Keep at least two distinct models on the panel when two are available. If only one is, say so in the reply.

**Corpus access for proposers.** If the session has documentation-search servers, including a named corpus server, every proposer may query them read-only. Proposers never read the repo or the corpus directory; only you and the scouts do.

### Launch

Launch all proposers in a single message so they run in parallel. Wait for every one to finish before reading any of them.

Fill in the Launch template from `references/templates.md`, and add nothing from your own view.

## Phase 4: Arbitrate

Work through the steps in order, and note each step's result for every proposal in your working notes.

### Step 1: Challenges

1. Accept or reject each `CHALLENGE` or `MISSING` line, giving a reason.
2. Accepted changes update the requirement list.
3. Gate each proposal against the wording it was given. Never disqualify a proposal for missing a requirement it never saw. Step 7 must cover any new or reworded requirement in the chosen design.

### Step 2: Gate

Disqualify a proposal, citing the R#, if any in-scope requirement:

- has no coverage row, or
- has a coverage row that uses a not-addressed word, or
- has a trace that, followed step by step, does not satisfy the requirement's testable statement.

UNVERIFIED assumptions do not disqualify. They carry forward to Step 6.

### Step 3: Trace and can't-miss

1. **Trace.** Cut every component that serves neither a requirement nor a can't-miss item, then re-run Step 2.
2. **Can't-miss.** Eliminate a proposal that leaves any can't-miss item unmitigated. Items marked N/A at framing count too, when this design makes them relevant.

### Step 4: Diversity check (size M and larger, once)

Run this step only when there are at least two survivors and all of them share one mechanism class. Launch one more proposer with the Clean-slate objective, evidence slice and model, plus a hard constraint forbidding that class. Run Steps 2 and 3 on its proposal.

### Step 5: Score

Recount each survivor's complexity yourself.

| Item | Points |
|---|---|
| New component | +1 |
| New technology not already in the stack | +2 |
| New place state lives | +2 |
| New failure mode | +1 |
| Cross-team dependency | +3 |
| Irreversible step | +3 |
| Recurring manual step | +1 |

The lowest score wins. Break ties in this order.

1. fewer places state lives;
2. fewer new technologies;
3. the earlier panel seat (the Step 4 extra proposer ranks after all seats).

### Step 6: Discriminating questions (at most once per run)

Run this step only in one of these cases:

- the top two scores are within 2 points;
- the leader rests on an UNVERIFIED assumption or on a fact a proposer found itself.

Then work through these steps.

1. For each unknown, write "if X then Pa wins; if Y then Pb wins". Keep only the unknowns that flip the winner. For a single leader, write "if X the leader holds; if Y the next survivor wins".
2. Resolve researchable unknowns yourself, or with one research subagent using the research template. Re-check any proposer-found fact against its cited source, and add confirmed facts to the packet.
3. Ask the user only the unknowns that are theirs to answer (Ground rules), at most 3 questions in one message.
4. Pick the lower score for every other unknown, using the Step 5 tiebreaks, and leave the unknown open. Phase 5 puts it before the panel. Do the same for the user's unknowns when no person is present.

### Step 7: Choose or synthesize

**Choose.** Take the winner as it stands, or merge in parts from other survivors when that lowers the score or closes a gap.

**Design format.** The chosen design consists of a components table in the proposer format, numbered decisions (D#) and coverage rows.

**Requirements for the design.**

- Every component keeps the R-ids or can't-miss items it serves.
- Every borrowed component's interfaces are restated against the components it now connects to.
- Requirements accepted in Step 1 are covered.
- **Claim check.** Every claim about how a library, service or command behaves is backed by an E-id that is not `unverified`. If it is not, confirm it now against a public source and add it to the packet as an `observed` E-id. Re-check any `unverified` corpus fact the design relies on the same way. Otherwise mark the claim unconfirmed.
- Every UNVERIFIED assumption, unconfirmed claim and open unknown stays marked on the rows that depend on it.

**No survivors.** If no proposal survived Steps 2 and 3, build the design yourself, in three steps.

1. Start from the components whose coverage rows were sound, from any proposal.
2. Cover the gaps.
3. If you cannot cover a gap, leave it open and mark it for Phase 5, where the panel proposes fixes. Ask the user only when the gap needs their answer (Ground rules), at most 3 questions. If no person is present, leave those gaps open.

**Re-gate.** Run Steps 2 and 3 on the whole design before verifying.

1. If it fails, fix the failing rows yourself and re-gate once more.
2. If it still fails, fall back to the best unmerged survivor that passes. Fall back at most once per run.
3. If none passes, continue with the design and keep the failures as open rows.

## Phase 5: Debate

Run this phase at every size, right after Phase 4. Skip it only under the no-subagent fallback.

Rebuttal between independent designers is the core of the method, as it is in a differential diagnosis. The proposers whose designs lost know the alternatives in detail, and they find simplifications and missed failure paths that a requirement check does not look for. In this phase they propose changes to the chosen design, vote on each other's changes, and argue with each item's authors before a final vote. Phase 6 then verifies the debated design and sends what it finds back to this panel.

| Role | Does | Never |
|---|---|---|
| Proposer | Proposes changes, votes, and answers objections to its own items | Votes in round 1 on its own items |
| Arbiter (you) | Merges and numbers items, routes messages, checks facts, tallies votes | Votes, argues for an item, or rewrites an item's text |

**Panel.** Every Phase 3 proposer takes part, the Step 4 extra proposer too, whether or not its design survived. Resume each one with its own context where the session allows it, by sending a message to its agent ID. Otherwise launch it fresh on its original model, with its proposal pasted in.

**Inputs.** From this phase on, a proposer may read the chosen design, requirements, can't-miss list, evidence packet and debate files. It may also read the repo, citing `file:line` for every claim about it. The rule on outside services still applies.

**Rounds.** Load `references/debate.md` and run its six steps, which keep the debate in one scratch folder of tables for the user to read.

1. **Rebuttals.** Each proposer proposes up to 3 changes. You merge them into numbered items and check their facts.
2. **Round 1.** Each proposer votes ACCEPT, REFUTE or AMEND on every item it did not write.
3. **Round 2.** Authors answer objections, and their answers become the items' final text.
4. **Round 3.** Every proposer votes ACCEPT or REJECT. An item passes with more than half the panel.
5. **Check.** You test minority objections, strike items that contradict a confirmed requirement, and settle conflicts.
6. **Apply.** You apply every passed item. The user may reverse any of them at Deliver.

Then go to Phase 6.

## Phase 6: Verify

**Who verifies.** The verifier is a fresh subagent: model `sonnet` at S and M, `opus` at L and for an integration run. The only exception is the no-subagent fallback in Ground rules. The verifier must never be the context that chose or merged the design.

**Allowed inputs, and nothing else:**

- requirement list and scope;
- can't-miss list;
- final design (components, decisions, coverage);
- evidence packet;
- list of open unknowns, UNVERIFIED assumptions and unconfirmed claims.

### Verifier prompt and How-ledger rules

Load `references/templates.md` and send the verifier its prompt, with the How-ledger rules pasted in. The ledger asks five questions of every new or changed component: trigger, inputs, outputs and state, failure, and deployment. It traces each in-scope requirement through the design, checks every interface edge for one writer and agreeing formats, and re-checks every can't-miss item. Each row ends ANSWERED, OPEN, OUT-OF-SCOPE or IMPLEMENTATION-DETAIL.

### Repair by the panel (at most 2 rounds)

The debate panel repairs the design, not you alone.

1. **Items.** Turn each OPEN row, contradiction and can't-miss problem into a repair item, V1, V2 and so on, quoting the verifier's reason. Fix an item yourself only when the fix changes no mechanism, as with a rename, a missing citation, or wording that replaces a not-addressed word. Record each such fix.
2. **Answers.** Send the remaining items to the Phase 5 panel, with the same inputs as in Phase 5. Each proposer answers every item with one of these:
   - a fix, naming the components it touches, with evidence;
   - `NEEDS-USER: <question>`, naming its kind (preference, setup fact or permission);
   - `ACCEPT-OPEN: <reason>`, when the item can stay open without leaving any requirement uncovered.
3. **Vote.** Merge the answers per item into `repair-<round>.md`, one row per item, and send it back. Each proposer votes ACCEPT or REJECT on each fix with a one-line reason, as in Phase 5 Round 3 (`references/debate.md`). A fix passes with more than half the panel. Run the Phase 5 checks (`references/debate.md`, Step 5) on the passed fixes.
4. **User questions.** Ask the NEEDS-USER items that a majority raised, or that no passed fix answers. Send them in one message, at most 3, each naming its kind. If no person is present, leave them open.
5. **Apply.** Apply the passed fixes and the user's answers. If a fix adds, removes or rewires a component, run the Phase 4 Step 7 re-gate first.
6. **Re-verify.** Send the updated design, marked with what changed, to a fresh verifier subagent with the same allowed inputs. It re-checks all of these:
   - rows that were OPEN;
   - reported contradictions and can't-miss problems;
   - all rows of a changed component;
   - requirement rows whose trace passes through a changed component or decision;
   - interface edges that touch a changed component.
7. **Limit.** Anything still open after 2 rounds stays open.
8. **Fallback.** If a re-gate falls back to a different survivor during repair, run Phase 5 on that survivor, then restart verification. The repair-round count does not reset.

Under the no-subagent fallback, play the panel yourself in each repair step, and say so in Deliver.

### Done

| Status | When it applies |
|---|---|
| **Complete** | Every row is ANSWERED, OUT-OF-SCOPE, or IMPLEMENTATION-DETAIL (listed), and the last verifier pass reported no open contradictions and no can't-miss problems. |
| **Complete (single-context)** | The same, under the no-subagent fallback. |
| **Incomplete** | Anything else. Never describe an incomplete design as complete. |

## Deliver

First, write to the corpus, following `references/corpus.md`.

Then give the user the design in the reply. If they asked for a file or document, write it there as well.

Include:

1. **The design:** components table and decisions list, plus a few lines on how it works.
2. **Requirements:** the list with scope tags and out-of-scope reasons; any changes from Step 1; whether the user confirmed them.
3. **Status:**
   - complete, complete (single-context), or incomplete;
   - any open rows, contradictions or can't-miss problems;
   - the IMPLEMENTATION-DETAIL list.
4. **Why it won:**
   - the score vectors of the survivors;
   - any decisive gate or can't-miss outcome;
   - one line on what would have to be true for the runner-up to win.
5. **Panel notes:** mention a single-model panel here if that happened.
6. **Debate and repair:** debate folder, applied items with their votes, struck or withdrawn items with reasons, and each repair round's votes. Say that the user may reverse any applied item.
7. **Decomposition,** at size XL: the contract sheet, each component's status, and the integration status. The overall status is the lowest of these.
8. **Corpus:**
   - If the corpus directory was temporary, send the domain files that changed this run, and say that attaching them next time carries the knowledge forward.
   - If a named corpus server was the corpus, report each add as queued, done or failed. If the server was named but unreachable, say so.
   - List the lines of any write that failed, for the user to add.

Do not narrate the phases.
