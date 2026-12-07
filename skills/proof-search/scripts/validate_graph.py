#!/usr/bin/env python3
"""Validate search-state consistency, never the truth of a mathematical claim."""

import argparse
import hashlib
import json
import sys
from pathlib import Path

SCHEMA = Path(__file__).parents[1] / "references" / "research-graph.schema.json"
JOB_IDENTIFIERS = ("request_id", "agent_id", "remote_response_id", "receipt_path")
JOB_BINDINGS = (
    "backend",
    "action_id",
    "input_revision",
    *JOB_IDENTIFIERS,
    "transport",
    "message_id",
)


def _same_job(old, current):
    if (
        old.get("backend") == "m365"
        and current.get("backend") == "m365"
        and old.get("agent_id")
        and old.get("message_id")
        and (old["agent_id"], old["message_id"])
        == (current.get("agent_id"), current.get("message_id"))
    ):
        return True
    if old.get("request_id") and current.get("request_id"):
        # A persistent agent can handle distinct requests; the packet ID takes precedence.
        return any(
            old.get(key) and current.get(key) == old[key]
            for key in ("request_id", "remote_response_id", "receipt_path")
        )
    identifiers = [
        key
        for key in JOB_IDENTIFIERS
        if old.get(key) and not (old["backend"] == "m365" and key == "agent_id")
    ]
    if not identifiers and old.get("local_pid") is not None:
        identifiers = ["local_pid"]
    if identifiers:
        return any(current.get(key) == old[key] for key in identifiers)
    return (
        current["backend"] == old["backend"]
        and current["note"] == old["note"]
        and (old["action_id"] is None or current["action_id"] == old["action_id"])
    )


def _validate_invocation_identities(jobs, events, errors):
    historical = [
        record["previous_job"]
        for event in events
        for record in event.get("job_reconciliations", [])
        if any(record["previous_job"].get(key) for key in JOB_IDENTIFIERS)
    ]
    for index, job in enumerate(jobs):
        if any(_same_job(previous, job) for previous in jobs[:index]):
            errors.append(
                "Duplicate active job identity; one invocation cannot bind multiple jobs."
            )
        if any(_same_job(previous, job) for previous in historical):
            errors.append("An active job reuses a historically reconciled invocation.")
    for index, job in enumerate(historical):
        if any(_same_job(previous, job) for previous in historical[:index]):
            errors.append("Conflicting or duplicate historical invocation records.")


def _validate_job_history(previous_jobs, current_jobs, new_events, errors):
    reconciled = [
        record["previous_job"]
        for event in new_events
        for record in event.get("job_reconciliations", [])
    ]
    for job in reconciled:
        if job not in previous_jobs:
            errors.append(
                "Job reconciliation does not bind an exact previous job record."
            )
    matched = set()
    for old in previous_jobs:
        candidates = [
            (index, current)
            for index, current in enumerate(current_jobs)
            if _same_job(old, current)
        ]
        if not candidates:
            if old not in reconciled:
                errors.append(
                    "Unresolved job disappeared without an evidence-bound job reconciliation."
                )
            continue
        if old in reconciled:
            errors.append(
                "A terminally reconciled job remains in the active checkpoint."
            )
        if len(candidates) != 1 or candidates[0][0] in matched:
            errors.append("Distinct job identities were duplicated or collapsed.")
            continue
        index, current = candidates[0]
        matched.add(index)
        if any(
            old.get(key) is not None and current.get(key) != old[key]
            for key in JOB_BINDINGS
        ):
            errors.append(
                "An existing job's known action/input/identity binding changed."
            )


def validate(graph, *, previous=None, graph_path=None, check_evidence=False):
    from jsonschema import Draft202012Validator, FormatChecker
    from rfc3339_validator import validate_rfc3339

    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    format_checker = FormatChecker()
    format_checker.checks("date-time")(
        lambda value: not isinstance(value, str) or validate_rfc3339(value.upper())
    )
    validator = Draft202012Validator(schema, format_checker=format_checker)
    errors = [
        f"schema {'.'.join(map(str, error.absolute_path))}: {error.message}"
        for error in validator.iter_errors(graph)
    ]
    if errors:
        return errors
    collections = {}
    for name in ("nodes", "inferences", "actions", "evidence", "events"):
        collections[name] = {row["id"]: row for row in graph[name]}
        if len(collections[name]) != len(graph[name]):
            errors.append(f"Duplicate IDs in {name}.")
    nodes, actions, evidence = (
        collections[name] for name in ("nodes", "actions", "evidence")
    )

    def references(values, target, label):
        for value in values:
            if value not in target:
                errors.append(f"{label}: unknown reference {value}.")

    references(graph["mission"]["solution_node_ids"], nodes, "mission")
    for identifier in graph["mission"]["solution_node_ids"]:
        if identifier in nodes and nodes[identifier]["kind"] != "goal":
            errors.append(f"Solution node {identifier} is not a goal.")
    if graph["mission"]["status"] == "resolved":
        resolution = graph["mission"]["resolution_node_id"]
        if (
            resolution not in graph["mission"]["solution_node_ids"]
            or resolution not in nodes
            or nodes[resolution]["status"] != "accepted"
        ):
            errors.append("Root resolution must name an accepted solution goal.")
    if sum(graph["policy"]["allocation_percent"].values()) != 100:
        errors.append("Strategy allocation percentages must sum to 100.")
    for node in graph["nodes"]:
        references(node["assumption_ids"], nodes, node["id"])
        references(node["evidence_refs"], evidence, node["id"])
    accepted_edges = {}
    conclusions = set()
    for inference in graph["inferences"]:
        references(
            inference["premise_ids"] + [inference["conclusion_id"]],
            nodes,
            inference["id"],
        )
        references(inference["evidence_refs"], evidence, inference["id"])
        conclusions.add(inference["conclusion_id"])
        if inference["status"] == "accepted":
            accepted_edges.setdefault(inference["conclusion_id"], []).append(inference)

    # Least fixed point admits grounded OR alternatives, not circular AND support.
    accepted = {
        identifier
        for identifier, node in nodes.items()
        if node["status"] in {"accepted", "ready"}
    }
    grounded = set()
    while True:
        newly_grounded = set()
        for identifier in accepted - grounded:
            node = nodes[identifier]
            edges = accepted_edges.get(identifier, [])
            if set(node["assumption_ids"]) <= grounded and (
                identifier not in conclusions
                or any(set(edge["premise_ids"]) <= grounded for edge in edges)
            ):
                newly_grounded.add(identifier)
        if not newly_grounded:
            break
        grounded.update(newly_grounded)
    if accepted - grounded:
        errors.append(
            "Unproved or circular accepted dependencies: "
            + ", ".join(sorted(accepted - grounded))
        )

    for action in graph["actions"]:
        references(
            action["target_ids"] + action["requires_node_ids"], nodes, action["id"]
        )
        references(action["input_refs"], evidence, action["id"])
        if (
            action["status"] in {"ready", "running"}
            and not set(action["requires_node_ids"]) <= grounded
        ):
            errors.append(f"Action {action['id']} has unmet prerequisites.")
        if action["status"] == "running" and action["budget"] is None:
            errors.append(
                f"Running action {action['id']} has no recorded budget authorization."
            )
    previous_revision = 0
    for event in graph["events"]:
        references(event["node_ids"], nodes, event["id"])
        references(event["action_ids"], actions, event["id"])
        references(event.get("evidence_refs", []), evidence, event["id"])
        for record in event.get("job_reconciliations", []):
            references(record["evidence_refs"], evidence, event["id"])
            action_id = record["previous_job"]["action_id"]
            if action_id is not None:
                references([action_id], actions, event["id"])
        if not previous_revision <= event["revision"] <= graph["revision"]:
            errors.append(f"Event {event['id']} has an inconsistent revision.")
        previous_revision = event["revision"]
    for action in graph["actions"]:
        if action["status"] == "completed" and not any(
            event["kind"] == "episode" and action["id"] in event["action_ids"]
            for event in graph["events"]
        ):
            errors.append(
                f"Completed action {action['id']} has no recorded outcome event."
            )
    frontier = graph["checkpoint"]["frontier_action_ids"]
    references(frontier, actions, "frontier")
    for identifier in frontier:
        if identifier in actions and actions[identifier]["status"] in {
            "completed",
            "failed",
            "cancelled",
        }:
            errors.append(
                f"Terminal action {identifier} remains on the active frontier."
            )
    _validate_invocation_identities(
        graph["checkpoint"]["jobs"], graph["events"], errors
    )
    for job in graph["checkpoint"]["jobs"]:
        action_id = job["action_id"]
        if action_id is not None:
            references([action_id], actions, "job")
        if job["status"] != "unknown":
            if action_id is None or job["input_revision"] is None:
                errors.append(
                    "A new live job requires an action ID and input revision."
                )
            if action_id in actions and actions[action_id]["status"] != "running":
                errors.append(f"Live job action {action_id} is not running.")
        if (
            job["input_revision"] is not None
            and job["input_revision"] > graph["revision"]
        ):
            errors.append("A job refers to a future graph revision.")
        if (
            job["backend"] == "native"
            and job["status"] == "running"
            and not (
                job["local_pid"]
                or job["remote_response_id"]
                or (
                    job.get("request_id")
                    and job.get("agent_id")
                    and job.get("receipt_path")
                )
            )
        ):
            errors.append(
                "A running native job requires a tracking identity, not only an action."
            )
        native_fields = any(
            job.get(key) is not None
            for key in ("request_id", "agent_id", "receipt_path")
        )
        if job["backend"] == "m365":
            if not (job.get("request_id") and job.get("receipt_path")):
                errors.append(
                    "An M365 job needs its local request UUID and receipt path."
                )
            if job.get("transport") not in {"cowork", "chat"}:
                errors.append("An M365 job needs its actual cowork or chat transport.")
            elif job["transport"] == "chat":
                if job.get("agent_id") is not None or job.get("message_id") is not None:
                    errors.append(
                        "M365 Chat exposes no task or message ID; do not invent them."
                    )
                if job["status"] != "unknown":
                    errors.append(
                        "M365 Chat liveness is not retrievable; retain unknown until local delivery is recorded."
                    )
            elif job["status"] != "unknown" and not (
                job.get("agent_id") and job.get("message_id")
            ):
                errors.append(
                    "A live M365 runtime job needs its returned task ID and original message ID."
                )
        elif any(job.get(key) is not None for key in ("transport", "message_id")):
            errors.append("M365 transport and message fields require backend m365.")
        if native_fields and job["backend"] != "m365":
            if job["backend"] != "native":
                errors.append("Native agent receipt fields require backend native.")
            if job["status"] != "unknown" and not (
                job.get("request_id") and job.get("receipt_path")
            ):
                errors.append(
                    "A native agent job needs a request UUID and receipt path."
                )
            if job["status"] == "running" and not job.get("agent_id"):
                errors.append("A running native agent job needs its returned agent ID.")

    if previous is not None:
        previous_errors = list(validator.iter_errors(previous))
        if previous_errors:
            errors.append(
                "Previous graph is structurally invalid; reconcile before replacing it."
            )
        else:
            new_events = graph["events"][len(previous["events"]) :]
            if graph["revision"] != previous["revision"] + 1:
                errors.append(
                    "The next revision must increment the previous revision by one."
                )
            if (
                graph["project"] != previous["project"]
                or graph["mission"]["statement"] != previous["mission"]["statement"]
            ):
                errors.append(
                    "Project identity and root statement must not change in place."
                )
            if graph["events"][: len(previous["events"])] != previous["events"]:
                errors.append("Event history is append-only.")
            if len(graph["events"]) <= len(previous["events"]):
                errors.append("A new revision requires an appended event.")
            if graph["updated_at"] == previous["updated_at"]:
                errors.append("A new revision must update updated_at.")
            for old in previous["evidence"]:
                if evidence.get(old["id"]) != old:
                    errors.append(
                        f"Evidence {old['id']} was removed or rebound; preserve it and create a new ID."
                    )
            for old in previous["nodes"]:
                new = nodes.get(old["id"])
                if (
                    new is None
                    or new["statement"] != old["statement"]
                    or new["scope"] != old["scope"]
                ):
                    errors.append(
                        f"Node {old['id']} changed scope/statement or disappeared; fork a new node."
                    )
            for old in previous["inferences"]:
                current = collections["inferences"].get(old["id"])
                if (
                    current is None
                    or current["premise_ids"] != old["premise_ids"]
                    or current["conclusion_id"] != old["conclusion_id"]
                ):
                    errors.append(
                        f"Inference {old['id']} disappeared or changed endpoints; retain it and create a new ID."
                    )
            old_actions = {row["id"]: row for row in previous["actions"]}
            for action in graph["actions"]:
                if (
                    action["status"] == "completed"
                    and old_actions.get(action["id"], {}).get("status") != "completed"
                    and not any(
                        event["kind"] == "episode"
                        and event["revision"] == graph["revision"]
                        and action["id"] in event["action_ids"]
                        for event in new_events
                    )
                ):
                    errors.append(
                        f"Completion of {action['id']} requires a newly appended episode outcome."
                    )
            _validate_job_history(
                previous["checkpoint"]["jobs"],
                graph["checkpoint"]["jobs"],
                new_events,
                errors,
            )
    if check_evidence:
        if graph_path is None:
            errors.append("Evidence validation requires the graph's actual path.")
        else:
            root = Path(graph["project"]["evidence_root"])
            if not root.is_absolute():
                root = Path(graph_path).resolve().parent / root
            for item in graph["evidence"]:
                path = Path(item["path"])
                if not path.is_absolute():
                    path = root / path
                if item["sha256"] is None:
                    errors.append(f"Evidence {item['id']} has no digest; not verified.")
                    continue
                try:
                    actual = hashlib.sha256(path.read_bytes()).hexdigest()
                except OSError as error:
                    errors.append(f"Cannot read evidence {item['id']}: {error}")
                    continue
                if actual != item["sha256"].lower():
                    errors.append(f"Evidence hash mismatch: {item['id']}")
    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    parser.add_argument("--previous", type=Path)
    parser.add_argument("--check-evidence", action="store_true")
    args = parser.parse_args(argv)
    try:
        graph = json.loads(args.graph.read_text(encoding="utf-8"))
        previous = (
            json.loads(args.previous.read_text(encoding="utf-8"))
            if args.previous
            else None
        )
        errors = validate(
            graph,
            previous=previous,
            graph_path=args.graph,
            check_evidence=args.check_evidence,
        )
    except ModuleNotFoundError as error:
        if error.name not in {"jsonschema", "rfc3339_validator"}:
            raise
        sys.stderr.write(
            f"proof-search: missing {error.name}; install scripts\\requirements.txt and rerun.\n"
        )
        return 2
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        sys.stderr.write(f"proof-search: {error}\n")
        return 2
    print(
        json.dumps(
            {
                "search_state_valid": not errors,
                "mathematical_truth_verified": False,
                "errors": errors,
            },
            indent=2,
        )
    )
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
