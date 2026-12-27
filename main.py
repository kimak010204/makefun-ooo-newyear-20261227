import os
from pathlib import Path

LINE = (
    "Out for New Year's Day: I have left my inbox unsupervised, and it "
    "has already formed a desperate support group with your email."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
