"""Write one deadpan excuse for being late to /output/entry.txt.

The competition gate accepts UTF-8 text of 1 to 200 characters.
Locally, when /output is not writable, fall back to ./out/entry.txt
so the same program can be tested outside the grader sandbox.
"""

import os

ENTRY = (
    "Sorry I'm late — at 7:58 my goldfish faked its death for attention, "
    "and I couldn't leave before the dramatic resurrection at 8:20."
)


def validate(entry: str) -> None:
    """Enforce the gate locally: one non-blank line, 1-200 characters."""
    assert entry.strip(), "entry must not be blank"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert 1 <= len(entry) <= 200, f"entry is {len(entry)} characters, gate is 1-200"


def write_entry(entry: str) -> str:
    """Write to /output/entry.txt, falling back to ./out/entry.txt locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(entry + "\n")
        return path
    except OSError:
        os.makedirs("out", exist_ok=True)
        path = os.path.join("out", "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(entry + "\n")
        return path


def main() -> None:
    validate(ENTRY)
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
