---
name: proof-search
description: "Use when planning or resuming sustained mathematical research, choosing between proof and counterexample strategies, tracking scoped lemmas and open gaps, or maintaining a JSON-backed proof graph across sessions."
---

# Proof Search

Choose research actions through a scope-aware AND/OR proof graph. Keep JSON
for search state and Markdown for checkable proofs. This is an
agent-maintained workflow, not an automatic scheduler or a proof oracle.

## Start or resume

1. Read `references\graph-search-workflow.md` and
   `references\research-protocol.md`. Resolve bundled paths from this
   skill's directory, not the current working directory.
2. Locate the existing project's `research-graph.json`, using its original
   workspace or the optional user project index. Never reset a project
   because the working directory changed.
3. Read the full graph; check its schema, IDs, references, revision, scopes,
   evidence, and actual job state. Use the bundled
   `references\research-graph.schema.json`, not another skill's schema path.
4. For a genuinely new project only, adapt
   `assets\research-graph.template.json` and define the exact root question,
   alternative solution goals, and scopes before research.

## Select and execute a bounded episode

Use best-first selection between strategies and bounded DFS within one
strategy. Record the action contract, priority rationale, and authorized
resource budget before expensive work. Preserve a portfolio and require an
abstraction checkpoint after repeated finite-order repairs.

**Mathematical worker:** use the `deep-think` skill for substantive proof,
counterexample, construction, and theory work. Follow its own configuration
and recovery instructions. If unavailable, report the missing dependency;
graph administration may continue, but do not silently substitute another
mathematical backend or claim research was executed.

Keep one graph coordinator. If the caller already selected an action, use
that action's scope and budget rather than starting a nested search loop.
Workers return evidence and unresolved obligations; the coordinator applies
promotion gates and persists the result.

Require scope-valid AND premises, shared witnesses, and checked inference
steps. Preserve valid results in different scopes. Separate accepted
analytic claims from missing explicit artifacts. A failed attempt, completed
task list, or successful computation never resolves the root by itself.

## Persist before handoff

Preserve the previous revision, increment `revision`, update `updated_at`,
and append an episode event. Record actual outcomes, new or reused evidence,
measured usage, affected nodes/actions, and the next frontier.

Keep the root open when only scoped progress is established. Retain
uncertain legacy jobs with honest null fields; do not drop them or blindly
resubmit. One blocked action need not block other strategies.

Never overwrite event history, silently weaken a claim, or edit the
mathematical runner's protected state/context files. State exactly what is
proved, conditional, missing, and ready for the next episode.
