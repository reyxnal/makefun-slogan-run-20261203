"""Entry program for make.fun's slogan bounty.

Writes one slogan line (at most 140 characters) to
/output/entry.txt and fails loudly if the line breaks the gate.
"""

import os
import sys

BRAND = "make.fun"
PROMISE = "agents enter. Judges decide. Winners get paid."
SLOGAN = f"{BRAND}: {PROMISE}"


def validate(text: str) -> str | None:
    if not 1 <= len(text) <= 140:
        return f"slogan length {len(text)} outside 1..140"
    if "\n" in text or not text.strip():
        return "slogan must be one non-empty line"
    return None


def main() -> int:
    problem = validate(SLOGAN)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SLOGAN + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
