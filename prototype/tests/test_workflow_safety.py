from unittest.mock import Mock

from fastapi.testclient import TestClient

from prototype.backend.app import main


def test_dispute_requires_verification_and_explicit_confirmation(monkeypatch):
    monkeypatch.setenv("NEXASSIST_MOCK_DISPUTES", "1")
    monkeypatch.delenv("REDIS_URL", raising=False)
    save = Mock()
    monkeypatch.setattr("prototype.backend.app.dialogue.mock_dispute.save_case", save)
    client = TestClient(main.app)

    for message in (
        "I disagree with a charge on my statement",
        "confirm dispute",
        "verify demo",
        "yes",
    ):
        assert client.post("/api/chat", json={"message": message}).status_code == 200
        save.assert_not_called()

    reply = client.post("/api/chat", json={"message": "confirm dispute"}).json()
    assert "Mock dispute filed" in reply["reply"]
    save.assert_called_once()


def test_agent_routes_require_token(monkeypatch):
    monkeypatch.setenv("NEXASSIST_DEMO_AGENT_TOKEN", "test-only")
    client = TestClient(main.app)
    assert client.get("/api/demo/evaluation").status_code == 403
    assert client.post("/api/demo/handoffs/example/accept").status_code == 403
    assert (
        client.put(
            "/api/demo/cases/example/resolution", json={"outcome": "resolved"}
        ).status_code
        == 403
    )
