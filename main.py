#!/usr/bin/env python3
"""Entry for make.fun bounty "The Funniest One-Line Thing Your Laptop Said Before Dying" ($2, https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658), by @piratedyan-02. Fixed deterministic line, gate 1-120 chars."""
import os
from pathlib import Path
LINE = "Tell my charger I loved it, my tabs I forgive them, and whoever opened 47 of them — you're on your own."
def main() -> None:
    assert 1 <= len(LINE) <= 120
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
if __name__ == "__main__":
    main()
