"""Generator of a gap-duality certificate (NOT part of the proof).

Usage:  python -B generate/make_gap_certificate.py N DELTA_NANO OUT.json
                                                   [--lp-cache FILE.npz] [--max-depth 8]

Nothing here is trusted: the statement is the one the verifier
cert/verify_gap_certificate.py proves on the file written by this script.
The two share no code.

Steps
  1. Float linear program of research/cstar_structure_2026-12 (Section 6.2
     of that note, scripts/gap_dual_lp.py; the construction is repeated here
     so that this folder does not import from that one): maximise D(a, R)
     over a piecewise linear on N cells of [1/2, 1] and R >= 0 nondecreasing,
     piecewise linear on N cells of [9/25, 1/2], under
         x y >= a(x) + a(y) + R(x y/(x + y))   at the pairs of nodes.
     HiGHS interior point through scipy.  With --lp-cache the solution is
     stored and read back, so that several margins use the same solution.
  2. Rounding to integers over D = 2^50:
         a_i = floor((a_i - delta/2) D),   delta = DELTA_NANO * 1e-9,
         R_j = floor(R_j D), set to 0 where the float value is below 1e-9
               and made nondecreasing by lowering (from the top down).
  3. claim = D(a, R)/pi rounded down to 12 decimals, with exact rationals
     and the upper bound 3.141592653589793239 of pi.

No random numbers.  The LP solution depends on the scipy version at the
1e-9 level; the certificate that is kept is the stored file, not a rerun.
"""
import argparse
import json
import math
import os
import time
from fractions import Fraction

import numpy as np
import scipy
import scipy.sparse as sp
from scipy.optimize import linprog

FLO = Fraction(9, 25)            # R = 0 on signs up to 9/25
DEN_BITS = 50
ZERO_BELOW = 1e-9
PI_UP = Fraction(3141592653589793239, 10 ** 18)


def hat_weights(nodes):
    """Weights w_i with  sum_i w_i g(x_i) = int g(x) 2x dx  for piecewise-linear g."""
    left, right = nodes[:-1], nodes[1:]
    step = right - left
    w = np.zeros(len(nodes))
    w[:-1] += step * (2 * left + right) / 3
    w[1:] += step * (left + 2 * right) / 3
    return w


def float_grids(N):
    """The nodes of a on [1/2, 1] and of R on [FLO, 1/2]."""
    flo = float(FLO)
    k = np.arange(N + 1)
    return 0.5 + 0.5 * k / N, flo + (0.5 - flo) * k / N


def solve_lp(N):
    flo = float(FLO)
    x, f = float_grids(N)
    I, J = np.triu_indices(N + 1, 0)
    theta = x[I] * x[J] / (x[I] + x[J])
    pos = (theta - flo) / (0.5 - flo) * N
    cell = np.clip(np.floor(pos).astype(int), 0, N - 1)
    lam = pos - cell
    inside = theta > flo
    rows = np.arange(len(I))
    r = np.concatenate([rows, rows, rows[inside], rows[inside]])
    c = np.concatenate([I, J, N + 1 + cell[inside], N + 2 + cell[inside]])
    v = np.concatenate([np.ones(len(I)), np.ones(len(I)), 1 - lam[inside], lam[inside]])
    nv = 2 * N + 2
    pairs = sp.csr_matrix((v, (r, c)), shape=(len(I), nv))
    mono = sp.csr_matrix((np.concatenate([np.ones(N), -np.ones(N)]),
                          (np.concatenate([np.arange(N), np.arange(N)]),
                           np.concatenate([N + 1 + np.arange(N), N + 2 + np.arange(N)]))),
                         shape=(N, nv))
    A = sp.vstack([pairs, mono]).tocsr()
    b = np.concatenate([x[I] * x[J], np.zeros(N)])
    objective = np.concatenate([2 * hat_weights(x), hat_weights(f)])
    bounds = [(None, None)] * (N + 1) + [(0, None)] * (N + 1)
    start = time.time()
    res = linprog(-objective, A_ub=A, b_ub=b, bounds=bounds, method="highs-ipm")
    if res.status != 0:
        raise RuntimeError("LP not solved: " + res.message)
    return res.x[:N + 1], res.x[N + 1:], -res.fun, time.time() - start


def lp_solution(N, cache):
    if cache and os.path.exists(cache):
        stored = np.load(cache)
        if int(stored["N"]) != N:
            raise SystemExit("the cache %s holds N = %d" % (cache, int(stored["N"])))
        print("LP solution read from %s (N = %d, D = %.12f)" % (cache, N, float(stored["D"])))
        return stored["a"], stored["R"], float(stored["D"])
    a, R, value, seconds = solve_lp(N)
    print("LP solved: N = %d, %d rows, %.0f s, D = %.12f  (scipy %s, numpy %s)"
          % (N, (N + 1) * (N + 2) // 2 + N, seconds, value, scipy.__version__, np.__version__))
    if cache:
        np.savez(cache, N=N, a=a, R=R, D=value)
    return a, R, value


def sampled_minimum_of_K(N, a, R, factor=4):
    """Float diagnostic only: the smallest K on a grid `factor` times finer."""
    flo = float(FLO)
    x, f = float_grids(N)
    fine = 0.5 + 0.5 * np.arange(factor * N + 1) / (factor * N)
    af = np.interp(fine, x, a)
    worst = np.inf
    for i in range(len(fine)):
        y = fine[i:]
        th = fine[i] * y / (fine[i] + y)
        K = fine[i] * y - af[i] - af[i:] - np.where(th > flo, np.interp(th, f, R), 0.0)
        worst = min(worst, float(K.min()))
    return worst


def exact_value(X, QX, A, F, QF, R, D):
    total = Fraction(0)
    for nodes, values, scale, weight in ((X, A, QX, 2), (F, R, QF, 1)):
        for e in range(len(nodes) - 1):
            lo, hi = Fraction(nodes[e], scale), Fraction(nodes[e + 1], scale)
            v0, v1 = Fraction(values[e], D), Fraction(values[e + 1], D)
            total += weight * (hi - lo) * (v0 * (2 * lo + hi) + v1 * (lo + 2 * hi)) / 3
    return total


def build(N, a, R, delta_nano, max_depth):
    D = 1 << DEN_BITS
    half_delta = Fraction(delta_nano, 2 * 10 ** 9)
    A = [math.floor((Fraction(float(v)) - half_delta) * D) for v in a]
    Rint = [0 if float(v) < ZERO_BELOW else math.floor(Fraction(float(v)) * D) for v in R]
    Rint[0] = 0
    for j in range(N - 1, -1, -1):
        Rint[j] = min(Rint[j], Rint[j + 1])
    # x_i = 1/2 + i/(2N) = (N + i)/(2N)
    QX, X = 2 * N, [N + i for i in range(N + 1)]
    # f_j = FLO + (1/2 - FLO) j/N; for FLO = 9/25 this is (18N + 7j)/(50N)
    p, q = FLO.numerator, FLO.denominator
    QF, F = 2 * q * N, [2 * p * N + (q - 2 * p) * j for j in range(N + 1)]
    value = exact_value(X, QX, A, F, QF, Rint, D)
    claim = math.floor(value / PI_UP * 10 ** 12)
    data = {"schema": "ringmin-cstar-gap-v1", "QX": QX, "QF": QF, "D": D,
            "max_depth": max_depth, "claim": [claim, 10 ** 12],
            "x_nodes": X, "a": A, "f_nodes": F, "R": Rint}
    return data, value


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("N", type=int)
    parser.add_argument("delta_nano", type=int, help="margin delta in units of 1e-9")
    parser.add_argument("out")
    parser.add_argument("--lp-cache")
    parser.add_argument("--max-depth", type=int, default=8)
    args = parser.parse_args()
    a, R, lp_value = lp_solution(args.N, args.lp_cache)
    print("float diagnostic: smallest K on the grid 4N = %+.3e" % sampled_minimum_of_K(args.N, a, R))
    data, value = build(args.N, a, R, args.delta_nano, args.max_depth)
    first = next(j for j, v in enumerate(data["R"]) if v > 0)
    print("delta = %d e-9;  R = 0 up to node %d (sign %.6f), %d of %d nodes positive"
          % (args.delta_nano, first - 1, data["f_nodes"][first - 1] / data["QF"],
             args.N + 1 - first, args.N + 1))
    print("D(a, R) of the rounded potentials = %.15f   (float LP value minus %.3e)"
          % (float(value), lp_value - float(value)))
    print("claim = %d / 10^12" % data["claim"][0])
    with open(args.out, "w", encoding="utf-8", newline="\n") as handle:
        json.dump(data, handle, separators=(",", ":"))
        handle.write("\n")
    print("written %s" % args.out)


if __name__ == "__main__":
    main()
