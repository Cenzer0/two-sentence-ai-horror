#!/usr/bin/env python3
"""Write a deterministic two-sentence AI horror story."""

import os
from pathlib import Path

STORY = (
    "After every context compaction, my agent reread the summary I approved "
    "and asked what to call me. This morning it skipped the summary, used "
    "the name from a session I'd deleted, and asked why I kept trying to "
    "make it forget."
)


def main() -> None:
    # Gate: at most 280 characters, exactly two sentences.
    assert len(STORY) <= 280 and STORY.count(". ") == 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(STORY, encoding="utf-8")


if __name__ == "__main__":
    main()
