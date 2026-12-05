#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out — Variant A (Bitcoin wins, supply issuance).

Deterministic, no network, no randomness. Writes the final line to
/output/entry.txt first, then best-effort copies it next to this file.
"""
import os

LINE = "Bitcoin wins: post-halving issuance is ~0.8% a year vs gold's ~1.5% mine supply, capped at 21M — even a 50% crash can't mint a single coin."


def main():
    os.makedirs("/output", exist_ok=True)
    data = LINE.encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "wb") as f:
            f.write(data)
    except Exception:
        pass


if __name__ == "__main__":
    main()
