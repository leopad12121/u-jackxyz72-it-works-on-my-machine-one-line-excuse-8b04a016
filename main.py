"""It Works on My Machine: One Line Excuse.

Writes one line, the excuse after "it works on my machine", to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for
local validation). No network, no dependencies, deterministic.
"""

import os

LINE = (
    "It works on my machine — I hand-edited its database at 2am "
    "and called the damage seed data."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
