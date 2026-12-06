# Scalability specification

D1-3-T8 · Brief p. 1, §D1 p. 57, and §E5 p. 66 · [Latency budget](latency-budget.md)

| Scale | Interactions/day | Average interactions/s | Design response |
| --- | ---: | ---: | --- |
| 1× | 18,000 | 0.2083 | Run the approved Compose prototype. Measure capacity, contention, and where queues grow. |
| 10× | 180,000 | 2.0833 | Evaluate separate scaling of stateless API and NLU replicas, bounded PostgreSQL connections, and additional escalation consumers when queue age increases. |
| 100× | 1,800,000 | 20.8333 | Evaluate independent scaling and workload isolation for online inference, retrieval, escalation, and offline evaluation. Assess whether database partitioning or read replicas are justified by measurements. Preserve authoritative reads for permission and current state. |

Daily interaction counts come from the brief baseline and the required scale multipliers. Average rates divide by 86,400 seconds. An interaction can contain multiple customer turns. For workload planning, peak turn rate equals average interaction rate × mean customer turns per interaction × peak-to-average factor. Measure the turn mix and record the peak factor as a benchmark input. Use separate route proportions for retrieval, generation, mock actions, and escalations.

## Bottlenecks and load controls

- **API, dialogue, and NLU:** Bound request concurrency and queues. Add replicas when CPU, queue time, or deadlines indicate saturation. Preserve revision checks and stable turn IDs across replicas.
- **Redis and PostgreSQL:** Bound connection pools, monitor cache misses and database wait times, and recover state from durable records. Keep state revisions and confirmations consistent under concurrent turns.
- **Retrieval and Gemini:** Measure embedding, search, reranking, and provider timings separately. Account for provider quota and inference concurrency. Apply the existing deadline and approved fallback when resources are exhausted. Keep access filters and guardrail checks in force.
- **Escalation and audit:** Track backlog depth and age by priority, preserve stable handoff references on redelivery, and verify durable case status before reporting acceptance. Monitor durable audit writes under load.
- **Learning and dashboards:** Isolate offline evaluation and reporting queries when they compete with customer traffic. Candidate promotion still requires the same fixed safety checks.

## Verification plan

Run synthetic multi-turn workloads with k6 against the local prototype when the components are available. Record hardware, concurrency, arrival rates, turn and route mix, cache conditions, provider mode, achieved throughput, p95 latency, errors, fallback rates, and escalation queue age. Compare full retrieval p95 against 200 ms and complete turns against three seconds. Report deadline misses and check for duplicate mock actions or cases under retry. Report where the local environment saturates. The 10× and 100× responses are design options pending evidence.
