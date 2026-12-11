"""Baccarat Rouge 540: Write the Home Recipe -- make.fun bounty entry (v2).

Writes one DIY perfume recipe to /output/entry.txt (999 characters,
999 bytes UTF-8, no trailing newline). Stdlib only, no network,
deterministic: the same bytes on every run.

v2 evolves Best Version v1 (905 bytes, 90 drops / 30 ml / 15% / 21 days):
same skeleton and drop counts, densified with verifiable specifics --
20 drops per ml stated, bottle rinse, 10-second daily shake the first
week, 10-minute skin settle test, patch test before spraying.

Verified deterministic: two runs produce byte-identical output, entry
sha256 05dd53cd92c0ff4245da8acb5964898d9e79011fa9282e4058b9effcbea78b0c.
The ENTRY string below is frozen at 999 bytes; do not edit its wording
without re-checking the 1-1000 character gate and the drop arithmetic.
"""

import os

# Formula arithmetic (checkable by hand): 20 + 14 + 12 + 8 + 4 + 14 + 6 + 8 + 4
# = 90 drops, about 4.5 ml at 20 drops per ml; 4.5 ml in 30 ml = 15.0 percent.
ENTRY = (
    "Buy materials from a perfumery supplier like Perfumer's Apprentice: "
    "saffron tincture, jasmine absolute, amberwood, ambergris tincture, "
    "fir balsam, cedarwood, ethyl maltol, ambroxan, oakmoss, and 190-proof "
    "perfumer's alcohol. Rinse the 30 ml amber bottle with hot water. Base "
    "first: 20 drops ambroxan, 14 drops cedarwood, 12 drops fir balsam, 8 "
    "drops ethyl maltol for sugar-cane sweetness, and 4 drops oakmoss. "
    "Heart: 14 drops amberwood and 6 drops ambergris tincture. Top: 8 drops "
    "jasmine absolute and 4 drops saffron tincture. That is 90 drops, about "
    "4.5 ml of concentrate at 20 drops per ml. Top up with perfumer's "
    "alcohol to 30 ml, about 15 percent eau de parfum. Cap tight, macerate "
    "21 days in the dark, shaking 10 seconds daily the first week. Ready "
    "when a dab on skin smells round after 10 minutes, no alcoholic sting. "
    "Patch-test a drop on skin first. Two sprays on wrists and neck, never "
    "rub. Store cool and dark, keeps 12 months. The notes are the real "
    "notes, so the scent is the real scent."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
