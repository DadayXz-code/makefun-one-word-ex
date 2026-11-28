"""One Word From Your Ex — entry program.

Writes exactly one word, the word my ex would use to describe me,
to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when the
variable is unset).

Deterministic: no clock, no randomness, no network. Python stdlib only.
"""

import os

WORD = "refundable"
# The word: "refundable". An ex does not call you a monster — she returns
# you like a faulty product and asks for her money back. One word, no
# explanation needed, and painfully relatable: everyone has been sent back.


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
