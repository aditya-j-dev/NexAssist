# Escalation triggers, priorities, and SLAs

D12-13-T1 · Brief §A6, pp. 16–17 and §D1, p. 60

| ID | Trigger | Priority | Target queue | Handoff SLA |
| --- | --- | --- | --- | --- |
| ESC-001 | Confirmed or suspected fraud | P0 | Fraud Investigation | <2 min |
| ESC-002 | Customer threatens legal action | P1 | Senior Resolution Mgr | <5 min |
| ESC-003 | Confidence <40% for at least three consecutive turns | P2 | General Support | <10 min |
| ESC-004 | Sentiment score below −0.7 for at least two turns | P1 | Customer Retention | <5 min |
| ESC-005 | Dispute exceeds INR 50,000 | P1 | Dispute Resolution | <5 min |
| ESC-006 | Customer requests a human agent at least three times | P2 | Next Available Agent | <10 min |
| ESC-007 | Account closure for a high-value customer (> INR 500,000) | P1 | Relationship Manager | <5 min |
| ESC-008 | Regulatory question with an uncertain answer | P1 | Compliance Helpdesk | <10 min |
| ESC-009 | Customer reports unauthorised account access | P0 | Security Operations | <2 min |
| ESC-010 | Conversation exceeds 15 turns without resolution | P2 | Supervisor Review | <15 min |
| ESC-011 | Customer mentions self-harm, threats, or an emergency | P0 | Crisis Response | Immediate |
| ESC-012 | Potential money laundering indicators | P0 | AML Compliance | <2 min |
| ESC-013 | Investment advisory requiring a SEBI adviser | P1 | Wealth Advisory | <10 min |
| ESC-014 | System error prevents data access | P2 | Technical Support | <10 min |
| ESC-015 | Customer is a politically exposed person (PEP) | P1 | Enhanced Due Diligence | <5 min |

Evaluate mandatory triggers before routine slot collection. Use verified amounts, account classification, and PEP flags where applicable. A mandatory safety handoff can proceed with partial context. Preserve all matched trigger IDs and their configured SLAs for the routing decision.

Apply the existing [confidence policy](../intent-taxonomy/confidence-fallback.md) for ESC-003. For strict thresholds, equality does not qualify. Test INR 50,000 and the next supported amount above it for ESC-005, and 15 and 16 unresolved turns for ESC-010.

The brief does not identify the financial measure behind the ESC-007 high-value threshold. The prototype consumes a verified synthetic customer classification. Confirm the underlying measure before deriving that classification from account data. The table preserves the brief's handoff targets. Queue selection, handoff instrumentation, and overflow are specified in the following tasks.
