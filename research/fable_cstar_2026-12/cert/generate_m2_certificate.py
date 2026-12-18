"""Generator (untrusted) of second-neighbour lower certificates for C_*.

It solves a float linear program for a dual pair (phi, h), rounds it to
integers over a common denominator, lowers phi by the smallest uniform shift
that makes its own exact check pass, and writes the JSON read by
verify_m2_certificate.py.  The verifier shares no code with this file and
re-proves every inequality; nothing printed here is evidence.

Inequality sought (NOTE.md, Theorem 5):
    max(s u, t u - s t) + h(s,u) - h(t,s) >= phi(u)   on [s0,1]^3,
phi piecewise linear, h piecewise bilinear on k uniform cells of [s0, 1].
The objective is int_{s0}^{1} 2 s phi(s) ds.

Reductions used by the LP (they only shrink the dual space):
  * h(t_i, s_j) is a free unknown only on "active" node pairs, those with a
    neighbouring (t,s)-cell where t(1-s) > s somewhere; elsewhere
    h(t_i, s_j) = alpha_j.
  * a node gets the constraint P1 >= 0 when g = tu - s(t+u) > 0 there and
    P0 >= 0 otherwise; cells where g changes sign get P0 >= 0 at the corners
    of the mixed leaves of a dyadic subdivision of depth `depth`.

Usage:
    python generate_m2_certificate.py --s0 2/5 --k 128 --depth 3 --out FILE
"""
import argparse
from fractions import Fraction
import json
import math
import platform
import time

import numpy as np
import scipy
import scipy.sparse as sp
from scipy.optimize import linprog

SCHEMA = "ringmin-cstar-m2-v1"
D_BITS = 46
PI_UP = Fraction(3141592653589793238462643383279502885, 10 ** 36)   # > pi


def hat_weights(x):
    """w_l = int hat_l(s) 2 s ds for the piecewise-linear hat functions.

    Marks i/n have signs with density 2 s ds: this is the objective of C_*.
    """
    w = np.zeros(len(x))
    for e in range(len(x) - 1):
        a, b = x[e], x[e + 1]
        w[e] += (b - a) * (2 * a + b) / 3.0
        w[e + 1] += (b - a) * (a + 2 * b) / 3.0
    return w


def active_pairs(x):
    k = len(x) - 1
    idx = np.arange(k + 1)
    thi = x[np.minimum(idx + 1, k)][:, None]
    slo = x[np.maximum(idx - 1, 0)][None, :]
    return thi * (1.0 - slo) > slo


class Builder:
    """Sparse LP: maximise sum w_l phi_l subject to the corner constraints."""

    def __init__(self, x, depth):
        self.x = np.asarray(x, dtype=float)
        self.k = len(self.x) - 1
        self.m = self.k + 1
        self.depth = depth
        self.ai, self.aj = np.nonzero(active_pairs(self.x))
        m = self.m
        self.kidx = -np.ones((m, m), dtype=np.int64)
        self.kidx[self.ai, self.aj] = 2 * m + np.arange(self.ai.size)
        self.nvar = 2 * m + self.ai.size
        self.rows, self.cols, self.vals, self.rhs = [], [], [], []
        self.nrow = 0

    def hvar(self, i, j):
        kk = self.kidx[i, j]
        return np.where(kk >= 0, kk, self.m + j)

    def add_rows(self, cols, vals, rhs):
        n, width = cols.shape
        r = self.nrow + np.arange(n)
        self.rows.append(np.repeat(r, width))
        self.cols.append(cols.ravel())
        self.vals.append(vals.ravel())
        self.rhs.append(rhs)
        self.nrow += n

    def build_nodal(self):
        x, m = self.x, self.m
        jj, ll = np.meshgrid(np.arange(m), np.arange(m), indexing="ij")
        jj, ll = jj.ravel(), ll.ravel()
        cols = np.stack([ll, m + jj, self.hvar(jj, ll)], axis=1)
        vals = np.tile(np.array([1.0, 1.0, -1.0]), (jj.size, 1))
        self.add_rows(cols, vals, x[jj] * x[ll])
        if self.ai.size == 0:
            return
        I = np.repeat(self.ai, m)
        J = np.repeat(self.aj, m)
        L = np.tile(np.arange(m), self.ai.size)
        t, s, u = x[I], x[J], x[L]
        g = t * u - s * (t + u)
        cols = np.stack([L, self.hvar(I, J), self.hvar(J, L)], axis=1)
        vals = np.tile(np.array([1.0, 1.0, -1.0]), (I.size, 1))
        self.add_rows(cols, vals, s * u + np.maximum(g, 0.0))

    def mixed_cells(self):
        x, k = self.x, self.k
        cand = set()
        for i, j in zip(self.ai.tolist(), self.aj.tolist()):
            for ci in (i - 1, i):
                for cj in (j - 1, j):
                    if 0 <= ci < k and 0 <= cj < k:
                        cand.add((ci, cj))
        out = []
        for ci, cj in sorted(cand):
            t = x[[ci, ci + 1]][:, None, None]
            s = x[[cj, cj + 1]][None, :, None]
            g = t * x[None, None, :] - s * (t + x[None, None, :])
            gmin = np.minimum(g[:, :, :-1], g[:, :, 1:]).min(axis=(0, 1))
            gmax = np.maximum(g[:, :, :-1], g[:, :, 1:]).max(axis=(0, 1))
            out.extend((ci, cj, cl) for cl in np.nonzero((gmin < 0) & (gmax > 0))[0].tolist())
        return out

    def build_surface(self):
        if self.depth == 0:
            return 0
        x = self.x
        n = 2 ** self.depth
        fr = np.arange(n + 1) / n
        count = 0
        for (ci, cj, cl) in self.mixed_cells():
            t = x[ci] + (x[ci + 1] - x[ci]) * fr
            s = x[cj] + (x[cj + 1] - x[cj]) * fr
            u = x[cl] + (x[cl + 1] - x[cl]) * fr
            g = (t[:, None, None] * u[None, None, :]
                 - s[None, :, None] * (t[:, None, None] + u[None, None, :]))
            gmin = np.full((n, n, n), np.inf)
            gmax = np.full((n, n, n), -np.inf)
            for di in (0, 1):
                for dj in (0, 1):
                    for dl in (0, 1):
                        blk = g[di:di + n, dj:dj + n, dl:dl + n]
                        gmin = np.minimum(gmin, blk)
                        gmax = np.maximum(gmax, blk)
            mixed = (gmin < 0) & (gmax > 0)
            need = np.zeros((n + 1, n + 1, n + 1), dtype=bool)
            for di in (0, 1):
                for dj in (0, 1):
                    for dl in (0, 1):
                        need[di:di + n, dj:dj + n, dl:dl + n] |= mixed
            pi, pj, pl = np.nonzero(need)
            if pi.size == 0:
                continue
            a, b, c = fr[pi], fr[pj], fr[pl]
            cols = np.empty((pi.size, 10), dtype=np.int64)
            vals = np.empty((pi.size, 10))
            cols[:, 0], vals[:, 0] = cl, 1 - c
            cols[:, 1], vals[:, 1] = cl + 1, c
            q = 2
            for da in (0, 1):
                wa = a if da else 1 - a
                for db in (0, 1):
                    wb = b if db else 1 - b
                    cols[:, q] = self.hvar(ci + da, cj + db)
                    vals[:, q] = wa * wb
                    q += 1
            for db in (0, 1):
                wb = b if db else 1 - b
                for dc in (0, 1):
                    wc = c if dc else 1 - c
                    cols[:, q] = self.hvar(cj + db, cl + dc)
                    vals[:, q] = -wb * wc
                    q += 1
            self.add_rows(cols, vals, s[pj] * u[pl])
            count += pi.size
        return count

    def solve(self, weights=None):
        """Solve the LP; `weights` replaces the objective of C_* (float scans)."""
        self.build_nodal()
        surface = self.build_surface()
        A = sp.csr_matrix((np.concatenate(self.vals),
                           (np.concatenate(self.rows), np.concatenate(self.cols))),
                          shape=(self.nrow, self.nvar))
        c = np.zeros(self.nvar)
        c[:self.m] = -(hat_weights(self.x) if weights is None else weights)
        bounds = [(None, None)] * self.m + [(-4.0, 4.0)] * (self.nvar - self.m)
        bounds[self.m] = (0.0, 0.0)                     # gauge alpha_0 = 0
        res = linprog(c, A_ub=A, b_ub=np.concatenate(self.rhs), bounds=bounds,
                      method="highs-ipm")
        if res.status != 0:
            raise RuntimeError(res.message)
        phi = res.x[:self.m]
        alpha = res.x[self.m:2 * self.m]
        H = np.tile(alpha[None, :], (self.m, 1))
        H[self.ai, self.aj] = res.x[2 * self.m:]
        info = {"lp_rows": self.nrow, "lp_columns": self.nvar,
                "active_pairs": self.ai.size, "surface_rows": surface,
                "lp_value": float(-res.fun)}
        return phi, H, info


def exact_shift(N, Q, D, PHI, H, depth):
    """Smallest uniform decrease of PHI (units 1/D) found by the corner test.

    need(box) = 0 if min P0 >= 0 or min P1 >= 0 over its corners; otherwise
    the smaller of the local deficit and the largest need among its halves.
    A local deficit below `tiny` is accepted without descending.
    """
    k = len(N) - 1
    m = k + 1
    n = 1 << depth
    Q2 = Q * Q
    scale = Q2 * n * n                 # one unit of 1/D raises P0, P1 by `scale`
    tiny = scale * (D >> 34)           # about 6e-11 in real units

    def cell_need(I, J, L):
        NI0, NI1, NJ0, NJ1, NL0, NL1 = N[I], N[I + 1], N[J], N[J + 1], N[L], N[L + 1]
        t00, t01, t10, t11 = H[I][J], H[I][J + 1], H[I + 1][J], H[I + 1][J + 1]
        u00, u01, u10, u11 = H[J][L], H[J][L + 1], H[J + 1][L], H[J + 1][L + 1]
        f0, f1 = PHI[L], PHI[L + 1]
        cache = {}

        def values(a, b, c):
            got = cache.get((a, b, c))
            if got is None:
                na, nb, nc = n - a, n - b, n - c
                T = NI0 * na + NI1 * a
                S = NJ0 * nb + NJ1 * b
                U = NL0 * nc + NL1 * c
                hsu = u00 * nb * nc + u01 * nb * c + u10 * b * nc + u11 * b * c
                hts = t00 * na * nb + t01 * na * b + t10 * a * nb + t11 * a * b
                common = Q2 * (hsu - hts) - Q2 * n * (f0 * nc + f1 * c)
                got = (S * U * D + common, T * (U - S) * D + common)
                cache[(a, b, c)] = got
            return got

        def box(a0, a1, b0, b1, c0, c1):
            corners = [values(a, b, c) for a in (a0, a1) for b in (b0, b1) for c in (c0, c1)]
            best = max(min(p0 for p0, _ in corners), min(p1 for _, p1 in corners))
            if best >= 0:
                return 0
            local = -best
            if a1 - a0 == 1 or local <= tiny:
                return local
            am, bm, cm = (a0 + a1) // 2, (b0 + b1) // 2, (c0 + c1) // 2
            worst = 0
            for (x0, x1) in ((a0, am), (am, a1)):
                for (y0, y1) in ((b0, bm), (bm, b1)):
                    for (z0, z1) in ((c0, cm), (cm, c1)):
                        worst = max(worst, box(x0, x1, y0, y1, z0, z1))
                        if worst >= local:
                            return local
            return worst

        return box(0, n, 0, n, 0, n)

    pairmax = [[max(H[I][j], H[I + 1][j]) * Q2 for I in range(k)] for j in range(m)]
    colmax = [max(col) for col in pairmax]
    worst = 0
    general = 0
    for J in range(k):
        for L in range(k):
            thr0 = min(N[J] * N[L] * D + Q2 * (H[J][L] - PHI[L]),
                       N[J] * N[L + 1] * D + Q2 * (H[J][L + 1] - PHI[L + 1]))
            thr1 = min(N[J + 1] * N[L] * D + Q2 * (H[J + 1][L] - PHI[L]),
                       N[J + 1] * N[L + 1] * D + Q2 * (H[J + 1][L + 1] - PHI[L + 1]))
            if colmax[J] <= thr0 and colmax[J + 1] <= thr1:
                continue
            for I in range(k):
                if pairmax[J][I] <= thr0 and pairmax[J + 1][I] <= thr1:
                    continue
                general += 1
                worst = max(worst, cell_need(I, J, L))
    return -(-worst // scale), general


def integral(N, Q, D, PHI):
    total = Fraction(0)
    for e in range(len(N) - 1):
        a, b = Fraction(N[e], Q), Fraction(N[e + 1], Q)
        total += (b - a) * (Fraction(PHI[e], D) * (2 * a + b)
                            + Fraction(PHI[e + 1], D) * (a + 2 * b)) / 3
    return total


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--s0", default="2/5", help="rational cutoff sign p/q")
    parser.add_argument("--k", type=int, default=128)
    parser.add_argument("--depth", type=int, default=3)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    s0 = Fraction(args.s0)
    p, q, k = s0.numerator, s0.denominator, args.k
    N = [p * k + (q - p) * j for j in range(k + 1)]
    Q = q * k
    x = np.array([v / Q for v in N])

    started = time.time()
    phi, Hf, info = Builder(x, args.depth).solve()
    info["lp_seconds"] = round(time.time() - started, 1)
    D = 1 << D_BITS
    PHI = [math.floor(v * D) for v in phi.tolist()]
    H = [[round(v * D) for v in row] for row in Hf.tolist()]

    started = time.time()
    shift, general = exact_shift(N, Q, D, PHI, H, args.depth)
    PHI = [v - shift for v in PHI]
    again, _ = exact_shift(N, Q, D, PHI, H, args.depth)
    if again != 0:
        raise RuntimeError("repair did not converge")
    info["repair_shift_units"] = shift
    info["repair_shift"] = shift / D
    info["repair_general_cells"] = general
    info["repair_seconds"] = round(time.time() - started, 1)

    J = integral(N, Q, D, PHI)
    digits = 12
    claim_num = math.floor(J / PI_UP * 10 ** digits)
    data = {
        "schema": SCHEMA,
        "k": k, "Q": Q, "nodes": N, "D": D, "max_depth": args.depth,
        "phi": PHI, "h": H,
        "claim": [claim_num, 10 ** digits],
        "provenance": {
            "generator": "generate_m2_certificate.py",
            "s0": args.s0,
            "python": platform.python_version(),
            "numpy": np.__version__, "scipy": scipy.__version__,
            **info,
        },
    }
    with open(args.out, "w", encoding="utf-8", newline="\n") as handle:
        json.dump(data, handle, separators=(",", ":"))
        handle.write("\n")
    print(json.dumps({"out": args.out, "claim": claim_num / 10 ** digits, **info}, indent=1))


if __name__ == "__main__":
    main()
