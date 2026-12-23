import os

# The suitcase speaks: overpacked, over-shopped, then abandoned
# by the door with the damp swimsuit still inside.
LINE = (
    "You packed for five days, shopped for ten, and left me by "
    "the door still holding your damp swimsuit."
)
LIMIT = 160


def main():
    if "\n" in LINE or not 1 <= len(LINE) <= LIMIT:
        raise ValueError(f"line must be 1-{LIMIT} chars, one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
