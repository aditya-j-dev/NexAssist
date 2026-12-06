# Hybrid retrieval and rank fusion

D7-8-T3 · Brief §A2.3, p. 7 and §D1, p. 58 · [KB schema](schema.md) · [Latency budget](../architecture/latency-budget.md)

The retriever receives a prepared query and server-verified authentication scope. Both search branches use the same eligible passages from a single database snapshot. A passage is eligible only if its version is published, approved, effective, fresh, and explicitly accessible at the verified authentication level. Unavailable eligibility data fails closed.

| Branch | Ranking signal | Initial fusion weight |
| --- | --- | ---: |
| Sparse | PostgreSQL full-text relevance over searchable passage text | 0.50 |
| Dense | pgvector cosine similarity over compatible query and passage embeddings | 0.50 |

Use weighted reciprocal rank fusion. For passage p, sum w/(60 + r) over the branches that returned p, where r is its one-based rank and w is the branch weight. A missing passage contributes zero for that branch. Deduplicate by passage ID before scoring. Break ties by passage ID in both branches and the fused list. Equal weights and the rank constant 60 are initial design settings. Rank fusion combines ordinal results without comparing incompatible raw scores. Candidate depth is a bounded setting to tune with retrieval evidence.

Send ranked passage IDs, approved content, version and source references, branch ranks, fusion scores, and branch health to the reranking stage. Fusion scores express rank and are not calibrated confidence. If one branch fails, use the available branch only when eligibility was verified, label the result degraded, and preserve downstream confidence checks. If both fail or no eligible passages match, return an explicit unavailable or empty result and use the dialogue fallback.

## Verification plan

- Check keyword-only and semantic-only hits, shared hits, stable tie ordering, and duplicate handling. A passage ranked first in both branches scores 1/61. One ranked first in only one branch scores 0.5/61.
- Include expired, unapproved, and access-restricted passages that would otherwise rank first. Verify that none reaches fusion.
- Compare the initial equal weights against each branch alone and candidate weight adjustments using held-out queries with relevance labels. Report recall at the candidate cutoff, rank quality, and observed latency. The existing search-and-fusion allocation is 70 ms within the full retrieval target of p95 below 200 ms.
