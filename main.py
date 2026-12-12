"""Funniest Loading Screen Tip for Real Life — make.fun entry.

Writes one loading screen tip (a single sentence, at most 25 words,
within the 1-160 character gate) to /output/entry.txt.
Pure standard library, deterministic: same output on every run.
The tip keeps the loading screen voice — second person, short, a little
fake helpfulness — and turns once on a small, familiar adult chore.
"""

import os

TIP = (
    "Tip: Take the trash out before it's full; it only becomes urgent "
    "at midnight, in the rain, while you're wearing socks."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TIP + "\n")


if __name__ == "__main__":
    main()
