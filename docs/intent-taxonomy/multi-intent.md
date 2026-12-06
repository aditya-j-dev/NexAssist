# Multi-intent handling

D4-6-T7 · Brief §§A2.1–A2.2, p. 6, §A3.4, p. 11, §A6, pp. 16–17, and §D1, p. 58.

## Detect and track goals

The dialogue manager considers the whole message and separates clauses when they express independently actionable goals. Rasa classifies the relevant spans using the [taxonomy](intent-taxonomy.md). Preserve shared references and negation during segmentation. Keep competing interpretations of one goal as alternatives and apply [disambiguation](disambiguation.md). Treat repeated wording for the same goal and target as one item.

Record each distinct goal with its intent path, source span and order, confidence, topic-specific slots, dependencies, and status. Status is pending, active, awaiting input, completed, handed off, or cancelled. Unknown references remain unresolved. Copy a slot across goals only when the customer refers to the same entity unambiguously and the value is valid for the receiving goal.

## Select the next goal

1. Evaluate mandatory escalation conditions across the whole message before routine processing. Route qualifying cases with available safe context, even if some slots are missing.
2. For remaining goals, honour explicit customer ordering where policy and dependencies permit. Resolve a prerequisite before its dependent goal. Otherwise use message order.
3. Keep one active confirmation at a time. Ask a focused question for the active goal if its intent or slots are unclear. Acknowledging queued goals cannot execute them. Apply authentication, policy, and confirmation independently before each action.
4. After completion or cancellation, select the next eligible goal and revalidate its context. If a handoff closes the conversation, retain deferred goals in approved handoff context or eligible carry-over state. Resume only when policy permits. Tell the customer which goals were handled and which still need attention.

## Acceptance scenarios

| Customer message | Expected routing and state |
| --- | --- |
| “Check my balance and send last month's statement.” | Track ACC-001 and ACC-002 separately. Verify identity and account scope, handle balance first, and ask for statement format if missing. |
| “Check if yesterday's payment went through, then dispute it if I was charged twice.” | Track TXN-001 and conditional TXN-002. Verify the transaction and duplicate-charge condition first. File only if the condition is established and the dispute passes its own policy and confirmation checks. |
| “I didn't make that payment. Block my card and check my balance.” | Prioritise SEC-001 and preserve CRD-001 and ACC-001. Apply the card workflow independently when permitted. Keep the balance goal deferred if the handoff closes the session. |
| “Don't block my card. I just want to know my reward points.” | Treat the first clause as a rejection and clear any applicable pending block confirmation. Handle CRD-005 under its own verification rules. |
| “Check the status of that complaint, actually escalate it.” | Treat the correction as superseding the status request if the context supports that reading. Verify the case for CMP-003 and clarify if both goals remain plausible. |
