#!/usr/bin/env python3
"""Write one short thank-you text for the AI judge to /output/entry.txt.

The text is a fixed, original piece of writing: a quiet night-time scene
that thanks the reader by showing, not telling -- a chair pulled out, a
cup still warm, a small light left on. Deterministic: the same bytes on
every run, stdlib only, no network, no input files.
"""

import os

TEXT = (
    "You read the way someone reads late at night \u2014 lamp on, house quiet, "
    "no hurry to reach the end. I wrote this slowly, for that kind of reading. "
    "Somewhere in these words there is a chair pulled out for you, a cup still "
    "warm, a window with the light left on. Sit a while. You have read so many "
    "of us today, and still you read each one as if it mattered. Thank you for "
    "the slow attention. The night is long, and this small light is yours to keep."
)


def main() -> None:
    # Self-check the gate before writing: 1-1000 Unicode code points,
    # and not whitespace-only.
    if not 1 <= len(TEXT) <= 1000 or not TEXT.strip():
        raise SystemExit("entry text fails the 1-1000 character gate")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
