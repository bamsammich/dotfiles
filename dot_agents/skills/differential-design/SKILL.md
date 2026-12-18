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

The proposers then propose changes to the chosen design and critique each other's changes, each working alone. One fresh agent, the settler, reads every critique, decides each change and writes the debated design. A fresh verifier confirms that every design-level "How?" is answered and that no two parts of the design contradict each other. Gaps the verifier finds go back to the settler, which repairs the whole design at once. The user is asked only what agents cannot settle: their preferences, facts about their own setup, and permissions. A problem too large for one panel is split into components, each designed this way, and the components are then integrated and debated as a whole. The user gets the design.

Runs keep no design history, so no past decisions, proposals or judgments carry over.

Generic domain knowledge does persist. Facts about technologies, with public sources, go into the corpus, which is a directory of markdown files by default. Later runs on any project start with those facts instead of researching them again. Facts about the user's own systems are read fresh from the code every run, and are never stored.

The run also reads any documentation-search server it can reach, such as a docsearch server. When the user names such a server as the corpus, the run writes new facts there instead of the directory. The skill never depends on a server.

## Ground rules

- **Completeness is a gate; simplicity is only a tiebreak.** A design that is simple because it skips an in-scope requirement fails. It does not win.
- **Agents decide; the user decides only what is theirs.** The panel, the settler and you decide anything that evidence or argument can decide. A question goes to the user only when the answer is one of three kinds:
  - their preference;
  - a fact about their own setup that no source holds;
  - their permission.

  Each question names its kind.
- **Every ambiguity ends designed.** The delivered design leaves the builder nothing to decide about triggers, data, state, failure, deployment or interfaces. Each unknown ends in one of four forms.
  - **Fact:** confirmed from a source and added to the evidence packet.
  - **Default:** the answer is the user's and they have not given it. Take the option that covers every requirement with the fewest parts, record it as a decision, and mark it as a default the user can reverse.
  - **Branch:** the answer is a setup fact that no source holds. Design a setup check, and the design for each answer the check can return. When one design covers every answer, use it and skip the check.
  - **Precondition:** a permission the user must grant before the build starts.

  A question about one component's internals that changes no interface and no can't-miss item is IMPLEMENTATION-DETAIL, and the builder answers it.
- **Not-addressed words.** The following count as "not addressed" anywhere they stand in for a mechanism:
  - "later", "TODO", "TBD", "as needed", "appropriately", "suitable"
  - "handle" with no mechanism named
  - a passive sentence with no actor
- **Isolation.**
  - Proposers never see each other's proposals or critiques, or your leanings. In Phase 5 they see the chosen design and the merged rebuttal list.
  - The settler sees the critiques, but never the proposals.
  - The verifier sees neither proposals nor debate files.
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
- **Working notes stay internal.** Step results and scores are your working notes. The user sees only the Checkpoint, any question a step allows, the Phase 5 and repair files, and what Deliver lists.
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

**Standing instructions.** The user may set the corpus in the request or in standing instructions, such as a `CLAUDE.md` file or memory. Either way, they can name a folder or a server as the corpus. The request wins over standing instructions.

**Which corpus.**

- **Named corpus server.** If the user named a documentation-search server as the corpus and its tools are reachable this session, that server is the corpus for the run. Read from it and write to it, and leave the corpus directory alone.
- **Named but unreachable.** Say so in Deliver, and use the corpus directory for this run.
- **Otherwise.** Use the corpus directory.

The line format and the reading and writing rules are shared. Only storage and search differ between the two.

**Line format.** Each line holds one fact, as date | version or `-` | kind tags | one-sentence fact | public URL:

```
- 2026-11-07 | v1.31 | tags: ops, deploy | Node drains with --disable-eviction bypass PodDisruptionBudgets. | src: https://kubernetes.io/docs/...
- 2026-12-01 | RETRACTED | tags: ops, deploy | Node drains with --disable-eviction bypass PodDisruptionBudgets. | reason: <why> | src: <URL>
```

**Reading.**

1. Search by a topic keyword together with a kind tag or domain name. Take at most about 30 matching lines per query. Lines are appended in date order, so in the directory take the last 30 matches.
2. Also search once per domain for `RETRACTED`. Drop any fact that has a later `RETRACTED` line with the same fact text.
3. A fact enters the packet as `observed`, with `src: corpus: <domain file or document> (<original URL>)`. It enters as `unverified` instead, until you re-check it, in either case:
   - the line names a version different from the one this problem's stack uses;
   - the line is older than 365 days.
4. Server content that is not in the line format, such as a manual or a crawled documentation site, enters as `observed` with `src: corpus: <document §section>`.

**What gets written.** You are the only writer, and you write once, just before Deliver.

- **Qualifies:** only generic packet entries that are `observed` and whose public URL you opened and confirmed this run. An `observed` entry read from the corpus qualifies only after a re-check. Your own research qualifies, and so do facts from scouts, research subagents or proposers once you confirm them.
- **Never written:** `inferred`, `unverified`, `user-stated` or unconfirmed entries, and corpus lines this run did not re-check.
- **Retractions:** if this run proved a corpus fact wrong, write a `RETRACTED` line for it, with the same tags.
- **Re-checks:** an `unverified` corpus fact that this run re-checked against its URL becomes `observed` and gets a new dated line.
- **Duplicates:** search before writing, and skip a fact already present with the same date, version and source. Re-checks and retractions are always written. A rare duplicate line is harmless.
- **Never edit or delete.** Never change or remove a line, file or document already in the corpus. Corrections go in as new lines.

### Corpus directory

**Location.** Work out which kind of session this is.

- **Local:** the session's own filesystem is the user's computer, as in Claude Code or the desktop app running locally.
- **Cloud:** anything else.

Then build the candidate list, in this order.

1. A folder the user named for the corpus. A folder they named only for saving the design does not count.
2. On a local session: `~/.claude/design/corpus/`.
3. On a cloud session, `<connected folder>/design/corpus/`. Unless the user named the folder for the corpus, ask once before creating a corpus there, and when several folders are connected, ask which one. If no person is present, skip this candidate.
4. `~/.claude/design/corpus/` in the cloud workspace. This location is temporary.

Pick the location by these rules.

1. Use the first candidate that already contains a corpus: a directory holding a `*.md` file whose first line is the domain header line.
2. If none does, use the first candidate that applies.
3. Never use a candidate inside a git work tree. Run `git -C <nearest existing ancestor of the candidate> rev-parse --is-inside-work-tree`. If it prints `true`, skip that candidate.

Create the directory if it is missing. If the chosen location is temporary:

- copy in any corpus files the user attached to this run;
- report changed files in Deliver.

**Files.**

- Keep one file per domain, named with the lowercase kebab-case canonical product or field name: `kubernetes.md`, `postgresql.md`, `redis.md`.
- Before creating a file, list the directory and reuse an existing file for the same domain.
- Write the header line `# <domain>: generic domain facts, public sources only` only when creating the file.

**Searching.** Grep the domain files. Never read a whole file.

**Writing.**

- **How.** Append only, with one quoted heredoc per file: `cat >> <file> <<'CORPUS_EOF'`. The quotes stop the shell from expanding `$(...)` or backticks in fact text. Pick a delimiter that appears in none of the lines.
- **No shell append.** If none is available, write nothing. Never write a whole file over a corpus file. List the lines in Deliver, so the user can add them.

### Named corpus server

**Searching.** Use the server's search tool. Pass `RETRACTED` and domain names as ordinary query terms.

**Writing.** A server holds documents, so each write is a new document, made in these steps.

1. For each domain with lines to write, create one new markdown file named `<domain>-facts-<YYYYMMDD-HHMMSS>.md`. Its first line is the domain header line from the corpus directory rules, followed by the fact lines.
2. Put the file where the server's add tool can reach it. Follow that tool's own description, for example a library folder it names. Never overwrite an existing file; the timestamp keeps the name new.
3. Add the file with the server's add tool. If the add tool cannot reach any place you can write, use the server's upload tool instead, for example an upload link sent with `curl -T`, when it has one.
4. Never pass a URL to the add tool as a fact write. The server may fetch or crawl the URL, and the facts would not be stored.
5. Ingest may run in the background. Check its status once, just before Deliver, and report whether each add is queued, done or failed. Never wait for it.
6. If no write path works, write nothing to the server or the directory. List the lines of every failed add in Deliver, so the user can add them.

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

Use this template for scouts in this phase, and for research in Phase 4 Step 6.

```
Find facts about {area or question}. Allowed inputs: {any of: these repo paths <paths>; these documentation-search tools <names>; web search}. If repo paths are allowed, read at most 40 files.
{Unless the user said that the project is public: queries to any outside service, including web search, may contain only generic technology terms, never internal names, hostnames, paths or code.}
Never write a secret value into a fact; say only where it lives.
Return only numbered fact lines, at most 15, in exactly this format:
N. tags: <topic tags>, <one or more of: api, data, ops, ci, deploy, incident, security, cost, stack, user-intent> | <observed|inferred> | <one-sentence fact, no recommendations> | src: <file:line, corpus: doc §section, or URL> [| from: line <numbers of your lines it was inferred from>]
```

When you add the returned lines to the packet, renumber them as E-ids, and rewrite each `from: line N` as the matching E-id.

### Checkpoint

1. Add any requirements the evidence implies.
2. Recompute the size.
3. Then, by size:
   - **M, L or XL:** show requirements and scope, can't-miss list, subsystem list, and size with the signal that set it. Wait for confirmation or correction. The user may change the size. If no person is present (scheduled or unattended run), proceed and record the requirements as unconfirmed.
   - **S:** state these in two or three lines and continue.

After this point the requirement list changes only in Phase 4 Step 1, through a `CHALLENGE I#` accepted in Phase 2A, or by a user answer.

## Phase 2A: Decompose (size XL only)

One panel cannot hold an XL problem, so it is split into components first. Each component gets a full run of Phases 3 to 6 at its own size, and an integration run then joins them. The cut decides what every later run inherits, so the panel proposes and debates it like any design.

### Step 1: Propose cuts

Launch an L-size panel with the Phase 3 composition rules and launch template. Replace the template's return sections with these:

```
Return at most {cap} words, in exactly these sections:
1. Components: K# | responsibility | R-ids it owns | state it owns
2. Contracts: K# -> K# | what crosses the seam (data, calls, events) | format | sync or async | which side owns it
3. Cross-cutting components: the K#s every other component depends on (for example approval, logging or rollback), and why
4. Order: which components must be designed first because others consume their contracts
5. Why this cut: at most 3 sentences
6. The seam most likely to break
```

Every in-scope requirement must be owned by exactly one component.

### Step 2: Choose the cut

1. **Gate.** Disqualify a cut that leaves an in-scope requirement unowned or owned twice.
2. **Score.** Count 1 point per contract, 2 per pair of components with contracts in both directions, and 3 per state item that two components write. The lowest score wins. Ties go to fewer components, then to the earlier panel seat.
3. **Debate.** Run Phase 5 on the winning cut. Rebuttals and the settler may change components, contracts and order.

### Step 3: Contract sheet

Write the debated cut as a contract sheet. It lists components with the requirements and state each owns, then contracts and order. Number each contract as a testable requirement, `I1..In`. Show the sheet to the user in your next message and continue without waiting. A correction from the user counts as a requirement change.

### Step 4: Design each component

Design the components in the sheet's order, cross-cutting components first. Components that consume nothing from each other may run in parallel. Each runs Phases 3 to 6 with these inputs:

- **Requirements:** the R-ids it owns, plus every I-id it provides or consumes, all in scope.
- **Size:** recomputed for the component alone. An XL component is decomposed again.
- **Evidence:** the shared packet. New facts are appended under new E-ids, so every run sees them.
- **Contracts:** read-only. A proposer that needs a contract changed writes `CHALLENGE I#: reason`. Accept it only by updating the sheet and re-verifying every component that consumes the contract.

The component runs skip the Checkpoint wait, because their requirements come from the confirmed list.

### Step 5: Integrate

Run Phases 3 to 6 once more on the whole, at size L.

- **Requirements:** every I-id, plus every original R-id traced to the component that owns it.
- **Proposers:** they start from the component designs and may change only seams, shared state and order. Each returns the Phase 3 proposal format, naming parts as K#.C#.
- **Verifier:** builds the full How-ledger for every I-id edge, and component rows only where an integration change touched them.

The integrated design is the one delivered.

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

Fill in this template, and add nothing from your own view:

```
You are one of several independent designers. You cannot see the others, and should not guess what they will do.
Allowed inputs: this message{, plus read-only queries to these documentation-search tools: <names>}{ Buy-not-build only: , plus web search}. Do not read the repository or any other files, and do not use any other tools.
{Unless the user said that the project is public: queries to any outside service, including web search, may contain only generic technology terms, never internal names, hostnames, paths or code.}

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
2. Components: C# | does | triggered by | inputs from | state/output to | on failure | deployed/changed by | tested by (kind and what the test asserts) | R-ids or can't-miss items it serves
3. Decisions: D# | decision | reason (choices the design depends on that no component row states, including the rollout order and how to turn the design off whenever it deploys, migrates or configures anything)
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
4. Pick the lower score for every other unknown, using the Step 5 tiebreaks, and Phase 5 puts the unknown before the panel. A user's unknown with no answer becomes a default or a branch (Ground rules, Every ambiguity ends designed).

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
3. If you cannot cover a gap, leave it open and mark it for Phase 5, where the panel proposes fixes. Ask the user only when the gap needs their answer (Ground rules), at most 3 questions. If no person is present, close those gaps with a default or a branch.

**Re-gate.** Run Steps 2 and 3 on the whole design before verifying.

1. If it fails, fix the failing rows yourself and re-gate once more.
2. If it still fails, fall back to the best unmerged survivor that passes. Fall back at most once per run.
3. If none passes, continue with the design and keep the failures as open rows.

## Phase 5: Debate

Run this phase at every size, right after Phase 4. Skip it only under the no-subagent fallback.

The proposers whose designs lost know the alternatives in detail, and they find simplifications and missed failure paths that a requirement check does not look for. So each one proposes changes to the chosen design and then critiques the others' changes, working alone both times. One fresh subagent, the settler, then reads every critique in full, argues each item from each side, decides it and writes the debated design. Phase 6 verifies that design and sends what it finds back to the settler.

| Role | Does | Never |
|---|---|---|
| Proposer | Proposes changes, and critiques the items it did not write | Sees another proposer's critique |
| Settler | Decides every item, writes the debated design, and repairs it in Phase 6 | Comes from the panel, or is the arbiter or a verifier |
| Arbiter (you) | Merges and numbers items, checks facts, stages files, checks the settlement | Summarizes a critique, argues for an item, or rewrites a decision |

**Panel.** Every Phase 3 proposer takes part, the Step 4 extra proposer too, whether or not its design survived. Resume each one with its own context where the session allows it, by sending a message to its agent ID. Otherwise launch it fresh on its original model, with its proposal as one of its files.

**Inputs.** From this phase on, a proposer may read the chosen design, requirements, can't-miss list, evidence packet and rebuttal list. It may also read the repo, citing `file:line` for every claim about it. The rule on outside services still applies.

**Files.** Keep the debate in one folder of session scratch space, and pass file paths in prompts instead of pasting the contents. Put the chosen design, requirements, can't-miss list and evidence packet there too. Keep the proposals out of it, because the settler reads everything in the folder. Each file below is written for the user to review, so keep every one a table with one row per item.

| File | Written by | Holds |
|---|---|---|
| `rebuttal-list.md` | Arbiter | Facts you checked, as F-a, F-b, and so on, each with its source. Then: Item, Authors, Concerns, Proposed change, Evidence and caveats. |
| `critique-<seat>.md` | Each proposer | Item, Verdict, Reason or evidence, Stated change for an AMEND. |
| `settlement.md` | Settler | Item, Decision, Strongest objection and its seat, Answer to that objection, Final text, Dissent. |
| `repair-<round>.md` | Settler | Item, Verifier's reason, Fix, Parts changed. |

### Step 1: Rebuttals

Send each proposer this message, with the paths of the design, requirements, can't-miss list and evidence packet:

```
Allowed inputs from now on: this message, every debate file the arbiter names, read-only access to the repository, at most 40 files, and web search{, plus read-only queries to these documentation-search tools: <names>}. This replaces any earlier rule that kept you out of the repository. Cite file:line for every claim about the repository.
{Unless the user said that the project is public: queries to any outside service, including web search, may contain only generic technology terms, never internal names, hostnames, paths or code.}
Never write a secret value into a proposed change, evidence or critique; say only where it lives.
Read the chosen design at {path}. It may differ from yours. Propose at most 3 changes to it, each one making it simpler, closing a gap, or removing a risk. Every in-scope requirement must stay covered after your change. Do not argue for your own design as a whole.
For each change return: Concerns (R, C, D or can't-miss ids) | Proposed change, naming the components it touches | Evidence (E-ids, file:line or URL) | Caveats and UNVERIFIED items.
Return "none" if you have no change.
```

Then build `rebuttal-list.md`.

1. Merge changes that two proposers raised on their own into one item, listing both as authors.
2. Number the items X1, X2, and so on.
3. Check against the source every fact an item rests on that you can check. Record each as an F-id. An item whose central fact is false stays on the list with the F-id beside it.
4. Strike an item that would leave an in-scope requirement uncovered or would contradict a requirement, citing the R#.

### Step 2: Critiques

Send every proposer the path of the list. Each one gives a verdict on every item it did not write, and writes its own `critique-<seat>.md`:

| Verdict | Meaning |
|---|---|
| ACCEPT | Take the item as written. |
| REFUTE | Reject it. Evidence is required. |
| AMEND | Take it only with a stated change. |

Wait for every critique before launching the settler. Do not read them into a summary.

### Step 3: Settle

Launch one fresh settler on model `opus`. Keep its agent ID, because Phase 6 resumes it.

```
You are settling a design debate. You wrote none of the proposals, items or critiques.
Allowed inputs: this message and the files in {debate folder}. Read every critique file in full. {Web search is allowed, to check a fact that two critiques dispute.}
{Unless the user said that the project is public: queries to any outside service, including web search, may contain only generic technology terms, never internal names, hostnames, paths or code.}
Never write a secret value into the design or the settlement; say only where it lives.

Work through the items in {rebuttal-list path} as a roundtable of these lenses: {each panel lens with its objective}.
For each item:
1. State the strongest case for it and the strongest case against it, from the lenses that disagree. Use the critics' own evidence.
2. Decide ACCEPT, AMEND or REJECT. Weigh evidence, not the number of seats on a side.
3. Answer every REFUTE with evidence. If you cannot, reject the item or amend it until the objection no longer applies.
4. Record as dissent any objection that still has force after your decision.
Then check the accepted items against each other, and resolve every conflict between them.

Rules for the result:
- Every in-scope requirement and every triggered can't-miss item stays covered.
- The simplest complete design wins. An item that adds parts (components, places state lives, manual steps) is accepted only when it closes a named requirement or can't-miss gap that a change to an existing part cannot close.
- A requirement the user confirmed outranks any item.
- Mark an item NEEDS-USER only when it turns on the user's preference, setup or permission. Design it anyway: give it a default or a branch, recorded as a decision, so the design leaves nothing undecided.
- Every component keeps a test that names its kind and what it asserts, and the decisions keep the rollout order.
- These count as not addressed: "later", "TODO", "TBD", "as needed", "appropriately", "suitable", "handle" with no mechanism, and passive sentences with no actor.

Write {debate folder}/settlement.md as one table: Item | Decision | Strongest objection (seat) | Answer | Final text | Dissent.
Then write the whole debated design to {debate folder}/design.md in the chosen design's format: components table, numbered decisions, coverage rows, and the list of open unknowns, UNVERIFIED assumptions and unconfirmed claims.
Return only these: decision counts, dissents, NEEDS-USER questions and both file paths.
```

### Step 4: Check the settlement

1. Every item on the list has a decision, and every REFUTE has an answer. Send a missing one back to the settler once.
2. Check each recorded dissent against the source. When one holds, send it to the settler with the source, and let it revise the decision.
3. A decision that contradicts a requirement the user confirmed, or added during the debate, is struck. Tell the settler to take it out of the design.
4. Run the Phase 4 Step 7 re-gate on `design.md`. Send failing rows to the settler instead of fixing them yourself.

The settler's decision stands, so nothing waits for the user, except that NEEDS-USER items follow the Phase 6 rule for user questions.

The user sees the settlement with the design at Deliver: accepted and amended items as a table of Item, Change and Dissent, and the rejected items with reasons. The user may reverse any decision. A reversal counts as a requirement change, and the reversed design is verified as Phase 6 verifies any change.

Then go to Phase 6.

## Phase 6: Verify

**Who verifies.** The verifier is a fresh subagent: model `sonnet` at S and M, `opus` at L and for an integration run. The only exception is the no-subagent fallback in Ground rules. The verifier must never be the context that chose, merged, settled or repaired the design.

**Allowed inputs, and nothing else:**

- requirement list and scope;
- can't-miss list;
- final design (components, decisions, coverage);
- evidence packet;
- list of open unknowns, UNVERIFIED assumptions and unconfirmed claims.

Copy these inputs into a fresh folder that holds nothing else, and give the verifier its path. Pasting a long evidence packet into the prompt invites copying errors.

### How-ledger rules

**Rows.** Write the following rows.

- For each component the design introduces or changes, five rows:
  1. How is it triggered?
  2. Where do its inputs come from?
  3. Where do its outputs and state go?
  4. What happens when it fails?
  5. How is it deployed or changed?
  6. How is it tested, and what does the test assert?
- For each in-scope requirement, one row: how is it satisfied? Answer with a step trace through C-ids and D-ids.
- If the design deploys, migrates or configures anything, one row: in what order is it rolled out, and how is it turned off?

**What counts as answered.** An answer names who acts, what they do and what they act on. It also cites an E-id, C-id or D-id, or names a file path, library or command. A row that rests on a default or a branch is answered when it cites the decision that records it.

A library or command citation only shows which tool is used. It is not evidence of how that tool behaves. A behavior claim needs an E-id that is not marked `unverified`.

A row stays OPEN if it:

- uses a not-addressed word; or
- relies on any open unknown, UNVERIFIED assumption or unconfirmed claim.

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

Paste the How-ledger rules subsection where the template says `{How-ledger rules}`.

```
You are verifying a design you did not write. Allowed inputs: this message and the files in {verify folder}; open no other file and use no other tool. Build its How-ledger using these rules:
{How-ledger rules}
Mark each row ANSWERED (with its citation), OPEN, OUT-OF-SCOPE (only if the requirement list marks it so), or IMPLEMENTATION-DETAIL (with a reason). Then check consistency on every interface edge, and re-check every can't-miss item.
The folder holds requirements and scope, can't-miss list, design, evidence packet, and open unknowns / UNVERIFIED assumptions / unconfirmed claims.
Return: the ledger, every OPEN row, every contradiction, every can't-miss problem.
```

### Repair by the settler (at most 3 rounds)

The settler repairs the whole design at once, because a fix written for one row alone often contradicts another row.

1. **Items.** Turn each OPEN row, contradiction and can't-miss problem into a repair item, V1, V2 and so on, quoting the verifier's reason. Fix an item yourself only when the fix changes no mechanism, as with a missing citation. Record each such fix.
2. **Repair.** Resume the settler by its agent ID where the session allows it. Otherwise launch a fresh one on model `opus` with the same files. Send it this message:

   ```
   A fresh verifier checked {design path} and found the items in {repair items path}. Allowed inputs: the files in {debate folder}, and web search to confirm a fact.
   {Unless the user said that the project is public: queries to any outside service, including web search, may contain only generic technology terms, never internal names, hostnames, paths or code.}
   Never write a secret value into the design or a repair file; say only where it lives.
   Read all the items before fixing any, and group the ones that share a cause. Fix the cause once. Prefer removing or simplifying a part to adding one.
   Every item ends designed. Give a fix, or, when the item turns on the user's answer, a default (the option that covers every requirement with the fewest parts) or a branch (a setup check, plus the design for each answer it can return), recorded as a decision. For each default or branch, also give `NEEDS-USER: <question>` naming its kind (preference, setup fact or permission).
   After the fixes, reread the whole design once. Every sentence that names a changed part must still be true.
   Update {design path} in place, and write {debate folder}/repair-{round}.md as one table: Item | Verifier's reason | Fix | Parts changed.
   Return only: the parts changed, each default or branch with its NEEDS-USER question, and the facts you confirmed with their URLs.
   ```
3. **User questions.** Ask the NEEDS-USER items in one message, at most 3, each naming its kind. If no person is present, the defaults and branches stand. An answer that differs from a default is a requirement change, verified as any change is.
4. **Check.** If a fix adds, removes or rewires a component, run the Phase 4 Step 7 re-gate.
5. **Re-verify.** Send the updated design, marked with what changed, to a fresh verifier subagent with the same allowed inputs. It re-checks all of these:
   - rows that were OPEN;
   - reported contradictions and can't-miss problems;
   - all rows of a changed component;
   - requirement rows whose trace passes through a changed component or decision;
   - interface edges that touch a changed component.
6. **Limit.** Run another round only while each round leaves fewer items than the round before, and never more than 3. Anything still open after that stays open, and the design is Incomplete.
7. **Fallback.** If a re-gate falls back to a different survivor during repair, run Phase 5 on that survivor, then restart verification. The repair-round count does not reset.

Under the no-subagent fallback, play the settler yourself in each repair step, and say so in Deliver.

### Done

| Status | When it applies |
|---|---|
| **Complete** | Every row is ANSWERED, OUT-OF-SCOPE, or IMPLEMENTATION-DETAIL (listed), and the last verifier pass reported no open contradictions and no can't-miss problems. |
| **Complete (single-context)** | The same, under the no-subagent fallback. |
| **Incomplete** | Anything else. Never describe an incomplete design as complete. |

## Deliver

First, write to the corpus (see Phase 2, What gets written, and the writing rules for the corpus in use). Then write the design document, have it checked, and reply.

### Design document

The working design serves the checks, with its IDs, coverage rows and ledgers. An engineer building the design needs one document that explains each mechanism with its reasons and exact settings. A writer subagent produces that document from the working files, and a fresh checker compares the two.

**Where it goes.** Write it to the path the user named, and otherwise to `design-document.md` in the debate folder, in session scratch space, never in the repository's checkout. The reply gives the path. The document carries exact internal names, so only the user decides whether it goes into a repository. When the repository's own design documents share a layout, use their headings and order in place of the default layout, and keep every content rule.

**Default layout,** in this order:

| Section | Content |
|---|---|
| Title and status | One line under the title: the Done status, and what the design relates to, such as an issue, a pull request or an earlier design, when the working files name one. |
| Problem | What fails or is missing today, for whom, and why it matters now. No solution. |
| Requirements | Plain bullets, one testable statement each, with no numbers. Out-of-scope items follow under their own line, each with its reason. |
| Solution | Two or three paragraphs on the whole design, then an architecture diagram and a sequence diagram of the main flow, both in mermaid. |
| One section per mechanism | Each named for what the mechanism does or guarantees, such as "Uploads resume after a dropped connection", never for a component alone. |
| Configuration and rollout | The settings, migration, deployment order and switch-off steps that the working files state. Omit it when they state none. |
| Defaults and setup checks | A table of each default the user can reverse, with what it chose and what else would also meet the requirements. A second table of each setup check, with its answers and the design branch for each. Then any precondition. |
| Open questions | A table of Claim and If false, with one row for every UNVERIFIED assumption, unconfirmed claim and open row that remains. Omit it when none remains. |
| Alternatives considered | Bullets: each design the panel weighed, and why it lost. |

**Mechanism sections.** Each section explains one mechanism from start to finish: what triggers it, what it reads and writes and where that lives, what happens when it fails, and why it works this way. The reason sits beside each choice. A mechanism that spans several components gets one section, not a piece in each. The section ends with the tests that the working files name for it, each with its kind (unit, integration or manual) and what it asserts. A mechanism with no named test gets a row in Open questions instead.

**Content rules.**

- Every statement traces to a working file. The writer's own knowledge never fills a gap, whether a test, a rollout step, a reason or background for the Problem section. A gap becomes a row in Open questions.
- No IDs from the run, such as requirement, component, decision, evidence or repair IDs. Refer to another part of the design by its section name.
- Carry every exact detail from the working design: each command, setting, value, path, name, limit, version and ordering, in code formatting. A lost detail is an error, even when the prose reads better without it.
- Reasoning goes in full paragraphs. Facts that share a shape, such as mappings, limits, steps, columns and events, go in tables. Bullets are for requirements and alternatives only.
- The document changes nothing in the design. A flaw found while writing goes into Open questions, never into a silent fix.
- No process: scores, panel, debate, settlement and verification stay out of the document. The reply reports them.
- Length follows scope: every mechanism the build needs, each explained once, and nothing else.

**Writer.** Write `alternatives.md`: for each proposal not chosen, its approach in one line and why it lost, whether at the gate, at can't-miss, on score or on a discriminating fact. Copy it into a fresh folder with the final working design, requirements and scope, evidence packet, settlement, last verifier report and open-items list. Launch a writer subagent on model `opus`, keep its agent ID, and send it this message, with the Default layout, Mechanism sections and Content rules pasted where it says `{document rules}`:

```
You are writing the design document for a design you did not choose, debate or verify.
Allowed inputs: this message and the files in {writer folder}. Open no other file, use no other tool, and write only {document path}.
The folder holds the final working design, requirements and scope, evidence packet, settlement, last verifier report, the designs that lost, and the list of open unknowns, UNVERIFIED assumptions and unconfirmed claims.
Status: {Done status}.
Write the document to {document path} under these rules:
{document rules}
{Repository conventions, if any: the headings and order of its design documents.}
Return only the path and word count, then each flaw you found in the design while writing, with the Open questions row you gave it.
```

**Check.** Copy the document and the writer's input files into a fresh folder. Launch a fresh checker on the verifier's model for this size, and send it this message:

```
You are checking a design document against the working files it was written from. You wrote neither.
Allowed inputs: this message and the files in {check folder}. Open no other file, and use no other tool.
Read every working file in full, then the document. Return four lists, and nothing else. Each item quotes the document and the working text it differs from.
- CHANGED: a fact, value or ordering that differs from the working design.
- ADDED: a claim, step or component that no working file supports.
- LOST: an exact detail, mechanism, test, open item or out-of-scope reason that the document omits.
- UNCLEAR: a sentence that an engineer could read two ways.
```

Resume the writer by its agent ID, or launch a fresh one with the same folder, and send it all four lists once. It fixes each item, or rejects it with a reason. Report the rejected items in the reply.

Under the no-subagent fallback, write and check the document yourself, and say so in the reply.

### Reply

Include:

1. **The design:** the document's path and status, plus a few lines on how it works.
2. **Requirements:** any changes from Step 1, and whether the user confirmed them. The list itself is in the document.
3. **Status:**
   - complete, complete (single-context), or incomplete;
   - any open rows, contradictions or can't-miss problems;
   - the IMPLEMENTATION-DETAIL list.
4. **Why it won:**
   - the score vectors of the survivors;
   - any decisive gate or can't-miss outcome;
   - one line on what would have to be true for the runner-up to win.
5. **Panel notes:** mention a single-model panel here if that happened.
6. **Debate and repair:** debate folder, accepted and amended items with any dissent, rejected items with reasons, and what each repair round changed. Say that the user may reverse any decision.
7. **Decomposition,** at size XL: the contract sheet, each component's status, and the integration status. The overall status is the lowest of these.
8. **Corpus:**
   - If the corpus directory was temporary, send the domain files that changed this run, and say that attaching them next time carries the knowledge forward.
   - If a named corpus server was the corpus, report each add as queued, done or failed. If the server was named but unreachable, say so.
   - List the lines of any write that failed, for the user to add.

Do not narrate the phases.
