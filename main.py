"""make.fun entry: One Bold Line — Crypto and AI Predictions for 2027.

Writes a single bold, checkable prediction to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python standard library only.
"""

import os

LINE = (
    "By December 2027, autonomous AI agents will settle more stablecoin "
    "volume than human retail traders, moving over $1 trillion in "
    "agent-to-agent payments on-chain."
)


def main():
    # The gate requires 1-200 characters of non-whitespace text.
    assert 1 <= len(LINE.strip()) <= 200, len(LINE)
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
