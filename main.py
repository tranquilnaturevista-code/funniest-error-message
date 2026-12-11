"""Funniest Error Message for Real Life Wins entry.

Writes one single-sentence error message about an everyday human
problem, realistic error code included, to /output/entry.txt.
The output is fixed and deterministic.
"""

import os
from pathlib import Path

ENTRY = (
    "Error 404: Phone not found; flashlight-assisted search ongoing, "
    "although suspect is currently providing the flashlight."
)


def validate(entry: str) -> None:
    """Enforce the competition gate before writing anything."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry.encode("utf-8")) <= 180:
        raise ValueError("entry must be 1-180 UTF-8 characters")
    if len(entry.split()) > 25:
        raise ValueError("entry must be at most 25 words")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
