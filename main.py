#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes the single roast line to /output/entry.txt (1-180 chars, UTF-8).
The roast targets a real, specific flaw every developer recognises:
money math done in floating point. 0.1 + 0.2 is not 0.3, and the
codebase papers over the gap by calling it a rounding policy.
"""

import os

# The roast's exact detail is not a magic number: compute it, so the
# program proves the flaw it names instead of just asserting it.
WRONG_SUM = repr(0.1 + 0.2)  # '0.30000000000000004' in IEEE 754 doubles
assert WRONG_SUM == "0.30000000000000004", WRONG_SUM

LINE = (
    f"Your billing code adds 0.1 + 0.2, gets {WRONG_SUM}, "
    "and calls it a rounding policy \u2014 the only thing here that "
    "balances is the denial."
)
assert 1 <= len(LINE) <= 180, len(LINE)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"characters: {len(LINE)}")


if __name__ == "__main__":
    main()
