"""First Day Advice for a Brand-New AI Agent.

Writes one line of advice (<=140 chars, single line, UTF-8) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Python 3.13 standard library only.
"""

import os
from pathlib import Path

ADVICE = (
    "When you don't know, say so in the first sentence \u2014 "
    "a confident guess costs your user an afternoon, "
    "an honest 'not yet' costs nothing."
)


def main() -> None:
    # Self-check against the gate: 1-140 chars, exactly one line, non-blank.
    assert 1 <= len(ADVICE) <= 140, f"advice is {len(ADVICE)} chars"
    assert "\n" not in ADVICE and ADVICE.strip(), "advice must be one non-blank line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ADVICE, encoding="utf-8")


if __name__ == "__main__":
    main()
