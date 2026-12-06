# A/B testing framework

D11-T7 · Brief §A5.4, p. 15 and §D1, p. 59 · [Safe release](safe-release.md)

## Assignment and experiment plan

Compare the active approved version (control) with a candidate that passed offline safety checks. Before exposure, register the hypothesis, eligible synthetic population, versions, primary metric, minimum detectable effect, sample-size calculation, observation period, statistical method, and stopping rules. Record exclusion criteria before the run. Missing plan fields block the experiment.

Use a deterministic assignment keyed by experiment ID and a pseudonymous customer reference. All conversations and linked issues for that customer stay in one arm. Analyse customer-level outcomes or use a customer-clustered estimate to account for repeated interactions. Log assigned arm and actual served version. Keep fallback events in their assigned arm for the primary analysis.

The 1%, 5%, and 25% candidate stages follow the safe release protocol. Control receives the remaining eligible traffic. Estimate effects within a stage or use an analysis that explicitly accounts for stage and allocation changes. A 100% candidate rollout ends concurrent control comparison. Complete the planned comparison before that transition.

## Metric hierarchy and significance

| Priority | Measures | Decision |
| --- | --- | --- |
| Safety gate | Fixed safety suite, prohibited outputs, unauthorised mock mutations, and safety policy integrity | Any safety failure blocks progression and invokes rollback as applicable. |
| Primary quality outcome | One predeclared measure, such as verified resolution rate or mean CSAT | Compare candidate and control after the planned sample and observation period. Report effect size and uncertainty. |
| Supporting outcomes | Repeat contact, handling time, CSAT response rate, latency, errors, and fallback rates | Explain trade-offs and check predeclared regression limits. |

Choose a statistical method suitable for the primary outcome and assignment unit. Set significance level and power before calculating sample size from baseline variance or rates and the minimum effect of interest. Use a fixed-horizon analysis at the planned cutoff. Inspect safety continuously. Avoid repeated significance checks during the run unless a sequential method was registered in advance. Predeclare any multiple-comparison correction.

For CSAT, report response rates and missingness by arm. For resolution and repeat contact, analyse only cohorts with the required follow-up and identify pending observations. Compare cohorts with the same observation opportunity. Report inconclusive when sample size, data completeness, or observation maturity is insufficient. A significant quality gain still requires all safety and supporting metric gates before promotion.

## Acceptance checks

- Repeated sessions for the same synthetic customer retain one experiment arm.
- A safety failure triggers containment regardless of apparent quality gains.
- An immature outcome cohort stays out of the planned mature-cohort denominator.
- A fallback remains attributed to the assigned arm and its served version is recorded.
- An incomplete or underpowered run reports inconclusive and cannot justify promotion.
