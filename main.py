"""What your phone battery really thinks of you, one line.

Writes entry.txt under MAKEFUN_OUTPUT_DIR (fallback /output).
"""

import os
from pathlib import Path

BATTERY_SAYS = (
    "I'm at 3% because you charge me like an afterthought, drain me "
    "like a hobby, and opened TikTok at 4% anyway."
)


def deliver() -> Path:
    assert len(BATTERY_SAYS) <= 200
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    entry = folder / "entry.txt"
    entry.write_text(BATTERY_SAYS, encoding="utf-8")
    return entry


if __name__ == "__main__":
    print(deliver())
