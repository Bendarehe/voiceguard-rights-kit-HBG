from pathlib import Path


def export_skool(src: Path, out: Path) -> int:
    sections = ["# Export Classroom Skool\n"]
    for path in sorted(src.rglob("*.md")):
        sections.append(f"\n---\n\n<!-- SOURCE: {path} -->\n\n")
        sections.append(path.read_text(encoding="utf-8"))
    out.write_text("".join(sections), encoding="utf-8")
    return len(sections) // 2


def main() -> None:
    src = Path("skool")
    out = Path("skool-export.md")
    export_skool(src, out)
    print(f"Export créé : {out}")


if __name__ == "__main__":
    main()
