"""Float scans of the second-neighbour dual LP (heuristic, Goal 1).

Uses the LP builder of the generator.  Prints the LP value divided by pi for
a list of (s0, k, depth).  These are float LP values, not certified bounds:
a certified bound needs the rounding, repair and exact verification done by
cert/generate_m2_certificate.py and cert/verify_m2_certificate.py.

Usage:
    python explore/lp_scan.py cutoff      # a0 scan at k = 96, depth 2
    python explore/lp_scan.py grid        # s0 = 2/5, several k and depths
    python explore/lp_scan.py quadratic   # marks (i/n)^2: the constant C_2
"""
import math
from pathlib import Path
import sys
import time

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "cert"))
from generate_m2_certificate import Builder   # noqa: E402

C_TERM = 0.1405690808452567
C2_OLD_LOWER = (434 + 4 * math.sqrt(2)) / (1587 * math.pi)


def uniform_weights(x):
    """w_l = int hat_l(s) ds: marks (i/n)^2 have uniform signs."""
    half = np.diff(x) / 2.0
    w = np.zeros(len(x))
    w[:-1] += half
    w[1:] += half
    return w


def run(s0, k, depth, quadratic=False):
    x = s0 + (1.0 - s0) * np.arange(k + 1) / k
    started = time.time()
    _, _, info = Builder(x, depth).solve(uniform_weights(x) if quadratic else None)
    value = info["lp_value"] / math.pi
    if quadratic:
        head, name, reference = "law=2 s0=%.6f" % s0, "old C_2 lower bound", C2_OLD_LOWER
    else:
        head, name, reference = "s0=%.6f a0=%.4f" % (s0, s0 * s0), "C_term", C_TERM
    print("%s k=%d depth=%d  LP/pi=%.8f  minus %s=%+.3e  rows=%d active=%d  %.1fs"
          % (head, k, depth, value, name, value - reference, info["lp_rows"],
             info["active_pairs"], time.time() - started), flush=True)


def main(argv):
    mode = argv[1] if len(argv) > 1 else "cutoff"
    if mode == "cutoff":
        for a0 in (0.10, 0.12, 0.14, 0.15, 0.16, 0.17, 0.18, 0.19, 0.195, 0.20, 0.21, 0.22, 0.24):
            run(math.sqrt(a0), 96, 2)
    elif mode == "grid":
        for k, depth in ((48, 1), (48, 2), (64, 2), (96, 1), (96, 2), (96, 3), (128, 2)):
            run(0.4, k, depth)
        for s0 in (0.39, 0.41):
            run(s0, 128, 2)
    elif mode == "quadratic":
        for s0 in (0.30, 0.34, 0.38, 0.40, 0.42, 0.46, 0.50):
            run(s0, 96, 2, quadratic=True)
        run(0.40, 128, 3, quadratic=True)
    else:
        raise SystemExit("unknown mode")


if __name__ == "__main__":
    main(sys.argv)
