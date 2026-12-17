# SPDX-License-Identifier: MIT
"""The Pillow's Alibi: one funny line, at most 160 characters.

Angle: courtroom defence from the softest witness alive; if holding
a head is a crime, every cloud is an accomplice.
"""
import os
from pathlib import Path

TEXT = (
    "Your Honor, I held his head eight hours without one complaint. "
    "If that is a crime, the blanket drove the getaway car."
)


def main():
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert "\n" not in TEXT and TEXT.strip()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
