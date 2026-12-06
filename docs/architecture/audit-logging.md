# Audit and compliance logging

D14-15-T5 · Brief §§A10.1–A10.3, pp. 27–29. This specification applies the brief to synthetic prototype data.

## Interaction schema

| Field | Type and meaning | Brief retention |
| --- | --- | --- |
| conversation_id | UUID session key | 7 years |
| customer_id | Pseudonymised UUID derived from a keyed hash | 7 years |
| channel | Enum of chat, voice, WhatsApp, app | 7 years |
| authentication_level | Enum recording highest verified level achieved | 7 years |
| primary_intent | String containing final classified intent | 7 years |
| resolution_status | Enum of resolved_ai, resolved_human, unresolved, escalated | 7 years |
| guardrails_activated | Array of guardrail IDs | 7 years |
| csat_score | Optional float bounded to 1–5 | 3 years |
| model_version | String identifying the serving model version | 7 years |
| turn_count | Nonnegative integer | 7 years |
| pii_detected | Boolean detection flag | 7 years |

## Turn schema

| Fields | Type and meaning |
| --- | --- |
| turn_id, conversation_id, speaker | Unique UUID, parent conversation UUID, and customer/agent/system enum |
| raw_message, agent_response | Encrypted message and delivered response after redaction |
| intent_classification | Object with label, confidence, and ranked alternatives |
| entities_extracted | Array of type, safe value or reference, confidence, and validation status |
| sentiment_score | Optional number from −1 to 1 |
| knowledge_items_retrieved, retrieval_confidence | Array of entry and version references, and optional confidence score |
| response_generation_method | Template, LLM, or hybrid enum when a response was generated |
| guardrails_checked, guardrails_triggered | Arrays of guardrail IDs |
| response_latency_ms | Optional nonnegative integer |
| action_taken | Respond, clarify, confirm, escalate, or authenticate when applicable |

Redact credentials and protected identifiers before persistence. Use stable event IDs to deduplicate retries and append corrections with actor, time, and prior reference. Retain policy version and safe outcome references to correlate protected actions and handoffs. The brief does not assign a separate retention period to turn logs. Confirm the approved period and deletion exceptions before configuring retention for real data.

## Compliance controls in the brief

| Area | Specification |
| --- | --- |
| Encryption | AES-256 at rest and TLS 1.3 in transit. Apply separate-key encryption to permitted retained PII fields and rotate keys quarterly through an HSM. |
| Access | Apply least privilege. Customer-facing staff see anonymised aggregates. Supervisors see detailed records only for assigned review conversations. Audit every log access with actor, scope, decision, and time. |
| Retention and deletion | Enforce field expiry automatically. Process deletion requests within 30 days under the brief. Track primary copies, backups, derived datasets, and model training inputs. Verify disposition before issuing a deletion certificate and record any unresolved copy. |
| Reporting | Prepare monthly AI interaction summaries for RBI, quarterly complaint analysis, and an annual accuracy, fairness, and safety audit. Track the 48-hour response target for ad hoc regulatory queries. |

## Acceptance checks

- Duplicate events produce one record and corrections preserve history.
- Redacted outputs contain no synthetic credential or full protected identifier.
- A supervisor outside the review queue is denied and the attempt is recorded.
- CSAT expires independently of the seven-year interaction fields.
- A deletion certificate requires verified disposition across copies and derived inputs.
