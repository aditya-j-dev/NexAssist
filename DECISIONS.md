# Decisions

## Brief and scope

- Submit the PDF-mandated specifications and build a separate runnable prototype using synthetic data and mocked banking APIs (§A1.1).
- Keep the seven published Part D milestones and handle one task at a time (§D1).
- Author 500 synthetic transcripts using the ten category counts and label their provenance (§A1.2).
- Keep dated work logs and seven milestone summaries (pp. 61–62).
- Verify the visible submission requirements. The ten referenced automatic failure conditions lack an explicit list in the brief (pp. 61, 67).
- Target p95 under 200 ms across the complete retrieval path, including query preparation, access filtering, search, reranking, and confidence scoring (pp. 1, 58).

## Prototype stack

| Layer | Approved choice | Rationale |
| --- | --- | --- |
| LLM | Gemini via a replaceable interface | Hosted inference with provider swappability (§E5). |
| NLU | Rasa Open Source with explicit validation and disambiguation rules | Supports classification and extraction while allowing explicit overlap handling (§A3). |
| Dialogue state | Redis and PostgreSQL | Fast active state with durable conversation records (§A2.1). |
| Retrieval | PostgreSQL full-text search and pgvector | Keep approved content, access metadata, and search data together (§D1, p. 58). |
| Backend | FastAPI | Python backend with typed contracts (§D1, p. 57). |
| UI | React and Vite | One frontend for chat and supervisor dashboards (§D1, p. 60). |
| Durable records | Reuse PostgreSQL | Keep related case, feedback, and audit updates transactional (§§A5, A6, A10). |
| Guardrails | Deterministic rules and constrained responses | Keep sensitive actions and output policy under testable application control (§§A4, A5.4). |
| Escalation | RabbitMQ and PostgreSQL | Broker delivery with durable case and SLA history (§A6). |
| Learning evaluation | MLflow | Compare versioned evaluation and safety results (§A5.4). |
| Simulation | Automated replay through FastAPI | Repeatable checks using synthetic fixtures and mock APIs (Parts B–C). |
| Testing | pytest, Playwright, and k6 | Cover service behavior, browser workflows, and measured load (§D1). |
| Deployment | Local Docker Compose | Reproduce runs locally and document hardware and workload (§E5). |
