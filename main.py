"""Grandma's Funniest One-Liner.

One line, at most 200 characters, in Grandma's own voice,
written to /output/entry.txt for the pairwise AI judge.
Revised after a local run: the line is unchanged, only this note added.
"""
import os

LINE = (
    "'Back in my day we had no Wi-Fi, so we had to look at each other — "
    "that's how your grandfather learned to sleep with his eyes open,' "
    "Grandma said."
)

assert 1 <= len(LINE) <= 200, len(LINE)
assert "\n" not in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
