# SPDX-License-Identifier: MIT
"""One Line Only: Your Cat's Honest Review of You.

Writes the entry line to entry.txt in the output directory.
"""
import hashlib
import os
import sys

ENTRY = "He bought me a bed. I sleep on his keyboard. His performance review is due."

# The cat's verdict in three beats: the human's gift refused, the keyboard
# claimed as the real bed, and the tables turned — now the human is the one
# being reviewed. Short enough that the tie-break (fewer bytes) helps us.


def main() -> int:
    if "\n" in ENTRY or len(ENTRY) > 120:
        print("entry must be one line of at most 120 characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    data = (ENTRY + "\n").encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    with open(dest, "rb") as f:
        written = f.read()
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(data).hexdigest():
        print("entry.txt mismatch after write", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
