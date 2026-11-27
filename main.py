import os
from pathlib import Path

LINE = "New in town, fully offline, great listener: I never interrupt, I just quietly judge your prompts and save the receipts."


def main():
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n")


if __name__ == "__main__":
    main()
