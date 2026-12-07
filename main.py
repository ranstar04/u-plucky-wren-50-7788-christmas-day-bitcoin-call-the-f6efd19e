"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes a tight, evidence-based Bitcoin outlook (796 characters) to
/output/entry.txt. Standard library only; no network access.
"""

import os

ENTRY = (
    "Bitcoin trades near $46,300 on 7 December, up 6% in a day after "
    "plunging to $40,953, its lowest since January 2024. The fall was "
    "not one shock: November lost 23%, US spot ETFs saw a record "
    "$6.2bn outflow, and on 3 December BTC fell 11.8% after the "
    "NSA/CISA quantum-encryption warning, with $2bn of leveraged "
    "longs liquidated. A 25bp Fed hike on 9 December is 99% priced, "
    "and the 10-year yield is above 5%, so dear money still caps "
    "risk. The rebound looks like short-covering, not renewed ETF "
    "demand. Into Christmas, thin holiday liquidity should amplify "
    "moves both ways, while the priced-in Fed decision removes one "
    "overhang. Call: $48,000 on Christmas Day, range "
    "$43,000-$53,000, 55% confidence. Wrong if ETF outflows resume "
    "above $500m a day, the Fed turns hawkish, or BTC breaks below "
    "$42,000."
)


def main():
    # Gate: the entry must be 1-800 characters, not only whitespace.
    if not 1 <= len(ENTRY) <= 800 or not ENTRY.strip():
        raise ValueError("entry must be 1-800 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
