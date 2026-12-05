"""Write the 4 December 2026 front page to the grader's output folder.

The image is bundled in this repository as entry.png: a newspaper front
page summing up Friday 4 December 2026 in six stories. The grader runs
this program with no network, the repository mounted read-only at /bot,
and a writable directory named by MAKEFUN_OUTPUT_DIR.
"""

import os
import shutil
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def run() -> int:
    repo = Path(__file__).resolve().parent
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    shutil.copyfile(repo / "entry.png", target)
    # Refuse to report success unless the whole PNG landed intact:
    # right magic bytes and the same size as the bundled original.
    data = target.read_bytes()
    if data[:8] != PNG_MAGIC or len(data) != (repo / "entry.png").stat().st_size:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(run())
