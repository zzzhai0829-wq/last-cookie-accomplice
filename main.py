#!/usr/bin/env python3
"""The last-cookie excuse: print it and save it as the entry.

One line, at most 120 characters, judged two at a time. Grandpa's
wink sets the scene; the accomplice plea is the punchline, so the
line stays exactly as written. Reviewed 2026-12-19 evening: 112
characters, inside the 120 gate, single sentence.
"""

from pathlib import Path

ENTRY = (
    "Grandpa winked at the last Christmas cookie and said, "
    "'You know what to do,' so legally I'm just the accomplice."
)


def main() -> None:
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
