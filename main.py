"""Write one funny excuse for being late to work to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late \u2014 I negotiated with my snooze button "
    "for 40 minutes, and technically I won."
)


def main() -> None:
    # Gate guard: one non-blank line, 1-140 characters once stripped.
    assert "\n" not in LINE and 1 <= len(LINE.strip()) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
