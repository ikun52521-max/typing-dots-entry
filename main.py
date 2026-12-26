"""Typing Dots, Then Nothing: The One-Liner Contest.

Writes one line (at most 140 characters) to /output/entry.txt,
as the competition gate requires. It carries the required
believable personal detail — cold tea, one damp sock — so the
vanishing dots land in a lived-in moment, not a generic one.
"""

import os

# Personal detail first, punchline on the dots walking out.
LINE = (
    "Great, a novel's coming — meanwhile my tea's cold, one "
    "sock's still damp, and the dots just left like they owed "
    "me money."
)

MAX_CHARS = 140


def main():
    # Mirror the sealed gate locally so an over-long edit fails
    # here instead of silently scoring zero.
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE, "line must be a single line"
    assert len(LINE) <= MAX_CHARS, f"{len(LINE)} chars, over {MAX_CHARS}"

    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
