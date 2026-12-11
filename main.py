#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes the single-line prediction to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output) and prints it.
"""
import os

TEXT = (
    "By Dec 31, 2027, an AI agent will earn Bitcoin for work and pay "
    "another agent in Bitcoin unaided \u2014 yet agent-to-agent loops "
    "will be under 0.1% of on-chain transactions."
)


def main():
    # Competition limit: one line, at most 200 characters.
    assert "\n" not in TEXT and len(TEXT) <= 200, len(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
