"""Excuse of a bus that drove right past your stop.

Emits exactly one sentence (English, spoken by the bus itself, at
most 280 characters) as entry.txt under the directory named by
MAKEFUN_OUTPUT_DIR, falling back to /output. Nothing beyond the
standard library is imported.
"""

import os
from pathlib import Path

ENTRY = "You waved at me with a coffee in one hand and your phone in the other every day this week, so today I waved back and kept driving."
MAX_CHARS = 280
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def check_line(line):
    if line != line.strip() or not line:
        raise ValueError("blank or padded line")
    if len(line.splitlines()) != 1:
        raise ValueError("more than one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"excuse runs {len(line)} characters, cap is {MAX_CHARS}"
        )
    if not line.endswith(".") or ". " in line:
        raise ValueError("entry must be exactly one sentence")
    return line


def emit(line, folder):
    target = Path(folder)
    target.mkdir(parents=True, exist_ok=True)
    destination = target / OUTPUT_FILENAME
    destination.write_text(line + "\n", encoding="utf-8")
    return destination


def resolve_output_dir():
    """MAKEFUN_OUTPUT_DIR wins; blank or unset falls back to /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return configured or DEFAULT_OUTPUT_DIR


def main():
    emit(check_line(ENTRY), resolve_output_dir())


if __name__ == "__main__":
    main()
