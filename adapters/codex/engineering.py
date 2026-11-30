#!/usr/bin/env python3
"""Read and update Mentor engineering tasks at hook-provided project locations."""

import argparse
import json
from pathlib import Path
import shlex
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from runtime.engineering import EngineeringTasks, KINDS, PROJECT_STAGES, STAGES
from runtime.preferences import PreferenceStore, control


def engineering_context(adapter: Path, project_id: str | None, data_root: str | None) -> dict:
    """Give callers the workflow and a pinned command when storage is available."""
    command = None
    if project_id is not None and data_root is not None:
        command = shlex.join([sys.executable, str(adapter / "engineering.py"),
                              "--project-id", project_id, "--data-root", data_root])
    return {
        "engineering_workflow_path": str(adapter.parents[1] / "core/workflows/engineering.md"),
        "project_engineering_workflow_path": str(adapter.parents[1] / "core/workflows/project-engineering.md"),
        "engineering_command": command,
        "target_command": shlex.join([sys.executable, str(adapter / "review_target.py")]),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-id", required=True)
    parser.add_argument("--data-root", required=True)
    parser.add_argument("--session", default="{}", help="current Mentor preference session as JSON")
    actions = parser.add_subparsers(dest="action", required=True)
    list_tasks = actions.add_parser("list")
    list_tasks.add_argument("--kind", choices=KINDS)
    show = actions.add_parser("show")
    show.add_argument("--task-id", required=True)
    start = actions.add_parser("start")
    start.add_argument("--task", required=True)
    start.add_argument("--kind", required=True, choices=KINDS)
    record = actions.add_parser("record")
    record.add_argument("--task-id", required=True)
    record.add_argument("--version", required=True, type=int)
    record.add_argument("--stage", required=True, choices=sorted((STAGES.keys() | PROJECT_STAGES.keys()) - {"problem"}))
    arguments = parser.parse_args()
    try:
        tasks = EngineeringTasks(arguments.data_root, arguments.project_id)
        if arguments.action == "list":
            result = {"tasks": tasks.list_tasks(arguments.kind)}
        elif arguments.action == "show":
            result = tasks.show(arguments.task_id)
        else:
            store = PreferenceStore(arguments.data_root, arguments.project_id)
            effective = control(store, session=json.loads(arguments.session))["effective"]
            if not effective["engineering_dialogue"] or not effective["coaching_enabled"]:
                raise ValueError("checkpoint writes require active coaching and engineering dialogue")
            details = json.load(sys.stdin)
            if arguments.action == "start":
                result = tasks.start(arguments.task, arguments.kind, details)
            else:
                result = tasks.record(arguments.task_id, arguments.version, arguments.stage, details)
    except (OSError, UnicodeError, ValueError, TypeError, RuntimeError) as error:
        print(f"Mentor engineering failed: {error}", file=sys.stderr)
        return 1
    json.dump(result, sys.stdout, ensure_ascii=False)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
