#!/usr/bin/env python3
"""Write the Baccarat Rouge 540 home-recipe entry (988 chars) to entry.txt."""
import os
from pathlib import Path

ENTRY = """Ruby Amber, inspired by Baccarat Rouge 540 — 30ml at 20%
Buy pre-diluted, from a perfumery supplier: saffron accord 10%, jasmine 10%, amberwood and ambergris accords, fir balsam 10%, cedarwood, ethyl maltol 10% (sugar-cane sweetness), ambroxan 10%, oakmoss 10%.
Concentrate 6.0ml: ambroxan 1.5 + amberwood 1.2 + ambergris 0.6 + fir balsam 0.6 + cedar 0.5 + jasmine 0.5 + saffron 0.5 + ethyl maltol 0.4 + oakmoss 0.2 = 6.0ml. Add 24.0ml perfumer's alcohol: 6.0+24.0=30.0ml; 6/30=20%.
Mix base first (ambroxan, oakmoss, cedar, fir), heart next (amberwood, ambergris, sugar), jasmine and saffron last. Cap, shake 30 seconds.
Rest 3 weeks cool/dark, shaking weekly. Settled when raw alcohol vanishes and saffron glows over cotton-candy amberwood without syrup; if sharp, wait another week.
Original inspired-by blend, not the commercial formula. Patch-test 24h, respect IFRA/supplier limits for oakmoss/saffron, keep off broken skin, flammable. Wear 2 sprays max. Store sealed, upright, dark."""


def main() -> None:
    # Hand-verified arithmetic: concentrate, total, concentration.
    assert abs((1.5 + 1.2 + 0.6 + 0.6 + 0.5 + 0.5 + 0.5 + 0.4 + 0.2) - 6.0) < 1e-9
    assert 6.0 + 24.0 == 30.0
    assert 6.0 / 30.0 == 0.20
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(ENTRY, encoding="utf-8")
    os.chmod(path, 0o644)
    # Re-read and verify what was written.
    written = path.read_text(encoding="utf-8")
    assert written == ENTRY
    assert 1 <= len(written) <= 1000


if __name__ == "__main__":
    main()
