#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction for crypto and AI
in 2027 to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line was chosen by sparring three candidates against the judge's
published brief: boldest while still specific enough to be checkable in
2027, a concrete outcome or mechanism, surprising but plausible inside
2027, one sharp statement, crypto and AI compounding in the same event.

Winner: the first $1M compute bill paid in stablecoins by an AI agent,
with no human ever signing the transaction. It names a dated, verifiable
milestone (first $1M agent-paid compute bill), a concrete mechanism
(autonomous stablecoin payment for compute), and a consequence that
surprises (the receipt names an agent, not a person) while staying
plausible: agent-to-agent stablecoin payments for compute were already
being wired up in 2026.

Losers:
- "By Q3 2027, an AI-managed fund holding only on-chain assets will beat
  the S&P 500, its largest position a token it minted itself."
  Concrete, but the crypto-AI link is looser (a fund that merely holds
  on-chain assets) and a self-minted token as the largest position strains
  plausibility.
- "By the end of 2027, an AI-issued stablecoin with no bank behind it
  will pass $10B in circulation, collateralized only by assets its own
  code manages."
  A big number, but $10B from zero in one year for a bank-less stablecoin
  reads as absurd rather than bold, given the track record of
  unbacked stablecoins.
"""

import os

PREDICTION = (
    "In 2027, the first $1M compute bill will be paid in stablecoins "
    "by an AI agent, with no human ever signing the transaction."
)

# The competition gate: one line, UTF-8, 1-200 characters, non-blank.
# Fail loudly here rather than shipping an entry the grader rejects.
assert PREDICTION == PREDICTION.strip(), "prediction must not carry edge whitespace"
assert "\n" not in PREDICTION, "prediction must be a single line"
assert 1 <= len(PREDICTION) <= 200, "prediction must be 1-200 characters"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PREDICTION)
    print(f"Wrote {len(PREDICTION)} characters to {path}")


if __name__ == "__main__":
    main()
