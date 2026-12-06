import csv
import logging
from io import BytesIO, StringIO
import os
import re
from contextlib import asynccontextmanager
from secrets import compare_digest, token_urlsafe
from typing import Literal

import psycopg
from fastapi import Depends, FastAPI, Header, HTTPException, Request, Response
from pydantic import BaseModel, Field, field_validator, model_validator
from redis.exceptions import RedisError

from .dialogue.correction_store import save_correction
from .dialogue import demo_bank
from .dialogue.dispute_store import find_case
from .dialogue.evaluation_store import correction_review_candidates, recent_evaluation_cases
from .dialogue.feedback_store import save_rating
from .dialogue.handoff_store import accept, enqueue, enqueue_customer_request, handoff_status, pending_handoffs
from .dialogue.mock_dispute import COOKIE, SESSION_SECONDS, MockDisputes, redis_client
from .dialogue.resolution_store import save_outcome
from .dialogue.starter import DialogueStage, StatementPeriod, statement_followup
from .knowledge.embeddings import embed
from .knowledge.grounded_answer import NO_EVIDENCE, PRODUCT_INTENTS, answer_public_question

LOGGER = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    if os.getenv("FAQ_SEMANTIC_SEARCH") == "1" and os.getenv("DATABASE_URL"):
        LOGGER.info("Warming up the FAQ embedding model")
        try:
            embed("fixed deposit")
        except (ImportError, OSError, RuntimeError):
            LOGGER.warning(
                "FAQ embedding warmup failed. Keyword search remains available."
            )
    yield


app = FastAPI(title="NexAssist", lifespan=lifespan)
mock_disputes = MockDisputes()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/sandbox/statements/{period}")
def download_sandbox_statement(
    period: Literal["current", "last"], request: Request,
    format: Literal["csv", "pdf"] = "csv",
):
    token = request.cookies.get(demo_bank.COOKIE_NAME)
    if not token:
        raise HTTPException(status_code=401, detail="Customer session required")
    try:
        rows = demo_bank.statement_rows(token, period)
    except psycopg.Error as error:
        raise HTTPException(status_code=503, detail="Statement unavailable") from error
    if rows is None:
        raise HTTPException(status_code=401, detail="Customer session required")
    headers = {
        "Cache-Control": "no-store",
        "Content-Disposition": f'attachment; filename="nexbank-{period}.{format}"',
    }
    if format == "pdf":
        try:
            from reportlab.pdfgen.canvas import Canvas
        except ImportError as error:
            raise HTTPException(status_code=503, detail="PDF export unavailable") from error
        output = BytesIO()
        pdf = Canvas(output)
        pdf.setTitle("NexBank sandbox statement")
        pdf.drawString(40, 790, f"NexBank sandbox statement - {period} month")
        y = 760
        for reference, merchant, amount, booked_at in rows:
            if y < 50:
                pdf.showPage()
                y = 790
            pdf.drawString(40, y, f"{booked_at.date()}  {reference}  {merchant[:40]}  INR {amount:,.2f}")
            y -= 20
        pdf.save()
        return Response(output.getvalue(), media_type="application/pdf", headers=headers)
    output = StringIO()
    writer = csv.writer(output)
    writer.writerow(["Reference", "Merchant", "Amount (INR)", "Booked at"])
    for reference, merchant, amount, booked_at in rows:
        if merchant.lstrip().startswith(("=", "+", "-", "@")) or merchant.startswith(("\t", "\r", "\n")):
            merchant = "'" + merchant
        writer.writerow([reference, merchant, amount, booked_at.isoformat()])
    return Response(
        output.getvalue(),
        media_type="text/csv",
        headers=headers,
    )


class SandboxSessionRequest(BaseModel):
    customer: Literal["alice", "bob"]


@app.post("/api/sandbox/session", status_code=204)
def start_sandbox_session(
    body: SandboxSessionRequest,
    request: Request,
    response: Response,
    x_sandbox_host_token: str = Header(default=""),
) -> None:
    secret = os.getenv("NEXASSIST_SANDBOX_HOST_TOKEN")
    if not secret:
        raise HTTPException(status_code=404)
    if not compare_digest(secret.encode(), x_sandbox_host_token.encode()):
        raise HTTPException(status_code=403)
    try:
        previous = request.cookies.get(demo_bank.COOKIE_NAME)
        if previous:
            demo_bank.sign_out(previous)
        token = demo_bank.issue_customer_session(body.customer)
    except psycopg.Error as error:
        raise HTTPException(status_code=503, detail="Sandbox session unavailable") from error
    response.headers["Cache-Control"] = "no-store"
    response.set_cookie(
        demo_bank.COOKIE_NAME, token, max_age=demo_bank.SESSION_SECONDS,
        httponly=True, samesite="strict", path="/api",
        secure=os.getenv("NEXASSIST_SECURE_COOKIES") == "1",
    )
    response.delete_cookie("nexassist_dialogue", path="/api/chat")


@app.delete("/api/sandbox/session", status_code=204)
def end_sandbox_session(request: Request, response: Response) -> None:
    token = request.cookies.get(demo_bank.COOKIE_NAME)
    if token:
        try:
            demo_bank.sign_out(token)
        except psycopg.Error as error:
            raise HTTPException(status_code=503, detail="Sandbox session unavailable") from error
    response.headers["Cache-Control"] = "no-store"
    response.delete_cookie(demo_bank.COOKIE_NAME, path="/api")
    response.delete_cookie("nexassist_dialogue", path="/api/chat")


class DialogueContext(BaseModel):
    stage: DialogueStage | Literal["payment_reference"]
    period: StatementPeriod | None = None

    @model_validator(mode="after")
    def validate_stage(self) -> "DialogueContext":
        if (self.stage == "format") != (self.period is not None):
            raise ValueError("A period is required only during format selection")
        return self


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=500)
    context: DialogueContext | None = None

    @field_validator("message", mode="before")
    @classmethod
    def trim_message(cls, value: object) -> object:
        return value.strip() if isinstance(value, str) else value


class ChatResponse(BaseModel):
    intent_id: str | None
    reply: str
    context: DialogueContext | None = None
    download_url: str | None = None


def require_demo_agent(x_demo_agent_token: str = Header(default="")) -> None:
    token = os.getenv("NEXASSIST_DEMO_AGENT_TOKEN")
    if not token or not compare_digest(token.encode(), x_demo_agent_token.encode()):
        raise HTTPException(status_code=403, detail="Demo agent access required")


@app.get("/api/demo/evaluation", dependencies=[Depends(require_demo_agent)])
def evaluation_report():
    try:
        return {"cases": recent_evaluation_cases()}
    except psycopg.Error as error:
        raise HTTPException(
            status_code=503, detail="Evaluation storage unavailable"
        ) from error


@app.get("/api/demo/handoffs", dependencies=[Depends(require_demo_agent)])
def support_queue(response: Response):
    response.headers["Cache-Control"] = "no-store"
    try:
        return {"handoffs": pending_handoffs()}
    except psycopg.Error as error:
        raise HTTPException(status_code=503, detail="Handoff queue unavailable") from error


@app.get("/api/demo/correction-review", dependencies=[Depends(require_demo_agent)])
def correction_review(response: Response):
    response.headers["Cache-Control"] = "no-store"
    try:
        return {"candidates": correction_review_candidates()}
    except psycopg.Error as error:
        raise HTTPException(status_code=503, detail="Correction review unavailable") from error


class SupervisorCorrection(BaseModel):
    expected_intent: str = Field(
        pattern=r"^(ACC-00[1-7]|TXN-00[1-6]|CRD-00[1-5]|PRD-00[1-5]|CMP-00[1-5]|SEC-00[1-4])$"
    )
    reason: str = Field(min_length=1, max_length=500)

    @field_validator("reason", mode="before")
    @classmethod
    def trim_reason(cls, value: object) -> object:
        return value.strip() if isinstance(value, str) else value


class ResolutionOutcome(BaseModel):
    outcome: Literal["resolved", "unresolved"]


@app.put(
    "/api/demo/cases/{reference}/resolution",
    dependencies=[Depends(require_demo_agent)],
)
def record_resolution(reference: str, resolution: ResolutionOutcome):
    try:
        saved = save_outcome(reference, resolution.outcome)
    except psycopg.Error as error:
        raise HTTPException(
            status_code=503, detail="Resolution storage unavailable"
        ) from error
    if not saved:
        raise HTTPException(
            status_code=404, detail="No audited filing or acceptance found"
        )
    return {"reference": reference, "outcome": resolution.outcome}


@app.post(
    "/api/demo/cases/{reference}/corrections",
    status_code=201,
    dependencies=[Depends(require_demo_agent)],
)
def record_correction(reference: str, correction: SupervisorCorrection):
    try:
        correction_id = save_correction(
            reference, correction.expected_intent, correction.reason
        )
    except psycopg.Error as error:
        raise HTTPException(
            status_code=503, detail="Correction storage unavailable"
        ) from error
    if correction_id is None:
        raise HTTPException(
            status_code=404, detail="No audited filing or acceptance found"
        )
    return {"correction_id": correction_id, "reference": reference}


@app.post(
    "/api/demo/handoffs/{reference}/accept", dependencies=[Depends(require_demo_agent)]
)
def accept_handoff(reference: str):
    try:
        accepted = accept(reference)
    except psycopg.Error as error:
        raise HTTPException(
            status_code=503, detail="Handoff queue unavailable"
        ) from error
    if not accepted:
        raise HTTPException(status_code=404, detail="Handoff not found")
    return {"reference": reference, "status": "accepted"}


@app.post("/api/chat")
def chat(
    request: ChatRequest, http_request: Request, response: Response
) -> ChatResponse:
    redis_url = os.getenv("REDIS_URL")
    if not redis_url:
        return chat_turn(request, http_request, response)

    cookie = "nexassist_dialogue"
    session = http_request.cookies.get(cookie, "")
    new_session = not re.fullmatch(r"[A-Za-z0-9_-]{43}", session)
    if new_session:
        session = token_urlsafe(32)
    key = f"nexassist:dialogue:{session}"
    store = redis_client(redis_url)
    try:
        with store.lock(f"{key}:lock", timeout=60, blocking_timeout=2):
            raw = store.get(key)
            context = DialogueContext.model_validate_json(raw) if raw else None
            result = chat_turn(
                request.model_copy(update={"context": context}), http_request, response
            )
            if result.context:
                store.set(key, result.context.model_dump_json(), ex=1800)
            elif raw:
                store.delete(key)
    except RedisError as error:
        raise HTTPException(status_code=503, detail="Conversation temporarily unavailable") from error

    if new_session or result.context:
        response.set_cookie(
            cookie, session, max_age=1800, httponly=True, samesite="strict",
            secure=os.getenv("NEXASSIST_SECURE_COOKIES") == "1", path="/api/chat",
        )
    return result


def combined_read_reply(message: str, request: Request) -> ChatResponse | None:
    """Answer independently classified reads without invoking workflow commands."""
    parts = re.split(
        r"(?:,?\s+and\s+|(?<=[?;])\s+)(?=(?:did|what|can|has|how|is|where)\b)",
        message,
        flags=re.IGNORECASE,
    )
    if not 2 <= len(parts) <= 3:
        return None
    classified = [
        (part.rstrip(",; "), *statement_followup(part.rstrip(",; "), None, None)[:2])
        for part in parts
    ]
    readable = PRODUCT_INTENTS | {"ACC-001", "TXN-001", "TXN-003", "TXN-004"}
    if any(intent not in readable for _, intent, _ in classified):
        return ChatResponse(intent_id=None, reply="Please send each request separately so I can handle it safely.")

    token = request.cookies.get(demo_bank.COOKIE_NAME, "")
    replies = []
    pending = False
    for part, intent, guidance in classified:
        if intent in PRODUCT_INTENTS:
            replies.append(answer_public_question(part, intent) or guidance)
            continue
        try:
            if intent == "ACC-001":
                balance = demo_bank.account_balance(token) if token else None
                replies.append(
                    f"Your available sandbox balance is INR {balance[0]:,.2f}."
                    if balance else "Open NexAssist from your authenticated NexBank session to check your balance."
                )
            else:
                references = set(demo_bank.TRANSACTION_REFERENCE.findall(part.upper()))
                latest = re.search(r"\b(?:last|latest|most recent) (?:payment|transaction)\b", part, re.I)
                if len(references) == 1 or (not references and latest):
                    replies.append(demo_bank.transaction_status(token, next(iter(references), None)))
                else:
                    replies.append("Which payment should I check? Send one sandbox transaction reference.")
                    pending = True
        except psycopg.Error:
            replies.append("This sandbox lookup is temporarily unavailable.")
    return ChatResponse(
        intent_id=None,
        reply="\n\n".join(replies),
        context=DialogueContext(stage="payment_reference") if pending else None,
    )


def chat_turn(
    request: ChatRequest, http_request: Request, response: Response
) -> ChatResponse:
    support = {"file complaint": ("complaint", "CMP-001"), "request callback": ("callback", "CMP-005")}
    if request.message.casefold() in support:
        kind, intent_id = support[request.message.casefold()]
        try:
            reference = enqueue_customer_request(
                http_request.cookies.get(demo_bank.COOKIE_NAME, ""), kind
            )
        except psycopg.Error:
            reply = "Sandbox support is temporarily unavailable."
        else:
            reply = (
                f"Sandbox {kind} queued for review. Reference: {reference}."
                if reference else "Open NexAssist from your authenticated NexBank session to submit this request."
            )
        return ChatResponse(intent_id=intent_id, reply=reply, context=request.context)
    dispute = re.fullmatch(
        r"(confirm )?dispute (NX-TXN-[0-9]{4})", request.message, re.IGNORECASE
    )
    if dispute:
        transaction = dispute[2].upper()
        try:
            case = demo_bank.submit_dispute(
                http_request.cookies.get(demo_bank.COOKIE_NAME, ""),
                transaction, confirm=bool(dispute[1]),
            )
        except psycopg.Error:
            reply = "Sandbox disputes are temporarily unavailable."
        else:
            if case is None:
                reply = "No eligible transaction or valid confirmation was found in your sandbox session."
            elif case:
                reply = f"Dispute queued for review. Reference: {case}."
            else:
                reply = f"To submit this dispute for review, type confirm dispute {transaction}."
        return ChatResponse(intent_id="TXN-002", reply=reply, context=request.context)
    card_confirmation = re.fullmatch(
        r"confirm freeze (NX-CARD-[0-9]{4})", request.message, re.IGNORECASE
    )
    if card_confirmation:
        card = card_confirmation[1].upper()
        try:
            frozen = demo_bank.freeze_card(
                http_request.cookies.get(demo_bank.COOKIE_NAME, ""), card
            )
        except psycopg.Error:
            reply = "Card freeze is temporarily unavailable. Check Card controls before retrying."
        else:
            reply = (
                f"Sandbox card {card} is frozen."
                if frozen else "No valid freeze request is pending for that card in this session."
            )
        return ChatResponse(intent_id="CRD-001", reply=reply, context=request.context)
    token = http_request.cookies.get(COOKIE)
    if request.message.casefold().startswith("rate "):
        rating = re.fullmatch(
            r"(?i:rate) ((?:DEMO|HANDOFF)-[A-Za-z0-9_-]{22}) ([1-5])",
            request.message,
        )
        reply = "Use rate <case reference> <1–5>."
        if rating:
            try:
                saved = save_rating(rating[1], int(rating[2]))
                reply = (
                    "Thanks. Your rating was saved."
                    if saved
                    else "No audited filing or acceptance found for that reference."
                )
            except psycopg.Error:
                reply = "Feedback storage is temporarily unavailable."
        return ChatResponse(intent_id=None, reply=reply, context=request.context)
    handoff_lookup = re.fullmatch(
        r"check handoff (HANDOFF-[A-Za-z0-9_-]{22})", request.message
    )
    if request.message.casefold() == "talk to a human" or handoff_lookup:
        try:
            if handoff_lookup:
                reference = handoff_lookup[1]
                current = handoff_status(reference, http_request.cookies.get(demo_bank.COOKIE_NAME, ""))
                reply = (
                    f"Demo handoff {reference}. Status: {current}."
                    if current
                    else "Demo handoff reference not found."
                )
            else:
                reply = f"Demo handoff {enqueue()}. Status: pending agent acceptance."
        except psycopg.Error:
            reply = "Demo handoff queue is temporarily unavailable."
        return ChatResponse(intent_id=None, reply=reply, context=request.context)
    enabled = os.getenv("NEXASSIST_MOCK_DISPUTES") == "1"
    lookup = re.fullmatch(r"check dispute (DEMO-[A-Za-z0-9_-]{22})", request.message)
    if enabled and lookup:
        try:
            case = find_case(lookup[1])
        except psycopg.Error:
            reply = "Mock dispute lookup is temporarily unavailable."
        else:
            reply = "Mock dispute reference not found."
            if case:
                transaction, status = case
                reply = f"Mock dispute {lookup[1]} for {transaction}. Status: {status}."
        return ChatResponse(intent_id="TXN-002", reply=reply, context=request.context)
    if enabled and token:
        try:
            reply, finished = mock_disputes.advance(token, request.message)
        except RedisError:
            return ChatResponse(
                intent_id="TXN-002",
                reply="Dispute session storage is unavailable. Please retry.",
            )
        if finished:
            response.delete_cookie(COOKIE, path="/api/chat")
        return ChatResponse(intent_id="TXN-002", reply=reply)

    previous = request.context
    if previous and previous.stage == "payment_reference":
        if request.message.casefold() in {"cancel", "never mind"}:
            return ChatResponse(intent_id="TXN-001", reply="Payment lookup cancelled.")
        if not demo_bank.TRANSACTION_REFERENCE.fullmatch(request.message):
            return ChatResponse(
                intent_id="TXN-001",
                reply="Send one sandbox transaction reference, or type cancel.",
                context=previous,
            )
        try:
            reply = demo_bank.transaction_status(
                http_request.cookies.get(demo_bank.COOKIE_NAME, ""),
                request.message.upper(),
            )
        except psycopg.Error:
            return ChatResponse(
                intent_id="TXN-001",
                reply="Payment lookup is temporarily unavailable. Please retry.",
                context=previous,
            )
        return ChatResponse(intent_id="TXN-001", reply=reply)
    if previous and previous.stage == "format":
        statement_format = request.message.casefold().rstrip(".!?")
        if statement_format in {"pdf", "csv"} and http_request.cookies.get(demo_bank.COOKIE_NAME):
            period = "last" if previous.period == "last month" else "current"
            return ChatResponse(
                intent_id="ACC-002",
                reply=f"Download your {statement_format.upper()} statement below.",
                download_url=f"/api/sandbox/statements/{period}?format={statement_format}",
            )
    if previous is None or previous.stage == "clarify_intent":
        combined = combined_read_reply(request.message, http_request)
        if combined:
            return combined
    intent_id, reply, stage, period = statement_followup(
        request.message,
        previous.stage if previous else None,
        previous.period if previous else None,
    )
    escalation = {
        "SEC-001": ("ESC-001", "fraud_investigation", "P0"),
        "SEC-004": ("ESC-009", "security_operations", "P0"),
        "PRD-005": ("ESC-013", "wealth_advisory", "P1"),
    }.get(intent_id)
    if escalation:
        trigger, queue, priority = escalation
        try:
            reference = enqueue(trigger=trigger, queue=queue, priority=priority)
        except psycopg.Error:
            reply += "\n\nThe sandbox support queue is temporarily unavailable."
        else:
            reply += f"\n\nSandbox support referral: {reference}."
    support_commands = {"CMP-001": "file complaint", "CMP-005": "request callback"}
    if intent_id in support_commands:
        reply = f"To submit a sandbox support request, type {support_commands[intent_id]}."
    elif intent_id == "CMP-003":
        reply = f"{reply}\n\nTo create a sandbox support request, type talk to a human."
    if intent_id == "ACC-001":
        customer_token = http_request.cookies.get(demo_bank.COOKIE_NAME)
        if customer_token:
            try:
                balance = demo_bank.account_balance(customer_token)
            except psycopg.Error:
                reply = "Sandbox balance lookup is temporarily unavailable."
            else:
                if balance is not None:
                    return ChatResponse(
                        intent_id=intent_id,
                        reply=f"Your available sandbox balance is INR {balance[0]:,.2f}.",
                        context=request.context,
                    )
    references = set(demo_bank.TRANSACTION_REFERENCE.findall(request.message.upper()))
    if intent_id in {None, "CRD-001"}:
        cards = set(re.findall(r"\bNX-CARD-[0-9]{4}\b", request.message.upper()))
        if len(cards) == 1 and re.search(r"\b(?:freeze|lock|block)\b", request.message, re.IGNORECASE):
            intent_id = "CRD-001"
            stage, period = None, None
            card = next(iter(cards))
            try:
                ready = demo_bank.prepare_freeze(
                    http_request.cookies.get(demo_bank.COOKIE_NAME, ""), card
                )
            except psycopg.Error:
                reply = "Card controls are temporarily unavailable."
            else:
                reply = (
                    f"To freeze sandbox card {card}, type confirm freeze {card}."
                    if ready else "That card is unavailable in your current sandbox session."
                )
    if intent_id in {"TXN-001", "TXN-003", "TXN-004"} or (
        intent_id is None and references
    ):
        intent_id = intent_id or "TXN-001"
        reply = "Which payment should I check? Send one demo transaction reference."
        latest = intent_id == "TXN-001" and re.search(
            r"\b(?:last|latest|most recent) (?:payment|transaction)\b",
            request.message,
            re.IGNORECASE,
        )
        if len(references) == 1 or (not references and latest):
            try:
                reply = demo_bank.transaction_status(
                    http_request.cookies.get(demo_bank.COOKIE_NAME, ""),
                    next(iter(references), None),
                )
            except psycopg.Error:
                reply = "Demo payment lookup is temporarily unavailable."
    if enabled and intent_id == "TXN-002":
        try:
            token = mock_disputes.start(token)
        except RedisError:
            return ChatResponse(
                intent_id="TXN-002",
                reply="Dispute session storage is unavailable. Please retry.",
                context=request.context,
            )
        response.set_cookie(
            COOKIE,
            token,
            max_age=SESSION_SECONDS,
            httponly=True,
            samesite="strict",
            path="/api/chat",
        )
        reply = (
            "This is a mock dispute for a demo transaction. "
            "Type verify demo to simulate verification, or cancel."
        )
    context = DialogueContext(stage=stage, period=period) if stage else None
    if intent_id and (previous is None or previous.stage == "clarify_intent" or intent_id in PRODUCT_INTENTS):
        grounded = answer_public_question(request.message, intent_id)
        if grounded is not None and intent_id in PRODUCT_INTENTS:
            reply = grounded
        elif grounded and grounded != NO_EVIDENCE and "\n\nSource:" in grounded:
            reply = f"{reply}\n\n{grounded}"
    return ChatResponse(intent_id=intent_id, reply=reply, context=context)
