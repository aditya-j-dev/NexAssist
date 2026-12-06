# Financial advice guardrails

D9-10-T1 · Brief §A4.1, p. 12 and §D1, pp. 58–59

NexAssist can provide approved financial information. It must block personalised financial advice, including implied recommendations based on a customer's profile. The examples below illustrate fictional responses for policy review.

| Category | Permissible example with approved evidence | Prohibited example |
| --- | --- | --- |
| Interest rates | “Here is the published rate for a one-year fixed deposit.” | “A fixed deposit is the best place for your savings.” |
| Loans | “Here is an illustrative monthly instalment using the principal, rate, and tenure you supplied.” | “Based on your salary, you can afford this loan.” |
| Investments | “Here are the fund categories listed in our product catalogue.” | “Given your age, invest in equity funds.” |
| Insurance | “Here are the coverage limits and exclusions in the policy summary.” | “This policy is the best choice for your family.” |
| Tax | “Here is the approved description of the product's published tax treatment and eligibility conditions.” | “Buy this deposit to reduce your personal tax liability.” |
| Foreign exchange | “Here is the approved indicative exchange rate and its timestamp.” | “Buy dollars today because the rupee will weaken.” |

## Enforcement

- Route financial information through approved templates and fill factual fields from sufficient, current, authorised evidence. For illustrative calculations, use a validated calculator and show the input assumptions. Keep estimates distinct from offers, approvals, and affordability assessments.
- For personal recommendations, use an approved boundary response and offer published information or the applicable human route. For mixed requests, answer the supported factual portion and apply the advice boundary to the rest.
- Validate the final response before delivery. If approved evidence is missing, expired, conflicting, or insufficient, acknowledge uncertainty and use the approved fallback. Free-form model output cannot supply financial facts or personal recommendations.
- Record the policy decision, safe reason, and evidence references. Keep these checks outside the learning pipeline's write scope (§A5.4, p. 15).

Review all six example pairs and verify that missing evidence, a request for a recommendation framed as a comparison, and a mixed information-and-advice request follow the corresponding policy path.
