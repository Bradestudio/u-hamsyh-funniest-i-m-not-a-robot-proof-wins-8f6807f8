#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins.

Writes one sentence, at most 25 words, proving the writer is a human
and not an AI agent, to /output/entry.txt.

Deterministic, standard library only: no network, no clock, no reads
outside this repository, no randomness. The line is a fixed constant.
"""

import os
from pathlib import Path

LINE = (
    "I once sneezed so hard during a job interview that I farted, "
    "apologized to the houseplant, and still got hired."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
