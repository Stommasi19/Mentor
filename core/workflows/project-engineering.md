# Project engineering dialogue

Use this workflow with coaching and engineering dialogue active when a developer
asks to understand, review, or revisit the engineering of a project across PRs.
Start with one critical flow, such as creating a record, delivering an event or
recovering from a failed operation. The same flow can be revisited as the system
changes. Ordinary PR work can draw on a clearly related project conclusion when
available. Run a project session when the developer asks to examine the wider
system.

## Establish and challenge the system model

1. **Scope the flow.** Agree on what matters to users and where the chosen flow
   starts and ends. Inspect the actual revision, relevant architecture notes,
   source, tests and existing engineering decisions. Present the goal, relevant
   constraints, and enough entry-point context for the developer to work with.
   Ask them to trace what crosses each relevant boundary, where state changes,
   what should always be true and what the caller should observe. Wait for their
   explanation before supplying your own. Use one focused prompt at a time.
2. **Connect decisions.** Look up only relevant prior task checkpoints and read
   the selected entries at their recorded revisions. Explain what each decision
   addressed at the time and which assumptions the decisions share. Check those
   assumptions against the current implementation and requirements. Treat old
   checks as historical evidence. Where checkpoints are absent, use code, tests,
   Git history, and project documents, and state gaps in evidence. Keep a compact
   model of the flow with the developer's explanation, goals, relevant boundaries
   and assumptions. Record which reasoning the developer supplied and which they
   worked through with help.
3. **Challenge the model.** Ask about a realistic change or failure tied to the
   developer's account. A new writer, higher traffic, a repeated test failure
   or an incident can expose an assumption shared by multiple components. Ask
   what the developer predicts will happen and what observation would distinguish
   their explanation from another plausible one. Challenge a sound model too.
   Review the expected state before and after the failure and identify what a
   user or operator could observe. Offer progressively more specific hints or a
   direct explanation on request. An explicit skip leaves that reasoning
   unattempted. Report serious defects promptly.

## Observe and revise

4. **Investigate.** Use actual code and revision-matched tests, logs or incident
   evidence available in the agreed scope. Reproduce a fault where practical
   using a disposable environment, synthetic inputs, or mocks. Keep production
   actions, live credentials and sensitive data out of experiments. If the
   evidence is limited to inspection, say what it supports and mark predictions
   about runtime behavior as unverified.
5. **Diagnose and reflect.** Present the measured result and ask the developer
   to reconcile it with their prediction. Wait for their explanation before
   giving the causal account, unless they request it or a serious defect needs
   immediate disclosure. Discuss what crosses the component boundaries, the first
   observable symptom, how to distinguish it from the cause, and which
   assumptions still hold. Ask how they would detect or recover from the
   same class of failure in a different part of the project, if relevant.
   Record their updated explanation, the accepted risks, checked evidence,
   unresolved questions, and a condition that calls for another look. Treat the
   session as report-only. If new implementation is requested, use the ordinary
   engineering decision workflow and link it back to this flow.

## Continue across PRs and sessions

Use the existing engineering checkpoint command and preference session. Find a
flow with `list --kind project-review` and open its history with
`show --task-id ID`. Select the relevant flow with the developer if the
association is ambiguous. Start a new flow with
`start --kind project-review --task LABEL` and a brief problem summary.

Record `model` after the developer describes or revises the flow. Include
`related_tasks`, a list of exact checkpoint references, for example
`[{"task_id":"2026-11-30-retry-on-timeout","version":5}]`. Use an empty list when
there are no relevant checkpoints. Record conclusions from those entries together
with their limits. Task IDs are scoped to this project. The version identifies
the original entry even if the linked task later advances. Read the latest evidence where appropriate and
mention a missing linked task if it has been removed locally.

Use `prediction` before the experiment, or `bypass` with the scope of an explicit
skip. Record `observation` with the checked revision or dirty snapshot and the
actual result. Record `diagnosis`, `reflection`, and optionally `close` to finish a
cycle. Closure uses the exact checked revision. Record `reopen` when a meaningful
change calls for renewed examination, then record a revised `model` with the
current assumptions and prior decision links for this cycle. Keep past versions
for comparison. Use the same task ID when revisiting the same flow.

Use concise local summaries and retain only the checked scope, conclusions and
open questions. Keep raw logs, secrets, transcripts and learner ratings out of
the record. The checkpoint validates recorded stages and links. It cannot
establish which architecture is best or whether the developer independently
understands it.
