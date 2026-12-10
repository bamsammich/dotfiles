# Phase 2A: Decompose (size XL only)

One panel cannot hold an XL problem, so it is split into components first. Each component gets a full run of Phases 3 to 6 at its own size, and an integration run then joins them. The cut decides what every later run inherits, so the panel proposes and debates it like any design.

## Step 1: Propose cuts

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

## Step 2: Choose the cut

1. **Gate.** Disqualify a cut that leaves an in-scope requirement unowned or owned twice.
2. **Score.** Count 1 point per contract, 2 per pair of components with contracts in both directions, and 3 per state item that two components write. The lowest score wins. Ties go to fewer components, then to the earlier panel seat.
3. **Debate.** Run Phase 5 on the winning cut. Proposers may change components, contracts and order.

## Step 3: Contract sheet

Write the debated cut as a contract sheet. It lists components with the requirements and state each owns, then contracts and order. Number each contract as a testable requirement, `I1..In`. Show the sheet to the user in your next message and continue without waiting. A correction from the user counts as a requirement change.

## Step 4: Design each component

Design the components in the sheet's order, cross-cutting components first. Components that consume nothing from each other may run in parallel. Each runs Phases 3 to 6 with these inputs:

- **Requirements:** the R-ids it owns, plus every I-id it provides or consumes, all in scope.
- **Size:** recomputed for the component alone. An XL component is decomposed again.
- **Evidence:** the shared packet. New facts are appended under new E-ids, so every run sees them.
- **Contracts:** read-only. A proposer that needs a contract changed writes `CHALLENGE I#: reason`. Accept it only by updating the sheet and re-verifying every component that consumes the contract.

The component runs skip the Checkpoint wait, because their requirements come from the confirmed list.

## Step 5: Integrate

Run Phases 3 to 6 once more on the whole, at size L.

- **Requirements:** every I-id, plus every original R-id traced to the component that owns it.
- **Proposers:** they start from the component designs and may change only seams, shared state and order. Each returns the Phase 3 proposal format, naming parts as K#.C#.
- **Verifier:** builds the full How-ledger for every I-id edge, and component rows only where an integration change touched them.

The integrated design is the one delivered.

