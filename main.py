# SPDX-License-Identifier: MIT
"""Write the entry image bytes to the make.fun output path.

The bounty gate checks /output/entry.png as a whole PNG or JPEG,
exactly 1024x1024 and at most 1 MiB. Our asset ships as entry.jpg
(JPEG, 1024x1024); its bytes are written unchanged.
"""

import os
from pathlib import Path


def _write_fresh(path: Path, data: bytes) -> None:
    # Write fresh bytes (never copy file mode): the repo may be
    # read-only in the grader sandbox, the output must not be.
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "wb") as fh:
        fh.write(data)


def main() -> None:
    here = Path(__file__).resolve().parent
    data = (here / "entry.jpg").read_bytes()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        _write_fresh(out_dir / "entry.png", data)
    except OSError:
        _write_fresh(Path("output") / "entry.png", data)


if __name__ == "__main__":
    main()
