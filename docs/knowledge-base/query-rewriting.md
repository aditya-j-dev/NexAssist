# Contextual retrieval queries

D7-8-T5 · Brief §A2.3, p. 7 and §D1, p. 58 · [Fusion](retrieval-fusion.md) · [Dialogue state](../architecture/dialogue-state-machine.md)

Build one query per active goal from the current message, its accepted intent, and relevant validated slots. Use deterministic rewriting to preserve the request and keep preparation within the existing 45 ms allocation shared with query embedding.

1. Isolate the span for the active goal. Preserve negation, product names, payment rails, and qualifiers such as tenure. Use approved aliases to normalise supported terms without changing meaning.
2. Resolve a pronoun or omitted detail from active or eligible carried-over context only when the reference is unique, current, and relevant to this goal. A correction supersedes the earlier value. Exclude suspended or unrelated topics.
3. Add only policy-search attributes such as product type, payment rail, or tenure. Remove credentials and customer-specific identifiers from the search text and logs. Use the authorised mock banking workflow for customer-record lookups.
4. Pass the same prepared meaning to both search branches. Pass server-verified authentication scope separately for eligibility filtering. Query text and inferred context cannot increase access.
5. If rewriting is unavailable, use the sanitised original span when it stands on its own. If a missing reference changes which policy applies, clarify before retrieval. If safe text or verified scope cannot be established, return a typed fallback to the dialogue manager.

| Customer message and context | Expected result |
| --- | --- |
| “What about two years?” after asking about FD rates | Search for two-year FD rates using the active product context. |
| “Actually RD, not FD. What are the rates?” | Search for RD rates without retaining the superseded FD constraint. |
| “What is its replacement policy?” with two plausible card references | Clarify which card product the customer means if the policy depends on it. |
| “UPI fail ho gaya” with a payment reference in the same turn | Search for the failed UPI payment procedure without including the customer-specific reference. |
| “How do I get a statement, and what is the FD rate?” | Prepare separate queries for statement procedure and deposit rates as each goal becomes active. |

Benchmark preparation and embedding together. Evaluate rewrite correctness against these scenarios and held-out English and Hinglish queries. Record the rewrite outcome and elapsed time using safe metadata.
