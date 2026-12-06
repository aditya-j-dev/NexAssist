# Retrieval confidence

D7-8-T6 · Brief §A2.3, p. 7, §A12.3, p. 34, and §D1, p. 58 · [Reranking](reranking.md)

## Score the selected evidence

Use a versioned calibration mapping from the top cross-encoder score to the estimated probability that the top passage supports the prepared query. Fit a monotonic logistic mapping on labelled query–passage outcomes from the reranked pipeline. Label a passage sufficient only when it supports the requested policy answer. Split queries by scenario before fitting and keep a separate held-out evaluation set. Bind the calibrator to the reranker revision and input configuration. Raw scores and fusion ranks cannot substitute for the calibrated value.

Use **0.65** as the initial threshold, inclusive, per §A12.3. The brief allows 0.50–0.90 and requires A/B testing for threshold changes. Return the score when available, the evidence references, and the status and reason below.

| Condition | Status | Dialogue behavior |
| --- | --- | --- |
| Score ≥ 0.65 and evidence supports the answer without unresolved conflicts | Sufficient | Provide eligible evidence to response generation. Apply output policy before delivery. |
| Score < 0.65, or evidence is incomplete or conflicts | Uncertain | Acknowledge uncertainty. Clarify if a missing detail can resolve it. Otherwise use an approved fallback or applicable handoff. |
| No eligible passage | Empty | Follow the same clarification or fallback policy without asserting a KB answer. |
| Degraded search, missing or incompatible calibrator, or invalid scores | Unscored | Preserve eligible candidates for diagnostics. Use the approved fallback or applicable handoff. |
| Eligibility cannot be established or retrieval fails entirely | Unavailable | Return no evidence. Use an approved fallback or applicable handoff. |

A high score cannot override access, freshness, or source conflicts. Keep NLU confidence separate. Mandatory escalation still applies.

## Acceptance and measurement

Check scores immediately below, at, and above 0.65, plus empty results, conflicts, degraded ranking, and invalid scores. Report accepted coverage, precision among accepted queries, false acceptance on insufficient evidence, fallback rates, and calibration reliability on held-out queries. Measure scoring and assembly against the 15 ms allocation and full retrieval against p95 below 200 ms. The scoring method is a design choice. Calibration and latency remain to be measured.
