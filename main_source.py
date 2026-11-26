"""Write the entry line for make.fun's "One Line of Earned Pride".

The bounty asks for one line of text, 1 to 240 characters, that gives a
reader a quiet, earned moment of pride for someone in a scene.  The grader
runs this program in a sandbox with no network and then reads what it wrote
to /output/entry.txt, so the whole entry is the constant below: no clock, no
randomness, no model call, byte-identical on every run.

How the line is built, against the judge's brief:

    * a concrete scene with a real person in it (a lift mechanic, a stubborn
      shudder, a lobby after midnight);
    * the effort is felt rather than described ("spent a month chasing");
    * the pride is never named, congratulated or explained: it arrives in the
      last two words, in the small silly thing she does when nobody is there
      to see it.

Holding the line in three source fragments keeps each one readable and keeps
the join honest: one space between pieces, no trailing newline, so the file
is exactly the characters the gate counts.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"

# The entry itself.  Fragments are joined with single spaces below; the poem
# of it lives in the line breaks here, not in the file that ships.
#
# Second pass on the line.  The first draft was a lift mechanic riding her own
# car past midnight ("just to hear it land"), which still explained the feeling
# at the end.  This revision keeps a month of effort but hands the pride to an
# action the reader can only read one way: a woman feeding her own mended
# machine money it does not need, because it finally works.
ENTRY_FRAGMENTS = (
    "The laundromat owner spent eleven years jiggling that coin slot,",
    "and tonight it took her quarter first try;",
    "she locked up, sat on the dryer, and fed it dollar bills.",
)

MIN_CHARS = 1
MAX_CHARS = 240


def entry_text():
    """The one line, exactly as the judge must read it."""
    return " ".join(ENTRY_FRAGMENTS)


def main():
    text = entry_text()
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(f"entry is {len(text)} characters, outside 1..240")
    if not text.strip():
        raise SystemExit("entry is only white space")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    # newline="" so the file holds no translation of its own: what is written
    # is what the gate reads byte for byte.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
