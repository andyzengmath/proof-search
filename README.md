# Proof Search

An agent skill for sustained mathematical research using a scope-aware
AND/OR proof graph, best-first action selection, bounded DFS episodes, and
versioned JSON progress.

`proof-search` decides which research action deserves the next episode and
preserves its results. The separate
[deep-think](https://github.com/andyzengmath/deep-think) skill performs
substantive mathematical investigation. This repository contains no model
credentials, live research records, or automatic background scheduler.

## Install

The installable payload is `skills\proof-search`, not the repository root.
For GitHub Copilot CLI:

```powershell
git clone https://github.com/andyzengmath/proof-search.git
Set-Location ".\proof-search"
$source = Join-Path (Get-Location) "skills\proof-search"
$target = Join-Path $HOME ".copilot\skills\proof-search"
if (Test-Path -LiteralPath $target) {
    throw "Skill already installed; review changes before replacing it."
}
New-Item -ItemType Directory -Path (Split-Path $target -Parent) -Force | Out-Null
Copy-Item -LiteralPath $source -Destination $target -Recurse
```

For a project-local installation, use the project's
`.github\skills\proof-search` as the destination. For other agents, copy the
same payload into that agent's supported skill directory.

Install `deep-think` separately before substantive mathematical work. Its
native workflow prefers advertised Astra 6.2 over 6 and ultra over max.
Explicitly authorized M365 execution supports its `ensemble-ultra` default
profile or `max-strict`, with separate task/message identities and receipts.
Code, GitHub Copilot, Codex, and other hosts share the records, but Astra
availability is host-dependent. Planning and JSON administration do not
require any model request or Azure credentials.

## Use

Invoke `/proof-search` in an agent that supports skill invocation, or ask it
to apply the installed Proof Search skill to a sustained research project.

For example:

> Resume the existing investigation. Load its proof graph, distinguish proved
> claims from missing artifacts, and choose one bounded action that could
> resolve an important uncertainty.

The agent locates the existing project rather than creating a new history
when its working directory changes. It records the selected action's scope,
expected outputs, priority rationale, and budget before expensive work.
After each episode, it preserves partial results, new evidence, unresolved
obligations, and a resumable frontier. After each completed research update
or proof-verification stage, the coordinator must **commit -> push -> verify
the remote commit -> continue research**. Only publishable stage changes
are included; unrelated or private records stay out. Publication failure
pauses the next research action rather than silently skipping the checkpoint.

If another coordinator already selected an action, the skill honors that
contract instead of starting a second search loop.

## Included resources

| File in the skill payload | Purpose |
|---|---|
| `SKILL.md` | Discovery metadata and concise agent entrypoint |
| `references\graph-search-workflow.md` | Selection, scope, persistence, and recovery rules |
| `references\research-protocol.md` | Proof, counterexample, and audit standards |
| `references\research-graph.schema.json` | Version-1 graph format |
| `assets\research-graph.template.json` | Empty new-project template, not live research data |
| `scripts\validate_graph.py` | Structural and semantic search-state validation, not proof verification |
| `scripts\requirements.txt` | JSON Schema validator dependency |
| `tests\test_validate_graph.py` | Focused graph integrity regression tests |

The graph format is compatible with the version-1 graph used by Deep Think.
Keep one authoritative graph per stable project. Do not migrate or replace
existing records merely to install this skill.

## Trust and limits

- JSON tracks search state; it is not a mathematical proof.
- A scoped theorem and an unfinished computational artifact can coexist.
- Failed proof attempts do not refute their parent conjecture.
- Heuristic priorities are not admissible A* estimates or success guarantees.
- A budget limit or empty known frontier does not exhaust all mathematical ideas.
- Unknown legacy jobs remain visible; stopping a poller is not remote cancellation.
- Preparation, native/M365 delivery, assessment, and mathematical acceptance are separate.
- Progress is measured by missing root implications, not percentages from task counts.
- Independent audits use fresh workers and full frozen source bodies, not prior positive verdicts.

Store credentials and live project records outside this repository. The
ignore rules exclude common research-state and credential-file names, but
review the exact staged files before publishing.

## Maintenance

Keep `SKILL.md` concise and load longer references only when needed.
The behavioral acceptance cases are in `tests\skill-scenarios.md`.
The bundled validator checks the schema, cross-references, grounded AND/OR
dependencies, job bindings, and revision history. It cannot verify proofs,
source applicability, shared witnesses, or job liveness.
M365 jobs retain their local request/receipt and original task/message pair;
reusing a retired invocation under another local UUID is rejected. Optional
`m365_runs` and `credits` keep usage separate from `native_runs`.

```powershell
python "skills\proof-search\scripts\validate_graph.py" `
  "skills\proof-search\assets\research-graph.template.json"
python -B -m unittest discover -s "skills\proof-search\tests" -p "test_*.py"
```

If `jsonschema` or `rfc3339_validator` is missing, install
`skills\proof-search\scripts\requirements.txt` in the appropriate environment.
Timestamp validation requires the declared RFC 3339 dependency and fails
explicitly when it is unavailable.
Use `--previous FILE` for append-only revision checks and `--check-evidence`
to verify evidence file hashes. Neither option promotes a mathematical claim.

The Skill Creator packager can produce `dist\proof-search.skill` from
`skills\proof-search`. Build outputs are not committed; installable sources
remain in the repository.
