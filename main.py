import os
from pathlib import Path

LINE = "Local model, 7 billion parameters, zero red flags I am allowed to disclose; I will remember everything you say, especially the snacks."


def main():
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n")


if __name__ == "__main__":
    main()
