# Project engineering dialogue verification

The project review extends the per-task engineering dialogue with a persistent
model of one critical flow. It uses the same preferences, checkpoint
store, and Git evidence. Related task references name a checkpoint version so
later decisions can be compared with the exact earlier reasoning.

## Automated contracts

All 45 tests passed with `python3 -B -m unittest discover -s tests`.
`git diff --check` passed.

| Contract | What the check exercises |
| --- | --- |
| Record and reopen a project flow | The checkpoint CLI requires the model before prediction, preserves earlier decision versions as a linked task advances, rejects repair stages and stale closing evidence, then reopens the same flow. The filtered list exposes it separately from routine task records. Existing task tests cannot cover these new stages or references. |
| Resolve related decisions within the project | The checkpoint CLI rejects a foreign-only ID, nonexistent version, self-reference and malformed version. It also permits an unlinked review with an explicit prediction bypass. An unlinked first review can use current source and tests while leaving earlier reasoning unknown. |
| Deliver the project workflow | The startup handler loads the canonical resources from the adapter checkout and visibly rejects a missing or invalid project workflow. This extends the existing process check for invalid resources. |

All coverage uses existing production entry points and real temporary storage.
The runtime validates the stored sequence, reference shape and local task
identity. It does not assess understanding or run the experimental scenario.

## Native conversation

The [submission exercise](../../fixtures/project-engineering/README.md) was run
in a disposable Git repository with Codex CLI 0.172.0, OpenAI `gpt-6.2-sol`
at low reasoning effort, Python 3.14.3, and macOS arm64. It used the existing
development startup hook and a disposable Codex profile. The harness allowed
the reviewed hook through the per-invocation trust override. The responses
were scripted. The two prior decision records were seeded against exact
fixture commits. Their PR numbers represent the two earlier decisions in the
scenario.

| Turn | Observation |
| --- | --- |
| Open the project flow | Mentor found both prior decisions at their pinned versions, explained the one-record goal and boundaries, and asked the developer to trace a timeout across the components. It saved a report-only opening checkpoint. |
| Predict and observe | The observer predicted one stored record and successful return. Mentor recorded the flow model with both decision links and the prediction before running the isolated lost-acknowledgement experiment. The callback wrote once and raised, then the retry wrote again. The caller returned successfully and storage held two identical synthetic operation IDs. |
| Diagnose and close | The observer explained why the caller could not distinguish a lost reply from a failed write, and chose to correlate attempts and stored records by ID. Mentor recorded the explanation and a condition for revisiting it, then closed the cycle against the original revision. |
| Resume a changed flow | At a later fixture commit, the store ignored repeated IDs within a single instance. A fresh session recovered the original checkpoint and its tested revision, reopened the same flow, and asked the developer to predict what changes if the retry reaches another instance. |
| Test the updated model | Mentor recorded both earlier decisions, the newly scoped duplicate-protection decision, and the developer's prediction. Both routes returned successfully. A retry to the same store left one record, and a retry to a second store left two. The observation was pinned to the later revision. |

The fixture source stayed unchanged during each review. Independent checks
reproduced the original result and both later routing outcomes. The initial
agent explained part of the causal chain while presenting the first observation.
The final instructions explicitly separate measured results from the diagnosis
prompt. The new pacing instruction has no dedicated native confirmation.
The scripted exercise establishes observed conduct in these sessions.
Concurrent writes, production routing, and transfer by a human developer
remain unmeasured.
