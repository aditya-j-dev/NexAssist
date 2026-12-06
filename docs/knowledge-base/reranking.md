# Cross-encoder reranking

D7-8-T4 · Brief §A2.3, p. 7 and §D1, p. 58 · [Fusion](retrieval-fusion.md) · [Latency budget](../architecture/latency-budget.md)

After hybrid fusion, take a bounded prefix of the eligible passage list. For each candidate, pass the prepared query and approved passage together to a cross-encoder. Joint scoring lets it assess whether the passage answers the specific question. Batch pairs within a request and retain passage ID, version, source, and fusion rank. An empty list returns an empty result without inference.

Order candidates by descending relevance score, then fusion rank, then passage ID. Return the ordered candidates, raw scores, model revision, and reranking status. Confidence calibration and uncertainty thresholds belong to D7-8-T6. Treat model scores as ranking signals. Downstream policy still checks evidence and access before responding.

## Deadline and degraded behavior

- Include queue wait, tokenisation, inference, and sorting in the existing **60 ms** reranking allocation. Apply the earlier of that deadline and the remaining turn deadline after reserving time for downstream steps.
- Keep candidate depth and input length bounded. Select limits using held-out queries and latency measurements on the prototype host. Include English and Hinglish in the evaluation.
- On timeout, model unavailability, or malformed scores, discard the partial batch. Return the original eligible fusion order marked degraded, without cross-encoder scores. Use the confidence fallback before using degraded evidence. When evidence cannot be established, clarify or use the applicable safe fallback.
- Keep the eligibility constraints from the fusion stage. Reranking may reorder or drop candidates. It cannot introduce a passage from another version or access scope.

## Acceptance checks

| Scenario | Expected result |
| --- | --- |
| Similar wording, different goal | For a failed UPI payment query, a failure procedure can move above a general payment status passage when it is more relevant. |
| Equal scores | Fusion order is preserved, with passage ID as the final tie-breaker. |
| Empty or restricted candidates | Empty input bypasses inference. Restricted passages never reach the model. |
| Timeout or incomplete batch | Eligible fusion order is returned with a degraded status and no partial reranker scores. |

Compare fusion-only and reranked results on held-out relevance judgements using nDCG at a fixed cutoff. Report stage timings and the complete retrieval p95 alongside fallback rates. The full retrieval target remains below 200 ms at p95. Model selection and candidate depth remain subject to benchmark results.
