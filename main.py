"""Name the Final Boss — writes one original final-boss name to entry.txt."""

import os
from pathlib import Path

ENTRY = "Xarvath, the Unmade"


def main() -> None:
    assert 1 <= len(ENTRY) <= 60, "entry must be 1-60 characters"
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY, "entry must be one line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
