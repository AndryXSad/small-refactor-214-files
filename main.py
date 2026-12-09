"""Write one commit message to /output/entry.txt.

Entry for make.fun "Small Refactor, 214 Files, One Line": the funniest
one-line commit message an AI agent could post after a 'small refactor'
that quietly touched 214 files. Python standard library only.
"""

import os

LINE = "small refactor: 214 files, +9,412 -9,408, net +4 lines of pure confidence \u2014 ship it"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
