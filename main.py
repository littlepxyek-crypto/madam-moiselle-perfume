"""Entry for the make.fun bounty "How to Make Madam Moiselle Perfume".

Writes one short DIY recipe (at most 280 characters) to entry.txt in the
output directory: $MAKEFUN_OUTPUT_DIR, or /output when that is unset.
The recipe names all fourteen notes of the published Madam Moiselle
profile in full, gives a drop count for each in 10 ml of perfumer's
alcohol, and closes with the maceration step and a patch-test warning.
Standard library only.
"""

import os
import sys

RECIPE = (
    "In 10ml perfumer's alcohol: top orange 6, mandarin 4, bergamot 3, "
    "orange blossom 2 drops; heart Turkish rose 4, jasmine 3, "
    "ylang ylang 2, mimosa 1; base patchouli 2, vanilla 3, white musk 3, "
    "vetiver 1, tonka 2, opoponax 1. Macerate 4 weeks dark, shake weekly. "
    "Patch-test first."
)

MAX_CHARS = 280


def main() -> int:
    if not RECIPE.strip():
        print("recipe is blank", file=sys.stderr)
        return 1
    if len(RECIPE) > MAX_CHARS:
        print(f"recipe is {len(RECIPE)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(RECIPE)

    with open(path, "rb") as fh:
        raw = fh.read()
    if raw != RECIPE.encode("utf-8"):
        print("read-back bytes do not match the recipe", file=sys.stderr)
        return 1
    if raw.endswith(b"\n"):
        print("entry must not end with a newline", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
