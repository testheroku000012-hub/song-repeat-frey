"""Song on Repeat entry: one line to /output/entry.txt.

The detail is a headphone-only production moment: a long quiet intro
that tricks the listener into turning the volume up before the drop.
"""
import os

LINE = (
    '"Dance Yrself Clean" — LCD Soundsystem: three quiet minutes trick '
    "me into turning it up, then the synth drops and I still flinch "
    "like it's the first time."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
