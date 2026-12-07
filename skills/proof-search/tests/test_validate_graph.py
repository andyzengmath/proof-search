import copy
import hashlib
import importlib.util
import io
import json
import sys
import tempfile
import unittest
from datetime import datetime, timedelta
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).parents[1]
SPEC = importlib.util.spec_from_file_location(
    "validate_graph", ROOT / "scripts" / "validate_graph.py"
)
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


class ProofGraphTests(unittest.TestCase):
    def setUp(self):
        self.graph = json.loads(
            (ROOT / "assets" / "research-graph.template.json").read_text("utf-8")
        )
        self.graph["record_type"] = "research-project"

    def accept(self, identifier):
        node = next(row for row in self.graph["nodes"] if row["id"] == identifier)
        node.update(
            status="accepted",
            evidence_refs=["proof"],
            acceptance_basis="Explicit inherited/direct proof.",
        )
        if not self.graph["evidence"]:
            self.graph["evidence"].append(
                {
                    "id": "proof",
                    "kind": "proof",
                    "path": "proof.md",
                    "sha256": None,
                    "provenance": "Frozen scoped source.",
                }
            )

    def edge(self, identifier, premises, conclusion):
        self.graph["inferences"].append(
            {
                "id": identifier,
                "premise_ids": premises,
                "conclusion_id": conclusion,
                "status": "accepted",
                "binding": "One shared object.",
                "argument": "Exact implication.",
                "evidence_refs": ["proof"],
            }
        )

    def running_action(self, identifier="work"):
        action = {
            "id": identifier,
            "lane": "developed",
            "strategy": "Check the root bridge.",
            "operator": "audit",
            "status": "running",
            "target_ids": ["prove-p"],
            "requires_node_ids": [],
            "input_refs": [],
            "question": "Does the candidate work?",
            "expected_output": "A checked result or exact gap.",
            "success_effect": "Advance the bridge.",
            "failure_effect": "Record the counterexample.",
            "stop_condition": "One bounded audit.",
            "score": None,
            "budget": {
                "reasoning_turns": 1,
                "wall_minutes": 5,
                "authorization": "Test fixture.",
            },
        }
        self.graph["actions"].append(action)
        return action

    def advance(self):
        previous = copy.deepcopy(self.graph)
        self.graph["revision"] += 1
        self.graph["updated_at"] = (
            datetime.fromisoformat(self.graph["updated_at"].replace("Z", "+00:00"))
            + timedelta(hours=1)
        ).isoformat()
        self.graph["events"].append(
            {
                "id": f"next-event-{self.graph['revision']}",
                "at": self.graph["updated_at"],
                "revision": self.graph["revision"],
                "kind": "bookkeeping",
                "summary": "A local checkpoint update.",
                "node_ids": [],
                "action_ids": [],
            }
        )
        return previous

    def native_job(self, action_id="work", request_id="request-id"):
        return {
            "action_id": action_id,
            "backend": "native",
            "status": "running",
            "remote_response_id": None,
            "local_pid": None,
            "input_revision": self.graph["revision"],
            "request_id": request_id,
            "agent_id": "persistent-agent",
            "receipt_path": f"{request_id}.json",
            "note": "Frozen native invocation.",
        }

    def m365_job(
        self,
        action_id="work",
        request_id="request-id",
        *,
        transport="cowork",
        status="running",
    ):
        return {
            "action_id": action_id,
            "backend": "m365",
            "transport": transport,
            "status": status,
            "remote_response_id": None,
            "local_pid": None,
            "input_revision": self.graph["revision"],
            "request_id": request_id,
            "receipt_path": f"{request_id}.json",
            "agent_id": "m365-task" if transport == "cowork" else None,
            "message_id": "original-message" if transport == "cowork" else None,
            "note": "Bound M365 invocation, not proof acceptance.",
        }

    def test_m365_runtime_jobs_require_the_original_task_and_message_binding(self):
        self.running_action()
        job = self.m365_job()
        self.graph["checkpoint"]["jobs"] = [job]
        self.assertEqual(validator.validate(self.graph), [])
        for field in (
            "request_id",
            "receipt_path",
            "agent_id",
            "message_id",
            "transport",
        ):
            with self.subTest(field=field):
                original = job[field]
                job[field] = None
                self.assertTrue(validator.validate(self.graph))
                job[field] = original

    def test_unknown_m365_chat_retains_null_service_ids_without_inventing_a_task(self):
        self.running_action()
        job = self.m365_job(transport="chat", status="unknown")
        self.graph["checkpoint"]["jobs"] = [job]
        self.assertEqual(validator.validate(self.graph), [])
        job.update(agent_id="invented-task", message_id="invented-message")
        self.assertTrue(
            any("Chat" in error for error in validator.validate(self.graph))
        )
        job.update(agent_id=None, message_id=None, status="running")
        self.assertTrue(
            any("Chat" in error for error in validator.validate(self.graph))
        )

    def test_m365_transport_and_message_fields_cannot_relabel_native_jobs(self):
        self.running_action()
        job = self.m365_job()
        job["backend"] = "native"
        self.graph["checkpoint"]["jobs"] = [job]
        self.assertTrue(
            any("M365" in error for error in validator.validate(self.graph))
        )

    def test_episode_usage_counts_m365_separately_and_rejects_negative_usage(self):
        self.graph["events"].append(
            {
                "id": "m365-episode",
                "at": self.graph["updated_at"],
                "revision": self.graph["revision"],
                "kind": "episode",
                "summary": "One M365 invocation archived.",
                "node_ids": [],
                "action_ids": [],
                "evidence_refs": [],
                "usage": {
                    "reasoning_turns": 1,
                    "native_runs": 0,
                    "m365_runs": 1,
                    "credits": 2.5,
                    "wall_minutes": 1,
                },
            }
        )
        self.assertEqual(validator.validate(self.graph), [])
        for field in ("m365_runs", "credits"):
            with self.subTest(field=field):
                original = self.graph["events"][0]["usage"][field]
                self.graph["events"][0]["usage"][field] = -1
                self.assertTrue(
                    any("minimum" in error for error in validator.validate(self.graph))
                )
                self.graph["events"][0]["usage"][field] = original

    def test_m365_original_task_message_pair_is_unique_even_with_different_local_requests(
        self,
    ):
        self.running_action()
        self.running_action("another-work")
        first = self.m365_job()
        second = self.m365_job(action_id="another-work", request_id="another-request")
        self.graph["checkpoint"]["jobs"] = [first, second]
        self.assertTrue(
            any(
                "Duplicate active job identity" in error
                for error in validator.validate(self.graph)
            )
        )
        second["message_id"] = "another-message"
        self.assertEqual(validator.validate(self.graph), [])
        second.update(agent_id="another-task", message_id=first["message_id"])
        self.assertEqual(validator.validate(self.graph), [])

    def test_m365_original_message_and_transport_bindings_cannot_change(self):
        self.running_action()
        job = self.m365_job()
        self.graph["checkpoint"]["jobs"] = [job]
        previous = self.advance()
        self.assertEqual(validator.validate(self.graph, previous=previous), [])
        for field, value in (("message_id", "another-message"), ("transport", "chat")):
            with self.subTest(field=field):
                original = job[field]
                job[field] = value
                self.assertTrue(
                    any(
                        "binding changed" in error
                        for error in validator.validate(
                            self.graph,
                            previous=previous,
                        )
                    )
                )
                job[field] = original

    def test_retired_m365_task_message_cannot_be_reused_under_a_fresh_local_request(
        self,
    ):
        self.running_action()
        self.running_action("another-work")
        retired = self.m365_job()
        self.graph["evidence"].append(
            {
                "id": "terminal-receipt",
                "kind": "audit",
                "path": "terminal.json",
                "sha256": None,
                "provenance": "Original M365 task/message terminal receipt.",
            }
        )
        self.graph["events"].append(
            {
                "id": "historical",
                "at": self.graph["updated_at"],
                "revision": 1,
                "kind": "reconciliation",
                "summary": "Original message archived.",
                "node_ids": [],
                "action_ids": [],
                "job_reconciliations": [
                    {
                        "previous_job": retired,
                        "outcome": "completed",
                        "evidence_refs": ["terminal-receipt"],
                    }
                ],
            }
        )
        self.graph["checkpoint"]["jobs"] = [
            self.m365_job(action_id="another-work", request_id="fresh-request"),
        ]
        self.assertTrue(
            any(
                "historically reconciled" in error
                for error in validator.validate(self.graph)
            )
        )

    def test_bad_cross_reference_and_unaccepted_root_are_rejected(self):
        self.assertEqual(validator.validate(self.graph), [])
        self.graph["nodes"][0]["assumption_ids"] = ["missing"]
        self.graph["mission"].update(status="resolved", resolution_node_id="prove-p")
        errors = validator.validate(self.graph)
        self.assertTrue(any("unknown reference" in error for error in errors))
        self.assertTrue(any("accepted solution goal" in error for error in errors))

    def test_circular_acceptance_is_rejected_but_grounded_or_route_is_allowed(self):
        self.accept("prove-p")
        self.accept("disprove-p")
        self.edge("cycle-a", ["disprove-p"], "prove-p")
        self.edge("cycle-b", ["prove-p"], "disprove-p")
        self.assertTrue(
            any("circular" in error for error in validator.validate(self.graph))
        )
        leaf = copy.deepcopy(self.graph["nodes"][0])
        leaf.update(
            id="independent-lemma", kind="claim", statement="A separately proved lemma."
        )
        self.graph["nodes"].append(leaf)
        self.edge("grounded-route", ["independent-lemma"], "prove-p")
        self.assertEqual(validator.validate(self.graph), [])

    def test_accepted_implication_with_open_premise_does_not_promote_conclusion(self):
        self.accept("prove-p")
        self.edge("needs-open-premise", ["disprove-p"], "prove-p")
        self.assertTrue(
            any("Unproved" in error for error in validator.validate(self.graph))
        )
        self.graph["nodes"][0]["status"] = "open"
        self.assertEqual(validator.validate(self.graph), [])

    def test_withdrawing_or_deleting_support_does_not_turn_a_conclusion_into_a_leaf(
        self,
    ):
        self.accept("prove-p")
        leaf = copy.deepcopy(self.graph["nodes"][0])
        leaf.update(
            id="independent-lemma", kind="claim", statement="A separately proved lemma."
        )
        self.graph["nodes"].append(leaf)
        self.edge("only-route", ["independent-lemma"], "prove-p")
        self.graph["mission"].update(status="resolved", resolution_node_id="prove-p")
        self.assertEqual(validator.validate(self.graph), [])
        previous = self.advance()
        for state in ("rejected", "proposed"):
            self.graph["inferences"][0]["status"] = state
            with self.subTest(state=state):
                self.assertTrue(
                    any(
                        "Unproved" in error
                        for error in validator.validate(
                            self.graph,
                            previous=previous,
                        )
                    )
                )
        self.graph["inferences"] = []
        self.assertTrue(
            any(
                "Inference only-route disappeared" in error
                for error in validator.validate(
                    self.graph,
                    previous=previous,
                )
            )
        )

    def test_previous_revision_protects_history_scope_and_evidence(self):
        self.accept("prove-p")
        self.graph["events"].append(
            {
                "id": "old-event",
                "at": self.graph["updated_at"],
                "revision": 1,
                "kind": "bootstrap",
                "summary": "Inherited proof recorded.",
                "node_ids": ["prove-p"],
                "action_ids": [],
            }
        )
        previous = copy.deepcopy(self.graph)
        self.graph["revision"] = 2
        self.graph["updated_at"] = "2026-11-29T17:00:00Z"
        self.graph["events"].append(
            {
                "id": "new-event",
                "at": self.graph["updated_at"],
                "revision": 2,
                "kind": "episode",
                "summary": "Root remains open.",
                "node_ids": [],
                "action_ids": [],
                "evidence_refs": [],
                "usage": {
                    "reasoning_turns": None,
                    "native_runs": 0,
                    "wall_minutes": None,
                },
            }
        )
        self.assertEqual(validator.validate(self.graph, previous=previous), [])
        self.graph["events"][0]["summary"] = "Rewritten history."
        self.graph["nodes"][0]["scope"]["fixed"] = ["A newly fixed parameter."]
        self.graph["evidence"][0]["path"] = "new-proof.md"
        errors = validator.validate(self.graph, previous=previous)
        self.assertTrue(any("append-only" in error for error in errors))
        self.assertTrue(any("fork a new node" in error for error in errors))
        self.assertTrue(any("rebound" in error for error in errors))

    def test_legacy_unknown_job_is_retained_but_new_unbound_job_is_invalid(self):
        job = {
            "action_id": None,
            "backend": "deep-think",
            "status": "unknown",
            "remote_response_id": None,
            "local_pid": None,
            "input_revision": None,
            "note": "Historical submission cannot be reconciled yet.",
        }
        self.graph["checkpoint"]["jobs"].append(job)
        self.assertEqual(validator.validate(self.graph), [])
        job.update(
            status="running",
            backend="native",
            request_id="request",
            receipt_path="receipt",
        )
        errors = validator.validate(self.graph)
        self.assertTrue(
            any("action ID and input revision" in error for error in errors)
        )
        self.assertTrue(any("returned agent ID" in error for error in errors))

    def test_running_native_jobs_need_identity_but_pid_only_calculations_still_work(
        self,
    ):
        self.running_action()
        job = {
            "action_id": "work",
            "backend": "native",
            "status": "running",
            "remote_response_id": None,
            "local_pid": None,
            "input_revision": 1,
            "note": "The selected native calculation.",
        }
        self.graph["checkpoint"]["jobs"] = [job]
        self.assertTrue(
            any(
                "tracking identity" in error for error in validator.validate(self.graph)
            )
        )
        job["local_pid"] = 123
        self.assertEqual(validator.validate(self.graph), [])
        job.update(local_pid=None, status="unknown")
        self.assertEqual(validator.validate(self.graph), [])

    def test_unknown_job_cannot_disappear_without_a_bound_terminal_record(self):
        job = {
            "action_id": None,
            "backend": "deep-think",
            "status": "unknown",
            "remote_response_id": None,
            "local_pid": None,
            "input_revision": None,
            "note": "An unreconciled legacy request.",
        }
        self.graph["checkpoint"]["jobs"] = [job]
        previous = self.advance()
        self.graph["checkpoint"]["jobs"] = []
        self.assertTrue(
            any(
                "job disappeared" in error
                for error in validator.validate(
                    self.graph,
                    previous=previous,
                )
            )
        )
        self.graph["evidence"].append(
            {
                "id": "terminal-receipt",
                "kind": "audit",
                "path": "terminal.json",
                "sha256": None,
                "provenance": "Original host cancellation result.",
            }
        )
        self.graph["events"][-1]["job_reconciliations"] = [
            {
                "previous_job": copy.deepcopy(job),
                "outcome": "cancelled",
                "evidence_refs": ["terminal-receipt"],
            }
        ]
        self.assertEqual(validator.validate(self.graph, previous=previous), [])
        self.graph["events"][-1]["job_reconciliations"][0]["previous_job"]["note"] = (
            "A different attempt."
        )
        self.assertTrue(
            any(
                "exact previous job" in error
                for error in validator.validate(
                    self.graph,
                    previous=previous,
                )
            )
        )

    def test_known_native_invocation_cannot_change_action_or_input_revision(self):
        self.running_action()
        self.running_action("another-work")
        job = {
            "action_id": "work",
            "backend": "native",
            "status": "running",
            "remote_response_id": None,
            "local_pid": None,
            "input_revision": 1,
            "request_id": "request-uuid",
            "agent_id": "agent-id",
            "receipt_path": "receipt.json",
            "note": "Frozen native invocation.",
        }
        self.graph["checkpoint"]["jobs"] = [job]
        previous = self.advance()
        self.assertEqual(validator.validate(self.graph, previous=previous), [])
        job.update(action_id="another-work", input_revision=2)
        self.assertTrue(
            any(
                "binding changed" in error
                for error in validator.validate(
                    self.graph,
                    previous=previous,
                )
            )
        )

    def test_new_jobs_cannot_share_request_or_receipt_identity_without_a_previous_checkpoint(
        self,
    ):
        self.running_action()
        self.running_action("another-work")
        for partial in (False, True):
            first, second = self.native_job(), self.native_job(action_id="another-work")
            if partial:
                first.update(
                    status="unknown",
                    request_id=None,
                    agent_id=None,
                    note="First unidentified job.",
                )
                second.update(
                    status="unknown",
                    request_id=None,
                    agent_id=None,
                    note="Second unidentified job.",
                )
            self.graph["checkpoint"]["jobs"] = [first, second]
            with self.subTest(receipt_only=partial):
                self.assertTrue(
                    any(
                        "Duplicate active job identity" in error
                        for error in validator.validate(self.graph)
                    )
                )

    def test_retired_invocation_cannot_be_reused_after_an_empty_checkpoint(self):
        self.running_action()
        self.running_action("another-work")
        job = self.native_job()
        self.graph["checkpoint"]["jobs"] = [job]
        previous = self.advance()
        self.graph["checkpoint"]["jobs"] = []
        self.graph["evidence"].append(
            {
                "id": "terminal-receipt",
                "kind": "audit",
                "path": "terminal.json",
                "sha256": None,
                "provenance": "Original terminal host report.",
            }
        )
        self.graph["events"][-1]["job_reconciliations"] = [
            {
                "previous_job": copy.deepcopy(job),
                "outcome": "completed",
                "evidence_refs": ["terminal-receipt"],
            }
        ]
        self.assertEqual(validator.validate(self.graph, previous=previous), [])
        previous = self.advance()
        for partial in (False, True):
            reused = self.native_job(action_id="another-work")
            if partial:
                reused.update(
                    status="unknown", request_id=None, agent_id="another-agent"
                )
            self.graph["checkpoint"]["jobs"] = [reused]
            for prior in (None, previous):
                with self.subTest(previous=prior is not None, partial_identity=partial):
                    self.assertTrue(
                        any(
                            "historically reconciled" in error
                            for error in validator.validate(
                                self.graph,
                                previous=prior,
                            )
                        )
                    )
        self.graph["checkpoint"]["jobs"] = [
            self.native_job(action_id="another-work", request_id="fresh-request"),
        ]
        self.assertEqual(validator.validate(self.graph, previous=previous), [])

    def test_receipt_only_historical_job_still_retires_its_receipt_identity(self):
        self.running_action()
        self.running_action("another-work")
        retired = self.native_job()
        retired.update(status="unknown", request_id=None, agent_id=None)
        reused = self.native_job(
            action_id="another-work", request_id="different-request"
        )
        reused["receipt_path"] = retired["receipt_path"]
        self.graph["checkpoint"]["jobs"] = [reused]
        self.graph["evidence"].append(
            {
                "id": "terminal-receipt",
                "kind": "audit",
                "path": "terminal.json",
                "sha256": None,
                "provenance": "Original host cancellation report.",
            }
        )
        self.graph["events"].append(
            {
                "id": "historical",
                "at": self.graph["updated_at"],
                "revision": 1,
                "kind": "reconciliation",
                "summary": "Receipt-only legacy job was cancelled.",
                "node_ids": [],
                "action_ids": [],
                "job_reconciliations": [
                    {
                        "previous_job": retired,
                        "outcome": "cancelled",
                        "evidence_refs": ["terminal-receipt"],
                    }
                ],
            }
        )
        self.assertTrue(
            any(
                "historically reconciled" in error
                for error in validator.validate(self.graph)
            )
        )

    def test_historical_invocation_bindings_are_checked_even_without_active_jobs(self):
        self.running_action()
        self.running_action("another-work")
        self.graph["evidence"].append(
            {
                "id": "terminal-receipt",
                "kind": "audit",
                "path": "terminal.json",
                "sha256": None,
                "provenance": "Historical host receipts.",
            }
        )
        self.graph["events"].append(
            {
                "id": "historical",
                "at": self.graph["updated_at"],
                "revision": 1,
                "kind": "reconciliation",
                "summary": "Historical dispositions.",
                "node_ids": [],
                "action_ids": [],
                "job_reconciliations": [
                    {
                        "previous_job": self.native_job(),
                        "outcome": "completed",
                        "evidence_refs": ["terminal-receipt"],
                    },
                    {
                        "previous_job": self.native_job(action_id="another-work"),
                        "outcome": "completed",
                        "evidence_refs": ["terminal-receipt"],
                    },
                ],
            }
        )
        self.assertTrue(
            any(
                "historical invocation records" in error
                for error in validator.validate(self.graph)
            )
        )

    def test_graph_and_event_timestamps_must_be_rfc3339(self):
        self.graph["updated_at"] = "not-a-date"
        self.graph["events"].append(
            {
                "id": "bad-date",
                "at": "not-a-date",
                "revision": 1,
                "kind": "bookkeeping",
                "summary": "Invalid time.",
                "node_ids": [],
                "action_ids": [],
            }
        )
        errors = validator.validate(self.graph)
        self.assertTrue(any("schema updated_at:" in error for error in errors))
        self.assertTrue(any("schema events.0.at:" in error for error in errors))

    def test_missing_timestamp_dependency_fails_explicitly_instead_of_skipping_checks(
        self,
    ):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "graph.json"
            path.write_text(json.dumps(self.graph), encoding="utf-8")
            stderr = io.StringIO()
            with (
                mock.patch.dict(sys.modules, {"rfc3339_validator": None}),
                mock.patch("sys.stderr", stderr),
            ):
                code = validator.main([str(path)])
        self.assertEqual(code, 2)
        self.assertIn("missing rfc3339_validator", stderr.getvalue())

    def test_old_planning_or_episode_events_cannot_stand_in_for_a_new_completion(self):
        action = self.running_action()
        self.graph["events"].append(
            {
                "id": "planned",
                "at": self.graph["updated_at"],
                "revision": 1,
                "kind": "planning",
                "summary": "Audit planned.",
                "node_ids": [],
                "action_ids": ["work"],
            }
        )
        previous = self.advance()
        action["status"] = "completed"
        self.assertTrue(
            any(
                "newly appended episode" in error
                for error in validator.validate(
                    self.graph,
                    previous=previous,
                )
            )
        )
        for graph in (previous, self.graph):
            graph["events"][0].update(
                kind="episode",
                evidence_refs=[],
                usage={"reasoning_turns": 0, "native_runs": 0, "wall_minutes": 0},
            )
        self.assertTrue(
            any(
                "newly appended episode" in error
                for error in validator.validate(
                    self.graph,
                    previous=previous,
                )
            )
        )
        self.graph["events"][-1].update(
            kind="episode",
            action_ids=["work"],
            evidence_refs=[],
            summary="The bounded audit was inconclusive; the root remains open.",
            usage={"reasoning_turns": 1, "native_runs": 1, "wall_minutes": None},
        )
        self.assertEqual(validator.validate(self.graph, previous=previous), [])

    def test_evidence_paths_are_resolved_from_graph_and_hashes_are_checked(self):
        self.accept("prove-p")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "proof.md"
            source.write_bytes(b"Exact proof bytes.")
            self.graph["evidence"][0]["sha256"] = hashlib.sha256(
                source.read_bytes()
            ).hexdigest()
            self.assertEqual(
                validator.validate(
                    self.graph, graph_path=root / "graph.json", check_evidence=True
                ),
                [],
            )
            source.write_bytes(b"Changed proof.")
            self.assertTrue(
                any(
                    "hash mismatch" in error
                    for error in validator.validate(
                        self.graph,
                        graph_path=root / "graph.json",
                        check_evidence=True,
                    )
                )
            )


if __name__ == "__main__":
    unittest.main()
