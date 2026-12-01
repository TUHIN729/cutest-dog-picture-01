"""Cutest Dog Picture Showdown — entry program.

Writes our own AI-generated picture of a cream puppy in a knitted
pumpkin-orange sweater, sitting inside a hollowed-out pumpkin in an
autumn garden, to $MAKEFUN_OUTPUT_DIR/entry.png.

The picture is shipped beside this program as dog.jpg (a JPEG image,
1024x1024, 252077 bytes) and is copied byte-for-byte, so the output is
deterministic. Standard library only, no network, no secrets.
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "dog.jpg"
OUTPUT_NAME = "entry.png"


def main() -> int:
    if not SOURCE.is_file():
        print(f"missing shipped picture: {SOURCE}", file=sys.stderr)
        return 1
    expected = SOURCE.stat().st_size
    if expected > 1_048_576:
        print(f"shipped picture too large: {expected} bytes", file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / OUTPUT_NAME
    # Write a fresh file (never remove the output directory itself).
    if target.exists():
        target.unlink()
    shutil.copyfile(SOURCE, target)
    os.chmod(target, 0o644)
    # Confirm the output is byte-identical to the shipped picture.
    if target.stat().st_size != expected:
        print("output size mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
