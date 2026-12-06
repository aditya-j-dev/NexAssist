# Deliverables and dependencies

Part D §D1, pp. 57–61, requires seven deliverable groups. The groups below follow its seven dated milestones. Part B §B2, pp. 38–40, provides the corresponding Campaign challenges and uses its own timeline. The dependency column identifies the inputs each group needs from the preceding specifications.

| ID | Part D milestone | Required handoff | Inputs from other deliverables |
| --- | --- | --- | --- |
| DEL-1 | Days 1–3, p. 57 | Initial changelog entry, draft architecture and system diagram, and component interface specifications. | Brief annotations from D1-3-T1 establish the constraints and acceptance targets. |
| DEL-2 | Days 4–6, pp. 57–58 | Complete intent taxonomy, entity extraction specification, disambiguation decision trees, and utterance library. | DEL-1 supplies dialogue and NLU interfaces, state fields, and fallback boundaries. |
| DEL-3 | Days 7–8, p. 58 | KB schema, 50+ entries, retrieval specification, and knowledge maintenance procedures. | DEL-1 supplies the retrieval contract and latency budget. DEL-2 supplies intents, entities, and context used to shape queries. |
| DEL-4 | Days 9–10, pp. 58–59 | Guardrail specification, 50+ adversarial safety cases, monitoring dashboard specification, and incident response playbook. | DEL-1 supplies action and response boundaries. DEL-2 supplies risky intents and ambiguity cases. DEL-3 supplies knowledge provenance, access rules, and retrieval confidence. |
| DEL-5 | Day 11, p. 59 | Learning pipeline specification, feedback integration specifications, A/B testing framework, and safety invariant testing protocol. | DEL-1 supplies system interfaces and outcome boundaries. DEL-4 supplies safety invariants and guardrail cases for evaluation. DEL-6 will supply final escalation and dashboard definitions for integration in DEL-7. |
| DEL-6 | Days 12–13, p. 60 | Escalation routing document, CSAT framework and dashboard wireframes, system prompt specification, and prompt template library. | DEL-1 supplies state and contracts. DEL-2 supplies intent triggers. DEL-3 supplies grounding and confidence rules. DEL-4 supplies escalation and prompt safety boundaries. DEL-5 supplies feedback and experiment metrics. |
| DEL-7 | Days 14–15, pp. 60–62 | 20+ annotated conversations, audit logging specification, risk matrix, complete changelog, final review, and repository transfer. | DEL-1 through DEL-6 supply the behavior, rules, and evidence exercised by the integrated conversations and final review. |

The learning specification can define the feedback inputs on Day 11 using §§A5 and A8. The Days 12–13 specifications refine the field and metric definitions. The final integration checks that both use the same definitions. The 50+ adversarial cases in DEL-4 are a separate acceptance threshold from the fixed 200-case minimum safety suite in §A5.4.
