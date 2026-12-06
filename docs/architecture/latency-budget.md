# End-to-end latency budget

D1-3-T7 · Brief p. 1, §A2.3, and §D1 pp. 57–58 · [Component contracts](component-contracts.md)

These are provisional engineering allocations for the approved local prototype. Measure a turn from client submission through receipt of the complete policy-checked reply or handoff acknowledgement. Customer time spent answering a clarification or completing verification belongs to the next turn. Human queue wait is tracked under escalation SLAs.

| Stage | Components | Allocation (ms) |
| --- | --- | ---: |
| Client, transport, gateway validation | C01, C02 | 180 |
| State read and dialogue orchestration | C03, C05 | 170 |
| Intent classification and extraction | C04 | 240 |
| Full knowledge retrieval | C06 | 190 |
| Action and response policy checks combined | C08 | 100 |
| Mock operation or durable handoff acknowledgement | C09, C10 | 250 |
| Draft generation or approved template | C07 | 1400 |
| State commit and required audit writes | C05, C13 | 220 |
| Scheduling and contention reserve | Shared | 200 |
| **Total** | | **2950** |

The table sums the synchronous stages conservatively. Routes can skip unused stages. RabbitMQ delivery, supervisor review (C11), and learning (C12) run outside the response path. The handoff reply describes the durable case status available at response time.

## Retrieval allocation

| Stage | Allocation (ms) |
| --- | ---: |
| Contextual query preparation and query embedding | 45 |
| Authorisation filters, hybrid search, and fusion | 70 |
| Cross-encoder reranking | 60 |
| Confidence scoring and result assembly | 15 |
| **Total** | **190** |

## Deadline and benchmark checks

- Reserve time for output validation and required writes before calling Gemini. If generation exceeds its budget, use the applicable approved fallback and check it before delivery. A deadline never bypasses safety or confirms an unknown action.
- Measure client-side turn latency and server-side full retrieval latency directly. Stage timings help locate delays. Adding stage percentiles cannot establish a request percentile.
- Use k6 for the repeatable workload. Report p50, p95, p99, sample counts, concurrency, corpus size, cache conditions, error rate, and fallback rate. Report generation, mock-action, and handoff routes so fast fallbacks cannot hide slow normal replies.
- Compare full retrieval p95 with the approved threshold of strictly below 200 ms. Compare complete turn timings with the brief's three-second target and report deadline misses. Results remain pending until the prototype runs under load.
