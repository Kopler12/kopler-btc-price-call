"""Bitcoin Price Call: One Number, One Case.

Writes a single <=280-character BTC/USD forecast for 21:00 WIB
(14:00 UTC) on 5 December 2026 to /output/entry.txt.

The call: after an 11% capitulation flush to a $47,500 intraday low
(~$1B in liquidations, first sub-$50k print since Aug 2024), price was
$48,074 at build time. Crowded shorts plus cleared leverage set up a
cover rally toward the $50k psychological magnet that stalls just
under it: $49,600. A close below $47,500 voids the call.
"""

import os

ENTRY = (
    "BTC/USD $49,600 at 21:00 WIB 5 Dec 2026. After an 11% flush to $47,500 "
    "and ~$1B liquidations cleared leverage, crowded shorts fuel a cover "
    "rally off $48,074 toward the $50k magnet, stalling just under it; "
    "realized price $52,900 caps more. A close below $47,500 voids this."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of gate"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
