"""Funniest CAPTCHA One-Liner.

Writes one line, spoken in the CAPTCHA's own voice, to
/output/entry.txt (1-200 characters).
"""

import os


def build_entry():
    """Assemble the line from the setup, the rug-pull, and the punchline."""
    setup = "Click all the traffic lights to prove you are human. "
    rug_pull = "There are no traffic lights. There never were. "
    punchline = "I just wanted to watch you try."
    return setup + rug_pull + punchline


def main():
    entry = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
