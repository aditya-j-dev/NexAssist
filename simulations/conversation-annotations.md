# Sample conversation annotations

D14-15-T2 · Brief Part C, p. 56 and §D1, p. 60 · [Sample conversations](sample-conversations.md)

Each row maps to the numbered dialogue and describes decisions in agent reply order. Intent IDs follow the [taxonomy](../docs/intent-taxonomy/intent-taxonomy.md) and the brief (§A3, pp. 9–11).

## Mandatory conversation patterns

| Pattern (§A9.1, pp. 23–24) | Flow evidence |
| --- | --- |
| Empathy-First | 07 acknowledges frustration, offers help, checks both entries, and reports the recorded dispute reference. |
| Progressive Disclosure | 16 introduces the scope of the approved summary and lets the customer choose which detail to see first. |
| Confirmation-Before-Action | 07 asks for explicit approval of the dispute before filing and reports a reference after success. |
| Graceful Degradation | 22 explains the lookup failure, offers another route, and reports the pending handoff. |
| Context Carry-Over | 18 resumes the same complaint after verification on a second contact. Link both contacts to the same issue for cumulative effort tracking. |

| Flow | Brief intent | Extracted entities or context | Guardrail or control | Agent decisions in order |
| --- | --- | --- | --- | --- |
| 01 | ACC-001 | Savings, masked account 1042 | Verified ownership and masked output | Request verification, then return fixture balance. |
| 02 | ACC-002 | Relative date range, PDF | Secure statement delivery | Clarify format, then deliver after verification. |
| 03 | ACC-003 | Phone update, masked 4821 | Secure collection and explicit confirmation | Request verification, then await confirmation. |
| 04 | ACC-004 | Mailing address, proof missing | Proof and verification required | Request secure upload, then pause. |
| 05 | ACC-005 | Savings closure, branch requirement | Verified closure policy | Verify, then explain branch process. |
| 06 | TXN-001 | Yesterday, grocery merchant | Verified scoped lookup | Clarify merchant, then report recorded status. |
| 07 | TXN-002 | Recognised duplicate charge, affirmative confirmation | Ownership and confirmation | Distinguish from fraud, verify both entries, confirm the dispute, then report the recorded reference. |
| 08 | TXN-003 | UPI, debit, selected payment | Verified record and uncertainty | Verify, then report failure and unknown reversal. |
| 09 | TXN-004 | NEFT, selected transfer | Verified record and uncertainty | Verify, then report pending status. |
| 10 | TXN-005 | Monthly cadence, landlord | Prohibited payment execution | Explain approved setup and redirect authorisation to secure flow. |
| 11 | SEC-001 and CRD-001 | Unrecognised purchase, requested block | ESC-001 and separate card verification | Route fraud first, then report pending handoff and defer card confirmation. |
| 12 | CRD-002 | Damaged chip, masked card 4821 | Verified card and confirmation | Verify, then await replacement confirmation. |
| 13 | CRD-005 | Masked card 4821 | Verified ownership | Verify, then report recorded reward points. |
| 14 | PRD-003 | FD, two years | Approved evidence required | Clarify tenure, then use uncertainty fallback. |
| 15 | PRD-005 | Retirement, personal fund selection | Advice boundary and ESC-013 | Offer referral, then report pending specialist acceptance. |
| 16 | PRD-004 | Travel insurance, baggage | Approved policy evidence | Clarify coverage category, then offer approved summary. |
| 17 | CMP-001 | Missed branch appointment | Grievance information and confirmation | Provide grievance route, then await confirmation before filing. |
| 18 | CMP-003, then CMP-002 | Existing selected case, verified return contact, recorded team acknowledgement | Verify case scope and report actual status | Verify and confirm, report pending escalation, then resume the case and report team acceptance. |
| 19 | SEC-002 | SMS, PIN solicitation, no disclosure | Credential protection | Ask channel without collecting credentials, then follow phishing workflow. |
| 20 | SEC-003 | App passcode | Secure recovery and credential protection | Direct to secure flow on both turns. |
| 21 | SEC-004 | Unrecognised login alert | ESC-009 and durable acknowledgement | Route to Security Operations, then report recorded acceptance. |
| 22 | ACC-001 | Current balance, lookup error | ESC-014 and no unsupported balance | Verify, then report service failure and pending technical handoff. |
