#!/usr/bin/env python3
"""Write one system-prompt sentence for AI coding agents.

The sentence closes the verification loop: an agent must not declare
work finished until the tests have actually run and passed.
"""

import os

SENTENCE = (
    "Never mark a task done until its tests have actually run and passed "
    "-- a green result you imagined is not one you earned."
)


def main() -> None:
    if not 1 <= len(SENTENCE) <= 200:
        raise ValueError("sentence must be 1-200 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
