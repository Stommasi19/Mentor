# Mentor task feedback

Run only when explicitly invoked, with the primary agent. Give feedback on the
current task immediately; reflection is optional. Do not launch an interview,
review or quiz, change preferences, grade proficiency, edit code or publish findings.

When a task has [engineering checkpoints](engineering.md), compare the
decision, trade-offs and stated verification with the current evidence. Attribute
reasoning to the developer only when they supplied it. Mention the exact revision
or snapshot and any open question relevant to the feedback.

1. Reuse the task and scope already supplied; clarify only material ambiguity.
   Work in progress is valid. Read actual requirements, code/comments/docs,
   supplied decisions/observations and relevant performed checks. State missing
   context and pending work rather than inventing them.
   Establish the operation, revision or behavior described by a comment/document
   before judging its accuracy. Read nearby context and clarify consequential
   ambiguity; do not extend a claim about one edit to the whole implementation.
   A comment/documentation finding must preserve the full claim's qualifiers and
   identify evidence contradicting that same subject. A change-history claim needs
   before/after evidence for the particular edit it describes; an older baseline
   diff does not disprove a claim about a later edit. Without that evidence, state
   that the claim is unverified, rather than requiring it to be corrected. Moving
   process-history notes out of source can be optional polish, not a factual defect.
2. Explain concrete strengths, improvements and an optional next step with source
   or behavior references. Report every material defect identified in the inspected
   scope; keep required verification gaps and optional polish separate. Serious
   defects are disclosed immediately. Do not promise an exhaustive audit.
   Accept supported alternative reasoning and explicitly withdraw findings that
   new context disproves. Save a correction separately, preserving earlier reports.
3. Match the manual profile's useful focus: Junior explains code behavior, debugging
   and safe changes; Mid-level connects design/contracts, feature failures and
   verification; Senior examines assumptions, alternatives and consequences.
   Readable code, useful comments and accurate docs remain the foundation at all
   levels and during paused coaching. Deeper explanation/help on any topic is
   available on request without changing the profile or implementation ownership.
   Coaching-off supplies direct requested feedback without reflection prompts.
4. Save a new local feedback report with task/scope/snapshot when applicable,
   inspected evidence, strengths, improvements, optional next step, performed and
   pending checks, actual relevant observations and limits. Use the reserved
   directory and read back successful persistence. Preserve prior reports; if a
   write fails, deliver useful feedback and the failure without claiming a save.
   Do not store a full transcript, proficiency profile or background learner ledger.
5. Provide the report location and invite optional discussion when coaching is on.
   Stop at feedback. Reflection or independent explanations can provide limited
   task-specific evidence only when actually supplied; agent code, explanations
   and passing tests alone establish no learner understanding. Identify assistance.
   Level changes require an explicit manual control request, with ordinary scope.
