"""The Worst Review Comment, One Line.

Writes one single-line code review comment to /output/entry.txt.
Deterministic: the same fixed text every run. Python 3.13, stdlib only.

The comment is aimed squarely at the change, not the person: it names a
real, specific wrong (fixing a bug by deleting the test that caught it)
in the deadpan voice of an annoyed senior engineer — no throat clearing,
no setup, every word doing work.
"""

import os

ENTRY = "This PR fixes the bug by deleting the test that caught it. Bold strategy."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
