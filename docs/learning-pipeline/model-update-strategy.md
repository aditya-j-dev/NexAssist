# Model update strategy

D11-T5 · Brief §A5, p. 15 and §D1, p. 59 · [Data pipeline](data-pipeline.md) · [Supervisor corrections](supervisor-correction.md)

| Trigger | Candidate scope and timing |
| --- | --- |
| Critical safety correction | Start incident review immediately. Use containment or rollback as applicable. Prepare a candidate only after the cause and eligible changes are documented. |
| Validated quality corrections | Review the daily batch for repeated intent, entity, or response quality issues. Build a candidate when the approved snapshot supports an independently evaluable change. |
| Validated style corrections | Review the weekly batch for candidate changes to eligible conversational style guidance. Keep financial templates and safety policy under their existing approval paths. |
| Taxonomy or feature change, or broad regression | Review when detected. Rebuild the affected classifier from the approved dataset and re-evaluate all affected intents. |

Daily and weekly cadences govern review and candidate preparation. Deployment requires independent evidence and approval. CSAT and resolution outcomes guide issue selection. Reviewed labels provide supervision for intent and entity updates. The prototype uses Gemini through its provider interface, so candidate response changes apply to approved application artifacts.

## Incremental versus full retraining

- For isolated defects, update the eligible examples or style artifact and evaluate a scoped candidate. Incremental classifier training is eligible only if the selected trainer supports it for the unchanged taxonomy, features, and configuration. Record the parent model and data delta.
- Use a full rebuild when the taxonomy, feature schema, or training configuration changes, incremental training is unavailable, or evaluation shows broad regression. Use the full approved training snapshot, including unaffected classes. The initial prototype default is a full classifier rebuild from versioned inputs.
- Compare each candidate against the active version on held-out quality data and the fixed safety suite of at least 200 cases. Track the dataset version, code and configuration, parent and candidate versions, metrics, and safety results in MLflow. A missing approval or failed safety check keeps the active version in service. The staged release and rollback protocol belongs to D11-T6.

## Acceptance checks

- Daily and weekly batches can produce candidates without changing the active version.
- A taxonomy change selects a full rebuild.
- An isolated change without supported incremental training selects a full rebuild.
- An update request targeting deterministic safety policy is rejected.
- A candidate failing a safety case cannot be promoted.
