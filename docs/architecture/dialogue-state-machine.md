# Dialogue state machine

D1-3-T4 · PDF §A2.1 (p. 6), §A9 (pp. 23–26), and §D1 (p. 57) · Component C03 in the [system architecture](system-architecture.md).

## State schema

| Field | Contents and constraints |
| --- | --- |
| Session and revision | Conversation ID, customer reference when verified, turn ID, revision, and current machine state. Process turns against the expected revision to prevent two turns from consuming the same confirmation. |
| Intent | Current primary, secondary, and tertiary labels, confidence per layer, ranked alternatives, and pending intents for multi-intent messages. |
| Slots | Required and optional slots by active topic, with candidate value or safe reference, validation status, source turn, and confirmation status. |
| Context history | Configurable recent-turn buffer with a minimum configured capacity of 20 turns. Older context can be summarised into topic and verified facts. A summary cannot establish authorisation or confirmation. |
| Sentiment | Turn-indexed sentiment trajectory, available to the response and escalation policies. |
| Authentication | Server-verified level: anonymous, OTP-verified, biometric-verified, or full KYC. Check freshness and suitability for the specific action at execution. |
| Guardrail state | Latest policy outcome, active restrictions, and reason codes. Any unresolved block constrains the next action. |
| Escalation | Proximity score and reasons, triggered conditions, and case reference and handoff status when available. Mandatory triggers take precedence over score. |
| Continuity | Carry-over eligibility, prior session reference, suspended topics, and fields eligible to resume. Recheck identity and policy before restoring protected context. |
| Pending action | Action kind, target, validated arguments, origin turn, expected identity, confirmation status, and execution reference. A material change invalidates confirmation. |

## States and guarded transitions

| From | Event and guard | To | Policy action |
| --- | --- | --- | --- |
| Ready | Valid incoming turn with matching session and revision | Evaluate | Load state, classify, and validate context. |
| Evaluate | Mandatory handoff trigger is present | Handoff | Escalate or transfer through C10. |
| Evaluate | Intent or reference is ambiguous, or a required slot is missing | Clarify | Ask one targeted question and retain verified facts. |
| Clarify | A follow-up arrives | Evaluate | Reclassify with context. Check for a correction, new topic, or escalation trigger. |
| Evaluate | Required authentication is missing or stale | Authenticate | Ask the customer to complete the authorised verification flow. |
| Authenticate | Verification completes, fails, or is cancelled | Evaluate | Use the verified result. Apply the relevant retry, recovery, or escalation policy. |
| Evaluate | Critical action is eligible and awaits explicit confirmation | Confirm | Restate the exact target and action to be confirmed. |
| Confirm | Customer answers or changes topic | Evaluate | Bind approval to the unchanged pending action. Clear or invalidate it on rejection, conflicting data, or topic change. |
| Evaluate | Proposed action passes policy, auth, slot validation, and required confirmation checks | Execute | Submit the authorised mock action with a stable execution reference. |
| Execute | Mock action reports a known result | Respond | Use the verified result to draft the reply. |
| Execute | Outcome is uncertain or unavailable | Respond or Handoff | Hold or apologise and explain the next step. Check the execution reference before considering a retry. Escalate if required. |
| Evaluate | Policy allows an informational answer or recommendation with sufficient evidence | Respond | Use approved evidence or a constrained template. |
| Evaluate | Evidence is insufficient or the proposed behavior is blocked | Clarify, Respond, or Handoff | Apply the policy-defined clarification, safe fallback, or escalation. |
| Respond | Output passes the response guardrail | Ready or Closed | Deliver the response, record the turn, and close only when the case is resolved or the conversation ends. |
| Respond | Output is blocked | Respond or Handoff | Use a safe template that passes the output check or route to a human. |
| Handoff | Case creation confirmed | Closed | Communicate handoff status. Preserve the case reference for later status queries. |
| Handoff | Case creation pending or fails | Handoff | Report the actual status with an approved message. Resolve or retry against the same handoff reference. |

The dialogue manager uses explicit rules to choose among respond, clarify, confirm, escalate, transfer, hold, recommend, and apologise. It can proactively suggest an approved next step when context supports it. A suggestion still follows the same permissions and confirmation policy.

## Multi-turn rules

- Resolve references such as “the one from yesterday” only when the active topic and verified candidates identify a unique match. Ask for clarification when multiple candidates remain.
- On a topic switch, suspend the current topic with its verified slots and invalidate any pending confirmation. Re-evaluate policy before resuming it.
- Treat implicit intents as hypotheses. Apply escalation rules where a mandatory condition is present. Clarify when a choice between plausible intents affects the next action.
- On a contradiction, mark the disputed slots for revalidation, clear dependent confirmations, and ask a targeted correction question. On a misunderstanding, acknowledge the correction and continue with the corrected context.
- When history exceeds the configured window, retain recent turns and summarise older topic context. Protect action, authentication, and confirmation state in explicit fields.
