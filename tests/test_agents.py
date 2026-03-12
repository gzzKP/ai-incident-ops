import pytest

from ai_incident_ops.agents import classifier, root_cause, summary, llm


class DummyResponse:
    def __init__(self, text):
        self.text = text


def fake_chat(prompt: str, model: str | None = None) -> str:
    # return a predictable JSON based on keywords in prompt
    if "Classify" in prompt:
        return '{"classification":"Mechanical Failure"}'
    if "root cause" in prompt.lower():
        return '{"root_cause":"valve stuck","confidence":95,"recommended_action":"replace valve"}'
    if "summarize" in prompt.lower():
        return "Three sentence summary."
    return ""


@pytest.fixture(autouse=True)
def patch_llm(monkeypatch):
    # the modules import ``chat`` directly, so patch each location
    monkeypatch.setattr(classifier, "chat", fake_chat)
    monkeypatch.setattr(root_cause, "chat", fake_chat)
    monkeypatch.setattr(summary, "chat", fake_chat)


def test_classify_incident_returns_json():
    result = classifier.classify_incident("Some incident text")
    assert "classification" in result


def test_root_cause_structure():
    result = root_cause.root_cause("Some incident text")
    assert "root_cause" in result
    assert "confidence" in result


def test_summary_short():
    result = summary.summarize("Text")
    assert result.startswith("Three sentence")
