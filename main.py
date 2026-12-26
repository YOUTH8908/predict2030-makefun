"""Funniest One-Line World Prediction for 2030 — make.fun entry.

Writes one funny one-line prediction for 2030 to entry.txt.
"""
import os

LINE = (
    "By 2030, every app will have its own AI assistant, and human "
    "progress will consist of watching our assistants negotiate with "
    "their assistants to schedule meetings nobody wanted in the first place."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
