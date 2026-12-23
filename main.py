"""make.fun entry: what your empty mug texts you at 3 PM (<=160 chars)."""
import os
from pathlib import Path

TEXT = (
    "Three hours since the last sip. My bottom is showing. "
    "I am not above begging, but I am above the coaster."
)


def write_text(folder: Path) -> int:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(TEXT, encoding="utf-8")
    return len(TEXT)


if __name__ == "__main__":
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    n = write_text(target_dir)
    assert 1 <= n <= 160
    print(f"mug text written ({n} chars)")
