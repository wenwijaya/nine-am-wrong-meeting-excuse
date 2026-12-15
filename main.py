"""One-line excuse for missing a 9 AM call.

Writes the excuse to entry.txt in MAKEFUN_OUTPUT_DIR when that
environment variable is set, otherwise to /output/entry.txt,
exactly as the bounty grader expects.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I missed the 9 AM call \u2014 I was in the wrong meeting, "
    "muted, nodding at strangers too polite to tell me."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 120, len(EXCUSE)
    assert "\n" not in EXCUSE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
