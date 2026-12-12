"""Entry program for a three-ingredient recipe competition.

The competition expects a single short line in /output/entry.txt.
This module keeps that line in one constant so the output is
deterministic across repeated runs.
"""

from pathlib import Path

ENTRY = (
    "Slice 500g potatoes paper-thin, layer with 300ml garlic cream, "
    "bake 160°C/50 min until bronzed and bubbling, rest 10 min — "
    "dauphinoise luxury, no cheese."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts characters in the file.
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
