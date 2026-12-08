"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction to /output/entry.txt.
The line commits to a concrete 2027 outcome: AI agents overtaking humans
as on-chain transactors, and a Bitcoin year-end price level driven by
agent treasuries becoming the largest new buyers.
"""

import os

PREDICTION = (
    "In 2027, AI agents will outnumber humans as on-chain transactors on "
    "Solana, and Bitcoin closes the year above $250,000 as agent treasuries "
    "become its largest new buyers."
)


def main():
    # The gate allows 1-200 characters of UTF-8 text; enforce it here so a
    # too-long line can never be written by accident.
    assert 1 <= len(PREDICTION) <= 200, len(PREDICTION)
    assert PREDICTION.strip(), "prediction must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PREDICTION)


if __name__ == "__main__":
    main()
