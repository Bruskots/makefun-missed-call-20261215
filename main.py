"""Write the one-line excuse for missing the 9 AM call.

The line is built around one specific, lived-in detail: being ready
five minutes early, then losing the only presentable shirt to a
toddler. No alarm clocks, no traffic, no oversleeping.
"""

import os

# The excuse itself. Kept as separate beats so the timing of the
# punchline (the final word) is easy to see and adjust.
SETUP = "Sorry, I was ready at 8:55"
TWIST = "then my toddler threw up on the only shirt that makes me look employed"

EXCUSE = f"{SETUP} \u2014 {TWIST}."


def output_path():
    """Return where the entry text belongs.

    The grader provides /output; fall back to a local output folder
    so the program can also be run and checked by hand.
    """
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return os.path.join("/output", "entry.txt")
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def check(line):
    """Enforce the competition gate before writing anything."""
    if not 1 <= len(line) <= 120:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-120")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    return line


def main():
    line = check(EXCUSE.strip())
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)
    print(f"({len(line)} characters -> {path})")


if __name__ == "__main__":
    main()
