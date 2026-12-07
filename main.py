#!/usr/bin/env python3
"""One-line cat-name entry for make.fun.

Writes a single line of plain text -- a cat's name and the real reason
behind it -- to entry.txt in the output directory.

The line: my cat is called Biscuit because the first night he came home
he kneaded my chest for an hour straight, and I have not slept properly
since. Short, honest, one stroke: the name comes from the habit.
"""

import os

LINE = (
    "My cat's called Biscuit because the first night home he kneaded "
    "my chest for an hour straight and I haven't slept properly since."
)


def main() -> int:
    # Gate self-check (RULES.txt): entry.txt must be UTF-8 text of
    # 1 to 280 characters, not only white space, on a single line.
    assert 1 <= len(LINE) <= 280, "line outside the 1-280 char gate"
    assert LINE.strip() != "", "line must not be only white space"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
