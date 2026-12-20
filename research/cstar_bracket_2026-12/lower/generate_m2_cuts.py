"""Generator (untrusted) of second-neighbour lower certificates, by cutting planes.

Same dual problem and same certificate format as
research/fable_cstar_2026-12/cert/generate_m2_certificate.py (Theorem 5 of
that note): maximise int 2 s phi(s) ds subject to

    max(s u, t u - s t) + h(s,u) - h(t,s) >= phi(u)   on [s0,1]^3,

phi piecewise linear and h piecewise bilinear on k uniform cells.  The older
generator hands every surface row of a depth-`depth` dyadic subdivision to
the LP solver at once, which limits the depth to 3.  This one keeps a small
working set of rows: it solves, evaluates all rows of the target depth with
the current solution, adds the most violated ones and repeats.  The rows are
the same family, so the output is read by the same verifier,
research/fable_cstar_2026-12/cert/verify_m2_certificate.py, unchanged.

The loop stops when no row is violated by more than --tol, or when the
largest violation is below 1e-7 (the feasibility tolerance of the LP solver)
and no longer halves from one round to the next.  The final rounding lowers
phi uniformly by a margin plus the float amount that the corner test of the
verifier still needs: a leaf passes when P0 >= 0 at its 8 corners or
P1 >= 0 at its 8 corners, which is less than the rows ask.  The verifier
decides whether that was enough.  Nothing printed here is evidence.

--profile 2 maximises int phi(s) ds instead (marks (i/n)^2; NOTE.md,
Theorem Q) and stores the value under "claim_quadratic" in place of "claim".
Such a file is read by verify_quadratic_claim.py.

Usage:
    python generate_m2_cuts.py --s0 2/5 --k 128 --depth 5 --out FILE
    python generate_m2_cuts.py --profile 2 --s0 2/5 --k 128 --depth 5 --out FILE
"""
import argparse
from fractions import Fraction
import json
import math
from pathlib import Path
import platform
import sys
import time

import numpy as np
import scipy
import scipy.sparse as sp
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "fable_cstar_2026-12" / "cert"))
from generate_m2_certificate import (  # noqa: E402
    D_BITS, PI_UP, SCHEMA, active_pairs, hat_weights, integral)


def trapezoid_weights(x):
    """Weights w with sum_j w_j phi_j = int phi(s) ds for piecewise linear phi."""
    w = np.zeros(len(x))
    w[:-1] += np.diff(x) / 2
    w[1:] += np.diff(x) / 2
    return w


def integral_quadratic(N, Q, D, PHI):
    """Exact int_{s0}^{1} phi(s) ds for the stored integers."""
    total = Fraction(0)
    for e in range(len(N) - 1):
        total += Fraction(N[e + 1] - N[e], Q) * Fraction(PHI[e] + PHI[e + 1], 2 * D)
    return total


class CutLP:
    def __init__(self, x, depth, profile=1):
        self.profile = profile
        self.x = np.asarray(x, dtype=float)
        self.k = len(self.x) - 1
        self.m = self.k + 1
        self.depth = depth
        self.n = 2 ** depth
        m = self.m
        self.ai, self.aj = np.nonzero(active_pairs(self.x))
        self.kidx = -np.ones((m, m), dtype=np.int64)
        self.kidx[self.ai, self.aj] = 2 * m + np.arange(self.ai.size)
        self.nvar = 2 * m + self.ai.size
        self.cols, self.vals, self.rhs = [], [], []     # working set, 10 entries per row

    def hvar(self, i, j):
        kk = self.kidx[i, j]
        return np.where(kk >= 0, kk, self.m + j)

    # ---- rows -----------------------------------------------------------
    def add_rows(self, cols, vals, rhs):
        width = cols.shape[1]
        if width < 10:
            pad = 10 - width
            cols = np.concatenate([cols, np.zeros((cols.shape[0], pad), dtype=np.int64)], axis=1)
            vals = np.concatenate([vals, np.zeros((vals.shape[0], pad))], axis=1)
        self.cols.append(cols)
        self.vals.append(vals)
        self.rhs.append(rhs)

    def nodal_rows(self):
        """P0 >= 0 where g <= 0 and P1 >= 0 where g > 0, at all node triples."""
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
        """Cells in which g = t u - s (t + u) changes sign."""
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

    def lattice(self, cell):
        ci, cj, cl = cell
        x, n = self.x, self.n
        fr = np.arange(n + 1) / n
        t = x[ci] + (x[ci + 1] - x[ci]) * fr
        s = x[cj] + (x[cj + 1] - x[cj]) * fr
        u = x[cl] + (x[cl + 1] - x[cl]) * fr
        return fr, t, s, u

    def need_mask(self, cell):
        """Lattice points that are corners of a leaf on which g changes sign."""
        n = self.n
        fr, t, s, u = self.lattice(cell)
        g = (t[:, None, None] * u[None, None, :]
             - s[None, :, None] * (t[:, None, None] + u[None, None, :]))
        gmin = g[:n, :n, :n].copy()
        gmax = gmin.copy()
        for di in (0, 1):
            for dj in (0, 1):
                for dl in (0, 1):
                    blk = g[di:di + n, dj:dj + n, dl:dl + n]
                    np.minimum(gmin, blk, out=gmin)
                    np.maximum(gmax, blk, out=gmax)
        mixed = (gmin < 0) & (gmax > 0)
        need = np.zeros((n + 1, n + 1, n + 1), dtype=bool)
        for di in (0, 1):
            for dj in (0, 1):
                for dl in (0, 1):
                    need[di:di + n, dj:dj + n, dl:dl + n] |= mixed
        return need

    def cell_p0(self, cell, phi, H):
        """P0 on the lattice of a cell for the float solution (phi, H)."""
        ci, cj, cl = cell
        fr, t, s, u = self.lattice(cell)
        w0, w1 = 1.0 - fr, fr
        a0, a1, b0, b1 = w0[:, None], w1[:, None], w0[None, :], w1[None, :]
        hsu = (H[cj, cl] * a0 * b0 + H[cj, cl + 1] * a0 * b1
               + H[cj + 1, cl] * a1 * b0 + H[cj + 1, cl + 1] * a1 * b1)
        hts = (H[ci, cj] * a0 * b0 + H[ci, cj + 1] * a0 * b1
               + H[ci + 1, cj] * a1 * b0 + H[ci + 1, cj + 1] * a1 * b1)
        f = phi[cl] * w0 + phi[cl + 1] * w1
        part = s[:, None] * u[None, :] + hsu - f[None, :]
        return part[None, :, :] - hts[:, :, None]

    def surface_rows(self, cell, pi, pj, pl):
        ci, cj, cl = cell
        fr, t, s, u = self.lattice(cell)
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

    # ---- solve ----------------------------------------------------------
    def solve(self):
        cols = np.concatenate(self.cols)
        vals = np.concatenate(self.vals)
        rhs = np.concatenate(self.rhs)
        nrow = cols.shape[0]
        rows = np.repeat(np.arange(nrow), 10)
        A = sp.csr_matrix((vals.ravel(), (rows, cols.ravel())), shape=(nrow, self.nvar))
        A.sum_duplicates()
        c = np.zeros(self.nvar)
        weights = hat_weights if self.profile == 1 else trapezoid_weights
        c[:self.m] = -weights(self.x)
        bounds = [(None, None)] * self.m + [(-4.0, 4.0)] * (self.nvar - self.m)
        bounds[self.m] = (0.0, 0.0)                     # gauge alpha_0 = 0
        res = linprog(c, A_ub=A, b_ub=rhs, bounds=bounds, method="highs-ipm")
        if res.status != 0:
            raise RuntimeError(res.message)
        phi = res.x[:self.m]
        alpha = res.x[self.m:2 * self.m]
        H = np.tile(alpha[None, :], (self.m, 1))
        H[self.ai, self.aj] = res.x[2 * self.m:]
        slack = rhs - A @ res.x
        return phi, H, float(-res.fun), nrow, slack


def run(x, depth, tol, per_cell, log, profile=1):
    lp = CutLP(x, depth, profile)
    lp.nodal_rows()
    lp.nodal_count = sum(c.shape[0] for c in lp.cols)
    cells = lp.mixed_cells()
    log("k=%d depth=%d variables=%d nodal rows=%d mixed cells=%d"
        % (lp.k, depth, lp.nvar, lp.nodal_count, len(cells)))
    masks = {}

    def check(indices, phi, H):
        """Add the most violated surface rows of the listed cells."""
        worst, added, near = 0.0, 0, []
        for idx in indices:
            cell = cells[idx]
            need = masks.get(idx)
            if need is None:
                need = lp.need_mask(cell)
                if depth <= 5:
                    masks[idx] = need
            p0 = np.where(need, lp.cell_p0(cell, phi, H), np.inf)
            low = float(p0.min())
            if low < 1e-4:
                near.append(idx)
            if low < -tol:
                worst = max(worst, -low)
                flat = p0.ravel()
                take = min(per_cell, int((flat < -tol).sum()))
                pick = np.argpartition(flat, take - 1)[:take]
                pi, pj, pl = np.unravel_index(pick, p0.shape)
                lp.surface_rows(cell, pi, pj, pl)
                added += take
        return worst, added, near

    everything = list(range(len(cells)))
    watch = everything
    round_no = 0
    previous = None
    while True:
        round_no += 1
        started = time.time()
        phi, H, value, nrow, slack = lp.solve()
        solve_seconds = time.time() - started
        started = time.time()
        checked = len(watch)
        worst, added, near = check(watch, phi, H)
        if added == 0 and len(watch) < len(cells):
            checked = len(cells)                 # confirm on every cell
            worst, added, near = check(everything, phi, H)
        log("round %d: rows %d, LP/pi %.10f, solve %.1fs, cells checked %d, "
            "worst violation %.3e, rows added %d, check %.1fs"
            % (round_no, nrow, value / math.pi, solve_seconds, checked, worst, added,
               time.time() - started))
        stalled = previous is not None and worst <= 1e-7 and worst >= 0.5 * previous
        if stalled:
            log("  stalled within the solver tolerance: stop, the shift absorbs the rest")
        if added == 0 or stalled:
            nodal = max(0.0, -float(slack[:lp.nodal_count].min()))
            return lp, phi, H, value, max(nodal, leaf_violation(lp, cells, phi, H))
        previous = worst
        watch = near if near else everything


def leaf_violation(lp, cells, phi, H):
    """Least uniform lowering of phi after which every depth-`depth` leaf of
    every mixed cell has P0 >= 0 at its 8 corners or P1 >= 0 at its 8 corners
    (float arithmetic).  P1 = P0 + g with g = t u - s (t + u)."""
    n = lp.n
    worst = 0.0
    for cell in cells:
        fr, t, s, u = lp.lattice(cell)
        p0 = lp.cell_p0(cell, phi, H)
        p1 = p0 + (t[:, None, None] * u[None, None, :]
                   - s[None, :, None] * (t[:, None, None] + u[None, None, :]))
        low0 = p0[:n, :n, :n].copy()
        low1 = p1[:n, :n, :n].copy()
        for di in (0, 1):
            for dj in (0, 1):
                for dl in (0, 1):
                    np.minimum(low0, p0[di:di + n, dj:dj + n, dl:dl + n], out=low0)
                    np.minimum(low1, p1[di:di + n, dj:dj + n, dl:dl + n], out=low1)
        worst = max(worst, -float(np.maximum(low0, low1).min()))
    return worst


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--s0", default="2/5", help="rational cutoff sign p/q")
    parser.add_argument("--k", type=int, default=128)
    parser.add_argument("--depth", type=int, default=5)
    parser.add_argument("--tol", type=float, default=2e-10)
    parser.add_argument("--per-cell", type=int, default=6)
    parser.add_argument("--profile", type=int, choices=(1, 2), default=1,
                        help="1: marks i/n (C_*); 2: marks (i/n)^2 (C_2)")
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    s0 = Fraction(args.s0)
    p, q, k = s0.numerator, s0.denominator, args.k
    N = [p * k + (q - p) * j for j in range(k + 1)]
    Q = q * k
    x = np.array([v / Q for v in N])

    def log(text):
        print(text, flush=True)

    started = time.time()
    lp, phi, Hf, value, worst = run(x, args.depth, args.tol, args.per_cell, log,
                                    args.profile)
    D = 1 << D_BITS
    # uniform lowering of phi: what the corner test still needs, rounding of
    # the stored integers (h enters with total weight 2, phi with 1), a margin
    shift = max(worst, 0.0) + 16.0 / D + 4e-13
    PHI = [math.floor((v - shift) * D) for v in phi.tolist()]
    H = [[round(v * D) for v in row] for row in Hf.tolist()]
    digits = 12
    if args.profile == 1:
        key, J = "claim", integral(N, Q, D, PHI)
    else:
        key, J = "claim_quadratic", integral_quadratic(N, Q, D, PHI)
    claim_num = math.floor(J / PI_UP * 10 ** digits)
    info = {"lp_value": value, "lp_value_over_pi": value / math.pi,
            "worst_float_violation": worst, "uniform_shift": shift,
            "tolerance": args.tol, "per_cell": args.per_cell,
            "active_pairs": int(lp.ai.size), "lp_columns": int(lp.nvar),
            "seconds": round(time.time() - started, 1)}
    data = {
        "schema": SCHEMA,
        "k": k, "Q": Q, "nodes": N, "D": D, "max_depth": args.depth,
        "phi": PHI, "h": H,
        key: [claim_num, 10 ** digits],
        "provenance": {
            "generator": "generate_m2_cuts.py",
            "profile": args.profile,
            "s0": args.s0,
            "python": platform.python_version(),
            "numpy": np.__version__, "scipy": scipy.__version__,
            **info,
        },
    }
    with open(args.out, "w", encoding="utf-8", newline="\n") as handle:
        json.dump(data, handle, separators=(",", ":"))
        handle.write("\n")
    print(json.dumps({"out": args.out, key: claim_num / 10 ** digits, **info}, indent=1))


if __name__ == "__main__":
    main()
