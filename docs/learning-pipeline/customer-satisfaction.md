# Customer satisfaction signals

D11-T2 · Brief §A5.2, p. 15 and §D1, p. 59

| Signal | Collection | Use |
| --- | --- | --- |
| In-conversation sentiment | Check at natural breakpoints, such as after troubleshooting or before closure. Record turn reference and confidence. | Flag possible dissatisfaction. Apply existing escalation policy independently. |
| Post-conversation CSAT | Offer one optional rating from 1 to 5 with optional free text. Record invitation and response separately. Deduplicate by interaction and survey ID. | Report mean rating, distribution, response rate, and sample size. Keep skipped surveys unrated. |
| Implicit signals | Record resolution without escalation, linked return visits, and time to resolution. Leave pending outcomes open. | Surface possible dissatisfaction even without a rating. Preserve each proxy as a distinct signal for review. |

## Attribution and bias

Attach each signal to the interaction, policy and model version, and relevant action references. Use a turn-level attribution only when feedback explicitly identifies an action or the collection point scopes it to that action. Otherwise retain conversation-level attribution. Redact optional text before reuse in evaluation. Keep explicit ratings separate from inferred dissatisfaction and send reviewable signals into versioned evaluation inputs.

Compare invitation and response rates by intent, language, escalation status, and resolution status. Report raw and response-adjusted results separately. For adjustment, weight observed responses to the eligible interaction mix by stratum where sample sizes support it. Flag sparse strata and report unadjustable coverage. An adjustment based on observed strata can leave residual non-response bias.

## Acceptance checks

- A skipped survey leaves CSAT missing while preserving the invitation denominator.
- An invalid rating is rejected and a retry does not duplicate a valid response.
- A return visit can flag possible dissatisfaction without creating an explicit score.
- Ambiguous feedback stays at conversation level.
- A stratum with no responses is flagged in the adjustment report.
