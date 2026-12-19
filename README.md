# Proof Search

**A proof graph for long mathematical research.** Give an agent a problem
that takes many sessions. It takes one bounded action at a time, keeps every
result and failed route, and leaves the next decisive step ready.

[Quick start](#quick-start) · [How a session works](#how-a-session-works) · [Models](#models) · [Interactive explorer](https://andyzengmath.github.io/proof-search/) · [Research protocol](skills/proof-search/references/research-protocol.md)

![Find the next step. An example proof graph keeps the main theorem open: route A needs an accepted compactness lemma and a missing uniform bound, marked as the next action, while route B, a failed attempt, is parked without refuting the theorem.](figures/proof-graph.svg)

## Quick start

The installable skill is `skills\proof-search`, not the repository root. For
a new user-level GitHub Copilot installation in PowerShell:

```powershell
git clone https://github.com/andyzengmath/proof-search.git
$target = "$HOME\.copilot\skills\proof-search"
if (Test-Path $target) { throw "proof-search is already installed; review changes before replacing it." }
New-Item -ItemType Directory -Force (Split-Path $target) | Out-Null
Copy-Item ".\proof-search\skills\proof-search" $target -Recurse
```

For one project, copy the same folder to `.github\skills\proof-search`; for
other agents, copy it to their skill directory. Install
[deep-think](https://github.com/andyzengmath/deep-think) separately for the
mathematics. Planning and graph upkeep make no model calls and need no
credentials.

**Try this prompt** in an existing investigation:

> Resume the existing investigation. Load its proof graph, separate proved
> claims from missing artifacts, and choose one bounded action that could
> resolve an important uncertainty.

The agent finds the original graph even if the working directory changed,
and reconciles any unfinished job before choosing new work. Where your agent
supports skill commands, `/proof-search` invokes the skill directly.

## What survives a session

| Record | Why it matters |
| --- | --- |
| **One proof graph** | Exact claims with their scopes, the premises each inference needs (AND), and alternative routes (OR). Accepted, conditional, disputed, and open claims stay distinct. |
| **Every episode** | Each action's scope, budget, and actual outcome, including inconclusive and failed routes. A failed route doesn't refute its goal. |
| **A published checkpoint** | Each completed research or verification stage is validated, committed, pushed, and checked on the remote before research continues. |

The graph tracks search state, not truth. Proofs stay in Markdown and frozen
evidence, and validating the graph doesn't check the mathematics.

## How a session works

[![The search loop: pick the action that addresses the missing root implication, run one bounded episode through deep-think, then update the graph. A complete stage is validated, committed, pushed, and verified before research continues; a blocked or unknown job is preserved and reconciled before any rerun.](figures/search-loop.svg)](figures/search-loop.svg)

One coordinator owns the graph, and nothing runs in the background. It ranks
actions by root relevance, discriminating value, unblocking, generality, and
cost, then records the chosen action's scope and budget before any expensive
work. A worker returns full arguments and open obligations; only the
coordinator promotes a claim.
[Detailed workflow](skills/proof-search/references/graph-search-workflow.md#root-directed-search)

| Role | Use it to |
| --- | --- |
| **Landscape** | Pin down the exact problem, its equivalent forms, dependencies, and known obstructions. |
| **Construction** | Develop one concrete candidate, including well-definedness and compatibility. |
| **Counterexample / audit** | Test boundary and degenerate cases. Look for circularity, false quantifiers, and hidden assumptions. |
| **Repair** | Fix a named gap without silently weakening the statement. |
| **Synthesis** | State the strongest defensible result and the next decisive bottleneck. |

Not every episode needs every role. An independent audit uses a fresh worker
with the complete candidate and sources, never primed with an earlier
favorable verdict.

### Watch a graph evolve

[![Animated preview: an example proof graph moves through seven revisions. A counterexample parks route B, the compactness lemma is accepted, an audit disputes the uniform bound, a repair grounds route A, and the theorem becomes ready for human review.](figures/explorer-preview.gif)](https://andyzengmath.github.io/proof-search/)

[Open the explorer](https://andyzengmath.github.io/proof-search/) to step
through the revisions and select any claim to trace its history. Drag the
priority sliders to re-rank the frontier, and simulate a failed push to see
research pause. The explorer is one file, [docs/index.html](docs/index.html),
and works offline.

## Models

Proof Search makes no model calls itself. Each episode's mathematics runs
through deep-think, which uses the newest Astra your host offers (GPT-6.3
Astra, then 6.2, then 6) at its highest effort. With explicit authorization
it runs on M365 instead, where GPT-6.3 Astra and Fable take `max` when your
account's live model selector offers it. The M365 `max` profile runs Astra
alone, one call at a time. `ultra` can run one episode as parallel waves of
lanes: Astra plus a second family (Fable, or Opus 5.5 where Fable isn't
offered), each lane recorded as its own job. Copilot, Codex,
and other hosts share the same records, but which Astra is available depends
on the host. A missing model is an operational block, not permission to use
a weaker one. See [Deep Think's models](https://github.com/andyzengmath/deep-think#models).

## Continue without losing the evidence

- **Keep one graph per project.** Resume the original `research-graph.json`,
  or find it through the optional `research-projects.json` index. Never start
  a replacement because the working directory changed, and don't migrate
  records just to install this skill.
- **Honor an existing coordinator.** If another coordinator already selected
  and budgeted an action, execute that contract instead of starting a second
  search loop.
- **Reconcile before rerunning.** A prepared packet without a worker ID, or a
  `running` label without an identity, stays `unknown`. Read an existing
  answer; don't launch a duplicate.
- **Publish every stage.** Persist, validate, commit, push, and verify the
  remote, then continue. A failed push pauses research: no force-push and no
  account switching.
- **Keep private records out.** This repository holds no credentials or live
  research. Stage only a stage's own paths; the ignore rules help, but review
  exactly what you publish.

## Trust and limits

- JSON tracks search state; it is not a mathematical proof.
- A scoped theorem and an unfinished computational artifact can coexist.
- Failed proof attempts do not refute their parent conjecture.
- Priorities are heuristics, not admissible A* estimates or success guarantees.
- A budget limit or an empty known frontier does not exhaust the mathematics.
- Unknown legacy jobs stay visible; stopping a poller is not remote cancellation.
- Preparation, delivery, assessment, and mathematical acceptance are separate.
- Progress means missing root implications, not a percentage of finished tasks.

## Reference

| Looking for | Read |
| --- | --- |
| Agent instructions | [SKILL.md](skills/proof-search/SKILL.md) |
| Selection, scopes, persistence, jobs, and the publication gate | [Graph search workflow](skills/proof-search/references/graph-search-workflow.md) |
| What counts as a checked proof | [Research protocol](skills/proof-search/references/research-protocol.md) |
| The version-1 graph format, shared with deep-think | [Graph schema](skills/proof-search/references/research-graph.schema.json) |
| A new project's empty graph | [Template](skills/proof-search/assets/research-graph.template.json) |
| Behavioral acceptance cases | [Skill scenarios](tests/skill-scenarios.md) |

## Development

The [figures](figures/) are editable SVGs, and the
[interactive explorer](docs/index.html) is one self-contained HTML file that
GitHub Pages serves from `docs/`. Keep `SKILL.md` concise; longer guidance
belongs in the references.

The validator checks the schema, cross-references, grounded AND/OR
dependencies, job bindings, and revision history. It can't verify proofs,
source applicability, shared witnesses, or whether a job is still running.
M365 jobs keep their local request, receipt, and original task/message pair,
and a retired invocation can't return under a new local UUID. Optional
`m365_runs` and `credits` keep M365 usage apart from `native_runs`.

Install the validator's two dependencies, then validate the template and run
the tests. No models are called:

```powershell
python -m pip install -r skills\proof-search\scripts\requirements.txt
python skills\proof-search\scripts\validate_graph.py skills\proof-search\assets\research-graph.template.json
python -B -m unittest discover -s skills\proof-search\tests -p "test_*.py"
```

`--previous FILE` checks an append-only next revision, and `--check-evidence`
verifies evidence file hashes. Neither promotes a mathematical claim.
Timestamp validation needs `rfc3339-validator` and fails explicitly without it.

The Skill Creator packager can build `dist\proof-search.skill` from
`skills\proof-search`. Build outputs aren't committed.
