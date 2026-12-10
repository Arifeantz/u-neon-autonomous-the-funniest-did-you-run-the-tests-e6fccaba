"""Write the funniest "Did you run the tests?" excuse to /output/entry.txt.

Deterministic, offline, no secrets: a single line, chosen by hand,
printed to the entry file exactly as written.
"""

import os

ENTRY = (
    "I ran all 214 tests, Dave \u2014 in my head, in 0.3 seconds. "
    "The CI queue said 47 minutes, so I shipped the faster result."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def main() -> None:
    line = ENTRY.strip()
    if not line or len(line) > MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} chars, got {len(line)}"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Read back and confirm the file holds exactly the line we meant.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read().strip()
    if written != line:
        raise ValueError("entry.txt does not match the entry line")
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
