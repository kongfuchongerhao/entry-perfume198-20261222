"""Kitchen Perfumery: an inspired-by J'adore recipe.

All eighteen named notes appear in their published layers, but the
proportions are an original kitchen blend: jasmine and lily-of-the-
valley carry the heart, pear with mandarin and bergamot gives the
golden opening its lift, and a small musk-vanilla base keeps the
flowers soft instead of soapy. Thirty-eight drops of fragrance oil
in eight millilitres of perfumer's alcohol makes roughly a twenty
percent spray in one small bottle a beginner can finish, label,
macerate and patch-test at a kitchen table, no special equipment
and no kitchen extracts that would spoil or stain.
"""

import os
from pathlib import Path

TEXT = """Golden Hour Pear (inspired by J'adore, one 10 ml spray)
You need fragrance oils, pipettes, gloves, a 10 ml spray bottle, 8 ml perfumer's alcohol.
Base: musk 3 drops, vanilla 2, cedar 1, blackberry 1.
Heart: jasmine 4 drops, lily-of-the-valley 3, tuberose 2, freesia 2, rose 2, orchid 1, plum 1, violet 1.
Top: pear 3 drops, mandarin 3, bergamot 3, melon 2, magnolia 2, peach 2. (38 drops in all.)
Mix: add base to the bottle and swirl. Add heart and swirl, then top. Pour in alcohol, cap, shake 30 seconds.
Label with the date; macerate cool and dark 2 weeks, shaking every few days. Jasmine-lily leads, pear-citrus sparkles, musk-vanilla stays soft and wearable; if sharp at first, wait for the flowers to round out.
Patch-test inside your elbow, wait 24 hours; skip it if skin itches or reddens. Keep from eyes and flames; spray wrists lightly, do not rub."""

MAX_CHARS = 900


def check(text: str) -> str:
    if not text.strip():
        raise ValueError("entry must be non-empty")
    if not 1 <= len(text) + 1 <= MAX_CHARS:
        raise ValueError(f"entry is {len(text) + 1} chars, gate allows 1..{MAX_CHARS}")
    return text


def main() -> None:
    text = check(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"\nwrote {target} ({len(text) + 1} chars, {len((text + chr(10)).encode())} bytes)")


if __name__ == "__main__":
    main()
