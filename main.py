"""Write one line: the excuse a cat gave for knocking it over.

The saturated excuses blame gravity, defend a sunbeam, or file an audit.
This cat is sincere instead: the fern had been leaning toward the window
for months like it was rehearsing its exit, so the cat helped it commit
to the decision — and refuses to be cast as the villain for respecting it.
"""

import os
import sys

LINE = (
    "Your fern had been leaning toward the window since March like it was "
    "rehearsing its exit, so I helped it commit — you're welcome, and do "
    "not make me the villain for respecting its decision."
)


def validate(line: str) -> str:
    if not line.strip():
        raise ValueError("entry must not be blank")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if len(line) > 280:
        raise ValueError(f"entry is {len(line)} characters, over the 280 limit")
    line.encode("utf-8")  # must be valid UTF-8 text
    return line


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(validate(LINE))
    print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
