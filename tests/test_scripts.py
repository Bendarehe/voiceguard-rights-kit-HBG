from datetime import date
from pathlib import Path

import pytest

from scripts.check_regulatory_dates import RegulatoryCalendarError, validate_calendar
from scripts.export_skool import export_skool
from scripts.validate_sources import SourceRegistryError, validate_registry


def test_export_skool_combines_markdown_in_sorted_order(tmp_path: Path) -> None:
    src = tmp_path / "skool"
    src.mkdir()
    (src / "02.md").write_text("Second", encoding="utf-8")
    (src / "01.md").write_text("First", encoding="utf-8")
    out = tmp_path / "export.md"

    count = export_skool(src, out)
    exported = out.read_text(encoding="utf-8")

    assert count == 2
    assert exported.index("01.md") < exported.index("02.md")
    assert "First" in exported
    assert "Second" in exported


def test_validate_registry_rejects_duplicate_ids(tmp_path: Path) -> None:
    path = tmp_path / "sources.yaml"
    path.write_text(
        """
sources:
  - id: GDPR
    authority: EU
    title: GDPR
    url: https://example.test/gdpr
    scope: [B2C]
    status: in_force
    confidence: 1
    limit: Context dependent
  - id: GDPR
    authority: EU
    title: Duplicate
    url: https://example.test/duplicate
    scope: [B2C]
    status: in_force
    confidence: 1
    limit: Context dependent
""",
        encoding="utf-8",
    )

    with pytest.raises(SourceRegistryError, match="ID dupliqué"):
        validate_registry(path)


def test_validate_registry_accepts_current_registry() -> None:
    assert validate_registry(Path("data/source_registry.yaml")) >= 1


def test_validate_registry_rejects_non_https_url(tmp_path: Path) -> None:
    path = tmp_path / "sources.yaml"
    path.write_text(
        """
sources:
  - id: HTTP
    authority: Test
    title: Test
    url: http://example.test
    scope: [B2C]
    status: in_force
    confidence: 1
    limit: Context dependent
""",
        encoding="utf-8",
    )

    with pytest.raises(SourceRegistryError, match="URL non HTTPS"):
        validate_registry(path)


def test_validate_registry_rejects_invalid_confidence(tmp_path: Path) -> None:
    path = tmp_path / "sources.yaml"
    path.write_text(
        """
sources:
  - id: CONFIDENCE
    authority: Test
    title: Test
    url: https://example.test
    scope: [B2C]
    status: in_force
    confidence: 2
    limit: Context dependent
""",
        encoding="utf-8",
    )

    with pytest.raises(SourceRegistryError, match="Confiance invalide"):
        validate_registry(path)


def test_validate_calendar_rejects_stale_future_milestone(tmp_path: Path) -> None:
    path = tmp_path / "calendar.yaml"
    path.write_text(
        """
milestones:
  - id: stale_rule
    date: 2026-01-01
    status: future_at_initial_release
    action: Revoir le contenu.
    source_id: TEST
""",
        encoding="utf-8",
    )

    with pytest.raises(RegulatoryCalendarError, match="stale_rule"):
        validate_calendar(path, today=date(2026, 7, 17))


def test_validate_calendar_returns_near_term_alert(tmp_path: Path) -> None:
    path = tmp_path / "calendar.yaml"
    path.write_text(
        """
milestones:
  - id: ai_act_article_50
    date: 2026-08-02
    status: future_at_initial_release
    action: Vérifier le message de transparence.
    source_id: TEST
""",
        encoding="utf-8",
    )

    alerts = validate_calendar(path, today=date(2026, 7, 17))

    assert alerts == [
        "ALERTE — ai_act_article_50 dans 16 jour(s): Vérifier le message de transparence."
    ]
