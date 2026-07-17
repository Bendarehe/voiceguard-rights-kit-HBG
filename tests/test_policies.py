from app.models import IntakeRequest, Requester, SensitiveIntent
from app.policies import decide


def payload(intent: SensitiveIntent) -> IntakeRequest:
    return IntakeRequest(
        intent=intent,
        call_id="call-123",
        requester=Requester(phone="+33102030405"),
        summary="Demande de test",
    )


def test_contractual_action_is_never_executed() -> None:
    decision = decide(payload(SensitiveIntent.REFUND_OR_CANCELLATION))
    assert decision.must_escalate is True
    assert decision.may_execute_contractual_action is False
    assert decision.may_answer_in_voice is False


def test_rights_request_escalates() -> None:
    decision = decide(payload(SensitiveIntent.GDPR_ACCESS))
    assert decision.queue == "data-protection"
    assert decision.target_sla_hours == 24


def test_information_can_be_answered_without_legal_interpretation() -> None:
    p = IntakeRequest(
        intent=SensitiveIntent.GDPR_INFORMATION,
        call_id="call-456",
        summary="Où lire la politique ?",
    )
    decision = decide(p)
    assert decision.may_answer_in_voice is True


def test_unknown_intent_goes_to_security_review() -> None:
    decision = decide(payload(SensitiveIntent.UNKNOWN))
    assert decision.queue == "security-or-manual-review"
    assert decision.target_sla_hours == 1


def test_human_request_goes_to_support() -> None:
    p = IntakeRequest(
        intent=SensitiveIntent.HUMAN_REQUEST,
        call_id="call-789",
        summary="Je veux parler à quelqu'un.",
    )
    decision = decide(p)
    assert decision.queue == "human-support"
    assert decision.target_sla_hours == 4
