#!/usr/bin/env python3
"""Kitchen perfumery entry: writes one recipe text to /output/entry.txt."""
import os, sys

TEXT = """GOLDEN HOUR IN A TEACUP: an inspired-by J'adore kitchen perfume, 10 ml roll-on (original blend, not a dupe).
Technique: warm-teacup layering - stand bottle in 40C water 10 minutes between tiers. Steep 0.5 g rose petals and 0.5 g jasmine tea in 7.5 ml jojoba oil at 40C for 30 minutes; strain in.
Base: 6 drops vanilla extract (or 0.2 g vanilla seeds), 3 drops cedarwood, 2 blackberry, 4 white-musk fragrance oil.
Heart: 5 drops jasmine, 3 rose, 2 each lily-of-the-valley, tuberose, freesia, orchid, violet and plum fragrance oils.
Top: 4 drops pear, 3 melon, 3 magnolia, 2 peach, 2 mandarin, 3 bergamot; add 1 drop honey absolute for the golden glow.
Cap, shake 30 seconds, macerate 14 days in the dark, shaking daily; rest 24 hours before use. Patch-test 1 drop inside the elbow, wait 24 hours, stop if it itches; keep off broken skin and out of eyes."""

REQUIRED_NOTES = ["pear", "melon", "magnolia", "peach", "mandarin", "bergamot",
                  "jasmine", "lily-of-the-valley", "tuberose", "freesia", "rose",
                  "orchid", "plum", "violet", "white-musk", "vanilla",
                  "cedarwood", "blackberry", "macerate", "Patch-test"]

if __name__ == "__main__":
    assert 1 <= len(TEXT) <= 900, len(TEXT)
    missing = [n for n in REQUIRED_NOTES if n not in TEXT]
    assert not missing, missing
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    d = os.path.dirname(os.path.abspath(out))
    os.makedirs(d, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT)
