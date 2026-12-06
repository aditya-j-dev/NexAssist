# Supervisor correction loop

D11-T1 · Brief §A5.1, p. 15 and §D1, p. 59

## Sampling and workload

Queue interactions through random sampling, low-confidence selection, escalation, or complaint triggers. Deduplicate by interaction and retain all sampling reasons. Prioritise suspected safety issues. Use the brief's target of 50 reviews per supervisor per day for capacity planning. Show backlog age and reassign overdue reviews.

## Review and correction

Show authorised reviewers the redacted conversation, intent and confidence, relevant evidence, guardrail decision, and resolution. The reviewer records the affected turn, original and corrected labels or approved response, rationale, severity, reviewer ID, and timestamp. Preserve the original event. Require a second review for critical safety corrections and adjudicate disagreements before including disputed labels in training data. Report agreement as matching independent labels divided by double-reviewed items, with sample counts.

| Correction category | Propagation |
| --- | --- |
| Critical safety error | Notify the incident owner immediately and contain affected behavior. Send the correction to the safety regression backlog. |
| Moderate quality issue | Batch validated corrections daily for evaluation. |
| Minor style improvement | Batch validated corrections weekly. |
| False-positive escalation | Review against mandatory triggers before including it in the quality batch. |

Use stable correction IDs so retries produce one record. Forward validated corrections with their provenance to versioned evaluation inputs. Supervisor feedback cannot change active guardrails or bypass release approval and safety regression testing (§A5.4).

## Acceptance checks

- One interaction selected by multiple triggers appears once with all reasons.
- An unauthorised reviewer cannot access or submit a correction.
- Retried submission produces a single correction and retains the original event.
- Disagreement holds the label out of training until adjudication.
- A critical correction triggers immediate incident review without modifying active policy.
