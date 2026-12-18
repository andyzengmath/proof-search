# Persistent graph-guided mathematical research

This is an agent-maintained workflow, not an automatic scheduler or proof
oracle. It complements `research-protocol.md`.

## Canonical records

Keep one `research-graph.json` in the original
`deep-think-transcripts\<project>` directory. Its `schema_version` remains 1.
Use the bundled `research-graph.schema.json`; optional native/M365 job fields
are backward-compatible. Do not add a competing graph inside a new backend's
record directory.

The graph is authoritative for **search state**, not mathematical truth.
Proofs, exact calculations, primary sources, and audits remain in their
original or frozen files, referenced by evidence IDs. The mathematical
runner alone owns its native/M365 packets/receipts, legacy state/context files,
transcripts, and locks.

For a genuinely new project, adapt `..\assets\research-graph.template.json`.
Change `record_type` to `research-project`, then replace slug, mission,
paths, scopes, and timestamp. Never overwrite an existing graph with the
template or select an unrelated project by recency.

An optional user index at
`<home>\deep-think-transcripts\research-projects.json` can locate graphs.
It contains only slugs, titles, graph paths, and aliases; statuses live in
the graphs. Resolve index paths relative to its directory.

`project.workspace_root` is relative to the graph directory unless absolute.
Evidence paths are relative to `project.evidence_root`, itself resolved from
the graph directory, unless the evidence path is absolute.

## Start or resume

1. Identify the exact project and original record root.
2. Read the full graph. A truncated preview is not a complete read; use
   remaining ranges or structured queries for the complete relevant records.
3. Validate its schema, IDs, cross-references, revision, accepted dependency
   closure, and evidence. An invalid graph blocks promotion/new submissions;
   never silently reset it.
4. Reconcile checkpoint jobs against actual native or runtime task/message
   IDs, receipts, and known processes. A historical `running` label is not
   liveness evidence.
5. Read the mission and the selected branch's full proof/source closure.
   Record a bounded action and budget before execution.
6. Reconcile the previous stage's Git checkpoint before new research. If its
   commit exists locally but is not published, finish pushing and verifying
   that same commit first; do not repeat its mathematical work.

## Root-directed search

```text
read/reconcile
  -> identify the missing root implication
  -> compare precise alternative actions
  -> execute one bounded, source-complete role
  -> reconcile delivery and audit the result
  -> update scoped evidence, obligations, and frontier
  -> validate and commit this stage's publishable changes
  -> push and verify the stage commit on the intended remote branch
  -> reassess globally before another episode
```

Each node is an exact goal, claim, or artifact, not a chapter. Record
hypotheses, quantifiers, fixed/free choices, and quantity conventions.
Different scopes get different IDs. A fixed-jet obstruction and a valid
escape using a different jet can coexist.

An inference's premises form an AND. Different inferences to the same
conclusion are OR alternatives. `mission.solution_node_ids` name alternative
complete verdicts, not an excluded-middle disjunction offered as a solution.
Reuse shared lemmas only through justified specialization.

Check the inference, not just its premises. Premises must bind the same
metric/object and compatible parameter choices. Extra hypotheses remain in
the conclusion until discharged. An accepted implication may have open
premises, but it cannot promote the conclusion until a grounded, acyclic
AND/OR route supplies them. A failed proposed route does not refute its goal;
exhausting known strategies is not an exhaustive impossibility proof.

Before selecting an action, write into its existing contract fields:

- **Root bridge:** which missing obligation it can discharge and what would
  still remain. Local novelty alone is insufficient.
- **Discriminator:** a positive/negative/inconclusive outcome and the exact
  change each would make to the frontier.
- **New information:** what mechanism, freedom, estimate, or evidence changes
  since the last equivalent attempt. Do not reprove a settled invariant or
  repeat a known sign-continuity result under another name.
- **Shared witness:** required common object, admissible parameter interval,
  regularity, boundary behavior, and global realization constraints.
- **Closure and admission:** the complete bodies needed for the action,
  source hashes/versions, actual context limit if known, and output contract.

Use the provisional priority `(4R + 3D + 2U + G) / (1 + C)`: root relevance,
discriminatory value, unblocking, generality, and remaining cost including
audit. R/D/U/G range 0--3; start with coarse C values 1, 2, 4, or 8. Record
uncertainty. This is not an admissible A* heuristic or a probability.

Initially develop at most three strategies. Suggested allocation is 50%
developed route, 30% root bridge/alternative, 20% audit/consolidation.
Required audit is not capped by that reserve; reduce exploration instead.
An initial episode has roughly three substantive reasoning turns and a
separate authorized budget. Null means **not set**, not unlimited authority.
The graph is not a spending authorization or automatic execution service.

After three episodes without meaningful progress, suspend and reassess the
branch. After two repairs merely shift the same finite-order zero set,
require a mechanism, uniform estimate, new freedom, or decisive obstruction.
Another coefficient must earn its cost. Parking is not refutation.

## Source packets and execution backends

Use `deep-think` for substantive mathematics. Its default uses native Astra
agents with capability-checked model/effort settings, not Azure. The same
portable recorder can be driven by Code, GitHub Copilot, Codex, or another
compatible host; unavailable model access must be reported honestly.

Explicitly authorized M365 `max`/`ultra` profiles (earlier
`max-strict`/`ensemble-ultra`) use deep-think's `references\m365-backend.md`.
`ultra` can run an action as parallel waves of lanes under one authorized
call ceiling; the graph still selects the action, and draft lanes stay
independent of one another. Chat `max` counts only where
deep-think's live catalog shows the account's model selector offers it;
otherwise Fable Chat effort is unknown, not `max`. Runtime requests require
exact live model/effort support. M365 role recommendations are advisory,
not another scheduler or proof graph. It is never automatic native/Azure
fallback.

Freeze one full packet per invocation, binding action ID, input graph
revision, source bytes/hashes, and model/effort request. A theorem inventory,
old summary, or accepted graph label is not a substitute for required proof
bodies. State explicitly which external premises are granted and which are
to be checked; imported acceptance is not a fresh audit.

Keep one coordinator. A worker executes its selected action, does not create
a nested search loop, and does not promote graph nodes. Independent audit
starts a fresh worker with candidate text and essential sources, excluding
favorable prior verdicts. A substantive repair triggers a fresh check of the
changed dependency closure, not another vote on an unchanged abstract.

Read complete inputs and outputs. A tool's clipped preview can be repaired
with remaining ranges; a model's lost/compacted context cannot be assumed
repaired that way. Record requested and observed settings separately.
Unknown context completeness blocks delivery admission. A self-report or
saved source hash is not independent proof of lossless model context.

Before a context boundary, obtain and check a concise continuation synopsis,
then explicitly rebase onto it plus required full source bodies. Preserve
the old packet. Record omissions and changed scope; never silently truncate,
lower a used admission floor, or claim exact hidden-reasoning replay.

## JSON contract and promotion

| Field | Meaning |
| --- | --- |
| `schema_version`, `revision`, `updated_at` | Format version, increasing revision, UTC update time |
| `record_type`, `project` | Template/live record and stable path anchors |
| `mission` | Exact root question, open/candidate/resolved state, complete solution goals |
| `policy` | Selection and bounded-episode defaults, not runtime enforcement |
| `nodes` | Scoped goals/claims/artifacts and applicable status vocabularies |
| `inferences` | AND premise sets, conclusion, shared-witness binding, argument state |
| `actions` | Bounded questions, prerequisites, output contracts, priorities, budgets |
| `evidence` | Stable source IDs, paths, provenance, optional whole-file hashes |
| `events` | Append-only decisions/outcomes with revisions and measurements |
| `checkpoint` | Frontier, next steps, and known/unknown active jobs |

Claims/goals use `open`, `candidate`, `conditional`, `accepted`, `disputed`,
or `refuted`. Artifacts use `missing`, `ready`, or `stale`. An accepted
analytic existence theorem may coexist with a missing expanded artifact.
Do not downgrade a theorem just because its output has not been materialized.

An imported theorem may be an accepted leaf at its stated scope with
`acceptance_basis` explicitly declaring inherited audit. Do not imply that
bootstrap reconstructed the proof closure or reran calculations.
An accepted node with incoming inferences is not a leaf: at least one
accepted route must have grounded premises. Rejecting its last route does
not turn it into independent evidence. Represent an independent inherited
proof as a separate accepted leaf and a checked inference; retain withdrawn
inferences with their rejected status instead of deleting or retargeting them.

Before acceptance, require the exact-scope argument, evidence, and independent
scrutiny specified by the research protocol. Numerical searches propose
data; exact finite checks support proofs but do not replace uniform/global
analysis. Hashes establish bytes, not truth. Mark recovered calculations
and inherited proofs honestly.

Resolve the mission only when `resolution_node_id` belongs to
`solution_node_ids`, names an accepted goal, and has a complete root-scope
argument. Inspect the entire proof obligations and trust basis manually.
`candidate` is for an actual root-level candidate awaiting scrutiny, not a
new local lemma. Keep `resolution_node_id` null until resolution.

### Validation

Run the portable structural/semantic validator:

```powershell
python "<skill-dir>\scripts\validate_graph.py" `
  "C:\research\deep-think-transcripts\project-slug\research-graph.json"
```

If it reports missing `jsonschema` or `rfc3339_validator`, install the declared
`scripts\requirements.txt` in the appropriate environment, then rerun.
Both are required: RFC 3339 graph/event timestamps must not silently escape
validation when jsonschema's optional format extras are absent.
No provider request is made. `--previous FILE` checks a staged next revision,
append-only history, stable scopes, and immutable old evidence.
`--check-evidence` also verifies each referenced file and its recorded hash;
hashless legacy evidence is not silently verified.

The validator checks schema, unique IDs, reference targets, accepted AND/OR
dependency grounding, action prerequisites, root resolution identity, job
bindings, and frontier consistency. It cannot verify the mathematical
inference, shared-witness identity, full source applicability, independence
of an audit, or execution liveness. Those remain explicit coordinator checks.

## Persist after every episode

One coordinator writes a graph. Record the loaded revision, preserve the
previous valid bytes, stage and validate the update, then recheck the original
revision before replacement. Stop on a concurrent change; no lock/update
service is supplied by this skill.

Increment `revision`, update `updated_at`, append an event, and update the
affected nodes/actions, new and reused evidence, budgets, and frontier.
An inconclusive or failed episode still gets a record. Do not keep the only
progress report in chat.

Use `kind: episode` for a completed research episode. Record the actual
outcome in `summary`, affected action/node IDs, `evidence_refs`, and `usage`
(reasoning turns, native runs, wall minutes). Optional `m365_runs` and
`credits` record M365 usage separately: never count M365 calls as native
runs. Unknown measurements are null, not fabricated zeros. Count fresh
reviewers separately from internal turns, qualification, metadata queries,
recovery, and reused reports.
Every transition to a completed action requires a newly appended episode
event naming that action at the new revision. A prior planning, launch, or
episode reference is not this stage's outcome.

Fork a new node for a scope/statement change. Preserve valid older theorems.
If a proof defect is found, mark affected claims disputed and evidence
stale/disputed through new records; block dependent promotions. Do not edit
an old false claim into a new true one. Replacing source bytes requires a new
evidence ID and preserved old bytes, not rebinding a certificate.

Pin cached results to input versions, parameters, conventions, and required
source closure. Reuse only at a justified scope. Incompatible frozen native
calculations need separate processes.

## Required publication gate

Every completed research update or proof-verification stage must follow
**persist -> validate -> commit -> push -> verify remote -> continue**.
This applies to partial, inconclusive, and negative updates too, with their
actual epistemic status. Do not wait for a complete theorem or the end of a
session, and do not batch multiple completed stages into one later commit.
Transient tool calls and job heartbeats are not separate research stages.

The graph coordinator, not a delegated mathematical worker, performs this
checkpoint:

1. **Persist and validate.** Save the graph revision, authored proof changes,
   verification outcome, unresolved obligations, and next frontier. Apply
   the mathematical promotion gate before labeling a result verified.
2. **Review the publication scope.** Inspect the working tree and index.
   Stage only explicit paths belonging to this stage, respecting repository
   publication rules. Never use blanket staging or include unrelated
   pre-staged work. Keep credentials, private API/native context, and
   nonredistributable source material out of the commit. Record publication
   exclusions honestly; a push does not imply every local artifact is public.
   If the stage cannot be isolated safely, pause for guidance.
3. **Commit.** Use a truthful message identifying the action/result and
   verification status. Preserve existing commits and others' changes;
   do not amend, reset, auto-stash, or rewrite history to pass this gate.
4. **Push and verify.** Push the stage commit to the intended configured
   remote branch. Check that the actual remote branch contains that exact
   commit; a local commit, cached tracking ref, or attempted push alone is
   insufficient. Record the commit SHA, branch, and verification in the
   handoff/output. Include these in the next normal graph update rather
   than creating a self-referential commit loop.
5. **Continue.** Only after successful publication, reassess the frontier
   and execute the next authorized action within the remaining scope and
   budget. Do not stop merely because a checkpoint was pushed.

If Git, a remote, authorization, commit, push, or remote verification is
unavailable, preserve the local stage and any existing commit, report the
publication blocker, and pause new research until it is resolved or the user
explicitly changes this policy. Never force-push, switch accounts, silently
skip the gate, or launch another paid mathematical turn while it is blocked.

After an interruption or ambiguous push response, inspect Git history and
the actual remote first. Reuse a completed commit/push rather than duplicating
it. If a revisited stage has no changes and its commit is already published,
verify that fact instead of creating an empty commit. Publication is a
durability checkpoint, not additional mathematical acceptance.

## Jobs and interruption

Separate preparation, invocation, delivery, assessment, and acceptance.
The runner's terminal receipt establishes recorded delivery/disposition, not
a theorem verdict.

For native agents, a checkpoint job uses `backend: native`, an actual
`action_id` and `input_revision`, plus `request_id`, `agent_id` when returned,
and `receipt_path`. A native agent ID is not an Azure `remote_response_id`.
Keep the latter null unless an actual remote response ID exists. Ordinary
native calculations can still use `local_pid` without agent fields.
A running native job needs a concrete tracking identity: a PID for a native
calculation, an actual remote ID, or complete request/agent/receipt bindings.
If those are unavailable, retain the job as `unknown`, not untrackable `running`.

For M365, use `backend: m365`, actual `action_id`/`input_revision`,
`request_id`, `receipt_path`, and `transport: cowork` or `chat`. A queued
or running runtime job must carry both actual task `agent_id` and original
`message_id`; `collect` reads that exact message, not the latest task run.
Do not use native `attach` or put a task UUID in `remote_response_id`.
Chat exposes no retrievable service IDs/liveness: keep `agent_id` and
`message_id` null and status `unknown` while reconciling local delivery.
Transport/message fields cannot relabel a native job.

An `ultra` wave dispatches several lanes of one action together. Record each
lane as its own job: the same `action_id` and `input_revision`, but its own
`request_id` and `receipt_path`, with the wave ID in its note. A wave is one
episode and one publication stage: collect and assess every delivered lane,
then persist, validate, commit, push, and verify. Count each lane in
`m365_runs`. Held lanes, whether a throttle or a local error stopped them,
were never sent; they are not jobs until a later `launch-wave` dispatches them.

Archive terminal outcomes as graph events/evidence and remove them through
the evidence-bound reconciliation procedure below without discarding receipts.
A local M365 `assess` disposition and clean model scopes do not establish
mathematical acceptance or satisfy the publication gate.

Across revisions, retain every unresolved job and its known backend, action,
input revision, request/agent/response IDs, transport, original message ID,
and receipt path. Unknown values
may be filled in after reconciliation; known bindings cannot be reassigned.
For a legacy job without any tracking identity, preserve its original note
as the matching anchor until identification; put new narrative in events.

To remove a terminally reconciled job from the active checkpoint, append an
event with `job_reconciliations`. Each entry contains `previous_job` (the exact
previous checkpoint job object), `outcome` (`completed`, `failed`, `cancelled`,
or `not_started`), and nonempty `evidence_refs` identifying the original host
or process evidence. The event summary explains the disposition. Validation
checks the binding, not the truth of a cancellation or completion claim.
Unknown liveness is never a terminal outcome, and unrelated bookkeeping
events do not authorize forgetting a job.
Current invocation identities must be unique even in a first graph revision.
Nonempty receipt paths are identities even when request or agent IDs are unknown.
Terminal request identities and bindings remain retired in reconciliation
history; an empty intermediate checkpoint does not make them reusable.
A persistent agent may handle a genuinely new request with a distinct packet
and receipt; reusing the agent/session alone is not reusing the old invocation.
For M365, the same actual task/message pair is one invocation even if a new
local request UUID is supplied. A message ID alone is not globally unique.
PID-only process handles are not permanent identities because operating
systems can recycle them.

| Evidence | Next action |
| --- | --- |
| Prepared packet, no ID | Inspect native invocation history. Preserve `unknown` if launch cannot be excluded. |
| Known active native ID | Wait/read that same ID; do not start a replacement. |
| Completed answer, assessment pending | Read the entire existing answer and finish local assessment, no new model call. |
| Local decoding/display/checksum command failed | Repair local handling against unchanged artifacts, not provider execution. |
| Reconciled terminal operational/context failure | Preserve evidence, narrow/repair the packet, then register an authorized fresh request. |
| Unknown old backend job | Retain IDs and nulls honestly. Do not duplicate its action or fabricate a verdict. |

Unknown legacy action/revision mappings remain null with an explanatory note;
do not drop the job or fabricate an action. Block duplicate submissions.
An explicit authorized backend change can start a genuinely independent,
source-complete action with a nonduplication rationale, without claiming the
old job was cancelled. No account switch, guard removal, or silent fallback.

Record completed work, exact unresolved obligations, ranked or unranked
frontier, selection rationale, and all in-flight jobs at handoff. Never edit
protected runner state to repair graph metadata.

## Progress and stopping

Report the strongest accepted statement, the missing root implication chain,
the first decisive bottleneck, and a discriminating next action. Counts of
episodes, certificates, or local results are not a percentage of a proof.

Operational limits are `paused`, `waiting`, or `blocked`. Close a mathematical
branch only under a proved exclusion at its exact scope. A negative tested
shape does not rule out an entire class; an intrinsically changed background
does not prove a favorable sign; local/formal results do not complete global
realization. Every final inequality, correction tensor, and compact-complement
argument must apply to the **same** witness on one compatible regime.

An empty known frontier does not exhaust mathematics. One blocked action need
not block the project: retain eligible independent strategies and reassess
them before claiming a project-wide operational block.
