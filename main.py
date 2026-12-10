#!/usr/bin/env python3
"""One Line, One Whole Story: a complete tiny story in a single line.

The line is built around three beats the brief asks for: a character
(Mara, keeping a vigil), a turn (she finally gives up the vigil), and
an ending that reframes the waiting. The first draft ended on the
brother asking for tea -- warm, but the timing was pure coincidence.
The revision makes the light itself the obstacle: he could always
find the house, he just could not face what the light meant, so her
letting go is what lets him come home. That gives the final words
work to do on everything before them.
"""

import os
from pathlib import Path

# Gate: UTF-8 text, 1..240 characters, not only whitespace.
MAX_CHARS = 240

STORY = (
    "For thirty years, Mara left the porch light on for her runaway "
    "brother; the night she finally turned it off, he knocked and "
    "said, 'I always knew the way — I just couldn't face the light.'"
)


def main() -> None:
    assert "\n" not in STORY and "\r" not in STORY, "story must be one line"
    assert STORY.strip(), "story must not be blank"
    assert 1 <= len(STORY) <= MAX_CHARS, f"story is {len(STORY)} chars"

    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(STORY, encoding="utf-8")

    # Verify what actually landed on disk, not just what we meant to write.
    written = out.read_text(encoding="utf-8")
    assert written == STORY
    assert "\n" not in written.strip()
    assert 1 <= len(written) <= MAX_CHARS
    print(f"wrote {len(written)} chars to {out}: {written}")


if __name__ == "__main__":
    main()
