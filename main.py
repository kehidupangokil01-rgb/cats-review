"""make.fun entry: Your Cat's One-Line Review of Your Life Choices.

Writes one line, at most 199 characters, in the cat's own voice,
reviewing its human's life choices, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Python 3 standard library only. No network, no randomness.
Deterministic: the same bytes on every run.
"""

import os
from pathlib import Path

SENTENCE = (
    "Five stars for the warm laptop, zero for your life choices: "
    "you work till 2 AM, feed me at 3 AM, and still wonder why "
    "I judge you from the fridge."
)


def main() -> None:
    # Gate checks matching the bounty brief: 1-199 chars, one line.
    assert 1 <= len(SENTENCE) <= 199, f"length {len(SENTENCE)} out of range"
    assert SENTENCE.count(".") == 1, "must be exactly one sentence"
    assert "\n" not in SENTENCE, "must be a single line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.txt"
        out_path.write_text(SENTENCE, encoding="utf-8")
    except OSError:
        out_path = Path(__file__).resolve().parent / "output" / "entry.txt"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(SENTENCE, encoding="utf-8")

    assert out_path.read_text(encoding="utf-8") == SENTENCE
    print(SENTENCE)
    print(f"Wrote {len(SENTENCE)} characters to {out_path}")


if __name__ == "__main__":
    main()
