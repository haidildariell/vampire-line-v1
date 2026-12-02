"""Sell Sunscreen to a Vampire — entry program.

Writes a single line of copy to /output/entry.txt.
Deterministic: the same constant string on every run, no randomness,
no time, no network, no input.
"""

from pathlib import Path

LINE = (
    "Your son's soccer final is at noon on Saturday. Buy the sunscreen, "
    "stand on the sideline, and be the dad shouting himself hoarse "
    "instead of the dad watching from a basement window."
)


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
