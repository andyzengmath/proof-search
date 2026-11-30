import copy
import hashlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).parents[1]
SPEC = importlib.util.spec_from_file_location("validate_graph", ROOT / "scripts" / "validate_graph.py")
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


class ProofGraphTests(unittest.TestCase):
    def setUp(self):
        self.graph = json.loads((ROOT / "assets" / "research-graph.template.json").read_text("utf-8"))
        self.graph["record_type"] = "research-project"

    def accept(self, identifier):
        node = next(row for row in self.graph["nodes"] if row["id"] == identifier)
        node.update(status="accepted", evidence_refs=["proof"], acceptance_basis="Explicit inherited/direct proof.")
        if not self.graph["evidence"]:
            self.graph["evidence"].append({
                "id": "proof", "kind": "proof", "path": "proof.md", "sha256": None,
                "provenance": "Frozen scoped source.",
            })

    def edge(self, identifier, premises, conclusion):
        self.graph["inferences"].append({
            "id": identifier, "premise_ids": premises, "conclusion_id": conclusion,
            "status": "accepted", "binding": "One shared object.", "argument": "Exact implication.",
            "evidence_refs": ["proof"],
        })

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
        self.assertTrue(any("circular" in error for error in validator.validate(self.graph)))
        leaf = copy.deepcopy(self.graph["nodes"][0])
        leaf.update(id="independent-lemma", kind="claim", statement="A separately proved lemma.")
        self.graph["nodes"].append(leaf)
        self.edge("grounded-route", ["independent-lemma"], "prove-p")
        self.assertEqual(validator.validate(self.graph), [])

    def test_accepted_implication_with_open_premise_does_not_promote_conclusion(self):
        self.accept("prove-p")
        self.edge("needs-open-premise", ["disprove-p"], "prove-p")
        self.assertTrue(any("Unproved" in error for error in validator.validate(self.graph)))
        self.graph["nodes"][0]["status"] = "open"
        self.assertEqual(validator.validate(self.graph), [])

    def test_previous_revision_protects_history_scope_and_evidence(self):
        self.accept("prove-p")
        self.graph["events"].append({
            "id": "old-event", "at": self.graph["updated_at"], "revision": 1,
            "kind": "bootstrap", "summary": "Inherited proof recorded.", "node_ids": ["prove-p"], "action_ids": [],
        })
        previous = copy.deepcopy(self.graph)
        self.graph["revision"] = 2
        self.graph["updated_at"] = "2026-11-29T17:00:00Z"
        self.graph["events"].append({
            "id": "new-event", "at": self.graph["updated_at"], "revision": 2,
            "kind": "episode", "summary": "Root remains open.", "node_ids": [], "action_ids": [],
            "evidence_refs": [], "usage": {"reasoning_turns": None, "native_runs": 0, "wall_minutes": None},
        })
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
            "action_id": None, "backend": "deep-think", "status": "unknown",
            "remote_response_id": None, "local_pid": None, "input_revision": None,
            "note": "Historical submission cannot be reconciled yet.",
        }
        self.graph["checkpoint"]["jobs"].append(job)
        self.assertEqual(validator.validate(self.graph), [])
        job.update(status="running", backend="native", request_id="request", receipt_path="receipt")
        errors = validator.validate(self.graph)
        self.assertTrue(any("action ID and input revision" in error for error in errors))
        self.assertTrue(any("returned agent ID" in error for error in errors))

    def test_evidence_paths_are_resolved_from_graph_and_hashes_are_checked(self):
        self.accept("prove-p")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "proof.md"
            source.write_bytes(b"Exact proof bytes.")
            self.graph["evidence"][0]["sha256"] = hashlib.sha256(source.read_bytes()).hexdigest()
            self.assertEqual(validator.validate(self.graph, graph_path=root / "graph.json", check_evidence=True), [])
            source.write_bytes(b"Changed proof.")
            self.assertTrue(any("hash mismatch" in error for error in validator.validate(
                self.graph, graph_path=root / "graph.json", check_evidence=True,
            )))


if __name__ == "__main__":
    unittest.main()
