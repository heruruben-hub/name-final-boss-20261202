"""Name the Final Boss — writes one original final-boss name to entry.txt."""

import os
from pathlib import Path

ENTRY = "Xarvath, the Unmade"
MAX_CHARS = 60


def _validate(entry: str) -> None:
    assert 1 <= len(entry) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"
    assert "\n" not in entry and entry.strip() == entry, "entry must be one line"


def main() -> None:
    _validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
