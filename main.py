#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI — make.fun bounty entry.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027: a price call plus a measurable claim about agent-driven volume.
"""

PREDICTION = (
    "By 31 December 2027, Bitcoin closes above $150,000 and AI agents "
    "autonomously execute at least 10% of on-chain BTC volume — most "
    "holders won't notice, but the mempool will."
)


def main() -> None:
    import os
    import re

    text = PREDICTION.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1-200"
    assert text == PREDICTION, "entry must be exactly one line"
    # The brief demands a line plainly on subject (Bitcoin AND AI agents)
    # and specific enough to be proven right or wrong: both subjects named,
    # plus at least one checkable number (a price and a share of volume).
    assert "Bitcoin" in text and "AI agents" in text, "line must name both subjects"
    assert re.search(r"\$\d[\d,]*", text) and re.search(r"\d+%", text), \
        "line needs a checkable price and a checkable percentage"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PREDICTION)


if __name__ == "__main__":
    main()
