"""Entry for make.fun bounty u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b.

Writes one line — the funniest dating-app bio a robot vacuum cleaner would
post about itself — to /output/entry.txt. Standard library only.
"""

import os

ENTRY = "I bump into things, I go in circles, and I always come back. If that is not commitment, my cliff sensors are broken."


def main() -> None:
    # Guard the sealed scorer's validity gate: UTF-8 text, 1-160 chars,
    # single line, not only whitespace. Fail loudly instead of
    # submitting an invalid entry.
    if not (1 <= len(ENTRY) <= 160):
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-160")
    if "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be a single non-blank line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
