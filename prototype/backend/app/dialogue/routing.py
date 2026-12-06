import re

from .rasa import classify_intent


def is_unrecognized_transaction(text: str) -> bool:
    return bool(
        re.search(r"\b(?:transaction|charge|payment|debit)\b", text)
        and re.search(
            r"\b(?:unrecogni[sz]ed|unauthori[sz]ed|"
            r"i (?:never|didn't|did not) (?:make|made|authori[sz]e|authori[sz]ed)|"
            r"i (?:don't|do not) recogni[sz]e)\b",
            text,
        )
    )


def is_explicit_dispute(text: str) -> bool:
    return bool(
        re.search(
            r"\b(disagree|dispute|unrecognized|unrecognised|unauthorized|unauthorised)\b",
            text,
        )
        and re.search(
            r"\b(charge|charges|transaction|transactions|payment|payments)\b", text
        )
    )


def route_intent(message: str, text: str) -> str | None:
    if text == "last":
        return None
    intent = classify_intent(message)
    if intent:
        return intent

    if re.search(r"\bpersonal loans?\b", text) and re.search(
        r"\b(?:interest|rates?|apr)\b", text
    ):
        return "PRD-003"

    if re.search(r"\b(?:lock|freeze|block)\s+(?:my|the)\s+(?:(?:debit|credit)\s+)?card\b", text):
        return "CRD-001"
    if re.search(
        r"\b(?:suggest|recommend)\s+(?:me\s+)?(?:an?\s+)?investment\b.*"
        r"\b(?:for me|suits me|my (?:budget|goals|income|risk tolerance))\b",
        text,
    ):
        return "PRD-005"
    return None
