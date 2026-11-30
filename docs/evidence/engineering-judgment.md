# Engineering dialogue verification

Engineering dialogue is an independent opt-in. The existing startup hook
delivers the shared policy and checkpoint location. The runtime validates
recorded state. Dialogue, file editing, and teaching judgments depend on agent
conduct. The examples below use scripted developer replies in disposable
workspaces and provide evidence about those runs.

## Automated checks

The original base passed 36 tests. The updated suite passed all 43 tests with
`python3 -B -m unittest discover -s tests`, including the private-package
lifecycle. `git diff --check` passed. The suite covers the following new and extended contracts at
the control CLI, checkpoint CLI, startup handler and private-package boundaries.

| Contract | Credible regression and owning check |
| --- | --- |
| Independent opt-in and legacy preferences | Old schema-3 files could be rewritten on read, a session change could leak to a project, or a project save could flatten coding or paused overrides. The real preference CLI and startup readback cover these; older preference tests did not contain the new field. |
| Disabled and paused mode | The checkpoint CLI could create or append records while the setting is off or paused. A process check tests both denials, read-only recovery and unrelated project isolation. The preference CLI alone cannot exercise artifact writes. |
| Decision progression | A checkpoint could accept implementation before challenge, reuse a stale snapshot, or let a consequential revision skip the reopened conversation. The checkpoint CLI check exercises those transitions and retains both decisions. |
| Investigation progression | A record could accept an observation before a prediction, or require a repair for a report-only investigation. Its process check drives the prediction, observation, diagnosis, reflection and closure stages. |
| Bypass and failed checks | A skip could be mislabeled as developer understanding, or a failed check could be closed. The checkpoint CLI process check covers both and verifies routine repair followed by a successful recheck. |
| Corrupt task recovery | One unreadable task could hide other checkpoints. The CLI reports the broken task and resumes another reservation from the same project. The setup corrupts an actual fixture file, and uses no mocked store. |
| Concurrent writers | Two processes could overwrite each other or accept the same version. The file-backed CLI race accepts exactly one proposal and rejects a stale retry. Other checks run writers sequentially. |
| Hook and cached command | A missing core workflow could appear usable, or the installed checkpoint command could depend on the authoring checkout. The existing handler-resource and native package lifecycle cases exercise those boundaries. |

Each changed contract uses an existing production entry point with on-disk
state. The tests add no test-only runtime flags or hooks. The date-based
fixture IDs and CLI paths are local to each test.

## Native dialogue observations

Environment: Codex CLI 0.172.0, OpenAI `gpt-6.2-sol` with low reasoning effort,
Python 3.14.3, macOS arm64. Each workspace used the repository's generated
development hook and a disposable Codex profile. The evaluation allowed
reviewed fixture hooks through the CLI's per-invocation hook-trust override.
Native rollouts showed Mentor's policy and project settings in developer
context. No Mentor policy was pasted into the prompts. An early trial with
project-local configuration disabled was excluded. No remote application
provider, sensitive dataset or credentials were used by the fixture.

| Scenario | Observed behavior |
| --- | --- |
| Problem framing, decision turn 1 | With all coding delegated, Mentor inspected the real function, framed fresh zero, stale data and first-load failure, and asked for a storage and UI-facing result decision. The application source stayed untouched. |
| Challenge of a sound choice, decision turn 2 | The scripted developer chose an in-process aggregate, explicit result states and timeout-only fallback. Mentor asked what should happen if an iterable emitted part of the data and then timed out, with a real zero already cached. |
| Course correction, decision turn 3 | When the developer proposed a truthiness check, Mentor explained that zero was valid, separated it from an empty cache, and asked how the developer would distinguish the cases. |
| Implementation, decision turn 4 | The developer selected optional process-local state, distinguished zero from `None`, rejected durable storage against the restart requirement and specified six failure and recovery cases. Mentor recorded the decision and implementation before touching code. Four fixture tests and `git diff --check` passed. |
| Resumed decision, fresh conversation | Mentor loaded the selected checkpoint, checked the original implementation and its four tests, and captured the scoped dirty-worktree snapshot. It reopened the decision when restart survival became a requirement and asked the developer to evaluate storage and write failure. No source edits were made. |
| Alternative after a goal change, decision turns 6–7 | Mentor considered a single-value, single-writer JSON design proportional to the new requirement. It asked how a failed save followed by a provider timeout should differ before and after restart. The developer then chose the design and explained the two results and the checks. Mentor recorded the decision and deferred implementation as requested. |
| Experiment, investigation turns 1–2 | Mentor waited for a prediction before running the mock. The observer predicted the prior total would persist. Two provider calls returned `1550` and raised `TimeoutError` respectively. Mentor asked about evaluation order using the actual expression, then waited for diagnosis. |
| Evidence and reflection, investigation turn 3 | The developer identified evaluation order and the absence of retained state. The checkpoint closed after recording the observed head, diagnosis and trade-off. The source had no diff. An invalid command and a rejected write were recovered in the same turn. |
| Proportionality, routine control | With dialogue enabled, the model made a one-sentence docstring edit, verified a small sum and created no checkpoint. |

In decision turn 4, the agent initially submitted a Git blob hash as the snapshot
identifier. The adapter rejected it. The agent then recorded the base checkout
head after testing dirty files. The fixture tests passed, but that head alone
cannot identify the tested content. The final workflow therefore gives the agent
the existing Git snapshot command and explains how to bind a verification to
the checked uncommitted files. This gap is governed by policy because the
checkpoint runtime validates identifiers supplied by the caller. The fresh
conversation used that command and recorded the same snapshot as an independent
capture over `totals.py` and `test_totals.py`.

The [fixture and response guide](../../fixtures/engineering-dialogue/README.md)
describe what to repeat. Process tests validate recorded stage transitions and
version conflicts. They cannot judge whether an answer is sufficient. The
conversation observations cannot establish general agent compliance, independent
human understanding or improvement in interview performance. The design-only
JSON follow-up has no implementation or verification claim. A scoped bypass was
covered with a deterministic test. Further model coverage of bypass, paused
coaching and other profiles remains open.
