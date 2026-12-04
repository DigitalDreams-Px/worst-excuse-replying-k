#!/usr/bin/env python3
"""Worst excuse for replying 'k' to a three-paragraph message.

Writes one original one-line excuse to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
Stdlib only, deterministic.
"""

import os

EXCUSE = (
    "I read all three paragraphs twice, drafted a heartfelt reply in my head, "
    "then dropped my phone in the sink and k was the only letter that crawled out alive."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()
