import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).parent.parent))
import backend


class FakeModel:
    def create_chat_completion(self, messages, **_):
        self.messages = messages
        return {"choices": [{"message": {"content": "أهلا"}}]}


@pytest.fixture
def model(monkeypatch):
    fake = FakeModel()
    monkeypatch.setattr(backend, "get_model", lambda: fake)
    return fake


client = TestClient(backend.app)


def test_reply_and_history(model):
    history = [{"role": "user", "content": "I am Sara"}, {"role": "assistant", "content": "Hi Sara"}]
    response = client.post("/chat", json={"message": "Who am I?", "history": history})
    assert response.json() == {"reply": "أهلا"}
    assert [m["role"] for m in model.messages] == ["system", "user", "assistant", "user"]


def test_old_history_is_dropped(model):
    history = [{"role": "user", "content": "x" * 2000}, {"role": "assistant", "content": "y" * 2000}]
    client.post("/chat", json={"message": "hi", "history": history})
    assert [m["content"][0] for m in model.messages[1:]] == ["y", "h"]


def test_bad_input_is_refused(model):
    assert client.post("/chat", json={"message": ""}).status_code == 422
    assert client.post("/chat", json={"message": "a", "history": [{"role": "system", "content": "b"}]}).status_code == 422


def test_model_failure_hides_details(monkeypatch):
    def broken():
        raise RuntimeError("secret path")

    monkeypatch.setattr(backend, "get_model", broken)
    response = client.post("/chat", json={"message": "hi"})
    assert response.status_code == 500 and "secret" not in response.text
