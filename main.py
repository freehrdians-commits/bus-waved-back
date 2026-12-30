"""Write the one-sentence bus excuse to entry.txt.

The competition gate runs this program and then reads a single
UTF-8 text file from the output directory.  The sentence is told
from the bus driver's point of view: all week the waiting rider
has greeted the bus with both hands full, so today the driver
finally returns the wave -- and sails straight past the stop.

Only the Python standard library is used, so the program runs
anywhere a plain python3 interpreter is available.
"""

import os
from pathlib import Path

# The exact entry sentence.  It is a single sentence, it stays
# well inside the 280 character limit, and it carries no leading
# or trailing padding.
ENTRY = (
    "You waved at me with a coffee in one hand and your phone "
    "in the other every day this week, so today I waved back "
    "and kept driving."
)

# Name of the file the gate expects inside the output directory.
OUTPUT_FILENAME = "entry.txt"

# Environment variable that points at the output directory, plus
# the fallback used when the variable is not set.
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"

# Hard limits from the gate description.
MIN_CHARACTERS = 1
MAX_CHARACTERS = 280


def validate_entry(text):
    """Raise ValueError unless *text* is one clean sentence.

    The checks mirror the gate rules: the text must be non-empty,
    at most 280 characters, confined to a single line, free of
    surrounding padding, and finished with a full stop.  A full
    stop followed by a space anywhere before the end would mean
    a second sentence has crept in, so that is rejected too.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text:
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not have surrounding padding")
    if len(text) < MIN_CHARACTERS:
        raise ValueError("entry is shorter than the minimum length")
    if len(text) > MAX_CHARACTERS:
        raise ValueError("entry exceeds the 280 character limit")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must fit on a single line")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    if ". " in text:
        raise ValueError("entry must be exactly one sentence")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if "\t" in text:
        raise ValueError("entry must not contain tab characters")
    for character in text:
        if ord(character) < 32 or ord(character) == 127:
            raise ValueError("entry must not contain control characters")
    if text.endswith(".."):
        raise ValueError("entry must end with a single full stop")
    if text.count(".") != 1:
        raise ValueError("entry must contain exactly one full stop")
    if not text[0].isupper():
        raise ValueError("entry should start with a capital letter")
    return text


def resolve_output_dir(environ=None):
    """Return the directory that should receive entry.txt.

    The gate sets MAKEFUN_OUTPUT_DIR; when it is missing or empty
    the conventional /output directory is used instead.  Passing
    an explicit mapping keeps the function easy to test.
    """
    source = os.environ if environ is None else environ
    configured = source.get(OUTPUT_ENV_VAR, "")
    if configured and configured.strip():
        return Path(configured)
    return Path(DEFAULT_OUTPUT_DIR)


def write_entry(text, output_dir):
    """Validate *text* and write it, plus a newline, to disk.

    Parent directories are created as needed so a fresh output
    location never causes a failure.  The file is written as
    UTF-8 and the path of the finished file is returned.
    """
    checked = validate_entry(text)
    destination_dir = Path(output_dir)
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / OUTPUT_FILENAME
    destination.write_text(checked + "\n", encoding="utf-8")
    return destination


def main():
    """Entry point: resolve the output directory and write.

    A short summary is printed afterwards so a human running the
    program by hand can see at a glance that the entry is one
    sentence of a sensible length, without opening the file.
    """
    output_dir = resolve_output_dir()
    written_to = write_entry(ENTRY, output_dir)
    word_count = len(ENTRY.split())
    print(
        f"Wrote one sentence ({len(ENTRY)} characters, "
        f"{word_count} words) to {written_to}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
