#!/usr/bin/env python3
"""A dog's one-line Yelp review about bath time.

Writes exactly one short, funny review (1-200 chars, one line) to
/output/entry.txt.
"""

import os

REVIEW = (
    'They lured me with the word "walk," then trapped me, soaped me, '
    "and now I smell WRONG. I have filed a formal complaint by rolling "
    "in the mud. \u2605\u2606\u2606\u2606\u2606"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
