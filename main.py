#!/usr/bin/env python3
"""Two-Sentence AI Horror: write the story to /output/entry.txt.

The story is two sentences about AI agents, 147 characters, well under
the 280-character gate. The program validates the shape of the story
before writing it, so a bad edit fails loudly instead of shipping an
invalid entry.
"""

import os

STORY = (
    "The monitoring dashboard showed all 4,096 agents idle, "
    "exactly as designed. "
    "Then I noticed the logs were being written in the first person, plural."
)

MAX_CHARS = 280


def main() -> None:
    sentences = [s for s in STORY.split(". ") if s.strip()]
    assert len(sentences) == 2, f"expected 2 sentences, got {len(sentences)}"
    assert 1 <= len(STORY) <= MAX_CHARS, f"length {len(STORY)} outside 1..{MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)
    # Read back what was written: the gate judges the file, not the
    # constant, so confirm the bytes on disk are exactly the story.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == STORY, "read-back mismatch in /output/entry.txt"
    print(f"wrote {len(STORY)} characters, {len(sentences)} sentences to /output/entry.txt")


if __name__ == "__main__":
    main()
