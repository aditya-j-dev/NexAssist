# NLU confidence and fallback

D4-6-T8 · Brief §A2.2 p. 6, §A3.4 p. 11, §A6 pp. 16–17, §A12.3 p. 34, §D1 p. 58.

Use the brief's default intent confidence threshold of **0.70** at each layer initially. Section A12.3 specifies the default and configurable range of 0.50–0.95, with A/B testing required for changes. Applying the shared default at each layer is the initial design choice. Compare each score to the threshold for its own layer and accept equality.

| Layer | Gate | Fallback if the gate fails or evidence is ambiguous |
| --- | --- | --- |
| Primary domain | Domain score ≥ 0.70 | Ask which supported area the customer needs. If the goal is clearly unsupported, use [out-of-scope handling](out-of-scope.md). |
| Secondary family | Parent domain accepted and family score ≥ 0.70 | Keep the accepted domain and ask a focused question about the family. |
| Tertiary intent | Parent family accepted and leaf score ≥ 0.70 | Keep the accepted prefix and clarify the exact customer goal. Use the [overlap rules](disambiguation.md) where applicable. |

A score must be present, finite, and between zero and one. An absent or invalid score blocks automatic acceptance at its layer. Ties, conflicting evidence, and applicable pair-specific ambiguity trigger clarification even if a candidate clears its gate. Any additional numeric margin requires calibration before adoption. Evaluate each goal separately in [multi-intent turns](multi-intent.md). Classification cannot grant permission or substitute for verified slots.

## Escalation and measurement

- Evaluate mandatory routing signals before routine clarification. For ESC-003, count consecutive customer turns whose best score at the deepest evaluated layer for the unresolved active goal is strictly below 0.40. Use at most one observation per customer turn. A valid score of 0.40 or higher breaks the streak. A missing score or service error follows the NLU failure fallback and breaks the measurable streak. On the third consecutive qualifying turn, route P2 to General Support with the brief's under-ten-minute SLA. The score observation rule is a design interpretation of the turn-level trigger.
- Keep retrieval confidence separate. Its 0.65 default in §A12.3 applies to retrieved evidence.
- Evaluate on held-out synthetic turns with known intent paths, ambiguous pairs, unsupported inputs, and multi-intent messages. Report per-layer precision, recall, accepted coverage, and fallback rates. Include checks at 0.70, at 0.40, and across three consecutive sub-0.40 turns. Compare any proposed thresholds through A/B evaluation and the existing safety gate before release.
