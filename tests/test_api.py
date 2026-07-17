import httpx
import pytest
import respx
from fastapi.testclient import TestClient
from pydantic import SecretStr

from app.config import settings
from app.main import app

client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.headers["cache-control"] == "no-store"
    assert response.headers["x-content-type-options"] == "nosniff"


def test_intake() -> None:
    response = client.post(
        "/v1/intake",
        json={
            "intent": "consumer_complaint",
            "call_id": "vapi-call-001",
            "requester": {"phone": "+33102030405"},
            "order_reference": "CMD-42",
            "summary": "Le client conteste la date de livraison.",
            "is_consumer": True,
        },
    )
    assert response.status_code == 200
    body = response.json()
    assert body["must_escalate"] is True
    assert body["queue"] == "customer-complaints"


def test_intake_rejects_extra_fields() -> None:
    response = client.post(
        "/v1/intake",
        json={
            "intent": "gdpr_information",
            "call_id": "vapi-call-002",
            "summary": "Où est votre politique de confidentialité ?",
            "unexpected": "ignored would be unsafe",
        },
    )
    assert response.status_code == 422


def test_intake_requires_traceability_for_sensitive_action() -> None:
    response = client.post(
        "/v1/intake",
        json={
            "intent": "consumer_complaint",
            "call_id": "vapi-call-003",
            "summary": "Je veux faire une réclamation.",
        },
    )
    assert response.status_code == 422


@respx.mock
def test_intake_delivers_complaint_webhook(monkeypatch: pytest.MonkeyPatch) -> None:
    webhook_url = "https://n8n.example.test/complaints"
    monkeypatch.setattr(settings, "n8n_complaints_webhook_url", webhook_url)
    monkeypatch.setattr(settings, "webhook_bearer_token", SecretStr("test-token"))
    route = respx.post(webhook_url).mock(return_value=httpx.Response(202))

    response = client.post(
        "/v1/intake",
        json={
            "intent": "consumer_complaint",
            "call_id": "vapi-call-004",
            "requester": {"email": "client@example.com"},
            "summary": "Le client conteste une promesse de livraison.",
        },
    )

    assert response.status_code == 200
    assert route.called
    request = route.calls.last.request
    assert request.headers["authorization"] == "Bearer test-token"


@respx.mock
def test_intake_returns_503_when_webhook_fails(monkeypatch: pytest.MonkeyPatch) -> None:
    webhook_url = "https://n8n.example.test/rights"
    monkeypatch.setattr(settings, "n8n_rights_webhook_url", webhook_url)
    route = respx.post(webhook_url).mock(return_value=httpx.Response(500))

    response = client.post(
        "/v1/intake",
        json={
            "intent": "gdpr_access",
            "call_id": "vapi-call-005",
            "requester": {"email": "client@example.com"},
            "summary": "Je veux accéder à mes données.",
        },
    )

    assert route.called
    assert response.status_code == 503
    assert "Basculer immédiatement vers un humain" in response.json()["detail"]
