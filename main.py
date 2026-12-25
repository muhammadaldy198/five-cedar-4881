"""Five-week Santal 33-inspired recipe, patient cure first.

Five weeks rounds the dry woods without dulling the spark;
sandalwood leads, suede leather and papyrus smoke settle.
"""

import os

LINES = [
    "Five-Week Santal: inspired-by Santal 33, 30.0g",
    "Cosmetic-grade only. Weigh 0.1g steps, tare each time.",
    "BASE, scale 3.7g: sandalwood oil 1.6g, Iso E Super 0.7g,",
    "leather accord 0.4g, cedarwood 0.3g, musk 0.4g, cashmeran 0.3g.",
    "HEART, scale 4.8g: iris accord 0.4g, ambroxan 10% in DPG 0.4g,",
    "cypriol (papyrus smoke) 0.3g. Swirl 30 seconds, rest 5 minutes.",
    "TOP, scale 5.4g: cardamom 0.4g, violet accord 0.2g.",
    "Add perfumer's alcohol 24.6g, swirl. Total 30.0g, 18% EdP.",
    "Cap, shake 1 minute. Macerate cool/dark 35 days, shake daily week 1,",
    "then twice weekly. Test day 14/35: dry sandalwood leads, suede",
    "leather, papery cedar, iris powder, cardamom spark, soft musk.",
    "Fix: if still harsh day 35, rest 7 more days before wearing.",
    "If cloudy, chill 24h, filter once. Decant only when clear.",
    "IFRA: if a supplier limit is lower, cut it, add alcohol instead.",
    "WARNING patch test: one drop, inner elbow, wait 24h before wider use.",
    "Stop if red/itchy. Keep from eyes, flame, children. Never use neat.",
]
TEXT = "\n".join(LINES)


def main():
    base = [1.6, 0.7, 0.4, 0.3, 0.4, 0.3]
    heart = [0.4, 0.4, 0.3]
    top = [0.4, 0.2]
    assert round(sum(base), 1) == 3.7
    assert round(sum(base + heart), 1) == 4.8
    assert round(sum(base + heart + top), 1) == 5.4
    assert round(5.4 + 24.6, 1) == 30.0
    assert round(5.4 / 30.0 * 100) == 18
    for note in ("sandalwood", "cardamom", "iris", "violet", "ambroxan",
                 "leather", "papyrus", "cedar", "musk", "cashmeran"):
        assert note in TEXT.lower(), note
    assert 960 <= len(TEXT) <= 1000, len(TEXT)
    assert "patch test" in TEXT and "35 days" in TEXT and "IFRA" in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
