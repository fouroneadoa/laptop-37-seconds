"""Write the dying laptop's one-line last words to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "At 1%, I've got 37 seconds left: just enough to update "
    "that app you deleted in 2019."
)


def validate_entry(text):
    """Return the entry unchanged when it fits the 1-120 character gate."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1-120 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    return text


def output_directory():
    """Prefer the grader's directory, then the local fallback."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    return Path(configured) if configured else Path("/output")


def write_entry():
    """Validate and write the single line as UTF-8, creating the folder."""
    text = validate_entry(ENTRY)
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(text, encoding="utf-8")
    return target


def main():
    write_entry()


if __name__ == "__main__":
    main()
