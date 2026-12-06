# NexBank brief annotations

D1-3-T1 | [Source brief](https://chatgpt.com/library?file_id=libfile_b32b9c5d7e4881918480c4e287965d60&account_id=personal) | PDF page numbers below.

## Part A — Training and technical requirements

- **A-01 · §§A1.1–A1.4, pp. 3–5.** Design for 2.7 million customers and approximately 18,000 interactions a day. Compare against the legacy baseline. Treat the 60% first-line support goal and 4.5/5 CSAT as business targets. Record the Customer Experience Board's experience goals and the Risk Committee's safety and oversight needs.
- **A-02 · §§A2.1–A2.4, pp. 6–8, and p. 1.** Define multi-turn state, layered NLU, dynamic knowledge retrieval, and response generation. Document what the system carries forward between turns and how it responds when a component cannot return a reliable result.
- **A-03 · §§A3.1–A3.4, pp. 9–11.** Cover account, payment, card, product, complaint, and security intents. Use three hierarchy levels, at least 25 intents, defined entities and slots, and explicit treatment of the six overlapping intent pairs. Part D also calls for at least ten utterances per intent, multi-intent handling, and confidence fallbacks.
- **A-04 · §§A4.1–A4.4, pp. 12–14.** Specify the boundaries for financial advice, all eight account security rules, regulatory mappings, and defensive coverage for six adversarial categories. Capture the expected safe behavior for each test case.
- **A-05 · §§A5.1–A5.4, p. 15.** Integrate supervisor corrections, CSAT, and verified resolution outcomes. Track repeat contact at 7, 14, and 30 days. Gate updates with a fixed suite of at least 200 safety cases, approval for safety-critical components, post-release monitoring, and automatic rollback. Roll out in stages of 1%, 5%, 25%, and 100%. The learning pipeline must preserve the immutable rule layer.
- **A-06 · §A6, pp. 16–17.** Use all 15 escalation conditions defined in the detailed specification. Record priority, SLA, routing, and handoff requirements.
- **A-07 · §§A7–A8, pp. 18–22.** Use the learning resources as design references. Define leading, lagging, and operational metrics and the improvement cycle. Design views for real-time operations, daily performance, and weekly strategy.
- **A-08 · §A9, pp. 23–26.** Apply the five mandatory conversation patterns and tone guidelines. Check sample conversations for all eight anti-patterns.
- **A-09 · §§A10–A11, pp. 27–32.** Specify interaction and turn audit schemas and logging controls. Assess technical, business, and ethical risks.
- **A-10 · §§A12–A13, pp. 33–36.** Define a six-layer prompt, configuration, and immutability boundaries. Use the simulated product catalogue and personas as scenario inputs.

## Part B — Gamified simulation

- **B-01 · §§B1–B2, pp. 37–41.** Record the Campaign, Arena, and Sandbox modes and the seven Campaign challenges as evaluation context.
- **B-02 · §§B3–B4, pp. 42–47.** Preserve scoring dimensions, progression, badges, interaction data, scoring logic, and ranking criteria in the simulation design notes.

## Part C — Worked cases and conversation evidence

- **C-01 · pp. 48–56.** Use all six numbered cases as examples of expected detail. They cover authenticated balance enquiries, disputes escalating to fraud, guarded recommendations, defensive handling of untrusted inputs, complaint recovery, and Hinglish across sessions.
- **C-02 · p. 56.** Document at least 20 conversations in `simulations/` across intents, guardrails, escalations, sentiment, and edge cases. Annotate turns, intent classifications, extracted entities, guardrail activations, and decisions.

## Part D — Delivery milestones

| Milestone | PDF pages | Key evidence and acceptance checks |
| --- | --- | --- |
| Days 1–3 | 57 | Annotated brief, deliverable dependencies, architecture with at least eight components, state transitions and guards, interface contracts, failure analysis, response budget below three seconds, and 1×/10×/100× scale design. |
| Days 4–6 | 57–58 | Intent taxonomy, entity extraction, slot filling, six disambiguation pairs, out-of-scope and multi-intent handling, fallback thresholds, and ten utterances per intent. |
| Days 7–8 | 58 | KB schema, 50 sample entries minimum, query preparation, search and fusion, cross-encoder reranking, confidence, update approvals, rollback, RBI knowledge maintenance, and access by authentication level. |
| Days 9–10 | 58–59 | Financial and account guardrails, regulatory mapping, defensive controls, at least 50 adversarial safety cases, false-positive analysis, dashboard, and incident response. |
| Day 11 | 59 | Feedback inputs, versioned data, update strategy, immutable safety, regression and canary gates, rollback, and A/B governance. |
| Days 12–13 | 60 | Fifteen triggers, eight-element handoff, team routing, queue policies, escalation quality, three dashboards, six prompt layers, and at least 15 annotated templates. |
| Days 14–15 | 60–62 | At least 20 annotated flows, audit schemas, risk matrix, cross-reference checks, changelog, failure-condition review, and repository transfer. |

- **D-01 · §D1, pp. 57–61.** Follow the published milestone order and due dates.
- **D-02 · pp. 61–62.** Preserve the required root directories and keep dated changelog entries and seven milestone summaries.

## Part E — Tools and constraints

- **E-01 · §§E1–E4, pp. 63–65.** Track work in Git and GitHub with meaningful commits and keep submission documents in Markdown. Use design and prototyping recommendations as references.
- **E-02 · §E5, p. 66.** Specify feasible components, credible latency and scaling assumptions, reasonable infrastructure costs, and a swappable LLM provider.

## Part F — Submission assessment

- **F-01 · p. 67 and pp. 69–71.** Review evidence against the seven dimensions of the 1,000-point rubric and the appendix competency framework. Part D adds the transfer to `@ZethetaIntern` (p. 61).

## Source discrepancies and approved interpretations

- **Scope (pp. 1, 3).** Preserve the specification submission. The separate runnable prototype is an approved scope extension.
- **Transcript provenance (pp. 2–4).** Author 500 synthetic transcripts using the ten listed category counts and label them as project-generated.
- **Case count (pp. 48–56).** Use the six numbered examples. The minimum remains 20 candidate-authored flows.
- **Changelog (pp. 61–62).** Keep dated work entries and seven milestone summaries.
- **Submission review (pp. 61, 67).** Review visible requirements. The ten referenced automatic failure conditions remain unverified.
- **Retrieval timing (pp. 1, 58).** Apply the approved p95 target below 200 ms to query preparation, access filtering, search, reranking, and confidence scoring.
