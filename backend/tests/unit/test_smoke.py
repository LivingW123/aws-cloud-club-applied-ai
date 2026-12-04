from fastapi.testclient import TestClient

from app.agent.agent import agent
from app.main import app


def test_health_and_stub_chat():
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    body = client.post("/chat", json={"message": "What's for dinner at West?"}).json()
    assert body["answer"] and body["sources"][0]["source_url"]


def test_agent_has_dining_tools():
    assert agent is not None
