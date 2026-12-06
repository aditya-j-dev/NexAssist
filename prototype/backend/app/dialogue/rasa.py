import os

import httpx

from .intent_policy import INTENT_IDS


def classify_intent(message: str) -> str | None:
    base_url = os.getenv("NEXASSIST_RASA_URL")
    if not base_url:
        return None

    try:
        with httpx.Client(timeout=2.0, trust_env=False) as client:
            response = client.post(
                f"{base_url.rstrip('/')}/model/parse",
                json={"text": message},
            )
        response.raise_for_status()
        result = response.json()
        intent = result.get("intent") if isinstance(result, dict) else None
        if not isinstance(intent, dict):
            return None
        confidence = intent.get("confidence")
        if type(confidence) not in (float, int) or not 0.70 <= confidence <= 1.0:
            return None
        name = intent.get("name")
        if isinstance(name, str):
            intent_id = name.upper().replace("_", "-")
            if intent_id in INTENT_IDS:
                return intent_id
        return None
    except (httpx.HTTPError, ValueError):
        return None
