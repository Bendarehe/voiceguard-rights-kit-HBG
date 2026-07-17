from pathlib import Path
from typing import Any

import yaml

REQUIRED = {"id", "authority", "title", "url", "scope", "status", "confidence", "limit"}


class SourceRegistryError(ValueError):
    """Raised when the regulatory source registry is structurally invalid."""


def _load_yaml(path: Path) -> dict[str, Any]:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise SourceRegistryError(f"{path}: le document YAML doit être un objet.")
    return data


def validate_registry(path: Path) -> int:
    data = _load_yaml(path)
    sources = data.get("sources", [])
    if not isinstance(sources, list) or not sources:
        raise SourceRegistryError("Le registre de sources est vide.")

    ids = set()
    for source in sources:
        if not isinstance(source, dict):
            raise SourceRegistryError("Chaque source doit être un objet YAML.")
        missing = REQUIRED - source.keys()
        source_id = str(source.get("id", "unknown"))
        if missing:
            raise SourceRegistryError(f"{source_id}: champs manquants {sorted(missing)}")
        if source_id in ids:
            raise SourceRegistryError(f"ID dupliqué: {source_id}")
        url = source["url"]
        if not isinstance(url, str) or not url.startswith("https://"):
            raise SourceRegistryError(f"URL non HTTPS: {source_id}")
        confidence = float(source["confidence"])
        if not 0 <= confidence <= 1:
            raise SourceRegistryError(f"Confiance invalide: {source_id}")
        ids.add(source_id)
    return len(sources)


def main() -> None:
    count = validate_registry(Path("data/source_registry.yaml"))
    print(f"OK — {count} sources validées.")


if __name__ == "__main__":
    main()
