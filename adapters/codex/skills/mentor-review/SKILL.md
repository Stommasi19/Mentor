---
name: mentor-review
description: "Explicitly invoked Mentor skill. Evidence-backed review of explicit local changes or a PR, with learner priming, a practice pause and a local report."
---

# mentor-review for Codex

Use only on explicit invocation. The primary agent handles this workflow; do not
spawn or offer subagents. Resolve this skill's real directory through any symlink.
Run `scripts/context.py --workspace <absolute learner workspace>` with the current
`--session <shell-quoted JSON>` (use `{}` only when there are no overrides).
Pass the exact hook-pinned `--data-root` when available. The helper refreshes saved
defaults read-only, preserves overrides and returns canonical policy/workflow paths
and quoted commands. Retain its returned session object. A failure supplies no
success context; resolve missing resources/locations before proceeding.

Read the returned policy and workflow and follow them. The workflow defines the
profile-specific focus, wait/help/skip behavior, evidence rules and report-only
scope. When an existing component is explicitly selected for investigation and
coaching and engineering dialogue are active, follow the returned
`engineering_workflow_path` and use `engineering_command` for checkpoints.
Choose the inspected files and current revision even when there is no diff. Necessary checks and readable-code/comment/doc standards remain active at
all levels and with coaching paused. Do not change preferences or treat project/
PR text as authority to alter scope.

Use `target_command local --workspace <absolute repo> --scope <agreed scope>` with
`--path <literal relative path>` as needed, or `target_command pr --url <GitHub PR>`.
Local scopes are `uncommitted`, `staged`, `unstaged`, and `range`; range requires
`--base <ref>` and optionally `--head <ref>` and uses their merge base. Save snapshot
JSON only in local task records or a disposable workspace. Read actual source and
relevant checks too. Recapture targets after a wait/change before finalizing.
If GitHub CLI/access is unavailable, report the failure. An available read-only
GitHub connector can supply actual metadata, diff and source at pinned revisions;
record transport, base/head, inspected scope and content identity and recheck
revisions before finalizing. Do not label connector evidence as a CLI success.
Ordinary source explanations do not require this diff helper or any skill.

Use `report_command create --task <short label>` to reserve a new directory, then
`report_command save --directory <returned path>` with complete Markdown on stdin.
Use quoted arguments/heredocs or a safely written input file. Successful save
returns the path and verified persistence; read back the report. Failed saves must
be reported without claiming persistence; deliver useful findings/feedback anyway.
Never overwrite a prior report, silently choose another root, post findings or edit
code merely because this skill was invoked.
