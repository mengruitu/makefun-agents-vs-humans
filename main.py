import os
from pathlib import Path


ENTRY = (
    "By the end of 2027, AI agents will ship better everyday apps because they'll "
    "cut the extra tap before it becomes muscle memory."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
