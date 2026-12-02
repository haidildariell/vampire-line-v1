"""Sell Sunscreen to a Vampire — entry program.

Writes a single line of copy to /output/entry.txt.
Deterministic: the same constant string on every run, no randomness,
no time, no network, no input.

Why this line works: the second beat is not "vampires burn in the sun"
but a named, concrete stake — a dad missing his son's soccer final.
The closing image is concrete and visible: a dad shouting himself
hoarse on the sideline, versus one watching from a basement window.
"""

from pathlib import Path

LINE = (
    "Your son's soccer final is at noon on Saturday. Buy the sunscreen, "
    "stand on the sideline, and be the dad shouting himself hoarse "
    "instead of the dad watching from a basement window."
)


def validate(line: str) -> None:
    """Enforce the competition gates for a one-line entry.

    Raises ValueError with a clear message when the line fails:
    not a string, empty or whitespace-only, longer than 199
    characters, spanning more than one line, or not encodable
    as UTF-8.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not line.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if len(line) > 199:
        raise ValueError(f"entry is {len(line)} characters, over the 199 limit")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("utf-8")


def write_entry(line: str) -> Path:
    """Validate the line, then write it to /output/entry.txt."""
    validate(line)
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    return target


def main() -> None:
    write_entry(LINE)


if __name__ == "__main__":
    main()
