import json
from pathlib import Path

POLICIES = json.loads(
    (Path(__file__).parent.parent / "knowledge" / "intent_policies.json").read_text(
        encoding="utf-8"
    )
)
INTENT_IDS = POLICIES["sections"].keys() | {"ACC-002", "TXN-002"}


def policy_reply(intent_id: str | None) -> str | None:
    guidance = POLICIES["sections"].get(intent_id)
    if guidance is None:
        return None
    return f"{guidance} Source: NexBank demo policy {intent_id}, v{POLICIES['version']}."
