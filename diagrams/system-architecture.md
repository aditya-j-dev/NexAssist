# NexAssist system diagram

[Component responsibilities](../docs/architecture/system-architecture.md)

## Customer turn

```mermaid
flowchart TD
    Chat["Customer chat"] -->|Turn| API["FastAPI gateway"]
    API --> DM["Dialogue manager"]
    DM <-->|Session state| State["Redis and PostgreSQL"]
    DM <-->|Intent and entities| NLU["Rasa NLU"]
    DM <-->|Approved evidence| KB["Knowledge retrieval"]
    DM <-->|Draft or template| Response["Response generation"]
    DM -->|Proposed action or reply| Guard["Deterministic guardrails"]
    Guard -->|Approved action| Mock["Mock banking adapter"]
    Mock -->|Action result| DM
    Guard -->|Approved reply| API
    API -->|Reply| Chat
    Guard -->|Handoff| Esc["Escalation service"]
    Esc -->|Case and queue delivery| Review["Supervisor workspace"]
```

## Feedback and release

```mermaid
flowchart TD
    Chat["Customer CSAT"] --> Records["Audit and feedback records"]
    Review["Supervisor corrections and outcomes"] --> Records
    Records --> Learn["Learning and evaluation"]
    Learn --> Gate["Safety tests and approval"]
    Gate -->|Pass| Release["Staged release"]
    Gate -->|Fail| Active["Active version"]
    Release -->|Safety regression| Active
    Release -->|Validated| Candidate["Approved candidate"]
```
