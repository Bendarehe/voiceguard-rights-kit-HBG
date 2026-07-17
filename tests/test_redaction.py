from app.redaction import redact


def test_redacts_phone_email_and_order() -> None:
    result = redact("Appelez +33 6 12 34 56 78, a.personne@example.com, CMD-ABC123")
    assert "+33" not in result
    assert "a.personne" not in result
    assert "CMD-ABC123" not in result


def test_keeps_non_sensitive_operational_words() -> None:
    result = redact("Le client demande un rappel demain matin.")
    assert result == "Le client demande un rappel demain matin."
