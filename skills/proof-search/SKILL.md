---
name: proof-search
description: "Use when planning or resuming sustained mathematical research, choosing proof versus counterexample strategies, assessing distance from the root goal, tracking scoped lemmas and unresolved bridges, reconciling native or explicitly authorized M365 jobs, or maintaining a versioned JSON AND/OR proof graph."
---

# Proof Search

Choose research actions through a scope-aware AND/OR proof graph. JSON records
search state; Markdown holds checkable proofs. Neither graph validation nor a
successful model invocation establishes mathematical truth.

## Start or resume

1. Read `references\graph-search-workflow.md` and
   `references\research-protocol.md`, resolving paths from this skill directory.
2. Locate the existing `research-graph.json` in its original workspace or
   project index. Never reset a project because the working directory changed.
3. Read the full graph and relevant evidence. Check schema, IDs, references,
   revision, scopes, accepted dependency closure, and actual execution state.
   The bundled `scripts\validate_graph.py` checks structural and graph
   consistency; it does not inspect proofs or certify source applicability.
4. For a genuinely new project only, adapt
   `assets\research-graph.template.json`. Fix the exact root question,
   alternative complete solution goals, and quantifiers before research.

## Choose one decisive episode

Identify the first missing implication on a plausible route to the root.
Record what would change if this action succeeds, fails, or is inconclusive,
and why it is not a relabeling of a settled calculation or invariant.

Use best-first strategy selection and bounded depth-first work within one
strategy. Record the source-complete action contract, priority rationale, and
authorized budget before expensive work. Keep alternative strategies alive.
Repeated finite-order repairs require an abstraction checkpoint, not an
automatic next-coefficient request.

**Mathematical worker:** use `deep-think` with a host-native Astra worker by
default. An explicitly authorized M365 `max` or `ultra` profile (earlier
`max-strict`/`ensemble-ultra`) follows deep-think's M365 guide, not native
`attach` commands. An `ultra` wave runs one action's lanes in parallel: it is
one episode, each lane is its own job, and every delivered lane is assessed
before the stage is published.
Follow the selected backend's actual capability selection, immutable packet,
execution IDs, context-admission, and reconciliation rules. Codex and other hosts can use
the same records, but must not assume Astra is locally selectable. Missing
capability is an operational block, not permission for Azure or a weaker model.

Keep one graph coordinator. If the caller already selected an action, execute
that scope and budget without starting a nested search. Workers return full
arguments, evidence, and unresolved obligations; the coordinator applies
promotion gates. An independent audit needs a fresh worker, complete frozen
candidate/source closure, and no priming with prior favorable verdicts.

## Admit the exact result

Separate **prepared**, **launched/unknown**, **delivered**, **assessed**, and
**mathematically accepted**. Context loss, API failure, or a negative finite
search has no theorem-level verdict by itself.

Require scope-valid AND premises, a checked inference, and the same witness
and common parameter regime. Preserve valid results in different scopes.
A changed geometry need not supply a favorable sign; one failed direction
does not exclude a whole shape class; formal/local compatibility is not a
global construction. Separate an accepted analytic theorem from an unbuilt
explicit artifact.

For progress reports, state the strongest accepted result, the missing
root-level implication chain, the first decisive bottleneck, and the next
discriminating test. Do not invent a completion percentage from episode
counts, transcript length, or the number of accepted local lemmas.

## Persist, commit, push, then continue

Preserve the previous revision, increment `revision`, update `updated_at`,
and append an episode event. Record actual outcomes, new/reused evidence,
measured usage (null when unknown), affected nodes/actions, and the frontier.
Revalidate against the previous graph before replacing it.

After **every completed research update or proof-verification stage**, the
coordinator must commit the stage's reviewed, publishable changes, push to
the intended remote branch, and verify that the remote contains that commit
**before continuing research**. Do not defer publication until the end of
the session or batch several completed stages. Follow the publication gate
in `references\graph-search-workflow.md`.

Stage only this work's explicit paths; preserve unrelated changes and private
records. A failed commit, failed push, or unverified remote blocks the next
research action. Keep the local work and resolve the publication issue rather
than force-pushing or silently continuing. On success, reassess the frontier
and proceed with the next authorized action within the remaining budget.

Keep the root open when only scoped progress is established. Preserve
uncertain legacy jobs; do not blindly resubmit, drop them, or fabricate an
adverse verdict. An explicitly authorized different action can proceed
without claiming an old job is resolved, but it needs its own packet and
nonduplication rationale. One blocked action need not block all strategies.

Never overwrite event history, silently weaken a statement, rewrite frozen
source evidence, or edit the mathematical runner's protected records. State
exactly what is proved, conditional, missing, and ready next.
