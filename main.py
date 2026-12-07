"""Write the Christmas Day Bitcoin call entry text to /output/entry.txt.

The text is a tight Bitcoin outlook: where BTC stands on 7 December 2026,
the three drivers that matter into Christmas, and one Christmas Day price
call with a range and a stated confidence. The program writes exactly the
judge-filtered text below and nothing else.
"""

import os
from pathlib import Path

ENTRY = (
    "Christmas Day call: $47,000 ($44,000-$50,000), 55% confidence. "
    "BTC is $47,100 on 7 December, up 7% in 24 hours after a weekend low "
    "of $40,953, its lowest since January 2024. Driver 1: Reuters reports "
    "fears that AI advances could threaten current encryption, pushing "
    "money toward safer assets. Driver 2: thin December liquidity — "
    "4 December swung from $52,853 to $42,000 intraday. Driver 3: the "
    "bounce is short-covering, not fresh demand; the 7-day return is "
    "still -21%. The fear premium lingers without breaking the market, "
    "so the range holds into Christmas."
)


def output_path() -> Path:
    """Where the entry text goes: $MAKEFUN_OUTPUT_DIR, else /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    if not 1 <= len(ENTRY) <= 800 or not ENTRY.strip():
        raise SystemExit("entry text is outside the 1-800 character gate")
    output_dir = output_path()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
