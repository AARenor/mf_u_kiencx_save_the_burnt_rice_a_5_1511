"""Write one short make.fun entry: three steps to save scorched rice."""

import os
import sys
from pathlib import Path

TEXT = "Off the heat, lid off, rice out of the middle into a warm bowl. Bread over the crust, lid back on, five minutes. The bread is the only part of dinner that gets thrown out."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dest = Path(out_dir)
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
