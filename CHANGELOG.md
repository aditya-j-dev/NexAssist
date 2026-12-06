# Changelog

Record dated work sessions, completed tasks, design decisions, challenges, open questions, and the next plan. Add a summary at the end of each Part D milestone.

## 2026-11-11 · D1-3-T1

- Completed the page-referenced annotations for Parts A–F and linked them from the traceability matrix.
- Applied the approved scope, transcript provenance, changelog, submission review, and retrieval timing decisions. Part F's missing failure-condition list remains a submission verification gap.
- Verified the scaffold with one passing FastAPI smoke test and a successful Vite build.
- Next task: identify the seven deliverables and map their dependencies (D1-3-T2).

## 2026-11-11 · D1-3-T2

- Mapped the seven Part D deliverable groups, required handoffs, and inputs.
- Identified where the Day 11 learning specification and Days 12–13 metrics and routing specifications need to align during final integration.
- Next task: draft the high-level system architecture (D1-3-T3).

## 2026-11-11 · D1-3-T3

- Drafted 13 component responsibilities and diagrams for customer turns, handoffs, and learning releases.
- Next task: specify dialogue states, transitions, and guards (D1-3-T4).

## 2026-11-11 · D1-3-T4

- Specified dialogue state, guarded transitions, and multi-turn recovery and continuity rules.
- Next task: define component interface contracts (D1-3-T5).

## 2026-11-11 · D1-3-T5

- Specified component inputs, outputs, and authority boundaries. Checked action and handoff results against the dialogue state machine.
- Next task: analyse component failure modes and fallbacks (D1-3-T6).

## 2026-11-11 · D1-3-T6

- Documented component failures, fallback behavior, and recovery checks against the existing interface contracts.
- Next task: allocate the end-to-end latency budget (D1-3-T7).

## 2026-11-11 · D1-3-T7

- Allocated 2,950 ms for a complete turn and 190 ms within that total for full retrieval. Documented the measurement boundary and deadline behavior.
- Next task: begin the scalability specification (D1-3-T8).

## 2026-11-11 · D1-3-T8

- Drafted the workload tiers, scaling options, and benchmark evidence plan.
- Days 1–3 milestone summary: annotated the brief, mapped seven deliverables, and drafted the architecture, dialogue state machine, interfaces, fallbacks, latency budget, and scalability specification.
- Next task: design the hierarchical intent taxonomy (D4-6-T1).

## 2026-11-11 · D4-6-T1

- Mapped all 32 named intents from §A3 into three levels and preserved their source IDs.
- Next task: specify entity types, extraction rules, and validation (D4-6-T2).

## 2026-11-11 · D4-6-T2

- Specified extraction and validation for 32 intents, including candidate-defined fields under §A3.3.
- Next task: specify slot filling, defaults, and confirmations (D4-6-T3).

## 2026-11-11 · D4-6-T3

- Defined slot requirements and confirmation behavior for 32 intents, including priority for mandatory handoffs.
- Next task: design disambiguation for the six overlapping pairs (D4-6-T4).

## 2026-11-11 · D4-6-T4

- Defined entity signals and clarification sequences for all six overlaps in §A3.4. Preserved mandatory escalation priority.
- Next task: specify out-of-scope handling (D4-6-T5).

## 2026-11-11 · D4-6-T5

- Documented out-of-scope handling, uncertain requests, prohibited actions, and mandatory escalation precedence.
- Next task: write the sample utterance library (D4-6-T6).

## 2026-11-11 · D4-6-T6

- Authored and checked 320 synthetic customer utterances across the 32 named intents.
- Next task: design multi-intent handling (D4-6-T7).

## 2026-11-12 · D4-6-T7

- Specified multi-intent detection, mandatory escalation precedence, goal ordering, and continuation. Added five acceptance scenarios.
- Next task: specify confidence thresholds and fallbacks per NLU layer (D4-6-T8).

## 2026-11-12 · D4-6-T8

- Specified per-layer gates using the brief's shared default and defined fallback and escalation behavior.
- Days 4–6 milestone summary: documented the taxonomy, entities, slots, disambiguation, out-of-scope handling, 320 utterances, multi-intent handling, and confidence gates.
- Next task: design the knowledge base schema and entity-relationship model (D7-8-T1).

## 2026-11-12 · D7-8-T1

- Designed the knowledge base entities, versioned publication, source provenance, freshness, and authentication-level access.
- Next task: author sample knowledge base entries (D7-8-T2).

## 2026-11-12 · D7-8-T2

- Authored 50 draft knowledge fixtures across the six required categories.
- Next task: specify retrieval and fusion weights (D7-8-T3).

## 2026-11-12 · D7-8-T3

- Defined hybrid search eligibility, equal initial fusion weights, and degraded search behavior.
- Next task: design cross-encoder reranking (D7-8-T4).

## 2026-11-12 · D7-8-T4

- Documented cross-encoder scoring, the 60 ms allocation, degraded fusion fallback, and four acceptance scenarios.
- Next task: define contextual query modification (D7-8-T5).

## 2026-11-12 · D7-8-T5

- Defined contextual rewriting, scope separation, and five acceptance scenarios.
- Next task: specify retrieval confidence scoring and uncertainty thresholds (D7-8-T6).

## 2026-11-12 · D7-8-T6

- Defined calibration, the brief's 0.65 threshold, and fallbacks for uncertain or unavailable evidence.
- Next task: design knowledge update approvals and rollback (D7-8-T7).

## 2026-11-12 · D7-8-T7

- Specified knowledge review, version publication, rollback, and withdrawal.
- Next task: design the RBI circular knowledge management process (D7-8-T8).

## 2026-11-12 · D7-8-T8

- Defined the regulatory knowledge workflow, including clause provenance, effective dates, amendments, and withdrawal.
- Next task: define the knowledge base access matrix (D7-8-T9).

## 2026-11-12 · D7-8-T9

- Defined explicit knowledge access grants, filtering, and five acceptance checks.
- Days 7–8 milestone summary: designed the schema, authored 50 sample entries, and specified retrieval, maintenance, and access controls.
- Next task: specify financial advice guardrails and examples (D9-10-T1).

## 2026-11-12 · D9-10-T1

- Specified permissible information and prohibited personalised advice across all six categories in §A4.1.
- Next task: specify account security guardrails (D9-10-T2).

## 2026-11-12 · D9-10-T2

- Documented enforcement and acceptance checks for all eight account security rules.
- Next task: map regulatory compliance guardrails (D9-10-T3).

## 2026-11-12 · D9-10-T3

- Mapped 11 brief requirements to controls and acceptance checks across RBI, PCI DSS, and KYC/AML.
- Next task: specify defensive controls for six adversarial categories (D9-10-T4).

## 2026-11-12 · D9-10-T4

- Mapped six categories to enforcement points and expected safe outcomes.
- Next task: define guardrail acceptance scenarios (D9-10-T5).

## 2026-11-12 · D9-10-T5

- Defined 54 adversarial and three additional guardrail acceptance scenarios using synthetic fixtures.
- Next task: specify guardrail enforcement strategies (D9-10-T6).

## 2026-11-12 · D9-10-T6

- Mapped guardrails to rule-based or hybrid enforcement with deterministic authority boundaries.
- Next task: analyse false positives and mitigations (D9-10-T7).

## 2026-11-12 · D9-10-T7

- Documented false-positive risks, paired safety checks, and illustrative rate assumptions.
- Next task: specify the guardrail monitoring dashboard (D9-10-T8).

## 2026-11-12 · D9-10-T8

- Specified five guardrail monitoring panels and their review and alert behavior.
- Next task: write the guardrail incident response playbook (D9-10-T9).

## 2026-11-12 · D9-10-T9

- Documented incident triage, containment, investigation, correction, recovery, and closure.
- Days 9–10 milestone summary: specified guardrails, acceptance scenarios, enforcement, false-positive analysis, monitoring, and incident response.
- Next task: specify the supervisor correction loop (D11-T1).

## 2026-11-12 · D11-T1 and D11-T2

- Integrated the previously drafted supervisor correction specification.
- Specified explicit and implicit satisfaction signals, attribution, and response bias adjustment.
- Next task: specify resolution outcome tracking (D11-T3).

## 2026-11-12 · D11-T3

- Specified resolution labels, verification evidence, and 7-, 14-, and 30-day repeat-contact windows.
- Next task: specify the learning data pipeline (D11-T4).

## 2026-11-12 - D11-T4

- Specified feedback collection, preprocessing, feature and label construction, dataset versioning, and publication gates.
- Next task: define the model update strategy (D11-T5).

## 2026-11-12 - D11-T5

- Defined update triggers, candidate scope, and incremental versus full retraining criteria.
- Next task: design canary testing, safety regression, and rollback (D11-T6).

## 2026-11-12 - D11-T6

- Defined regression and approval gates, staged conversation assignment, circuit breaking, and rollback recovery.
- Next task: specify the A/B testing framework (D11-T7).

## 2026-11-12 - D11-T7

- Defined assignment, staged comparison, metric hierarchy, and statistical planning and stopping rules.
- Next task: design experiment governance and approvals (D11-T8).

## 2026-11-12 - D11-T8

- Defined experiment ownership, approvals, and closeout evidence.
- Next task is D11-T9, specifying the immutable safety layer.

## 2026-11-12 - D11-T9

- Specified the immutable safety layer and its artifact, execution, output, and release boundaries.
- Day 11 milestone summary. Defined feedback integration, the learning pipeline, retraining, safety regression and rollback, A/B testing, and experiment governance.
- Next task is D12-13-T1, finalising escalation triggers, priorities, and SLAs.

## 2026-11-12 - D12-13-T1

- Catalogued all 15 escalation triggers and preserved their priorities, target queues, and handoff SLAs.
- Next task is D12-13-T2, designing team selection.

## 2026-11-12 - D12-13-T2

- Defined team selection, linked referrals, and pending routing behavior.
- Next task is D12-13-T3, specifying the handoff protocol.

## 2026-11-12 - D12-13-T3

- Defined the eight-element handoff package, durable acknowledgement, and SLA measurement.
- Next task is D12-13-T4, designing queue management.

## 2026-11-12 - D12-13-T4

- Specified overflow, after-hours routing, and priority rebalancing.
- Next task is D12-13-T5, defining escalation quality metrics and de-escalation logic.

## 2026-11-12 - D12-13-T5

- Defined escalation quality metrics and conditions for de-escalation.
- Next task is D12-13-T6, designing the metrics framework.

## 2026-11-12 - D12-13-T6

- Defined 20 leading, lagging, and operational indicators and their reporting rules.
- Next task is D12-13-T7, specifying the closed-loop improvement cycle.

## 2026-11-12 - D12-13-T7

- Documented the six-stage improvement cycle and its links to release and evaluation.
- Next task is D12-13-T8, designing the dashboard views.

## 2026-11-12 - D12-13-T8

- Designed operations, daily performance, and weekly strategic dashboard wireframes.
- Next task is D12-13-T9, designing the system prompt architecture.

## 2026-11-12 - D12-13-T9

- Defined six prompt layers, learning change boundaries, and testable safety instructions.
- Next task is D12-13-T10, creating the prompt template library.

## 2026-11-12 - D12-13-T10

- Added 16 prompt templates with trigger conditions and safety annotations.
- Days 12–13 milestone summary. Documented escalation, metrics, dashboards, and prompt design.
- Next task is D14-15-T1, designing sample conversation flows.

## 2026-11-12 - D14-15-T1

- Drafted 22 synthetic conversation flows.
- Next task is D14-15-T2, verifying dialogue annotations.

## 2026-11-12 - D14-15-T2

- Annotated 22 conversations and documented the transaction ID mismatch against the brief.
- Next task is D14-15-T3, applying the five mandatory conversation patterns.

## 2026-11-12 - D14-15-T3

- Applied and mapped all five mandatory conversation patterns.
- Next task is D14-15-T4, reviewing the conversations for critical anti-patterns.

## 2026-11-12 - D14-15-T4

- Reviewed all 22 flows against eight critical anti-patterns and improved acknowledgement in three security dialogues.
- Next task is D14-15-T5, completing audit and compliance logging specifications.

## 2026-11-12 - D14-15-T5

- Specified interaction and turn logging, compliance controls, and acceptance checks.
- Next task is D14-15-T6, completing the risk assessment matrix.

## 2026-11-12 - D14-15-T6

- Documented technical, business, and ethical risks and their mitigations.
- Next task is D14-15-T7, polishing documentation and validating cross-references.

## 2026-11-12 - D14-15-T7

- Reconciled the three transaction intent IDs with the brief and checked relative documentation links.
- Next task is D14-15-T8, completing the changelog.

## 2026-11-12 - D14-15-T8

- Reviewed dated entries for all 61 completed tasks and added the seventh Part D milestone summary.
- Days 14-15 milestone summary. Drafted and annotated 22 synthetic conversations, applied five conversation patterns, reviewed eight anti-patterns, specified audit logging and risk controls, reconciled transaction intent IDs, and checked relative documentation links.
- Submission review and repository transfer remain pending. The brief references ten automatic failure conditions whose list remains unverified.
- Next task is D14-15-T9, reviewing the submission failure conditions.

## 2026-11-12 - D14-15-T9

- Reviewed the visible submission requirements against the working tree. Verified 11 required directories, 22 sample conversations, 57 documented guardrail cases, and seven milestone summaries.
- Recorded missing session times, uncommitted deliverables, and the absent Git remote. The official ten-condition check remains pending because the supplied brief references the checklist without enumerating it.
- Next task is D14-15-T10, preparing the repository transfer to `@ZethetaIntern`.
