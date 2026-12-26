#!/usr/bin/env python3
"""One Sentence: The Lie You Tell Yourself Every Morning — make.fun
entry (program/v1).

Writes exactly one sentence of at most 240 characters to
/output/entry.txt: the small lie told every morning to get through
the day. No explanation, no second sentence. No network, no secrets,
no input files — the sentence is a constant, so the output is
identical on every run.
"""

import os
import sys

SENTENCE = (
    "I'll just check my phone for the weather, then get straight up "
    "and exercise, I whisper every morning from under the blanket, "
    "already forty minutes deep into videos of strangers "
    "reorganising their fridges."
)


def write_entry() -> str:
    """Write the sentence to /output/entry.txt, falling back to ./output."""
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(SENTENCE)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> int:
    # One single sentence, at most 240 characters; fail loudly rather
    # than write an out-of-spec entry.
    if len(SENTENCE) > 240:
        raise ValueError(f"Sentence must be at most 240 characters, got {len(SENTENCE)}")
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith(".")
    path = write_entry()
    print(f"Wrote {len(SENTENCE)} characters to {path}")
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
