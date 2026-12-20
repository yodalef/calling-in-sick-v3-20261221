"""Entry writer for the calling-in-sick one-liner contest.

The joke: a plain food-poisoning excuse that keeps talking and
accidentally confesses how last night actually went.
"""

import os
import sys

# The excuse itself. Kept well under the 160-character gate.
EXCUSE = (
    "Can't come in, food poisoning. In my defense, the gas-station "
    "sushi was a 3 a.m. dare, and Greg still owes me twenty bucks "
    "for eating it."
)

CHAR_LIMIT = 160


def main() -> int:
    # Guard the gate locally so a bad edit fails loudly, not silently.
    if not 1 <= len(EXCUSE) <= CHAR_LIMIT:
        print(f"excuse is {len(EXCUSE)} chars, limit is {CHAR_LIMIT}",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)

    print(f"wrote {len(EXCUSE)} chars to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
