#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive - make.fun entry.

Writes one line, at most 160 characters, naming three ingredients
(chicken thighs, honey, lemon) and the one trick (a cold pan, skin
down, untouched) to /output/entry.txt. Fully deterministic: the same
line every run, no randomness, no network, no input files.
"""

import os
import sys

# Exactly three ingredients: chicken thighs, honey and lemon. The
# cold-pan start is the trick; the glaze is made in the pan juices.
ENTRY = (
    "4 chicken thighs skin-down, cold pan, medium heat, untouched "
    "12 min till skin shatters; flip 2, glaze with 2 tbsp honey + "
    "a lemon's juice boiled amber, rest 5."
)

MAX_CHARS = 160


def resolve_output_path():
    """Return the entry file path: argv[1], $MAKEFUN_OUTPUT_DIR, /output."""
    if len(sys.argv) > 1:
        return sys.argv[1]
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(output_dir, "entry.txt")


def validate_entry(text):
    """Check the bounty gate: one line, 1 to 160 characters."""
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1 to 160 characters"
    assert "\n" not in text, "entry must be one line"
    assert text.strip(), "entry must not be only white space"
    return text


def main():
    validate_entry(ENTRY)
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
