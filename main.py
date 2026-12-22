#!/usr/bin/env python3
"""Write one funny excuse for forgetting to reply to a text."""
import os
from pathlib import Path

LINE = (
    "Sorry, I read your text in the shower, gave the shampoo bottle a "
    "brilliant 7:42 a.m. reply, and by the time I dried off my brain "
    "had filed you under 'answered'."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
