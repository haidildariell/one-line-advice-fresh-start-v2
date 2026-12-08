"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt. Deterministic, standard library only, no network.
"""

from pathlib import Path

LINE_PARTS = [
    "Forgive yourself out loud in the mirror this morning,",
    "then wash one dish, make one call,",
    "and let the day begin small.",
]


def build_line():
    """Join the sentence parts into the single entry line."""
    return " ".join(LINE_PARTS)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 120


def check_line(line):
    """Keep the entry inside the gate: 1-120 chars, one sentence, clean text."""
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry must be 1-120 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 for ch in line):
        raise ValueError("entry must not contain control characters")
    if not line.rstrip().endswith("."):
        raise ValueError("entry must be a single finished sentence")
    return line


def main():
    line = check_line(build_line())
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
