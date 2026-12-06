# Component interface contracts

D1-3-T5 | Part D §D1, p. 57 | [Architecture](system-architecture.md) | [Dialogue state machine](dialogue-state-machine.md)

These logical contracts describe the data passed between components. The architecture IDs identify the owner of each operation. All banking records and actions in the prototype are synthetic.

| ID | Operation and caller | Input | Output |
| --- | --- | --- | --- |
| C01 | Customer chat sends a turn to C02 and displays the result | Conversation reference, client-generated turn ID, message or explicit confirmation tied to a pending-action reference | Rendered reply, clarification, confirmation prompt, or handoff status. CSAT submission contains a rating and conversation reference. |
| C02 | Gateway admits a turn and invokes C03 | Session credential, conversation reference, turn ID, and request payload from C01 | Validated turn with server-verified identity and authentication level, or a typed rejection. Returns C03's approved result to C01. |
| C03 | Dialogue manager processes the turn | Validated turn and current conversation snapshot from C05 | Approved reply with next state and revision, or a typed conflict, pending outcome, or handoff status. |
| C04 | Rasa NLU analyses a message for C03 | Message and minimal relevant topic context | Ranked intent paths with confidence per hierarchy level, candidate entity spans, and multi-intent or out-of-scope indicators. Entities remain candidates until validated. |
| C05 | State store loads or saves on behalf of C03 | Session reference and caller scope for reads. Expected revision, turn ID, and next state for writes. | State snapshot and revision, committed new revision, duplicate turn outcome, revision conflict, or unavailable status. |
| C06 | Retrieval returns evidence to C03 | Query, validated topic and slots, and server-derived authentication scope | Ranked approved passages with source IDs, versions, scores, and confidence status, or an explicit empty or unavailable result. |
| C07 | Response generator drafts for C03 | Approved evidence, safe context, selected response policy, and verified action or handoff outcome when applicable | Draft text, evidence references, and template or provider metadata, or a typed failure for fallback. |
| C08 | Guardrails check a proposal before action or delivery | Proposed action or draft, verified identity and scope, validated slots, confirmation record, and evidence where applicable | Permit, block, clarify, or escalate, with a policy version and reason code. An action permit binds the exact action, arguments, identity, and execution reference. |
| C09 | Mock adapter executes an authorised operation | Synthetic record reference, validated operation and arguments, bound policy permit, and stable execution reference | Known success or rejection, prior result for a duplicate, or unknown outcome. Return safe result fields and execution reference. |
| C10 | Escalation service accepts a handoff from C03 and routes it to C11 | Trigger, safe handoff context, conversation reference, and stable handoff reference | Case reference, priority, assigned team, SLA, and actual status. RabbitMQ delivery uses a case reference and deduplication key. |
| C11 | Supervisor workspace reads cases and submits corrections or outcomes | Verified staff scope, case or review reference, and correction or outcome when submitted | Authorised case and metrics view, or receipt with record reference and status. |
| C12 | Learning pipeline evaluates an eligible candidate | Versioned feedback derived from corrections, CSAT, and outcomes, candidate version, fixed safety suite, and approval evidence for promotion | MLflow run reference, comparison and safety results, and candidate state such as rejected, eligible, staged, promoted, or rolled back. |
| C13 | Audit and feedback store records and exposes scoped events | Interaction and turn IDs, safe event fields, policy decisions, CSAT, corrections, outcomes, and actor scope | Durable event reference or typed write failure. Scoped reads return authorised records or versioned evaluation inputs. |

## Cross-component rules

- **Identity and data handling.** The gateway derives identity and authentication from verified session data. Client-provided slots, model output, and retrieved content carry no authority. Downstream callers pass only the context each operation needs. Use safe references for sensitive values in audit and handoff records.
- **State and retries.** Use the conversation ID, turn ID, and expected revision to detect duplicates and stale updates. An authorised action or handoff uses its stable reference on retries. Resolve an uncertain outcome against that reference before considering another attempt.
- **Policy and delivery.** Check the action permit before mock execution and evaluate every final message before delivery. Unknown or unavailable outcomes stay explicit. A handoff response reflects the case status returned by C10.
- **Learning boundary.** Candidate updates apply only to eligible artifacts. Promotion consumes recorded evaluation and approval evidence. The runtime safety policy is outside the learning pipeline's write scope (§A5.4, p. 15).
