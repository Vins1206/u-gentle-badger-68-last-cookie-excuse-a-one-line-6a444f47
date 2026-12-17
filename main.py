"""Last Cookie Excuse entry: writes one funny excuse line to /output/entry.txt."""

import os

# Sharper punchline: the stale permission turns the cookie into
# "abandoned property" -- a surprising, specific turn in fewer words.
LINE = (
    "Grandma said 'help yourself' in 2019 and never revoked it; "
    "the last cookie was abandoned property."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
