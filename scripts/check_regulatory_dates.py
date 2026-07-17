from datetime import date
from pathlib import Path
from typing import Any

import yaml


class RegulatoryCalendarError(ValueError):
    """Raised when a regulatory milestone is stale or malformed."""


def _load_yaml(path: Path) -> dict[str, Any]:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise RegulatoryCalendarError(f"{path}: le document YAML doit être un objet.")
    return data


def validate_calendar(path: Path, today: date | None = None) -> list[str]:
    data = _load_yaml(path)
    effective_today = today or date.today()
    failures = []
    alerts = []
    for item in data.get("milestones", []):
        if not isinstance(item, dict):
            raise RegulatoryCalendarError("Chaque jalon doit être un objet YAML.")
        milestone = date.fromisoformat(str(item["date"]))
        delta = (milestone - effective_today).days
        if delta < 0 and item["status"] == "future_at_initial_release":
            failures.append(
                f"{item['id']} est dépassée depuis {-delta} jour(s) : mettre à jour le statut et le contenu."
            )
        elif 0 <= delta <= 30:
            alerts.append(f"ALERTE — {item['id']} dans {delta} jour(s): {item['action']}")
    if failures:
        raise RegulatoryCalendarError("\n".join(failures))
    return alerts


def main() -> None:
    alerts = validate_calendar(Path("data/regulatory_calendar.yaml"))
    for alert in alerts:
        print(alert)
    print("OK — calendrier réglementaire cohérent.")


if __name__ == "__main__":
    main()
