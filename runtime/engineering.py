"""Task-specific engineering checkpoints independent of host and code authorship."""

import json
from pathlib import Path
import re

from runtime.reports import ReportStore, publish_once


STAGES = {
    "problem": (),
    "prediction": ("observation",),
    "observation": ("diagnosis", "prediction"),
    "diagnosis": ("proposal", "prediction", "reflection"),
    "proposal": ("challenge",),
    "challenge": ("challenge", "proposal", "prediction", "decision"),
    "decision": ("implementation", "verification", "reopen"),
    "bypass": ("implementation", "verification", "reopen"),
    "implementation": ("verification", "reopen"),
    "verification": ("verification", "implementation", "reflection", "close", "reopen"),
    "reflection": ("close", "reopen"),
    "close": ("reopen",),
    "reopen": ("proposal", "prediction"),
}
# A system flow can outlive any one PR. Its checkpoints track understanding
# and evidence; actual repairs belong to a separate engineering decision.
PROJECT_STAGES = {
    "problem": ("model",),
    "model": ("model", "prediction", "bypass", "reopen"),
    "prediction": ("observation", "reopen"),
    "bypass": ("observation", "reopen"),
    "observation": ("diagnosis", "prediction", "reopen"),
    "diagnosis": ("model", "prediction", "reflection", "reopen"),
    "reflection": ("close", "reopen"),
    "close": ("reopen",),
    "reopen": ("model",),
}
KINDS = ("decision", "investigation", "project-review")
BYPASSABLE = ("problem", "prediction", "observation", "diagnosis", "proposal", "challenge", "reopen")
CHECKPOINT = re.compile(r"checkpoint-([0-9]{8})\.json")
TASK_ID = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}-[a-z0-9-]{1,70}")
EXTRA_FIELDS = {
    "decision": {"understanding"},
    "verification": {"result"},
    "model": {"related_tasks"},
}


def validate_summary(value, field: str, limit: int) -> None:
    if not isinstance(value, str) or not value.strip() or len(value) > limit:
        raise ValueError(f"{field} must contain 1–{limit} characters")


def revision(reference: dict) -> dict:
    return {field: reference[field] for field in ("base", "head", "snapshot") if field in reference}


def validate_reference(reference: dict) -> None:
    """Keep exact Git evidence identifiers and avoid saving source or remote credentials."""
    if not isinstance(reference, dict) or not reference or set(reference) - {"base", "head", "snapshot", "pr"}:
        raise ValueError("reference must contain base, head, snapshot or PR identifiers")
    for field in ("base", "head", "snapshot"):
        if field not in reference:
            continue
        length = r"{64}" if field == "snapshot" else r"{40}(?:[0-9a-f]{24})?"
        identifier = reference[field]
        if not isinstance(identifier, str) or not re.fullmatch(r"[0-9a-f]" + length, identifier):
            raise ValueError(f"invalid {field} identifier")
    if "pr" in reference and (type(reference["pr"]) is not int or reference["pr"] < 1):
        raise ValueError("PR number must be a positive integer")


def validate_related_tasks(links: list) -> None:
    """Validate pinned references without re-reading linked tasks on every show."""
    if not isinstance(links, list):
        raise ValueError("related_tasks must be a list of task IDs and checkpoint versions")
    seen = set()
    for link in links:
        if (not isinstance(link, dict) or set(link) != {"task_id", "version"}
                or not isinstance(link["task_id"], str) or not TASK_ID.fullmatch(link["task_id"])
                or type(link["version"]) is not int or link["version"] < 1):
            raise ValueError("each related task requires a valid task_id and positive version")
        key = (link["task_id"], link["version"])
        if key in seen:
            raise ValueError("duplicate related task checkpoint")
        seen.add(key)


def validate_checkpoint(kind: str, stage: str, details: dict, history: list[dict]) -> None:
    """Validate state and evidence labels. The model evaluates the learner's reasoning."""
    stages = PROJECT_STAGES if kind == "project-review" else STAGES
    if kind not in KINDS or not isinstance(stage, str) or stage not in stages:
        raise ValueError("unknown engineering kind or stage")
    extra = EXTRA_FIELDS.get(stage, set())
    required = {"summary", *extra}
    if not isinstance(details, dict) or not required <= set(details) <= required | {"reference"}:
        raise ValueError(f"{stage} requires {', '.join(sorted(required))} and accepts an optional reference")
    validate_summary(details["summary"], "summary", 4000)
    if "reference" in details:
        validate_reference(details["reference"])
    if stage == "model":
        validate_related_tasks(details["related_tasks"])
    if stage == "decision" and details["understanding"] not in ("independent", "assisted"):
        raise ValueError("a decision requires independent or assisted developer understanding")
    if stage == "verification" and details["result"] not in ("passed", "failed", "pending"):
        raise ValueError("verification result must be passed, failed or pending")

    if not history:
        if stage != "problem":
            raise ValueError("engineering tasks begin at problem")
        return

    previous = history[-1]["stage"]
    allowed = stages[previous]
    if kind != "project-review":
        if previous == "problem":
            allowed = ("prediction",) if kind == "investigation" else ("proposal",)
        if previous in BYPASSABLE:
            allowed += ("bypass",)
        if kind == "decision" and previous == "diagnosis":
            allowed = tuple(option for option in allowed if option != "reflection")
    if stage not in allowed:
        raise ValueError(f"cannot record {stage} after {previous}; available: {', '.join(allowed)}")

    current_revision = revision(details.get("reference", {}))
    if stage in ("verification", "observation") and not {"head", "snapshot"} & current_revision.keys():
        if current_revision or any(revision(entry.get("reference", {})) for entry in history):
            raise ValueError("evidence for a Git-linked task requires a current revision or snapshot")

    if stage in ("reflection", "close"):
        # Only evidence from the active discussion can support closure. Earlier
        # successful checks stay in history when a material change reopens it.
        evidence = None
        for entry in reversed(history):
            if entry["stage"] in ("problem", "reopen"):
                break
            if entry["stage"] in ("verification", "observation"):
                evidence = entry
                break
        if evidence is None or evidence.get("result") in ("failed", "pending"):
            raise ValueError("finish with a successful verification or a completed investigation")
        if stage == "close" and revision(evidence.get("reference", {})) != current_revision:
            raise ValueError("closing reference differs from the latest evidence; refresh verification")


class EngineeringTasks:
    """Resume task-local history through the same project reservations as Mentor reports."""

    def __init__(self, data_root: str, project_id: str):
        self.store = ReportStore(data_root, project_id, "engineering")

    def start(self, task: str, kind: str, details: dict) -> dict:
        validate_summary(task, "task", 160)
        validate_checkpoint(kind, "problem", details, [])
        path = self.store.create(task)
        return self.publish(path, 1, task, kind, "problem", details, [])

    def task_path(self, task_id: str) -> Path:
        if not isinstance(task_id, str) or not TASK_ID.fullmatch(task_id):
            raise ValueError("invalid engineering task ID")
        return self.store.locate(str(self.store.directory / task_id))

    def list_tasks(self, kind: str | None = None) -> list[dict]:
        """List the latest stage per local task or requested kind, without writes."""
        self.store.check_path(self.store.directory)
        try:
            paths = sorted(self.store.directory.iterdir(), reverse=True)
        except FileNotFoundError:
            return []
        tasks = []
        for path in paths:
            if not TASK_ID.fullmatch(path.name):
                continue
            try:
                history = self.load(self.task_path(path.name))
            except (OSError, UnicodeError, ValueError) as error:
                tasks.append({"task_id": path.name, "error": str(error)})
                continue
            if history and (kind is None or history[-1]["kind"] == kind):
                tasks.append({"task_id": path.name, **history[-1]})
        return tasks

    def show(self, task_id: str) -> dict:
        history = self.load(self.task_path(task_id))
        if not history:
            raise ValueError("no engineering checkpoint has been published for this task")
        return {"task_id": task_id, "history": history}

    def record(self, task_id: str, expected_version: int, stage: str, details: dict) -> dict:
        """Append only to the version observed by the caller. Reload on a conflict."""
        path = self.task_path(task_id)
        history = self.load(path)
        if not history or type(expected_version) is not int or expected_version != history[-1]["version"]:
            raise ValueError("engineering checkpoint version changed or is missing; show the task again")
        current = history[-1]
        validate_checkpoint(current["kind"], stage, details, history)
        if stage == "model":
            for link in details["related_tasks"]:
                if link["task_id"] == task_id:
                    raise ValueError("a flow model must link to another task")
                linked = self.show(link["task_id"])
                if link["version"] > linked["history"][-1]["version"]:
                    raise ValueError(f"related checkpoint does not exist: {link['task_id']} version {link['version']}")
        return self.publish(path, expected_version + 1, current["task"], current["kind"], stage, details, history)

    def load(self, path: Path) -> list[dict]:
        history = []
        files = (file for file in path.iterdir() if file.match("checkpoint-*.json"))
        for file in sorted(files):
            match = CHECKPOINT.fullmatch(file.name)
            version = len(history) + 1
            if match is None or int(match[1]) != version:
                raise ValueError("engineering checkpoint history has an invalid version sequence")
            self.store.check_path(file)
            entry = json.loads(file.read_text(encoding="utf-8"))
            if not isinstance(entry, dict):
                raise ValueError("invalid engineering checkpoint")
            kind = entry.get("kind")
            task = entry.get("task")
            stage = entry.get("stage")
            if (type(entry.get("version")) is not int or entry["version"] != version
                    or (history and (task, kind) != (history[0]["task"], history[0]["kind"]))):
                raise ValueError("invalid engineering checkpoint identity")
            details = {key: value for key, value in entry.items()
                       if key not in {"task", "kind", "stage", "version"}}
            validate_summary(task, "task", 160)
            validate_checkpoint(kind, stage, details, history)
            history.append(entry)
        return history

    def publish(self, path: Path, version: int, task: str, kind: str, stage: str,
                details: dict, history: list[dict]) -> dict:
        entry = {"version": version, "task": task, "kind": kind, "stage": stage, **details}
        try:
            publish_once(path / f"checkpoint-{version:08}.json", json.dumps(entry, ensure_ascii=False) + "\n")
        except FileExistsError as error:
            raise ValueError("engineering checkpoint was published by another writer; show the task again") from error
        except (OSError, ValueError) as error:
            raise ValueError(f"engineering task {path.name}: checkpoint publication unverified: {error}") from error
        return {"task_id": path.name, "history": [*history, entry]}
