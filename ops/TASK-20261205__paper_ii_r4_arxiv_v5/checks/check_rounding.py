"""Exact simulation of the proof of Lemma 5.4 (dyadic rounding), revision 4.

Follows the proof step by step in rationals and asserts each sentence:
  (a) coordinate sum of sum_J h_J c(J) is r 2^-l sum_J h_J; null vectors have sum 0;
  (b) Phi_l integer, Phi_l < |support| when the support is nonempty, Phi_l <= k-1;
      at l = rho at most one support block per type, every h_J integer;
  (c) C_l = sum g^(l) ext, C_{rho+1} = 0, d^(rho+1) = 0; level-l selected blocks
      cost <= C_l - C_{l+1} and count d^(l) - d^(l+1); totals <= C_0 and = d;
  statement: sum m_J <= |d|/r + (k-1) rho.
Placements are random nondecreasing coordinates with q points of each type;
the lemma uses only extents and count vectors, not feasibility.
"""
from fractions import Fraction as F
import random
import sys


def null_vector(columns, k):
    """A nonzero rational z with sum_j z_j columns[j] = 0, or None."""
    s = len(columns)
    rows = [[F(columns[j][i]) for j in range(s)] for i in range(k)]
    pivots, r = [], 0
    for c in range(s):
        p = next((i for i in range(r, k) if rows[i][c] != 0), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        inv = 1 / rows[r][c]
        rows[r] = [v * inv for v in rows[r]]
        for i in range(k):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
        pivots.append(c)
        r += 1
        if r == k:
            break
    free = [c for c in range(s) if c not in pivots]
    if not free:
        return None
    fc = free[0]
    z = [F(0)] * s
    z[fc] = F(1)
    for i, c in enumerate(pivots):
        z[c] = -rows[i][fc]
    return z


def run(kappa, rho, q, rng, extra_integer):
    k, r = 1 << kappa, 1 << rho
    assert q % (r // k) == 0
    types = [j for j in range(k) for _ in range(q)]
    rng.shuffle(types)
    coords, x = [], F(0)
    for _ in types:
        x += F(rng.randint(0, 5), rng.randint(1, 3))
        coords.append(x)
    npts = k * q

    def block(lo, hi):  # points lo..hi-1
        c = [0] * k
        for t in types[lo:hi]:
            c[t] += 1
        return (lo, hi), tuple(c), coords[hi - 1] - coords[lo]

    F0 = [block(i, i + r) for i in range(0, npts, r)]
    T = rng.randint(1, 4)
    g = {J: F(T * r, k * q) for J, _, _ in F0}
    info = {J: (c, e) for J, c, e in F0}
    if extra_integer:
        for J, _, _ in F0:
            g[J] += rng.randint(0, 2)
    d = [sum(g[J] * info[J][0][i] for J in g) for i in range(k)]
    assert all(v.denominator == 1 for v in d) and sum(d) % r == 0
    d = [int(v) for v in d]

    C0 = sum(g[J] * info[J][1] for J in g)
    total_m, total_cost, total_count = 0, F(0), [0] * k
    dl, gl = d, g
    for l in range(rho + 1):
        size = r >> l
        Cl = sum(w * info[J][1] for J, w in gl.items())
        for J, w in gl.items():
            assert info[J][0] and sum(info[J][0]) == size
        h = {J: w for J, w in gl.items() if w > 0}
        # (a) coordinate sum
        assert sum(sum(w * info[J][0][i] for J, w in h.items()) for i in range(k)) == size * sum(h.values())
        while True:
            support = list(h)
            z = null_vector([info[J][0] for J in support], k)
            if z is None:
                break
            assert sum(z) == 0  # (a): summing coordinates
            if sum(zj * info[J][1] for zj, J in zip(z, support)) > 0:
                z = [-v for v in z]
            assert any(v < 0 for v in z) and any(v > 0 for v in z)
            t = min(h[J] / -zj for zj, J in zip(z, support) if zj < 0)
            new = {J: h[J] + t * zj for zj, J in zip(z, support)}
            assert sum(new.values()) == sum(h.values())
            h = {J: w for J, w in new.items() if w > 0}
            assert len(h) < len(support)
        assert len(h) <= k
        cost_h = sum(w * info[J][1] for J, w in h.items())
        assert cost_h <= Cl
        H = sum(h.values())
        assert H == F(sum(dl) * (1 << l), r) and H.denominator == 1
        m = {J: w.numerator // w.denominator for J, w in h.items()}
        f = {J: h[J] - m[J] for J in h}
        Phi = sum(f.values())
        assert Phi.denominator == 1  # (b)
        if h:
            assert Phi < len(h)
        assert Phi <= k - 1
        dnext = [sum(f[J] * info[J][0][i] for J in f) for i in range(k)]
        assert all(v.denominator == 1 and v >= 0 for v in dnext)
        dnext = [int(v) for v in dnext]
        if l < rho:
            assert sum(dnext) % (r >> (l + 1)) == 0
            gnext = {}
            for (lo, hi), w in f.items():
                if w == 0:
                    continue
                mid = (lo + hi) // 2
                for a, b in ((lo, mid), (mid, hi)):
                    Jh, ch, eh = block(a, b)
                    info[Jh] = (ch, eh)
                    gnext[Jh] = gnext.get(Jh, 0) + w
            Cnext = sum(w * info[J][1] for J, w in gnext.items())
            assert Cnext <= sum(f[J] * info[J][1] for J in f)
            assert sum(gnext.values()) == 2 * Phi
        else:
            # (b): at most one support block per type; every h_J integer
            types_used = [info[J][0].index(1) for J in h]
            assert len(types_used) == len(set(types_used))
            assert all(w.denominator == 1 for w in h.values()) and Phi == 0
            assert dnext == [0] * k  # (c)
            gnext, Cnext = {}, F(0)
        sel_cost = sum(m[J] * info[J][1] for J in m)
        sel_count = [sum(m[J] * info[J][0][i] for J in m) for i in range(k)]
        assert sel_cost <= Cl - Cnext  # (c)
        assert sel_count == [a - b for a, b in zip(dl, dnext)]  # (c)
        assert sum(m.values()) == H - Phi
        total_m += sum(m.values())
        total_cost += sel_cost
        total_count = [a + b for a, b in zip(total_count, sel_count)]
        dl, gl = dnext, gnext
    assert total_count == d and total_cost <= C0
    assert total_m <= F(sum(d), r) + (k - 1) * rho
    return total_m


def main(seed=20261205):
    rng = random.Random(seed)
    runs = 0
    for kappa in range(0, 4):
        for rho in range(kappa, 6):
            k, r = 1 << kappa, 1 << rho
            for mult in (1, 2, 3):
                q = (r // k) * mult
                for trial in range(12):
                    run(kappa, rho, q, rng, extra_integer=trial % 3 == 2)
                    runs += 1
    print(f"PASS dyadic rounding: {runs} random instances, 0<=kappa<=3, kappa<=rho<=5, every sentence added in revision 4")
    return 0


if __name__ == "__main__":
    sys.exit(main())
