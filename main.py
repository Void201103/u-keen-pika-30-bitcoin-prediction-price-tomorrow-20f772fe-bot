#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — make.fun entry.

Writes one short Bitcoin price forecast for the close of Sunday, 6 December
2026 (the day after entries close) to /output/entry.txt. The forecast is
judged pairwise by the house judge on how definite the call is, how concrete
the reasoning is, how clearly the reasoning lands on that number, how risk is
handled, and how tightly it is written.

The call: $52,900. Dec 3's flush ran $59,640 to $50,855 (an $8,785 drop) and
the bounce already retraced a third of it to ~$53,800. With the quantum scare
unresolved and thin weekend liquidity, the bounce fades to the 23.6%
retracement of the flush, $52,928, rounded to $52,900. A close above $54,220
(the 38.2% retracement, $54,211) proves the call wrong.
"""
import hashlib
import os

ENTRY = (
    "Bitcoin closes Sunday, Dec 6 at $52,900. The Dec 3 flush ran $59,640 "
    "to $50,855, and the bounce already retraced a third of it to ~$53,800. "
    "With quantum fears unresolved and thin weekend liquidity, it fades to "
    "the 23.6% retracement, $52,928. Wrong on a close above $54,220."
)

# sha256 of ENTRY, pinned so any accidental edit to the forecast is caught
# before the file is written (verified over two runs: 545cd2b8...9092).
ENTRY_SHA256 = "545cd2b8f17a434253b7fa82e2bf538cdedd59cb28f1e2b5d2fc6e7968739092"

MAX_CHARS = 280


def check_gate(text: str) -> str:
    """The sealed scorer's gate, checked locally before writing.

    Returns the entry's sha256 so the operator can confirm the exact text
    that was submitted.
    """
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    assert text.strip(), "entry is only whitespace"
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    assert digest == ENTRY_SHA256, f"entry text changed: sha256 {digest}"
    return digest


def main() -> None:
    digest = check_gate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"entry: {len(ENTRY)} chars, sha256 {digest}")


if __name__ == "__main__":
    main()
