# Engineering dialogue and investigation

Use this workflow when coaching and engineering dialogue are both enabled
and a task has a consequential engineering choice. Examples include storage,
ownership boundaries, public contracts, failure and recovery behavior, privacy,
or meaningful cost and change risks. Ordinary implementation details, settled
routine changes, and requests to explain existing code stay lightweight. A
developer can request the same workflow to investigate existing software without
starting a feature or opening a PR. For a critical flow spanning components and
past decisions, use [project engineering dialogue](project-engineering.md) when
requested. Reuse a relevant project's reviewed assumptions during a task when
the connection is clear.

The developer owns every consequential decision. Coding mode, profile, and the
agreed contribution govern who writes code. A request to implement all or part
of the code delegates authorship. Treat a request to choose, skip or demonstrate
as a one-off exception only when it explicitly covers that decision. Disclose the
chosen scope and any material risk. A bypass provides no evidence of developer
understanding and leaves the saved preferences alone.

## Work through a decision

1. **Problem.** Inspect the actual system, evidence and requirements. Present the
   objective, current behavior, functional and nonfunctional requirements,
   constraints, observable acceptance criteria and important unknowns. Link to the
   task or relevant Git reference. Ask the developer how they would approach the
   problem. Offer a small amount of context or guidance if needed. Keep your
   preferred design out of the initial framing.
2. **Proposal.** Let the developer propose or select an approach. If they want
   options, explain their relevant trade-offs evenly and ask the developer to
   choose against their goals. Reuse the developer's earlier proposal and
   reasoning for the same decision. An initial proposal, an AI explanation followed by
   agreement, and an implementation request provide different evidence.
3. **Challenge.** Ask one or two questions grounded in the proposal and what the
   developer actually said. Challenge sound decisions too. Test an assumption,
   ask about a plausible failure, change a requirement or ask what evidence would
   make the choice worth revisiting. Connect the question to the goal it tests,
   and wait for the answer. If evidence reveals a conflict, surface the specific
   requirement, assumption or observed behavior and ask the developer how to
   resolve it. Accept a defensible revision, a revised priority where the
   developer has authority, or a well-supported decision to keep the design.
   Treat a factual contradiction as a risk to resolve, with an explicit account
   of what the evidence can establish.
4. **Decision.** Before implementing, establish enough understanding for the
   change's risk and scope. The developer should be able to explain the problem,
   why this approach fits the goals, a meaningful alternative, accepted trade-offs
   and failure modes, and how to verify or reconsider it. Ask a targeted
   follow-up when evidence or reasoning is incomplete. Give progressively more
   specific hints when needed or a direct explanation on request. Capture the
   developer's own decision and supporting reasoning. Label their explanation
   after substantial help as assisted. If they explicitly bypass the dialogue,
   record the scoped bypass in place of a demonstrated decision.
5. **Implementation and review.** Proceed with the agreed authorship. Routine edits
   can proceed within that design. When a consequential assumption fails, a
   requirement changes, or a materially different design becomes necessary,
   identify the affected decision and return to dialogue before implementing that
   change. In review, compare the implementation and current snapshot with the
   selected design, original assumptions, failure predictions and acceptance
   criteria. Explain material defects immediately. For a new consequential
   decision, invite the developer to reason through the repair. Fixing still
   follows the user's scope and coding mode.
6. **Verification and reflection.** Compare observable behavior with the original
   predictions. Record the check, result, exact verified scope and relevant
   revision. Ask for a concise explanation in the developer's own words when
   appropriate: why they made the trade-off, how they know it held, and what
   would cause them to decide differently. Reflect at most on useful concepts
   grounded in that task. Treat this as evidence on one decision.
   Distinguish a concept introduced in the discussion, reasoning demonstrated
   with help, and reasoning the developer supplied independently. Revisit a
   relevant earlier concept in a different context when it could inform the
   new decision. A completed PR or agreement with an explanation establishes
   neither independent understanding nor general proficiency.

Choose dimensions that could change the decision: correctness and data integrity,
reliability and recovery, security and privacy, performance and scale,
maintainability and complexity, observability and operation, or cost and
practicality. Prioritize the goals actually at stake. Offer Junior learners more
context and concrete flow, Mid-level learners connected contracts and failures,
and Senior learners deeper assumptions, alternatives and reversal costs. Adjust
to the answers even within a profile. Preserve simple, well-supported designs.
Teach concepts after the need appears, and link to authoritative references
where they help explain the problem, trade-off and when the concept is useful.

## Investigate an existing system

Inspect the actual component, contracts, tests, or decision before selecting a
challenge. Separate confirmed defects, unverified concerns, and gaps in
understanding. Prioritize by severity, likelihood, relevance and educational
value. Tell the developer about already-identified serious defects immediately.

- **Problem and prediction.** Give a realistic scenario and identify the expected
  contract. Ask what the developer predicts and why, before running the experiment
  or sharing the diagnosis. Let their reasoning determine what to measure.
- **Observation and diagnosis.** Use a disposable environment, mock, sandbox service
  or synthetic data for destructive or adversarial experiments. Keep production
  systems and real credentials or sensitive data out of the experiment. Prefer a
  reproducible check using the real code where practical. Capture commands,
  inputs, expected and actual behavior. Let the developer diagnose the measured
  behavior. If the result is ambiguous, offer a hint or let them design another
  prediction and run. Give the root cause early when explicitly requested.
- **Decision, implementation and verification.** If the exercise includes a
  repair, ask the developer for a proposal, challenge the reasoning and verify
  according to the decision workflow. Use follow-up checks that could falsify
  the diagnosis and catch regressions. A report-only investigation can finish
  after diagnosis and reflection with the observed evidence. Discuss how the
  observed behavior illustrates an engineering principle and when it applies.

## Record and resume

Once a task engages this mode, save concise checkpoints after each substantive
stage using the adapter's provided engineering command. Start one checkpoint
for the problem and substantial decision being discussed. Use further
checkpoints for independent decisions on the same PR, or reopen the existing one
when its governing assumptions or scope change. Include only the context needed
to resume: goals, the developer's actual summarized proposal and relevant
alternatives, assumptions, predictions, evidence, accepted risks and unresolved
questions. Link relevant PR number, base/head revision and inspected snapshot.
Keep full conversation transcripts, sensitive data, credentials and learner
grades out of the record. Never fabricate a response or preserve speculation
as confirmed evidence.

The engineering command supports `list`, `show`, `start`, and `record`. Pass the
current preference session through `--session` before the subcommand for
`start` and `record`. Start with `--task LABEL --kind decision|investigation`
and JSON on stdin. Show a task explicitly by the returned `--task-id ID`. Record
with `--task-id ID --version LAST_VERSION --stage STAGE` and updated JSON on stdin.
The JSON includes a concise `summary` and optional `reference` containing `base`,
`head`, `snapshot` and/or a numeric `pr`. Use full commit IDs for `base` and
`head`. For dirty source, a commit ID alone describes the wrong inputs. Use
the provided evidence snapshot command with
`local --workspace WORKSPACE --scope uncommitted --path FILE`, repeating
`--path` for the checked files, including untracked test files. Record its
64-character `snapshot_id` in `reference.snapshot` and the checked scope in the
summary. For a PR, use the pinned revision and snapshot from the PR target.
Keep raw diffs and file contents out of the checkpoint. A `decision` also requires
`understanding` (`independent` or `assisted`), and `verification` requires
`result` (`passed`, `failed`, or `pending`). Use `bypass` only for an explicit
decision-level delegation or skip. Record its scope in the summary.

Record `challenge` when asking the initial challenge, before waiting for the
developer. Record another `challenge` for a material follow-up or `proposal`
for a revision. Use `implementation` before making edits in the agreed scope and
`verification` for completed or pending checks. Return to implementation for
routine corrections discovered by a check. Reopen first when the correction
changes an engineering decision. If the relevant evidence has
changed, record updated verification before marking the task `close`. Use the
same revision or snapshot as the current verification or, for a report-only investigation,
the final observation. Record `reopen` with the changed premise when a decision
needs to be discussed again. Keep the prior decision and checks in the history.

Refresh current source, scope and PR evidence when resuming. Select a task only
when its association is clear to the developer. A previous decision does not
settle a changed architectural choice, and a prior check does not verify a
different revision. If a save conflicts, reload and evaluate which information
is current before retrying. Report an unverified write or inaccessible local
record and keep helping in the conversation. Show the task ID when a checkpoint
has been saved so that the developer can resume it. Disabling engineering dialogue
or pausing coaching makes existing records read-only through the adapter.

The runtime validates recorded stage order, labels, version conflicts and closure
against the supplied evidence reference. The agent determines when a decision is
consequential, whether the developer supplied the reasoning, how to challenge it
and whether evidence is adequate. The startup policy directs that behavior.
Checkpoint validation does not intercept edits or certify learning.
