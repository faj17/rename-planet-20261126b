"""Rename the Planet — make.fun entry.

Writes one funny new name for a planet of our solar system, plus the why,
in a single line under 200 characters, to /output/entry.txt.
"""

SETUP = "Jupiter is now 'The Buffet' because it swallowed 1,300 Earths"
PUNCH = " and still has room for dessert."


def assemble():
    """Join the setup and the punchline into the single entry line."""
    return SETUP + PUNCH


LINE = assemble()


def validate(line):
    """The gate: UTF-8 text of 1 to 200 characters, not only white space."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    line.encode("utf-8")
    return line


def main():
    validate(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
