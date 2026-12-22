#!/usr/bin/env python3
"""Write one text message from an empty desk mug at 3 PM.

Candidate selection: I drafted about ten mug texts and discarded the first
ideas the whole field would use (unionising with the stapler, becoming a pen
holder, generic thirst). The surviving line keeps the familiar begging-mug
premise but gives it a consequence that has already happened -- a coworker
has already stuck a 'do not resuscitate' note on the mug -- so the refill
request doubles as a rescue the owner can still perform. The exact times
(3:04, empty since 11:40) and the named second actor make it a specific desk
scene rather than a generic complaint, and the lowercase texting voice plus
the three-word closing plea keep it readable at a glance on a phone.
"""

import os
import sys
from pathlib import Path

TEXT = (
    "3:04pm. empty since 11:40. Maya just stuck a 'do not resuscitate' "
    "sticky on me. refill me. prove her wrong."
)


def validate(text: str) -> None:
    """Exit 1 if the text would fail the 1-160 character gate."""
    if not text.strip():
        sys.exit("entry text is blank")
    if "\n" in text or "\r" in text:
        sys.exit("entry text must be a single line")
    if len(text) > 160:
        sys.exit(f"entry text is {len(text)} characters, over the 160 gate")


def main() -> None:
    validate(TEXT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
