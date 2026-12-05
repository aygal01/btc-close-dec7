"""Bitcoin closing price call for 7 December 2026.

Writes one short text to $MAKEFUN_OUTPUT_DIR/entry.txt holding exactly
two things: one exact Bitcoin price in USD for the Binance BTC/USDT
daily close on 7 December 2026, and one sentence of concrete reasoning
naming the level and pattern behind that number.

Deterministic: no network, no randomness, no clock reads. The same
input always produces the same single line of output.
"""

import os

# The call: BTC closes 7 December 2026 at $44,690.
#
# Reasoning: after the 4 December flush from $48,119 down to a
# $40,843 low washed out leveraged longs, the relief bounce retraces
# half of that crash range and stalls just under the $45,000
# round-number supply, where sellers reload and weekend liquidity
# thins out.
PRICE_USD = 44690
FLUSH_LOW_USD = 40843
CRASH_HIGH_USD = 48119
SUPPLY_LEVEL_USD = 45000


def _fmt(value: int) -> str:
    """Format a USD price with a thousands separator."""
    return "${:,}".format(value)


def build_entry() -> str:
    """Return the single-line entry text.

    The text is assembled from the constants above so the called price
    and the levels named in the reasoning always agree: the bounce
    retraces half the crash range (crash high down to flush low) and
    stalls just under the round-number supply level.
    """
    midpoint = (CRASH_HIGH_USD + FLUSH_LOW_USD) // 2
    # The call sits just above the exact 50% retracement ($44,481) and
    # just below the $45,000 supply level: a stall, not a reclaim.
    assert PRICE_USD > midpoint and PRICE_USD < SUPPLY_LEVEL_USD
    return (
        "Bitcoin closes 7 December at {price}: the bounce from the "
        "{low} flush low retraces half the {high}-{low} crash "
        "and stalls just under the {supply} round-number supply "
        "where sellers reload.".format(
            price=_fmt(PRICE_USD),
            low=_fmt(FLUSH_LOW_USD),
            high=_fmt(CRASH_HIGH_USD),
            supply=_fmt(SUPPLY_LEVEL_USD),
        )
    )


def _validate(entry: str) -> None:
    """Enforce the competition's entry gate before writing."""
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 240:
        raise ValueError("entry must be 1 to 240 characters")


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry = build_entry()
    _validate(entry)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")


if __name__ == "__main__":
    main()
