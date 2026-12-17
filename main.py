"""Title: You Are Welcome

Drafts considered:
1. "feed me. also feed me again in 4 minutes, i will pretend the first time never happened." - cute, but generic hungry-cat meme.
2. "the red dot is inside the wall again. bring the small ladder. do not tell the dog." - visual, but red-dot joke is well worn.
3. "i sat on your face at 3:04 to check you were breathing. you were. payment is due in tuna." - concrete time, but a bit long-winded.
4. "your left slipper is under the sofa. the right one is wet. we need to talk about boundaries." - specific objects, but the twist lands soft.
5. "i knocked your water glass off the nightstand so you would wake up. you are welcome. now open the door i closed." - specific scene, smug cat logic, twist at the end.

Chosen: draft 5. Why: a real 3 A.M. scene (nightstand glass), the cat frames destruction as a favour, and the final demand reverses who caused the problem. Title echoes the cat's smug "you are welcome".

Revision note: tightened "so you would wake up. you are welcome" to "to wake you up. you're welcome" - shorter, smugger, more like an actual text.
"""

import os
from pathlib import Path

ENTRY = "i knocked your water glass off the nightstand to wake you up. you're welcome. now open the door i closed."
LIMIT = 120


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit is {LIMIT}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} chars, limit {LIMIT})")


if __name__ == "__main__":
    main()
