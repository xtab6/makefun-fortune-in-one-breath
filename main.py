"""Write the Fortune in One Breath entry to /output/entry.txt.

One line of fortune-cookie wisdom for a person living in 2026: a
single sentence, short enough to fit a paper slip, spoken in one
breath — the em-dash joins the two halves instead of a second
sentence. The line is 76 characters, inside the 1..80 gate.
Deterministic: the exact same line on every run. No network, no
randomness, no input read, stdlib only.
"""

import os
import shutil

LINE = (
    "The scroll never ends; your life does \u2014 "
    "guard your attention like a fortune."
)

MIN_CHARS = 1
MAX_CHARS = 80


def _clean_output_dir(out_dir):
    """Remove only the contents of the output dir, never the dir itself."""
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main():
    text = LINE
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit("entry out of gate: not 1..80 characters")
    if not text.strip() or text.strip() != text:
        raise SystemExit("entry out of gate: blank or padded")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry out of gate: must be a single line")
    # One sentence: the line ends with its single full stop, and no
    # sentence break (". " or "! " or "? ") hides inside it.
    if text.count(".") != 1 or ". " in text or "! " in text or "? " in text:
        raise SystemExit("entry out of gate: must be one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    _clean_output_dir(out_dir)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
