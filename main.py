#!/usr/bin/env python3
"""Write the Bitcoin next-Friday price entry to /output/entry.txt (or $OUT_DIR/entry.txt)."""

import os

ENTRY = "BTC $46,750 on Fri Dec 18: after last week's FOMC hike, leveraged longs keep unwinding and thin year-end books amplify the slide."


def main() -> None:
    out_dir = os.environ.get("OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
