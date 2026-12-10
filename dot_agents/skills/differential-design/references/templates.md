# Prompt templates

Copy each template exactly, filling only the braces.

## Research

Use this template for scouts in Phase 2, and for research in Phase 4 Step 6.

```
Find facts about {area or question}. Allowed inputs: {any of: these repo paths <paths>; these documentation-search tools <names>; web search}. If repo paths are allowed, read at most 40 files.
{Unless the user said that the project is public: queries to any outside service, including web search, may contain only generic technology terms, never internal names, hostnames, paths or code.}
Never write a secret value into a fact; say only where it lives.
Return only numbered fact lines, at most 15, in exactly this format:
N. tags: <topic tags>, <one or more of: api, data, ops, ci, deploy, incident, security, cost, stack, user-intent> | <observed|inferred> | <one-sentence fact, no recommendations> | src: <file:line, corpus: doc §section, or URL> [| from: line <numbers of your lines it was inferred from>]
```

When you add the returned lines to the packet, renumber them as E-ids, and rewrite each `from: line N` as the matching E-id.

## Launch

Use this template for every Phase 3 proposer, and add nothing from your own view:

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
2. Components: C# | does | triggered by | inputs from | state/output to | on failure | deployed/changed by | R-ids or can't-miss items it serves
3. Decisions: D# | decision | reason (choices the design depends on that no component row states)
4. Coverage: one row per in-scope R: R# | C-ids / D-ids | how (a step trace naming actor, action, object)
5. Can't-miss: every item on the list, including ones marked N/A: N/A (reason) or Mitigated-by-C#. If your design makes an N/A item relevant, say so and mitigate it.
6. Why this design: at most 3 sentences
7. Assumptions: UNVERIFIED items, cited E-ids, and facts you found yourself with their sources
8. The one unknown that would most change your design
9. CHALLENGE / MISSING lines, if any
```

## Rebuttal

Send each proposer this message, with the design, requirements, can't-miss list and evidence packet:

```
Allowed inputs from now on: this message, every debate file the arbiter sends you, read-only access to the repository, at most 40 files, and web search{, plus read-only queries to these documentation-search tools: <names>}. This replaces any earlier rule that kept you out of the repository. Cite file:line for every claim about the repository.
{Unless the user said that the project is public: queries to any outside service, including web search, may contain only generic technology terms, never internal names, hostnames, paths or code.}
Never write a secret value into a proposed change, evidence, vote or answer; say only where it lives.
The design the panel chose follows this message, and it may differ from yours. Propose at most 3 changes to it, each one making it simpler, closing a gap, or removing a risk. Every in-scope requirement must stay covered after your change. Do not argue for your own design as a whole.
For each change return: Concerns (R, C, D or can't-miss ids) | Proposed change, naming the components it touches | Evidence (E-ids, file:line or URL) | Caveats and UNVERIFIED items.
Return "none" if you have no change.
```

## Verifier

## How-ledger rules

**Rows.** Write the following rows.

- For each component the design introduces or changes, five rows:
  1. How is it triggered?
  2. Where do its inputs come from?
  3. Where do its outputs and state go?
  4. What happens when it fails?
  5. How is it deployed or changed?
- For each in-scope requirement, one row: how is it satisfied? Answer with a step trace through C-ids and D-ids.

**What counts as answered.** An answer names who acts, what they do and what they act on. It also cites an E-id, C-id or D-id, or names a file path, library or command.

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

## Verifier prompt

Paste the How-ledger rules section where the template says `{How-ledger rules}`.

```
You are verifying a design you did not write. Allowed inputs: this message only; do not open any files or use any tools. Build its How-ledger using these rules:
{How-ledger rules}
Mark each row ANSWERED (with its citation), OPEN, OUT-OF-SCOPE (only if the requirement list marks it so), or IMPLEMENTATION-DETAIL (with a reason). Then check consistency on every interface edge, and re-check every can't-miss item.
{requirements and scope, can't-miss list, design, evidence packet, open unknowns / UNVERIFIED assumptions / unconfirmed claims}
Return: the ledger, every OPEN row, every contradiction, every can't-miss problem.
```

