"""Float dual of the gap model: how far Model 1 is from optimal (NOTE.md Section 6.2).

Usage:  python -B gap_dual_lp.py [N ...]          (default 200 400 800)

Proposition G of NOTE.md: if a on [1/2, 1] and R >= 0 on (0, 1/2) satisfy

    (G)   span(x; f_1, ..., f_m; y) >= a(x) + a(y) + R(f_1) + ... + R(f_m)

for every gap (two signs x, y >= 1/2 and hosted signs f_i < 1/2 between
them), then  E >= D(a, R) = int_{1/2}^{1} 2 a(x) 2x dx + int_0^{1/2} R(f) 2f df.

This script solves, in floats, the linear program

    maximise D(a, R)   subject to   x y >= a(x) + a(y) + R(x y/(x + y))
                                    at the grid pairs (x_i, x_j),
                                    R nondecreasing, R >= 0,

with a piecewise linear on N cells of [1/2, 1] and R piecewise linear on N
cells of [FLO, 1/2], R = 0 below FLO.  Then it samples by how much the
solution violates (G):

    K   gaps with at most one hosted sign that fits (m <= 1, f <= capacity),
        on grids 4 and 16 times finer than the LP;
    V1  one hosted sign above the capacity of its gap (401 x 401 x 401 points);
    V2  two hosted signs (81 x 81 pairs of backbone signs, 121 x 121 hosted);
    m >= 3 through the two numbers  D_end = max [a(x) + R(f)/2 - x f]  and
        S_int = min [f g - (R(f) + R(g))/2]  over signs with R > 0:
        (G) holds for m >= 3 as soon as S_int >= D_end (NOTE.md Section 6.1).

If v <= 0 is the smallest of these violations, D + 3v/4 is a lower estimate
of E for the potentials found: every gap loses at most |v| and there are
3n/4 gaps.  It is a FLOAT estimate on finite grids, not a certificate: the
violations are sampled, not enclosed.

No random numbers.  The LP solver is HiGHS through scipy (interior point);
its solution depends on the scipy version, the reported numbers at the 1e-9
level.
"""
import math
import sys
import time

import numpy as np
import scipy
import scipy.sparse as sp
from scipy.optimize import linprog

from common import E1, R_model, a_model

FLO = 0.36


def hat_weights(nodes):
    """Weights w_i with  sum_i w_i g(x_i) = int g(x) 2x dx  for piecewise-linear g."""
    left, right = nodes[:-1], nodes[1:]
    step = right - left
    w = np.zeros(len(nodes))
    w[:-1] += step * (2 * left + right) / 3
    w[1:] += step * (left + 2 * right) / 3
    return w


def solve(N):
    M = N
    x = 0.5 + 0.5 * np.arange(N + 1) / N
    f = FLO + (0.5 - FLO) * np.arange(M + 1) / M
    I, J = np.triu_indices(N + 1, 0)
    theta = x[I] * x[J] / (x[I] + x[J])
    pos = (theta - FLO) / (0.5 - FLO) * M
    cell = np.clip(np.floor(pos).astype(int), 0, M - 1)
    lam = pos - cell
    inside = theta > FLO
    rows = np.arange(len(I))
    r = np.concatenate([rows, rows, rows[inside], rows[inside]])
    c = np.concatenate([I, J, N + 1 + cell[inside], N + 2 + cell[inside]])
    v = np.concatenate([np.ones(len(I)), np.ones(len(I)), 1 - lam[inside], lam[inside]])
    nv = N + M + 2
    A1 = sp.csr_matrix((v, (r, c)), shape=(len(I), nv))
    mono = sp.csr_matrix((np.concatenate([np.ones(M), -np.ones(M)]),
                          (np.concatenate([np.arange(M), np.arange(M)]),
                           np.concatenate([N + 1 + np.arange(M), N + 2 + np.arange(M)]))),
                         shape=(M, nv))
    A = sp.vstack([A1, mono]).tocsr()
    b = np.concatenate([x[I] * x[J], np.zeros(M)])
    objective = np.concatenate([2 * hat_weights(x), hat_weights(f)])
    bounds = [(None, None)] * (N + 1) + [(0, None)] * (M + 1)
    start = time.time()
    res = linprog(-objective, A_ub=A, b_ub=b, bounds=bounds, method="highs-ipm")
    if res.status != 0:
        raise RuntimeError("LP not solved: " + res.message)
    return x, res.x[:N + 1], f, res.x[N + 1:], -res.fun, time.time() - start


def R_of(values, f, R):
    return np.where(values > FLO, np.interp(values, f, R), 0.0)


def violations(x, a, f, R):
    """Smallest values of the four families of (G), sampled on finer grids."""
    N = len(x) - 1
    out = {}
    # K: m <= 1 with a hosted sign that fits, on two finer grids
    for factor in (4, 16):
        fine = 0.5 + 0.5 * np.arange(factor * N + 1) / (factor * N)
        af = np.interp(fine, x, a)
        worst, where = 0.0, None
        for i in range(len(fine)):
            y = fine[i:]
            K = fine[i] * y - af[i] - af[i:] - R_of(fine[i] * y / (fine[i] + y), f, R)
            j = int(np.argmin(K))
            if K[j] < worst:
                worst, where = float(K[j]), (float(fine[i]), float(y[j]))
        out["K%d" % factor] = (worst, where)
    # V1: one hosted sign above the capacity
    grid = 0.5 + 0.5 * np.arange(401) / 400
    ag = np.interp(grid, x, a)
    frac = (np.arange(401) / 400)[None, :]
    worst = 0.0
    for i in range(len(grid)):
        y = grid[i:]
        theta = grid[i] * y / (grid[i] + y)
        fs = theta[:, None] + (0.5 - theta[:, None]) * frac
        val = fs * (grid[i] + y)[:, None] - ag[i] - ag[i:, None] - R_of(fs, f, R)
        worst = min(worst, float(val.min()))
    out["V1"] = (worst, None)
    # V2: two hosted signs (both orders; the smaller span counts)
    first = float(f[np.nonzero(R > 1e-12)[0][0]]) if (R > 1e-12).any() else 0.5
    xs = 0.5 + 0.5 * np.arange(81) / 80
    ax = np.interp(xs, x, a)
    fs = max(FLO, first - 0.005) + (0.5 - max(FLO, first - 0.005)) * np.arange(121) / 120
    Rf = R_of(fs, f, R)
    F, G = fs[:, None], fs[None, :]
    worst = 0.0
    for i in range(len(xs)):
        for j in range(i, len(xs)):
            p, q = xs[i], xs[j]
            span = np.maximum(np.maximum(p * q, np.maximum(F, G) * (p + q)),
                              F * G + np.minimum(p * F + G * q, p * G + F * q))
            val = span - ax[i] - ax[j] - Rf[:, None] - Rf[None, :]
            worst = min(worst, float(val.min()))
    out["V2"] = (worst, None)
    # m >= 3
    pos_f = fs[fs >= first]
    Rp = R_of(pos_f, f, R)
    d_end = float(np.max(ag[:, None] + Rp[None, :] / 2 - grid[:, None] * pos_f[None, :]))
    s_int = float(np.min(pos_f[:, None] * pos_f[None, :] - (Rp[:, None] + Rp[None, :]) / 2))
    out["m3"] = (d_end, s_int)
    out["first"] = first
    return out


def compare_with_model(x, a, f, R):
    am = np.array([a_model(v) for v in x])
    Rm = np.array([R_model(v) for v in f])
    print("  potentials against Model 1 (max |difference|):")
    for lo, hi in [(0.25, 0.50), (0.50, 0.68), (0.68, 1.0)]:
        m = (x ** 2 >= lo) & (x ** 2 <= hi)
        print("    a, backbone marks in [%.2f, %.2f]: %.2e" % (lo, hi, np.abs(a - am)[m].max()))
    for lo, hi in [(0.13, 0.17), (0.17, 0.25)]:
        m = (f ** 2 >= lo) & (f ** 2 <= hi)
        print("    R, hosted marks in [%.2f, %.2f]:   %.2e" % (lo, hi, np.abs(R - Rm)[m].max()))
    print("    a(1) = %.9f (Model 1: %.9f);  R(1/2) = %.9f (Model 1: %.9f)"
          % (a[-1], am[-1], R[-1], Rm[-1]))
    I, J = np.triu_indices(len(x), 0)
    K = x[I] * x[J] - a[I] - a[J] - R_of(x[I] * x[J] / (x[I] + x[J]), f, R)
    tight = K < 2e-9
    lo2, hi2 = x[I][tight] ** 2, x[J][tight] ** 2
    cap = (x[I][tight] * x[J][tight] / (x[I][tight] + x[J][tight])) ** 2
    diag = (x[J][tight] - x[I][tight]) < 2.5 * (x[1] - x[0])
    print("  tight grid pairs (reduced cost < 2e-9): %d" % int(tight.sum()))
    print("    equal marks (within 2 grid steps): %d, marks from %.4f to %.4f"
          % (int(diag.sum()), lo2[diag].min(), hi2[diag].max()))
    off = ~diag
    low_cap = off & (cap <= 0.1440)
    dev = np.abs(lo2[low_cap] - (1 - 0.75 * hi2[low_cap]))
    print("    unequal marks with capacity <= 0.1440: %d, max |l - (1 - 3h/4)| = %.4f"
          % (int(low_cap.sum()), dev.max()))
    high_cap = off & (cap > 0.1440)
    if high_cap.any():
        print("    unequal marks with capacity > 0.1440: %d; larger mark in [%.4f, %.4f],"
              " smaller in [%.4f, %.4f], capacity in (0.1440, %.4f]"
              % (int(high_cap.sum()), hi2[high_cap].min(), hi2[high_cap].max(),
                 lo2[high_cap].min(), lo2[high_cap].max(), cap[high_cap].max()))


def main():
    sizes = [int(v) for v in sys.argv[1:]] or [200, 400, 800]
    print("scipy %s, numpy %s;  E_1 = %.12f;  FLO = %.2f" % (scipy.__version__, np.__version__, E1, FLO))
    values = []
    for N in sizes:
        x, a, f, R, D, seconds = solve(N)
        out = violations(x, a, f, R)
        v = min(0.0, out["K4"][0], out["K16"][0], out["V1"][0], out["V2"][0])
        d_end, s_int = out["m3"]
        values.append((N, D))
        print("\nN = %d  (%d constraints, %.0f s)" % (N, (N + 1) * (N + 2) // 2 + N, seconds))
        print("  D = %.12f      D - E_1 = %+.3e" % (D, D - E1))
        print("  first node with R > 0: sign %.5f, mark %.5f" % (out["first"], out["first"] ** 2))
        print("  sampled violations of (G):")
        print("    K  (m <= 1, hosted sign fits), grid  4N   %+.3e at signs (%.6f, %.6f)"
              % (out["K4"][0], out["K4"][1][0], out["K4"][1][1]))
        print("    K  (m <= 1, hosted sign fits), grid 16N   %+.3e at signs (%.6f, %.6f)"
              % (out["K16"][0], out["K16"][1][0], out["K16"][1][1]))
        print("    V1 (one sign above capacity)    %+.3e" % out["V1"][0])
        print("    V2 (two hosted signs)           %+.3e" % out["V2"][0])
        print("    m >= 3: D_end = %.6f, S_int = %.6f, S_int >= D_end: %s"
              % (d_end, s_int, s_int >= d_end))
        print("  lower estimate D + 3v/4 = %.12f   = E_1 %+.3e   (/pi: %.12f)"
              % (D + 0.75 * v, D + 0.75 * v - E1, (D + 0.75 * v) / math.pi))
        compare_with_model(x, a, f, R)
    if len(values) >= 3:
        (n1, d1), (n2, d2), (n3, d3) = values[-3:]
        if n2 == 2 * n1 and n3 == 2 * n2 and d2 != d1:
            ratio = (d2 - d1) / (d3 - d2)
            limit = d3 + (d3 - d2) / (ratio - 1) if ratio > 1 else float("nan")
            print("\nlast three sizes: successive differences %.3e, %.3e (ratio %.2f)"
                  % (d2 - d1, d3 - d2, ratio))
            print("geometric extrapolation of D: %.12f = E_1 %+.3e   (/pi: %.12f)"
                  % (limit, limit - E1, limit / math.pi))


if __name__ == "__main__":
    main()
