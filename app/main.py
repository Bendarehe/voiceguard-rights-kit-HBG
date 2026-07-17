import logging
from collections.abc import Awaitable, Callable

import httpx
from fastapi import FastAPI, HTTPException, Request, Response

from app.config import settings
from app.models import Decision, IntakeRequest
from app.policies import decide
from app.redaction import redact

logger = logging.getLogger("voiceguard")


async def add_security_headers(
    request: Request,
    call_next: Callable[[Request], Awaitable[Response]],
) -> Response:
    response = await call_next(request)
    response.headers.setdefault("Cache-Control", "no-store")
    response.headers.setdefault("Referrer-Policy", "no-referrer")
    response.headers.setdefault("X-Content-Type-Options", "nosniff")
    response.headers.setdefault("X-Frame-Options", "DENY")
    return response


async def deliver_webhook(payload: IntakeRequest, decision: Decision, webhook_url: str) -> None:
    headers: dict[str, str] = {}
    if settings.webhook_bearer_token:
        headers["Authorization"] = f"Bearer {settings.webhook_bearer_token.get_secret_value()}"

    outbound = {
        "request": payload.model_dump(mode="json"),
        "decision": decision.model_dump(mode="json"),
    }
    async with httpx.AsyncClient(timeout=settings.webhook_timeout_seconds) as client:
        response = await client.post(webhook_url, json=outbound, headers=headers)
        response.raise_for_status()


def create_app() -> FastAPI:
    api = FastAPI(
        title="VoiceGuard Rights Gateway",
        version="0.1.0",
        description=(
            "Routage déterministe des demandes RGPD, réclamations et décisions sensibles "
            "issues d'un agent vocal."
        ),
    )
    api.middleware("http")(add_security_headers)
    return api


app = create_app()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "voiceguard-rights-gateway"}


@app.post("/v1/intake", response_model=Decision)
async def intake(payload: IntakeRequest) -> Decision:
    decision = decide(payload)
    logger.info(
        "intake call_id=%s intent=%s queue=%s summary=%s",
        payload.call_id,
        payload.intent,
        decision.queue,
        redact(payload.summary),
    )

    webhook_url = (
        settings.n8n_rights_webhook_url
        if decision.queue in {"data-protection", "privacy-information"}
        else settings.n8n_complaints_webhook_url
    )

    if webhook_url:
        try:
            await deliver_webhook(payload, decision, webhook_url)
        except httpx.HTTPError as exc:
            logger.error("webhook delivery failed: %s", type(exc).__name__)
            raise HTTPException(
                status_code=503,
                detail="La demande n'a pas pu être transmise. Basculer immédiatement vers un humain.",
            ) from exc

    return decision
