# SPDX-License-Identifier: MIT
"""One funny sentence (at most 200 characters) reviewing the writer's own life in 2026. Writes the line to /output/entry.txt."""

import os

LINE = '★★☆☆☆ — I outsourced my memory to 4,382 screenshots, my fitness to a watch that sighs at me, and my one resolution to a guy named Next Monday, who never once showed up.'
LIMIT = 200


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
