import re
from typing import Final

EMAIL_RE: Final = re.compile(
    r"\b([A-Za-z0-9._%+-])[A-Za-z0-9._%+-]*(@[A-Za-z0-9.-]+\.[A-Za-z]{2,})\b"
)
PHONE_RE: Final = re.compile(r"(?<!\d)(?:\+?\d[\d .-]{6,}\d)(?!\d)")
ORDER_RE: Final = re.compile(r"\b(?:CMD|ORDER|BC|DEVIS)[-_ ]?[A-Z0-9]{3,}\b", re.IGNORECASE)


def redact(text: str) -> str:
    text = EMAIL_RE.sub(r"\1***\2", text)
    text = PHONE_RE.sub("[PHONE]", text)
    text = ORDER_RE.sub("[ORDER_REF]", text)
    return text
