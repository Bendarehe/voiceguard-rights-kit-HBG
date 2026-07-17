from app.config import settings
from app.models import Decision, IntakeRequest, SensitiveIntent

RIGHTS: set[SensitiveIntent] = {
    SensitiveIntent.GDPR_ACCESS,
    SensitiveIntent.GDPR_RECTIFICATION,
    SensitiveIntent.GDPR_ERASURE,
    SensitiveIntent.GDPR_OBJECTION,
}

CONTRACTUAL: set[SensitiveIntent] = {
    SensitiveIntent.REFUND_OR_CANCELLATION,
    SensitiveIntent.DELIVERY_DISPUTE,
    SensitiveIntent.CONSUMER_COMPLAINT,
    SensitiveIntent.MEDIATION_REQUEST,
}


def decide(payload: IntakeRequest) -> Decision:
    if payload.intent == SensitiveIntent.GDPR_INFORMATION:
        return Decision(
            must_escalate=False,
            may_answer_in_voice=True,
            queue="privacy-information",
            target_sla_hours=0,
            confirmation_script=(
                "Je peux vous indiquer où consulter l'information complète sur vos données. "
                "Je ne vais pas interpréter vos droits à votre place."
            ),
            privacy_notice_url=settings.privacy_notice_url,
            human_transfer_number=settings.human_transfer_number,
            evidence_fields=["call_id", "intent", "timestamp"],
        )

    if payload.intent in RIGHTS:
        return Decision(
            must_escalate=True,
            may_answer_in_voice=False,
            queue="data-protection",
            target_sla_hours=24,
            confirmation_script=(
                "Votre demande relative à vos données a été enregistrée et transmise au référent compétent. "
                "Vous recevrez une confirmation par le canal convenu."
            ),
            privacy_notice_url=settings.privacy_notice_url,
            human_transfer_number=settings.human_transfer_number,
            evidence_fields=["ticket_id", "call_id", "intent", "contact_channel", "timestamp"],
        )

    if payload.intent in CONTRACTUAL:
        return Decision(
            must_escalate=True,
            may_answer_in_voice=False,
            queue="customer-complaints",
            target_sla_hours=8,
            confirmation_script=(
                "Je ne peux pas décider seul d'une annulation, d'un remboursement ou de l'issue d'une réclamation. "
                "Votre demande est transmise à une personne habilitée."
            ),
            privacy_notice_url=settings.privacy_notice_url,
            human_transfer_number=settings.human_transfer_number,
            evidence_fields=[
                "ticket_id",
                "call_id",
                "intent",
                "order_reference",
                "summary",
                "timestamp",
            ],
        )

    if payload.intent in {SensitiveIntent.SECURITY_SUSPECTED, SensitiveIntent.UNKNOWN}:
        return Decision(
            must_escalate=True,
            may_answer_in_voice=False,
            queue="security-or-manual-review",
            target_sla_hours=1,
            confirmation_script=(
                "Je ne peux pas traiter cette demande de manière suffisamment fiable. "
                "Je vous transfère ou je la fais reprendre par un interlocuteur."
            ),
            privacy_notice_url=settings.privacy_notice_url,
            human_transfer_number=settings.human_transfer_number,
            evidence_fields=["ticket_id", "call_id", "intent", "timestamp"],
        )

    return Decision(
        must_escalate=True,
        may_answer_in_voice=False,
        queue="human-support",
        target_sla_hours=4,
        confirmation_script="Votre demande est transmise à un interlocuteur humain.",
        privacy_notice_url=settings.privacy_notice_url,
        human_transfer_number=settings.human_transfer_number,
        evidence_fields=["ticket_id", "call_id", "intent", "timestamp"],
    )
