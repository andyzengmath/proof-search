# Mathematical research protocol

## Resume from the graph

Follow `graph-search-workflow.md` before choosing another research action.
Keep one versioned `research-graph.json` per stable project. The JSON tracks
scopes, AND/OR obligations, sources, action contracts, unresolved bridges,
and frontier; Markdown holds checkable proofs.

Read relevant evidence in full. Update the graph after every bounded episode
and before handoff, including inconclusive outcomes and uncertain jobs.
It is not the runner's protected state. Validate search consistency without
claiming that a validator checked the mathematics.

After each completed research update or verified-proof stage, the coordinator
must commit the reviewed, publishable stage, push it, and verify remote
publication before the next research action. Continue within the existing
authorization after success; pause on publication failure. Follow the
workflow's publication gate, keeping unrelated work and private records out
of the commit. A successful push does not strengthen a mathematical claim.

## Frame the action

Supply:

- Exact target and quantifiers: proof, disproof, construction, classification,
  bound, or one missing implication on a root-level route.
- Definitions, notation, base field, regularity, conventions, and permitted
  foundational results.
- Full needed lemmas/source bodies and provenance; distinguish task-granted
  premises from premises being audited.
- Fixed/free choices, common witnesses and parameter ranges, constraints on
  methods, boundary/degenerate examples, and global realization obligations.
- Success, counterexample, and inconclusive criteria; a stopping condition,
  budget, and a concrete effect on the graph frontier.
- What changed since the previous equivalent attempt. A renamed invariant
  or another coefficient is not automatically new information.

Use epistemic labels: **Proved**, **Externally established**,
**Computationally checked**, **Heuristic**, **Conjectural**, and **Blocked**.
Request checkable arguments, not hidden chain-of-thought.

## Distinct roles

1. **Landscape:** normalize the exact problem, equivalent formulations,
   dependencies, and obstructions.
2. **Construction:** develop one concrete candidate, including well-definedness
   and compatibility.
3. **Counterexample/audit:** test minimal, boundary, singular, and degenerate
   cases; look for circularity, false quantifiers, hidden assumptions, and
   unjustified limits.
4. **Repair:** address a named gap without weakening the statement silently.
5. **Synthesis:** give the strongest defensible result, its dependency graph,
   and the next decisive bottleneck.

Not every episode needs all roles. Use `deep-think`'s native capability
checks and frozen packets by default, or its separately authorized M365
profile and task/message-bound lifecycle. An independent audit needs a fresh worker and no
prior favorable verdicts. A follow-up to the constructing worker is self-review.
Substantive repairs require checking the changed dependency closure again.

M365 structured reviews bind the exact candidate hash and every canonical
scope. Named defects require targeted repair; repeated repairs of the same
obligation require replanning. Missing source coverage/context is inconclusive,
not a disproof. A clean model grade is not the promotion gate.

Maximum effort is a compute choice, not a correctness certificate. Requested
settings are not observed settings. A completed agent turn, finite exact
calculation, or intact source archive does not establish a global theorem.

## Promotion gate

Before acceptance require:

1. A checkable line-by-line argument and explicit dependency list.
2. Every boundary, singular, degenerate, and low-dimensional case.
3. Counterexample scrutiny under the exact hypotheses.
4. Precise primary-source hypotheses/conclusions and their actual application.
5. The same witnesses and compatible parameter choices across all AND premises.
6. A self-contained final proof separated from exploratory discussion.
7. Independent expert or formal verification when the claim is novel or
   consequential; do not present native review as human peer review.

No positive model verdict upgrades excluded claims or establishes novelty.
If source/context completeness is uncertain, report incomplete delivery and
preserve the attempt. If only a scoped lemma is proved, retain it and keep
the root open. A failed approach or negative finite search is not a global
impossibility proof.
