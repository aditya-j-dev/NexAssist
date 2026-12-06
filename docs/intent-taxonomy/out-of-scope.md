# Out-of-scope handling

D4-6-T5 · Brief §A2.2, p. 6, §§A4.1–A4.2, p. 12, §A6, pp. 16–17, and §D1, p. 58.

Rasa supplies intent candidates and an out-of-scope signal. The dialogue manager evaluates that signal alongside the active topic, the stated goal, and the applicable policy. Check mandatory escalation triggers first, including when classification is uncertain. An unrelated request leaves verified context intact and cannot confirm a pending action. A material change or a topic switch invalidates pending approval under the [dialogue state machine](../architecture/dialogue-state-machine.md).

| Situation | Handling | Example customer reply |
| --- | --- | --- |
| Clearly unrelated to NexBank | Explain the support boundary and offer relevant NexBank topics. | “I can help with NexBank accounts, payments, cards, and complaints.” |
| Banking-related request outside supported services | Explain the boundary. Point to an approved support channel when one exists. | “I can help check a NexBank payment. For another bank’s account balance, use that bank’s official app or support channel.” |
| Ambiguous wording or an unclear reference | Ask one focused question using the active context. If it stays unclear, offer supported topics or the applicable handoff. | “Are you asking about a payment or an existing complaint?” |
| Supported goal with a prohibited action or response | Keep the identified goal and apply its guardrail. Offer approved information or the applicable handoff. | “I can explain the published investment options and their terms. For a recommendation based on your circumstances, speak with a qualified adviser.” |
| Mandatory escalation signal | Follow §A6 routing with the available safe context. Communicate the actual handoff status. | For suspected unauthorised activity, follow the fraud workflow and report whether a case was accepted. |

A low confidence score alone calls for uncertainty handling. Numeric gates belong to D4-6-T8. Record the selected outcome and safe reason code with the turn reference. All customer replies pass the existing output policy.
