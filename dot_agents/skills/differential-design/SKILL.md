---
name: "differential-design"
description: "Run independent design proposals through a completeness gate, can't-miss review and simplicity tiebreak to choose the simplest complete design, with or without existing code."
---

# Differential design

Several independent proposers each design a solution to the user's problem from a different angle. As the arbiter, you then work through four steps:

1. Disqualify every proposal that leaves an in-scope requirement unaddressed.
2. Eliminate every proposal that carries an unmitigated catastrophic risk.
3. Rank the survivors by countable complexity.
4. Select the winner, or synthesize a design from the pieces.

A fresh verifier then confirms that every design-level "How?" is answered and that no two parts of the design contradict each other. The user gets the design.

No design history is kept between runs: no past decisions, proposals or judgments.

Generic domain knowledge does persist. Facts about technologies, with public sources, go into a corpus directory of markdown files, so later runs on any project start with them instead of researching them again. Facts about the user's own systems are read fresh from the code every run, and are never stored.

An external documentation corpus, such as a docsearch server, is used when one is reachable. The skill never depends on one.

## Ground rules

- **Completeness is a gate; simplicity is only a tiebreak.** A design that is simple because it skips an in-scope requirement fails. It does not win.
- **Not-addressed words.** These count as "not addressed" anywhere they stand in for a mechanism:
  - "later", "TODO", "TBD", "as needed", "appropriately", "suitable"
  - "handle" with no mechanism named
  - a passive sentence with no actor
- **Isolation.**
  - Proposers never see each other's output or your leanings.
  - The verifier never sees the proposals.
  - Every subagent prompt states its allowed inputs, and the subagent gets nothing else.
- **Allowed sources.**
  - The sources are: the repo, the corpus directory, documentation-search tools (for example a docsearch server), and web search.
  - Never use email, chat, cloud drives, note apps, calendars, finance, company wikis or ticketing tools.
- **No internal identifiers leave the session.** For a work or private codebase, any query sent to a service outside this session, including web search and any corpus not on the user's own machine, uses only generic technology terms. Never include internal names, hostnames, paths or code.
- **No secret values.** Never copy a secret value (credential, token or key) into the evidence or any prompt. Say only where it lives.
- **Only generic facts go in the corpus directory.**
  - Only you write to it.
  - Every line must be a fact about a public technology, with a public URL as its source.
  - Never write anything about the user's own code, systems, employer or project, and never write judgments.
- **Working notes stay internal.** Step results and scores are your working notes. Only what Deliver lists reaches the user.
- **No subagent tool.** Run each subagent role yourself:
  - write each proposal in full before starting the next;
  - verify last, working only from the verifier's listed inputs.

  The best status a design can reach this way is **complete (single-context)**. That status means the proposals were not independent and the verification was not fresh. Say so in the reply.

## Phase 1: Frame

### 1. Draft requirements

Number the requirements `R1..Rn`. Each one is a single testable statement, tagged **in scope**, or **out of scope** with a one-line reason.

Draw them from:

- what the user said;
- the default checklist below, keeping only the items that apply.

Mark items taken from the checklist with `(checklist)`. The checklist:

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

Mark each item **triggered**, or **N/A** with a reason:

- data loss or corruption
- security or privacy exposure
- irreversible step
- blast radius beyond the change
- cost runaway
- silent wrong results

### 3. Tier

The tier is the highest one any signal below reaches. Any triggered can't-miss item forces at least M.

| Signal | S | M | L |
|---|---|---|---|
| In-scope requirements, not counting `(checklist)` items | ≤5 | 6–12 | >12 |
| New places state will live (expected) | 0–1 | 2–3 | >3 |
| Reversibility | easy | costly | irreversible |

## Phase 2: Evidence

### Sources

Gather the facts the requirements depend on. Work through these sources in order, skipping any that are unavailable:

1. **Corpus directory** (below). Grep the domain files the problem touches.
2. **External documentation corpus.** If the session has one (see Ground rules), query it for the domains the problem touches. Having none is normal. Never stop or ask because one is missing.
3. **The repo**, if there is one. Read it for facts about this system.
   - If the reading would exceed about 20 files, delegate it to up to 2 scout subagents (model `sonnet`), one per area, using the research template below.
4. **The user.** Record what they said, including their intended stack.
5. **Web search.** Use it for whatever remains.

### Corpus directory

**Location.** Work out which kind of session this is:

- **Local:** the session's own filesystem is the user's computer, as in Claude Code or the desktop app running locally.
- **Cloud:** anything else.

Then build the candidate list, in this order:

1. A folder the user named for the corpus. A folder they named only for saving the design does not count.
2. On a local session: `~/.claude/design/corpus/`.
3. On a cloud session, `<connected folder>/design/corpus/`. If several folders are connected and none was named for the corpus, ask the user once. If no person is present, skip this candidate.
4. `~/.claude/design/corpus/` in the cloud workspace. This location is temporary.

Pick a location:

1. Use the first candidate that already contains a corpus.
2. If none does, use the first candidate that applies.
3. Never use a candidate inside a git repo. If `git -C <dir> rev-parse` succeeds, skip that candidate.

Create the directory if it is missing. If the chosen location is temporary:

- copy in any corpus files the user attached to this run;
- report changed files in Deliver.

**Files.**

- Keep one file per domain, named with the lowercase kebab-case canonical product or field name: `kubernetes.md`, `postgresql.md`, `grandma2.md`.
- Before creating a file, list the directory and reuse an existing file for the same domain.
- Write the header line `# <domain>: generic domain facts, public sources only` only when creating the file.

**Line format.** Each line holds one fact, as date | version or `-` | kind tags | one-sentence fact | public URL:

```
- 2026-11-07 | v1.31 | tags: ops, deploy | Node drains with --disable-eviction bypass PodDisruptionBudgets. | src: https://kubernetes.io/docs/...
- 2026-12-01 | RETRACTED | Node drains with --disable-eviction bypass PodDisruptionBudgets. | reason: <why> | src: <URL>
```

**Reading.**

1. Grep by a topic keyword together with a kind tag. Take at most about 30 matching lines per query, newest first. Never read a whole file.
2. Drop any fact that has a later `RETRACTED` line with the same fact text.
3. When two lines state the same fact differently, the later date wins.
4. A fact enters the packet as `observed` with `src: corpus-dir: <domain>.md (<original URL>)`, unless one of these applies. In that case it enters as `unverified` until you re-check it:
   - the line names a version different from the one this problem's stack uses;
   - the line is older than 365 days.

**Writing.** You are the only writer.

- **When:** once, just before Deliver.
- **What qualifies:** only packet entries that are `observed`, carry a public URL, and are generic. That covers this run's web and documentation research and the proposer-found facts you confirmed. Never write `inferred`, `unverified`, `user-stated` or unconfirmed entries, and never rewrite lines that came from the corpus.
- **Retractions:** if this run proved a corpus fact wrong, append a `RETRACTED` line for it.
- **Re-checks:** a fact re-checked this run gets a new dated line.
- **Duplicates:** grep before appending. A rare duplicate line is harmless.
- **How:** append only, with one shell `cat >> <file>` per file. Lines are never edited or deleted.
- **No shell append:** if no shell append is available, write nothing to the corpus. Never write a whole file over a corpus file. List the lines in Deliver, so the user can add them.

### Evidence packet

The evidence packet exists only for this run and holds facts only. Anything phrased as "should", "better", "recommend" or "prefer" is a judgment and is left out.

Number each entry:

```
E7 | tags: postgres, data | observed | Advisory locks are session-scoped and are lost under transaction-mode pooling. | src: corpus: pgbouncer-docs §features
E8 | tags: auth, data | observed | Sessions are stored in Redis with a 24h TTL; no refresh path exists. | src: internal/auth/session.go:88
```

| Field | Contents |
|---|---|
| Tags | Topic tags, plus at least one kind tag: `api`, `data`, `ops`, `ci`, `deploy`, `incident`, `security`, `cost`, `stack`, `user-intent`. |
| Confidence | `observed` (read from a source), `inferred` (add `from: E-ids`), `user-stated`, or `unverified` (an old or version-mismatched corpus line, not yet re-checked). An `unverified` entry never backs a claim. |
| Source | A file and line, `corpus: <doc §section>`, `corpus-dir: <domain>.md (<URL>)`, a URL, or `user`. |

### Research template

Use this template for scouts in this phase, and for research in Phase 4 Step 6.

```
Find facts about {area or question}. Allowed inputs: {any of: these repo paths <paths>; these documentation-search tools <names>; web search}. If repo paths are allowed, read at most 40 files.
{If work or private code: queries to any outside service, including web search, may contain only generic technology terms, never internal names, hostnames, paths or code.}
Never write a secret value into a fact; say only where it lives.
Return only numbered fact lines, at most 15, in exactly this format:
N. tags: <topic tags>, <one or more of: api, data, ops, ci, deploy, incident, security, cost, stack, user-intent> | <observed|inferred> | <one-sentence fact, no recommendations> | src: <file:line, corpus: doc §section, or URL> [| from: line <numbers of your lines it was inferred from>]
```

When you add the returned lines to the packet:

- renumber them as E-ids;
- rewrite each `from: line N` as the matching E-id.

### Checkpoint

1. Add any requirements the evidence implies.
2. Recompute the tier.
3. Then, by tier:
   - **M or L:** show the requirements and scope, the can't-miss list and the tier, and wait for confirmation or correction. If no person is present (scheduled or unattended run), proceed and record the requirements as unconfirmed.
   - **S:** state these in two or three lines and continue.

After this point the requirement list changes only in Phase 4 Step 1.

## Phase 3: Panel and proposals

### Panel size

| Tier | Proposers | Word cap per proposal |
|---|---|---|
| S | 3 | 300 + 40 per in-scope requirement |
| M | 4 | 500 + 40 per in-scope requirement |
| L | 5 | 700 + 40 per in-scope requirement |

### Lenses

Each proposer gets a lens. A lens has four parts: an objective, an evidence slice, a hard constraint and a default model. Varying all four is what makes proposals differ in substance and not just in tone.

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

**Corpus access for proposers.** If the session has a documentation corpus, every proposer may query it read-only. Proposers never read the repo; only you and the scouts do.

### Launch

Launch all proposers in a single message so they run in parallel. Wait for every one to finish before reading any of them.

Fill in this template, and add nothing from your own view:

```
You are one of several independent designers. You cannot see the others, and should not guess what they will do.
Allowed inputs: this message{, plus read-only queries to these documentation-search tools: <names>}{ Buy-not-build only: , plus web search}. Do not read the repository or any other files, and do not use any other tools.
{If work or private code: queries to any outside service, including web search, may contain only generic technology terms, never internal names, hostnames, paths or code.}

Problem: {problem statement}
Requirements (address every in-scope one): {R-list with scope tags}
Can't-miss list: {every item, with triggered/N-A}
Your objective: {lens objective}. Optimize for it, but a design that misses any in-scope requirement is rejected outright.
Hard constraint: {lens constraint}
Evidence (cite by ID; treat as true except entries marked unverified, which cannot back a claim): {evidence slice}
Any fact you find yourself must cite its source (corpus doc and section, or URL). Any other fact you rely on that is not in the evidence, mark UNVERIFIED. Every claim about how a library, service or command behaves needs an E-id, a cited source, or an UNVERIFIED mark.
You may not declare a requirement out of scope. If you believe one is wrong or missing, add `CHALLENGE R#: reason` or `MISSING: requirement`, and still address the list as given.
These count as not addressed: "later", "TODO", "TBD", "as needed", "appropriately", "suitable", "handle" with no mechanism, and passive sentences with no actor.

Return at most {cap} words, in exactly these sections:
1. Mechanism class: one line naming the core approach.
2. Components: C# | does | triggered by | inputs from | state/output to | on failure | deployed/changed by | R-ids or can't-miss items it serves
3. Decisions: D# | decision | reason (choices the design depends on that no component row states)
4. Coverage: one row per in-scope R: R# | C-ids / D-ids | how (a step trace naming actor, action, object)
5. Can't-miss: every item on the list, including ones marked N/A: N/A (reason) or Mitigated-by-C#. If your design makes an N/A item relevant, say so and mitigate it.
6. Why this design: at most 3 sentences
7. Assumptions: UNVERIFIED items, cited E-ids, and facts you found yourself with their sources
8. The one unknown that would most change your design
9. CHALLENGE / MISSING lines, if any
```

## Phase 4: Arbitrate

Work through the steps in order, and note each step's result for every proposal in your working notes.

### Step 1: Challenges

1. Accept or reject each `CHALLENGE` or `MISSING` line, giving a reason.
2. Accepted changes update the requirement list.
3. Gate each proposal against the wording it was given. Never disqualify a proposal for missing a requirement it never saw. Step 7 must cover any new or reworded requirement in the chosen design.

### Step 2: Gate

Disqualify a proposal, citing the R#, if any in-scope requirement:

- has no coverage row, or
- has a coverage row that uses a not-addressed word.

UNVERIFIED assumptions do not disqualify. They carry forward to Step 6.

### Step 3: Trace and can't-miss

1. **Trace.** Cut every component that serves neither a requirement nor a can't-miss item, then re-run Step 2.
2. **Can't-miss.** Eliminate a proposal that leaves any can't-miss item unmitigated. This includes items marked N/A at framing that this design makes relevant.

### Step 4: Diversity check (M and L only, once)

Run this step only when there are at least two survivors and all of them share one mechanism class. Launch one more proposer, with a hard constraint forbidding that class. Run Steps 2 and 3 on its proposal.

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

The lowest score wins. Break ties in this order:

1. fewer places state lives;
2. fewer new technologies;
3. the earlier panel seat (the Step 4 extra proposer ranks after all seats).

The weights are a tiebreaker, not a truth.

### Step 6: Discriminating questions (at most once per run)

Run this step only in one of these cases:

- the top two scores are within 2 points;
- the leader rests on an UNVERIFIED assumption or on a fact a proposer found itself.

Then:

1. For each unknown, write "if X then Pa wins; if Y then Pb wins". Keep only the unknowns that flip the winner. For a single leader, write "if X the leader holds; if Y the next survivor wins".
2. Resolve researchable unknowns yourself, or with one research subagent using the research template. Re-check any proposer-found fact against its cited source, and add confirmed facts to the packet.
3. Ask the user the rest: at most 3 questions, in one message.
4. If the user is not present, the lower score wins (with the Step 5 tiebreaks), and the unknown stays open.

### Step 7: Choose or synthesize

**Choose.** Take the winner as it stands, or merge in parts from other survivors when that lowers the score or closes a gap.

**Design format.** The chosen design has three parts:

- a components table, in the proposer format;
- a numbered decisions list (D#);
- coverage rows.

**Requirements for the design.**

- Every component keeps the R-ids or can't-miss items it serves.
- Every borrowed component's interfaces are restated against the components it now connects to.
- Requirements accepted in Step 1 are covered.
- **Claim check.** Every claim about how a library, service or command behaves is backed by an E-id. If it is not, confirm it now and add it to the packet as a new E-id. Otherwise mark it unconfirmed.
- Every UNVERIFIED assumption, unconfirmed claim and open unknown stays marked on the rows that depend on it.

**No survivors.** If no proposal survived Steps 2 and 3, build the design yourself:

1. Start from the components whose coverage rows were sound, from any proposal.
2. Cover the gaps.
3. If you cannot cover a gap, ask the user (at most 3 questions). If no person is present, leave the gap open.

**Re-gate.** Run Steps 2 and 3 on the whole design before verifying.

1. If it fails, fix the failing rows yourself and re-gate once more.
2. If it still fails, fall back to the best unmerged survivor that passes. This can happen at most once per run.
3. If none passes, continue with the design and keep the failures as open rows.

## Phase 5: Verify

**Who verifies.** The verifier is a fresh subagent: model `sonnet` at S and M, `opus` at L. The only exception is the no-subagent fallback in Ground rules. The verifier must never be the context that chose or merged the design.

**Allowed inputs, and nothing else:**

- the requirement list and scope;
- the can't-miss list;
- the final design (components, decisions, coverage);
- the evidence packet;
- the list of open unknowns, UNVERIFIED assumptions and unconfirmed claims.

### How-ledger rules

**Rows.** Write these rows:

- For each component the design introduces or changes, five rows:
  1. How is it triggered?
  2. Where do its inputs come from?
  3. Where do its outputs and state go?
  4. What happens when it fails?
  5. How is it deployed or changed?
- For each in-scope requirement, one row: how is it satisfied? Answer with a step trace through C-ids and D-ids.

**What counts as answered.** An answer names an actor, an action and an object, and cites one of:

- an E-id;
- a C-id;
- a D-id;
- a named file path, library or command.

A library or command citation only shows which tool is used. It is not evidence of how that tool behaves. A behavior claim needs an E-id that is not marked `unverified`.

A row stays OPEN if it:

- uses a not-addressed word; or
- relies on an open unknown, an UNVERIFIED assumption, or an unconfirmed claim.

**Depth.**

- Ask further only about things the design itself introduces.
- Stop at existing verified components and at named standard tools.
- Never go more than 3 levels below the requirement rows.

**Scope boundary.**

- Design scope covers triggers, inputs, outputs, state, failure behavior, deployment, and every interface between components.
- A question about one component's internals that changes no interface and no can't-miss item is IMPLEMENTATION-DETAIL. List it; do not answer it.

**Consistency.** On every interface edge, check that:

- each data item has exactly one writer and one owner;
- both ends agree on format, direction, and sync vs async;
- no two assumptions, decisions or components contradict each other.

**Can't-miss.** Re-check the whole design against every item on the list.

### Verifier prompt

Paste the How-ledger rules subsection above where the template says `{How-ledger rules}`.

```
You are verifying a design you did not write. Allowed inputs: this message only; do not open any files or use any tools. Build its How-ledger using these rules:
{How-ledger rules}
Mark each row ANSWERED (with its citation), OPEN, OUT-OF-SCOPE (only if the requirement list marks it so), or IMPLEMENTATION-DETAIL (with a reason). Then check consistency on every interface edge, and re-check every can't-miss item.
{requirements and scope, can't-miss list, design, evidence packet, open unknowns / UNVERIFIED assumptions / unconfirmed claims}
Return: the ledger, every OPEN row, every contradiction, every can't-miss problem.
```

### Repair (at most 2 rounds)

1. Fix the open rows, contradictions and can't-miss problems yourself.
2. If a fix adds, removes or rewires a component, first run the Phase 4 Step 7 re-gate on the design.
3. Send the updated design, marked with what changed, to a fresh verifier subagent with the same allowed inputs. It re-checks:
   - every row that was OPEN;
   - every reported contradiction and can't-miss problem;
   - every row of a changed component;
   - every requirement row whose trace passes through a changed component or decision;
   - every interface edge that touches a changed component.
4. After 2 rounds, ask the user about whatever is still open (at most 3 questions). Apply the answers as a third and final round, verified the same way. If no person is present, skip this round.
5. If a re-gate falls back to a different survivor during repair, verification restarts from the beginning of Phase 5. The repair-round count does not reset.
6. Anything still open after the last round stays open.

### Done

| Status | When it applies |
|---|---|
| **Complete** | Every row is ANSWERED, OUT-OF-SCOPE, or IMPLEMENTATION-DETAIL (listed), and the last verifier pass reported no open contradictions and no can't-miss problems. |
| **Complete (single-context)** | The same, under the no-subagent fallback. |
| **Incomplete** | Anything else. Never describe an incomplete design as complete. |

## Deliver

First, write to the corpus directory (see Phase 2, Corpus directory, Writing).

Then give the user the design in the reply. If they asked for a file or document, write it there as well.

Include:

1. **The design:** the components table, the decisions list, and a few lines on how it works.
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
6. **Corpus:**
   - If the corpus directory was temporary, send the domain files that changed this run, and say that attaching them next time carries the knowledge forward.
   - If no shell append was available, list the lines for the user to add.

Do not narrate the phases.