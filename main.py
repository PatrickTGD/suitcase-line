import os

# The suitcase speaks: overpacked, over-shopped, then abandoned
# by the door with the damp swimsuit still inside.
LINE = (
    "You packed for five days, shopped for ten, and left me by "
    "the door still holding your damp swimsuit."
)
LIMIT = 160
OUTPUT_PATH = "/output/entry.txt"


def validate_line(line):
    # The suitcase gets one line, damp swimsuit and all.
    if "\n" in line or "\r" in line:
        raise ValueError("suitcase line must be one line")
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"suitcase line must be 1-{LIMIT} chars")
    return line


def main():
    validate_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
