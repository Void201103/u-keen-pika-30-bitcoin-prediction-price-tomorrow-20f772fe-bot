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
import os

ENTRY = (
    "Bitcoin closes Sunday, Dec 6 at $52,900. The Dec 3 flush ran $59,640 "
    "to $50,855, and the bounce already retraced a third of it to ~$53,800. "
    "With quantum fears unresolved and thin weekend liquidity, it fades to "
    "the 23.6% retracement, $52,928. Wrong on a close above $54,220."
)

MAX_CHARS = 280


def check_gate(text: str) -> None:
    """The sealed scorer's gate, checked locally before writing."""
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    assert text.strip(), "entry is only whitespace"
    assert text.encode("utf-8"), "entry is not UTF-8 text"


def main() -> None:
    check_gate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
