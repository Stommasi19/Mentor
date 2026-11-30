# Mentor agent instructions

Use `README.md`, `docs/ROADMAP.md`, and the active handoff under `docs/handoffs/`
for current scope and status. Use `docs/IMPLEMENTATION-PLAN.md` for first-release
contracts, `docs/TESTING.md` for immediate verification criteria, and
`docs/DESIGN.md` for the intended experience. Read only relevant references.
A previous conversation is not required.

Mentor is a standalone project. DoughTracker can inform examples, but do not
modify its implementation as part of Mentor work. Planning does not itself
authorize implementation.

For implementation requests, agree on a focused slice with observable behavior
and relevant verification. Write readable implementation, tests when they protect
a meaningful contract, and documentation. Explain important decisions and invite
learner participation; respect requests for the agent to implement or demonstrate
a part. Do not impose a fixed coding quota or confuse unfinished placeholders
with a completed change.

Adapt upstream skills for learning: focused questions, explicit assumptions,
progressive hints, meaningful contributions, and evidence-backed review feedback.
Keep optional polish distinct from actual defects. Do not impose exhaustive
interviews, mandatory diagram counts, or perfection scores on small tasks.

Use the Junior, Mid-level and Senior profiles in the design. Junior focuses
on code understanding/safe changes and offers a meaningful coding contribution;
Mid-level focuses on feature ownership/design and offers coding or reviewing;
Senior focuses on engineering judgment/tradeoffs and defaults to agent implementation
with learner direction/review. Legacy guided/supported/independent controls and
saved/session choices translate to those profiles without implicit writes. Explicit requests/project
agreements can change allocation. Coaching focus and who writes code are separate.
The independent `coding_mode` preference is `manual` or `assisted`. In manual mode,
guide and review while the learner writes the code; do not edit project
implementation or provide complete solutions unless explicitly requested for that
part. Return to manual guidance after the scoped exception. Level changes and
paused coaching preserve ownership; project persistence requires an explicit request.
Engineering dialogue is opt-in and separate from coding mode. With dialogue and
coaching active, use the canonical engineering workflow to test consequential
decisions against the developer's goals before implementing them. A bounded
coding contribution is optional when the developer delegates implementation.
Use the project engineering workflow when the developer asks to trace and
revisit a critical system flow across decisions, revisions, or failures.
Readable code, useful comments and accurate documentation are the foundation at
every level and while coaching is paused.

Levels remain manually selected, with local per-project preferences. Pausing
coaching retains readable-code/documentation expectations and necessary checks.
The full interview, review and task-feedback skills run only when explicitly
invoked, with the primary agent handling their workflows. Ordinary clarification,
help and material-defect reporting remain available without those skills.
M06 provides immediate feedback on the task at hand and a local Markdown report;
reflection is optional. Do not infer/switch levels, collect a background learner
ledger or grade proficiency. Respect overrides and allow attempts/self-correction.
A single mistake does not establish overall ability. Agent-written code alone
establishes no learning; independently supplied learner reasoning can provide
limited evidence on that task.

Implement and verify each requested slice immediately against its handoff and
the applicable criteria. Keep the full evaluation runner outside the critical
path to first use. Report pending checks honestly; policy injection alone cannot
guarantee code readability.

Keep the core independent of any coding language, model, or provider. Host hook schemas,
roles, environment variables, and skill wrappers belong in thin adapters. C# is
an initial test case; Python is a possible helper implementation; neither sets
the learner's coding language. Codex is the first development adapter, not the
core's LLM requirement.

Prove generated-code behavior, readability, useful comments, and documentation
before distribution work. Use local development hooks for early integration.
Marketplace discovery, distributable packaging, public installation, and release
are the final phase. Record tested language/model/host combinations and avoid
claiming universal compatibility from a neutral design alone.

Keep the core/adapters independent of personal toolkit paths and private integrations.
Reuse already exposed Serena and verified dedicated Mentor Prism MCP connections
for optional navigation/project context. Preserve Workflow's shared Prism; Mentor
defaults to separate Docker-volume memory with no published host port. Set up
requested missing compatible connections through the repository adapter; never
silently fall back to shared memory or overwrite an existing registration. Prism loading
requires project opt-in and saving requires a request; keep learner data and
preferences in Mentor's existing local storage. Use the adapter guide and retain
ordinary-tool/local-document fallback.
Record upstream attribution when adapting source material. Verify hook delivery
through the actual development host runtime; manually supplied policy tests core
behavior but does not prove automatic hook delivery. Report simulated behavior, code correctness, and observed human
learning separately. Never claim checks or learning outcomes without evidence.
