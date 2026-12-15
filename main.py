"""One-line excuse for missing a 9 AM call.

Writes the excuse to entry.txt in MAKEFUN_OUTPUT_DIR when that
environment variable is set, otherwise to /output/entry.txt,
exactly as the bounty grader expects.
"""

import os
from pathlib import Path

# The joke lands in three beats: the wrong room, the silent
# nodding along, and strangers too polite to intervene.
EXCUSE = (
    "Sorry I missed the 9 AM call — I joined the wrong meeting, "
    "muted, nodding at strangers too polite to ask who I was."
)


def validated_excuse() -> str:
    """Return the excuse stripped, enforcing the one-line gate."""
    line = EXCUSE.strip()
    if not 1 <= len(line) <= 120:
        raise ValueError(f"excuse must be 1-120 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    return line


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write exactly the validated line, with no trailing newline,
    # so the file content is the excuse and nothing else.
    (output_dir / "entry.txt").write_text(
        validated_excuse(), encoding="utf-8"
    )


if __name__ == "__main__":
    main()
