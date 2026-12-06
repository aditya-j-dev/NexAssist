import json
import os
from dataclasses import dataclass, field
from functools import lru_cache
from secrets import token_urlsafe
from threading import Lock
from time import monotonic

import psycopg

from .dispute_store import save_case


@lru_cache(maxsize=1)
def redis_client(url: str):
    from redis import Redis

    return Redis.from_url(
        url, decode_responses=True, socket_timeout=2, socket_connect_timeout=2
    )


COOKIE = "nexassist_demo_dispute"
SESSION_SECONDS = 300
DEMO_TRANSACTION = "DEMO-TXN-001"


@dataclass
class PendingDispute:
    expires_at: float
    verified: bool = False
    case_id: str = field(default_factory=lambda: f"DEMO-{token_urlsafe(16)}")
    filed: bool = False


@dataclass
class MockDisputes:
    pending: dict[str, PendingDispute] = field(default_factory=dict)
    lock: Lock = field(default_factory=Lock)

    def start(self, previous_token: str | None) -> str:
        url = os.getenv("REDIS_URL")
        if url:
            token = token_urlsafe(32)
            redis_client(url).set(
                f"nexassist:dispute:{token}",
                json.dumps({"case_id": f"DEMO-{token_urlsafe(16)}", "stage": "verify"}),
                ex=SESSION_SECONDS,
            )
            return token
        with self.lock:
            now = monotonic()
            self.pending = {
                token: item
                for token, item in self.pending.items()
                if item.expires_at > now and token != previous_token
            }
            token = token_urlsafe(32)
            self.pending[token] = PendingDispute(now + SESSION_SECONDS)
            return token

    def advance(self, token: str, message: str) -> tuple[str, bool]:
        command = message.casefold().strip()
        url = os.getenv("REDIS_URL")
        if url:
            return self.advance_redis(url, token, command)
        with self.lock:
            item = self.pending.get(token)
            if item is None or item.expires_at <= monotonic():
                self.pending.pop(token, None)
                return (
                    "This demo dispute expired. Start a new dispute to continue.",
                    True,
                )
            if item.filed:
                return f"Mock dispute already filed. Reference {item.case_id}.", True
            if command == "cancel":
                del self.pending[token]
                return "Demo dispute cancelled.", True
            if not item.verified:
                if command != "verify demo":
                    return (
                        "Type verify demo to simulate verification, or cancel.",
                        False,
                    )
                item.verified = True
                return (
                    (
                        f"Demo verification complete. To dispute {DEMO_TRANSACTION}, "
                        "type confirm dispute, or cancel."
                    ),
                    False,
                )
            if command != "confirm dispute":
                return "Type confirm dispute to file the mock case, or cancel.", False
            try:
                save_case(item.case_id, DEMO_TRANSACTION)
            except psycopg.Error:
                return "Could not save the mock dispute. Retry confirm dispute.", False
            item.filed = True
            return (
                f"Mock dispute filed for {DEMO_TRANSACTION}. Reference {item.case_id}.",
                True,
            )

    def advance_redis(self, url: str, token: str, command: str) -> tuple[str, bool]:
        from redis.exceptions import WatchError

        key = f"nexassist:dispute:{token}"
        client = redis_client(url)
        try:
            with client.pipeline() as pipe:
                pipe.watch(key)
                raw = pipe.get(key)
                if raw is None:
                    return (
                        "This demo dispute expired. Start a new dispute to continue.",
                        True,
                    )
                state = json.loads(raw)
                stage = state["stage"]
                if command == "cancel" and stage != "filing":
                    pipe.multi()
                    pipe.delete(key)
                    pipe.execute()
                    return "Demo dispute cancelled.", True
                if stage == "verify" and command != "verify demo":
                    return (
                        "Type verify demo to simulate verification, or cancel.",
                        False,
                    )
                if stage == "verify":
                    state["stage"] = "confirm"
                    pipe.multi()
                    pipe.set(key, json.dumps(state), xx=True, keepttl=True)
                    pipe.execute()
                    return (
                        f"Demo verification complete. To dispute {DEMO_TRANSACTION}, "
                        "type confirm dispute, or cancel."
                    ), False
                if command != "confirm dispute":
                    return "Type confirm dispute to file or retry the mock case.", False
                if stage == "confirm":
                    state["stage"] = "filing"
                    pipe.multi()
                    pipe.set(key, json.dumps(state), xx=True, keepttl=True)
                    if not pipe.execute()[0]:
                        return (
                            "This demo dispute expired. Start a new dispute to continue.",
                            True,
                        )
        except WatchError:
            return "The dispute changed. Please retry your last message.", False

        reference = state["case_id"]
        try:
            save_case(reference, DEMO_TRANSACTION)
        except psycopg.Error:
            return "Could not save the mock dispute. Retry confirm dispute.", False
        return (
            f"Mock dispute filed for {DEMO_TRANSACTION}. Reference {reference}.",
            True,
        )
