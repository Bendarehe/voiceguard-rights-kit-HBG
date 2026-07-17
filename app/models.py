from datetime import UTC, datetime
from enum import StrEnum
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator, model_validator


def _blank_to_none(value: object) -> object:
    if isinstance(value, str) and not value.strip():
        return None
    return value


class SensitiveIntent(StrEnum):
    GDPR_INFORMATION = "gdpr_information"
    GDPR_ACCESS = "gdpr_access"
    GDPR_RECTIFICATION = "gdpr_rectification"
    GDPR_ERASURE = "gdpr_erasure"
    GDPR_OBJECTION = "gdpr_objection"
    CONSUMER_COMPLAINT = "consumer_complaint"
    DELIVERY_DISPUTE = "delivery_dispute"
    REFUND_OR_CANCELLATION = "refund_or_cancellation"
    MEDIATION_REQUEST = "mediation_request"
    HUMAN_REQUEST = "human_request"
    SECURITY_SUSPECTED = "security_suspected"
    UNKNOWN = "unknown"


class Requester(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    full_name: str | None = Field(default=None, max_length=120)
    company: str | None = Field(default=None, max_length=160)
    phone: str | None = Field(default=None, max_length=40)
    email: EmailStr | None = Field(default=None, max_length=254)

    @field_validator("full_name", "company", "phone", "email", mode="before")
    @classmethod
    def blank_identity_fields_to_none(cls, value: object) -> object:
        return _blank_to_none(value)


class IntakeRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    intent: SensitiveIntent
    call_id: str = Field(min_length=3, max_length=128, pattern=r"^[A-Za-z0-9._:-]+$")
    requester: Requester = Field(default_factory=Requester)
    order_reference: str | None = Field(default=None, max_length=80)
    summary: str = Field(min_length=1, max_length=1000)
    requested_outcome: str | None = Field(default=None, max_length=500)
    is_consumer: bool | None = None
    authentication_level: int = Field(default=0, ge=0, le=2)
    source: str = Field(default="voice_agent", max_length=40, pattern=r"^[A-Za-z0-9_.:-]+$")

    @field_validator("order_reference", "requested_outcome", mode="before")
    @classmethod
    def blank_optional_fields_to_none(cls, value: object) -> object:
        return _blank_to_none(value)

    @model_validator(mode="after")
    def refuse_excessive_identity_data(self) -> "IntakeRequest":
        if not any([self.requester.phone, self.requester.email, self.order_reference]) and (
            self.intent not in {SensitiveIntent.GDPR_INFORMATION, SensitiveIntent.HUMAN_REQUEST}
        ):
            raise ValueError("Un moyen de suivi ou une référence est requis pour cette demande.")
        return self


class Decision(BaseModel):
    model_config = ConfigDict(extra="forbid")

    ticket_id: str = Field(default_factory=lambda: f"VG-{uuid4().hex[:10].upper()}")
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    must_escalate: bool
    may_answer_in_voice: bool
    may_execute_contractual_action: bool = False
    queue: str
    target_sla_hours: int
    confirmation_script: str
    privacy_notice_url: str
    human_transfer_number: str
    evidence_fields: list[str]
