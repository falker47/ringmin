"""Heuristic repair of the seam of the n = 3200 witness read as a cyclic word.

The line witness of paper_assets/line_upper ends with the mark 1 and starts
with the mark 0.913, so closing it into a cycle pays a step of 0.956 at the
seam.  This script rearranges a window around the seam to lower the growth
per period of the periodic word (the circumference of the cyclic placement).

Usage:  python explore/seam_search.py OUT.json [SEED] [PROPOSALS]
Output: OUT.json holds the repaired cyclic order as {"n", "order"}.
Float arithmetic, random proposals: nothing here is evidence.
"""
import json
import math
from pathlib import Path
import random
import sys

import numpy as np

from g0_reformulation_check import envelope_steps, load_witness


def costs(signs):
    """Step costs of the envelope recursion on an array of signs."""
    return np.array([cost for cost, _ in envelope_steps(signs.tolist())], dtype=float)


def growth(order, n):
    s = np.sqrt(np.array(order) / n)
    N = len(s)
    c = costs(np.tile(s, 3))
    return float(c[2 * N:].sum())


def main(argv):
    out_path = argv[1]
    seed = int(argv[2]) if len(argv) > 2 else 1
    proposals = int(argv[3]) if len(argv) > 3 else 30000
    cert = load_witness()
    n = cert["n"]
    order = cert["order"]
    N = len(order)
    base = growth(order, n)
    # rotate: the old seam sits in the middle of `word`
    half = N // 2
    word = order[half:] + order[:half]
    seam = N - half
    lo, hi = seam - 150, seam + 150          # evaluation span
    wlo, whi = seam - 40, seam + 40          # positions allowed to change
    rng = random.Random(seed)

    def local(w):
        return float(costs(np.sqrt(np.array(w[lo:hi]) / n)).sum())

    best = local(word)
    start = best
    for _ in range(proposals):
        cand = list(word)
        swap = rng.random() < 0.5
        i, j = rng.randrange(wlo, whi), rng.randrange(wlo, whi)
        if swap:
            cand[i], cand[j] = cand[j], cand[i]
        else:
            cand.insert(j, cand.pop(i))
        val = local(cand)
        if val <= best:
            best, word = val, cand
    new = growth(word, n)
    print(json.dumps({"seed": seed, "proposals": proposals,
                      "growth_before": base, "growth_after": new,
                      "local_before": start, "local_after": best,
                      "C_upper_before": base / n / math.pi,
                      "C_upper_after": new / n / math.pi}, indent=1))
    Path(out_path).write_text(json.dumps({"n": n, "order": word}), encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv)
