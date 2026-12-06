from typing import Literal

from ..knowledge.public_faq import lookup_public_faq
from .intent_policy import policy_reply
from .routing import is_explicit_dispute, is_unrecognized_transaction, route_intent

StatementPeriod = Literal["this month", "last month"]
DialogueStage = Literal["period", "format", "clarify_intent"]

CLARIFICATION = (
    "Which do you need: a statement, a dispute for a charge you recognize, "
    "or help reporting a transaction you don't recognize? "
    "Reply statement, dispute, or unrecognized transaction."
)

STATEMENT_REQUESTS = {
    "how do i download my account statement",
}


def statement_followup(
    message: str, stage: DialogueStage | None, period: StatementPeriod | None
) -> tuple[str | None, str, DialogueStage | None, StatementPeriod | None]:
    text = " ".join(message.casefold().replace("\u2019", "'").split()).rstrip(".?!")
    if stage and text in {"cancel", "never mind"}:
        return None, "Request cancelled.", None, None

    if stage == "clarify_intent":
        if text in {
            "unrecognized transaction",
            "i don't recognize it",
            "i don't recognise it",
        }:
            return (
                "SEC-001",
                "Use your bank's secure fraud-reporting channel to report the "
                "unrecognized transaction. This prototype hasn't filed a report.",
                None,
                None,
            )
        if text in {"dispute", "i recognize it", "i recognise it"}:
            return dispute_guidance()
        if text == "statement":
            return "ACC-002", "Which period: this month or last month?", "period", None

    if is_unrecognized_transaction(text):
        return "SEC-001", policy_reply("SEC-001"), None, None

    if is_explicit_dispute(text):
        return dispute_guidance()

    faq_reply = lookup_public_faq(text)
    if faq_reply:
        return "PRD-001", faq_reply, stage, period

    if text in {"i need my account statement", "i need an account statement"}:
        return "ACC-002", "Which period: this month or last month?", "period", None

    if text == "i need last month's statement":
        return "ACC-002", "Which format: PDF or CSV?", "format", "last month"

    if stage == "period" and text == "last":
        text = "last month"

    if stage == "period" and text in {"this month", "last month"}:
        return "ACC-002", "Which format: PDF or CSV?", "format", text

    if stage == "format" and period and text in {"pdf", "csv"}:
        return (
            "ACC-002",
            f"For a {text.upper()} statement for {period}, sign in and use the secure "
            "statement flow. This prototype cannot access your statement.",
            None,
            None,
        )

    intent_id, reply = reply_to_message(message)
    if intent_id is None:
        routed_intent = route_intent(message, text)
        if routed_intent == "TXN-002":
            return dispute_guidance()
        if stage in {None, "clarify_intent"} and routed_intent == "ACC-002":
            return "ACC-002", "Which period: this month or last month?", "period", None
        guidance = policy_reply(routed_intent)
        if guidance:
            return routed_intent, guidance, stage, period
    if intent_id is None and any(word in {"deposit", "deposits", "fd", "rd"} for word in text.split()):
        return (
            None,
            "The demo knowledge base has no verified answer for that deposit question.",
            stage,
            period,
        )

    if stage in {"period", "format"} and intent_id is None:
        choices = "this month or last month" if stage == "period" else "PDF or CSV"
        return (
            "ACC-002",
            f"For your pending statement request, reply with {choices}, or type cancel.",
            stage,
            period,
        )
    return intent_id, reply, "clarify_intent" if intent_id is None else None, None


def reply_to_message(message: str) -> tuple[str | None, str]:
    normalized = " ".join(message.casefold().split()).rstrip(".?!")
    if normalized in STATEMENT_REQUESTS:
        return (
            "ACC-002",
            "Use the secure statement flow after signing in. "
            "This prototype can explain the step. It cannot access your statement.",
        )
    return None, CLARIFICATION


def dispute_guidance() -> tuple[str, str, None, None]:
    return (
        "TXN-002",
        "Use your bank's secure dispute flow to report the transaction. "
        "This prototype cannot open a dispute.",
        None,
        None,
    )
