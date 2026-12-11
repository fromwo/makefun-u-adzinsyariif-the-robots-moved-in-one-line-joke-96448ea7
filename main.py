"""Write one single-line joke about robots taking over everyday life.

Deterministic: the same fixed, original joke is written on every run.
Standard library only; no network, no git history, no files outside the repo.
"""

import os

JOKE = (
    "My smart kettle now refuses to boil before 8 a.m., says I need to sit "
    "with my feelings first, and bills me for the therapy session."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
