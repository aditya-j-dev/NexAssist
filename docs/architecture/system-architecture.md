# NexAssist system architecture

D1-3-T3 | Part D §D1, p. 57 | [System diagram](../../diagrams/system-architecture.md)

See the [dialogue state machine](dialogue-state-machine.md) for component C03's state and transition policy.

See the [component contracts](component-contracts.md) for input, output, and authority boundaries.

See the [failure mode analysis](failure-modes.md) for fallback and recovery behavior.

NexAssist handles account queries, transaction disputes, product recommendations, and complaints for a fictional bank serving 18,000 daily interactions. The runnable prototype uses synthetic records and mocked banking APIs. The architecture preserves the approved stack and keeps safety rules outside the learning pipeline. (Brief p. 1 and §§A2, A4–A6)

| ID | Component | Responsibility |
| --- | --- | --- |
| C01 | Customer chat | React/Vite interface for conversation, clarification, confirmation, and handoff status. |
| C02 | FastAPI gateway | Validates incoming requests and supplies server-verified session identity to the dialogue manager. |
| C03 | Dialogue manager | Coordinates intent, slots, topic changes, and pending confirmations. Selects a proposed response, mock action, clarification, or handoff. |
| C04 | Rasa NLU | Classifies intents and extracts entities. Explicit rules validate slots and resolve documented overlaps. |
| C05 | Conversation state | Redis serves active state. PostgreSQL stores durable conversation records. |
| C06 | Knowledge retrieval | Searches approved knowledge using PostgreSQL full-text search and pgvector, filters by authentication level, and returns reranked evidence with confidence. |
| C07 | Response generation | Uses approved templates for sensitive responses and a replaceable Gemini adapter for eligible drafts grounded in retrieved evidence. |
| C08 | Deterministic guardrails | Check permissions, confirmation, and response policy. Reject unsafe drafts or actions and trigger the applicable fallback or escalation. |
| C09 | Mock banking adapter | Performs authorised reads and changes against synthetic fixtures after the guardrail check. Returns simulated outcomes for the next response. |
| C10 | Escalation service | Records cases and SLA history in PostgreSQL and uses RabbitMQ to deliver handoffs to workers. |
| C11 | Supervisor and metrics workspace | Shows queued cases and performance metrics, collects supervisor corrections, and records resolution outcomes. |
| C12 | Learning and evaluation | Combines corrections, CSAT, and resolution signals. Uses MLflow to track candidate results and requires regression, approval, staged release, and rollback gates. |
| C13 | Audit and feedback records | Persists interaction and turn events, policy decisions, CSAT, and resolution evidence in PostgreSQL for review and evaluation. |

The dialogue manager loads state before interpreting a turn, then combines Rasa output with validated context. Knowledge queries use server-verified authentication scope. Before a proposed mock action executes, the guardrails check authorisation and any required confirmation. Every outgoing response passes the output policy, including responses based on mock action results. An unclear request can prompt clarification. A qualifying safety or routing condition sends the case to human review.

The learning pipeline reads feedback and can propose changes to eligible artifacts. Promotion requires the fixed safety suite and approval process. Runtime safety rules stay under a separate application release path. (Brief §A5.4, p. 15)

The brief sets a response budget below three seconds and the approved benchmark applies p95 below 200 ms to the full retrieval path. These are design targets. Component budgets and measured results belong to later tasks. (Brief p. 1 and §D1, pp. 57–58)
