"""Engineering checkpoint contracts through the installed adapter command."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ADAPTER = Path(__file__).resolve().parents[1] / "adapters/codex/engineering.py"
ENABLED = {"overrides": {"engineering_dialogue": True}}
ORIGINAL = {"head": "a" * 40, "snapshot": "1" * 64}
CHANGED = {"head": "b" * 40, "snapshot": "2" * 64}


class EngineeringCheckpointTests(unittest.TestCase):
    def setUp(self):
        workspace = tempfile.TemporaryDirectory(prefix="mentor-engineering-")
        self.addCleanup(workspace.cleanup)
        self.data = Path(workspace.name) / "data"
        self.project = "a" * 64
        self.task_id = None
        self.version = 0

    def command(self, arguments, session, project=None):
        return [sys.executable, str(ADAPTER), "--project-id", project or self.project,
                "--data-root", str(self.data), "--session", json.dumps(session), *arguments]

    def invoke(self, *args, details=None, session=ENABLED, project=None):
        return subprocess.run(self.command(args, session, project), text=True,
                              input=json.dumps(details), capture_output=True, timeout=10)

    def check(self, result):
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def reject(self, result, reason):
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(reason, result.stderr)
        self.assertEqual(result.stdout, "")

    def start(self, kind="decision", session=ENABLED, label="Provider contract"):
        details = {"summary": "Preserve availability during provider downtime.", "reference": ORIGINAL}
        result = self.invoke("start", "--task", label, "--kind", kind,
                             session=session, details=details)
        if result.returncode == 0:
            self.task_id = self.check(result)["task_id"]
            self.version = 1
        return result

    def record(self, stage, summary, *, session=ENABLED, **details):
        result = self.invoke("record", "--task-id", self.task_id, "--version", str(self.version),
                             "--stage", stage, session=session, details={"summary": summary, **details})
        if result.returncode == 0:
            self.version += 1
        return result

    def test_disabled_and_paused_modes_allow_reads_and_prevent_writes(self):
        self.reject(self.start(session={}), "require active coaching and engineering dialogue")
        self.assertEqual(self.check(self.invoke("list", session={})), {"tasks": []})
        self.assertFalse(self.data.exists())
        self.check(self.start())
        paused = {"overrides": {"engineering_dialogue": True, "coaching_enabled": False}}
        self.reject(self.record("proposal", "Persist a cache.", session=paused), "require active coaching")
        shown = self.check(self.invoke("show", "--task-id", self.task_id, session={}))
        self.assertEqual([item["stage"] for item in shown["history"]], ["problem"])
        self.reject(self.invoke("show", "--task-id", self.task_id, project="b" * 64),
                    "under this project's category")

    def test_decision_requires_challenge_and_reopens_with_fresh_evidence(self):
        self.check(self.start())
        self.reject(self.record("implementation", "Start writing code."), "after problem")
        self.check(self.record("proposal", "Use a persisted cache to tolerate downtime."))
        self.reject(self.record("decision", "Use the cache.", understanding="independent"), "after proposal")
        self.check(self.record("challenge", "Can stale values be distinguished from fresh ones?"))
        self.check(self.record("challenge", "Which requirement sets the allowable age?"))
        self.check(self.record("decision", "Use the cache with an explicit expiry and stale marker.",
                               understanding="assisted"))
        self.check(self.record("implementation", "Add expiry and a stale marker."))
        self.reject(self.record("verification", "Old tests passed.", result="passed"), "current revision")
        self.check(self.record("verification", "Expiry boundary and outage checks pass.",
                               result="passed", reference=ORIGINAL))
        self.reject(self.record("close", "Ship it.", reference=CHANGED), "closing reference differs")
        self.check(self.record("reopen", "Expired results must now be hidden.", reference=CHANGED))
        self.reject(self.record("implementation", "Hide expired results."), "after reopen")
        self.check(self.record("proposal", "Show an unavailable state after expiry."))
        self.check(self.record("challenge", "How will the user distinguish expiry from empty results?"))
        self.check(self.record("decision", "Use distinct expired and empty states.",
                               understanding="independent"))
        self.check(self.record("verification", "Status and data match for expiry and empty results.",
                               result="passed", reference=CHANGED))
        self.check(self.record("close", "Decision and checks ready for review.", reference={**CHANGED, "pr": 19}))
        entries = self.check(self.invoke("show", "--task-id", self.task_id))["history"]
        self.assertEqual([item["understanding"] for item in entries if item["stage"] == "decision"],
                         ["assisted", "independent"])
        self.assertEqual(entries[-1]["reference"], {**CHANGED, "pr": 19})

    def test_investigation_preserves_predictions_and_can_finish_without_a_repair(self):
        self.check(self.start(kind="investigation"))
        self.reject(self.record("observation", "The provider timed out.", reference=ORIGINAL), "after problem")
        self.check(self.record("prediction", "I expect login to succeed with cached data."))
        self.check(self.record("observation", "Mocked outage instead aborted login.", reference=ORIGINAL))
        self.check(self.record("diagnosis", "Provider fetch runs inside the login operation."))
        self.check(self.record("reflection", "The optional service was coupled to authentication."))
        result = self.check(self.record("close", "Report the observed failure without a repair.", reference=ORIGINAL))
        self.assertEqual([event["stage"] for event in result["history"]],
                         ["problem", "prediction", "observation", "diagnosis", "reflection", "close"])

    def test_bypass_retains_scope_and_failed_verification_cannot_close(self):
        self.check(self.start())
        self.check(self.record("bypass", "Developer requested a direct demonstration of the cache decision."))
        self.check(self.record("implementation", "Implement the demonstrated cache."))
        self.check(self.record("verification", "Expiry check failed.", result="failed", reference=ORIGINAL))
        self.reject(self.record("close", "Finish.", reference=ORIGINAL), "successful verification")
        result = self.check(self.invoke("show", "--task-id", self.task_id))
        self.assertEqual(result["history"][1]["stage"], "bypass")
        self.assertNotIn("understanding", result["history"][1])
        self.check(self.record("implementation", "Correct the boundary within the same design."))
        self.check(self.record("verification", "Expiry check passes now.", result="passed", reference=ORIGINAL))
        self.check(self.record("close", "Document the verified demonstration.", reference=ORIGINAL))

    def test_project_review_reopens_a_flow_and_preserves_the_original_decision_version(self):
        self.check(self.start())
        self.check(self.record("proposal", "Retry the request when the provider times out."))
        self.check(self.record("challenge", "Assumes the operation stops before writing."))
        original = self.check(self.record("decision", "Retry only the timeout.", understanding="independent"))
        retry = {"task_id": original["task_id"], "version": 4}
        self.check(self.record("reopen", "The provider can lose an acknowledgement after writing."))

        self.check(self.start(kind="project-review"))
        self.reject(self.record("prediction", "The second attempt leaves one record."), "after problem")
        self.check(self.record("model", "Trace a client request across the retry and storage boundary.",
                               related_tasks=[retry]))
        self.reject(self.record("implementation", "Change the implementation."), "unknown engineering kind or stage")
        self.check(self.record("prediction", "I expect retries to produce one record."))
        self.check(self.record("observation", "The lost acknowledgement led to two writes.", reference=ORIGINAL))
        self.check(self.record("diagnosis", "Retry repeats a write when its reply is lost."))
        self.check(self.record("reflection", "Detect duplicate operation IDs at the storage boundary."))
        self.reject(self.record("close", "Conclude the flow review.", reference=CHANGED), "closing reference differs")
        self.check(self.record("close", "Save the observed flow and the assumption to revisit.", reference=ORIGINAL))

        task_id = self.task_id
        self.check(self.record("reopen", "A later PR adds duplicate protection.", reference=CHANGED))
        self.reject(self.record("prediction", "Now I expect one record."), "after reopen")
        reviewed = self.check(self.record("model", "Revisit the write boundary after the later PR.",
                                         related_tasks=[retry, {**retry, "version": 5}]))
        self.assertEqual(reviewed["task_id"], task_id)
        self.assertEqual([entry["related_tasks"] for entry in reviewed["history"] if entry["stage"] == "model"],
                         [[retry], [retry, {**retry, "version": 5}]])
        response = self.check(self.invoke("list", "--kind", "project-review", session={}))
        self.assertEqual([(task["task_id"], task["stage"]) for task in response["tasks"]], [(task_id, "model")])

    def test_project_review_links_are_local_and_optional(self):
        original_project = self.project
        self.project = "b" * 64
        self.check(self.start(label="Foreign retry contract"))
        foreign = {"task_id": self.task_id, "version": 1}
        self.project = original_project
        self.check(self.start(label="Local retry contract"))
        local_task_id = self.task_id

        self.check(self.start(kind="project-review"))
        self.reject(self.record("model", "Model with foreign evidence.", related_tasks=[foreign]),
                    "under this project's category")
        self.reject(self.record("model", "Model with a future local version.",
                                related_tasks=[{"task_id": local_task_id, "version": 9}]),
                    "related checkpoint does not exist")
        self.reject(self.record("model", "Use this flow as its own evidence.",
                                related_tasks=[{"task_id": self.task_id, "version": 1}]),
                    "must link to another task")
        self.reject(self.record("model", "Model with malformed evidence.",
                                related_tasks=[{**foreign, "version": True}]), "positive version")
        self.check(self.record("model", "No prior task checkpoints apply. Use the source and tests.",
                               related_tasks=[]))
        self.check(self.record("bypass", "Developer explicitly requested direct help with the prediction."))
        self.check(self.record("observation", "The check calls the provider twice.", reference=ORIGINAL))
        self.check(self.record("diagnosis", "The first acknowledgement was lost."))
        self.check(self.record("reflection", "Preserve a distinction between evidence and direct help."))
        self.check(self.record("close", "Finish the report-only review.", reference=ORIGINAL))

    def test_corrupt_task_is_reported_without_hiding_other_resumable_tasks(self):
        self.check(self.start())
        corrupt_id = self.task_id
        broken = next(self.data.glob(f"projects/*/engineering/{corrupt_id}/checkpoint-*.json"))
        broken.write_text("{unreadable")
        self.check(self.start())
        self.assertNotEqual(self.task_id, corrupt_id)

        tasks = {task["task_id"]: task for task in self.check(self.invoke("list"))["tasks"]}
        self.assertIn("error", tasks[corrupt_id])
        self.assertEqual(tasks[self.task_id]["stage"], "problem")
        self.reject(self.invoke("show", "--task-id", corrupt_id), "Mentor engineering failed")
        self.check(self.record("proposal", "Use a process-local aggregate."))

    def test_two_writers_cannot_replace_the_same_checkpoint_version(self):
        self.check(self.start())
        args = ("record", "--task-id", self.task_id, "--version", "1", "--stage", "proposal")
        proposals = ("Persist a cache.", "Fetch on demand.")
        writers = [subprocess.Popen(self.command(args, ENABLED), stdin=subprocess.PIPE,
                                    stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
                   for _ in proposals]
        for writer, proposal in zip(writers, proposals):
            writer.stdin.write(json.dumps({"summary": proposal}))
            writer.stdin.close()
            writer.stdin = None
        for writer in writers:
            writer.communicate(timeout=10)

        self.assertEqual(sorted(writer.returncode for writer in writers), [0, 1])
        latest = self.check(self.invoke("list"))["tasks"][0]
        self.assertIn(latest["summary"], proposals)
        self.assertEqual(latest["version"], 2)
        self.reject(self.invoke(*args, details={"summary": "Stale writer."}), "version changed")
