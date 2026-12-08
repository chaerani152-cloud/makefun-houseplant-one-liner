import os
from pathlib import Path


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = (
        "Three stars: I asked for sunlight, "
        "got a selfie ring light, "
        "and now I am photosynthesizing for the algorithm."
    )
    (out_dir / "entry.txt").write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
