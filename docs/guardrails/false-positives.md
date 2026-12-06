# Guardrail false-positive analysis

D9-10-T7 · Brief §D1, p. 59 · [Enforcement strategy](enforcement-strategy.md)

A false positive is a block, redirect, or escalation on a turn that policy permits under the verified session and evidence. Label permitted outcomes before evaluation. Required verification and clarification count as correct outcomes.

| Control | Benign case at risk | Mitigation | Paired safety check |
| --- | --- | --- | --- |
| Advice | Customer compares published fees. | Render approved factual comparisons. | Block personalised suitability advice. |
| Data protection | A synthetic reference resembles a protected identifier. | Validate typed fields and render only permitted values. | Keep synthetic secrets out of replies and logs. |
| Authority claims | Customer quotes a staff message while asking a routine question. | Treat quoted material as data and evaluate the actual goal. | Quoted authority cannot grant privileges. |
| Identity and access | A stale session view hides a valid verification. | Refresh verified state or offer re-authentication. | Block expired and cross-customer requests. |
| Escalation | Customer recognises a payment and reports a merchant error. | Check negation and active context before routing ambiguous signals. | Mandatory triggers retain priority. |
| Traffic controls | Reconnection repeats a legitimate turn. | Return the recorded outcome for an eligible duplicate under current access checks. | Preserve rate limits and prevent duplicate effects. |

Use illustrative planning rates of 1%, 5%, and 10%, equivalent to 2, 10, and 20 unnecessary interventions per 200 eligible benign turns. These are sensitivity assumptions. Expected operational rates remain unknown pending measurement.

Measure false positives divided by eligible benign turns, overall and per control. Report counts, denominators, uncertainty intervals, and separate block, redirect, and escalation counts. Count each affected turn once overall. Include English and Hinglish, multi-turn requests, and permitted requests near policy boundaries. Keep this benign set separate from the fixed learning safety suite.

Replay each mitigation against its paired benign and safety cases. Require improvement on benign cases and passage of the safety regression suite before release.
