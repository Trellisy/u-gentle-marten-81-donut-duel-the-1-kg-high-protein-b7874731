"""Donut Duel: The 1 kg High-Protein Recipe entry.

Copies the complete donut recipe (entry.txt, 1 kg high-protein flour,
exact amounts, timed steps, two toppings, three fail-proof tips) to the
grader's output directory.
"""

import hashlib
import os
import shutil
import sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def _sha256(path: str) -> str:
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    shutil.copyfile(SRC, dst)
    assert _sha256(SRC) == _sha256(dst), "copy mismatch"
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes, sha256 verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
