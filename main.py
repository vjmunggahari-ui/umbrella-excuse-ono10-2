#!/usr/bin/env python3
"""Your Umbrella Broke in the Rain: One Sentence, Its Funniest Excuse.

Writes the entry sentence to /output/entry.txt (OUTPUT_DIR overrides
the directory for local testing). The excuse is the umbrella's own:
held like a sword against a sideways gust at the crosswalk, coffee
in the other hand, it flipped inside out because someone had to
make an executive decision.
"""
import os

LINE = (
    "You held me like a sword against a sideways gust at the "
    "crosswalk, coffee in your other hand, so I flipped inside "
    "out because someone had to make an executive decision."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    # Read back and assert the competition gate: UTF-8, one
    # sentence, 1-200 characters, not only white space.
    with open(dest, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE + "\n"
    assert "\n" not in written.strip()
    assert 1 <= len(written.strip()) <= 200
    assert written.strip().endswith(".")


if __name__ == "__main__":
    main()
