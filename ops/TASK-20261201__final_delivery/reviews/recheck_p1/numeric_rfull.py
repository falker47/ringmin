"""NON-RIGOROUS numerical cross-check: R_full(witness order) by bisection.

Usage: python -I numeric_rfull.py <repo_root> <out_json>

For the cyclic order of each stored upper witness, the fixed-order optimum
R_full(order) is estimated by bisection on the difference-constraint system
   x_j - x_i >= theta_R(a_i,a_j),   x_i - x_j >= theta_R(a_i,a_j) - 2 pi   (i<j)
(feasible iff no positive cycle; Floyd-Warshall on Arb midpoints at 256 bits,
comparisons on midpoints => numerical evidence only).  A correct bracket
requires  L < R_full(order) <= U  for every stored witness order, because
R* <= R_full(order) and the witness realises this order at U.
"""
import json
import os
import sys
from fractions import Fraction as Fr

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rc_common as rc
from flint import arb

rc.set_prec(256)
ROOT, OUT = sys.argv[1], sys.argv[2]


def feasible(order, R):
    n = len(order)
    tau = rc.two_pi()
    NEG = None
    d = [[NEG] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            th = rc.theta(R, order[i], order[j])
            d[i][j] = th.mid()
            d[j][i] = (th - tau).mid()
    for k in range(n):
        dk = d[k]
        for i in range(n):
            dik = d[i][k]
            if dik is None:
                continue
            di = d[i]
            for j in range(n):
                if dk[j] is None:
                    continue
                v = dik + dk[j]
                if di[j] is None or bool(v.mid() > di[j].mid()):
                    di[j] = v.mid()
    return all(d[i][i] is None or not bool(d[i][i] > 0) for i in range(n))


def rfull(order, L, U):
    lo, hi = L - Fr(1, 10 ** 6), U + Fr(1, 10 ** 6)
    assert feasible(order, hi) and not feasible(order, lo)
    for _ in range(70):
        mid = (lo + hi) / 2
        if feasible(order, mid):
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def main():
    rows = []
    cand = json.load(open(os.path.join(ROOT, "reproducibility", "global_brackets", "originals", "source",
                                       "ringmin_global_interval_candidate.json"), encoding="utf-8"))
    ok = True
    for case in cand["certificate"]["cases"]:
        n = case["n"]
        L, U = rc.parse_dec(case["L"]), rc.parse_dec(case["U"])
        vals = []
        for w in case["upper_witnesses"]:
            vals.append(rfull(w["order"], L, U))
        inside = all(L < v <= U for v in vals)
        ok = ok and inside
        o = json.load(open(os.path.join(ROOT, "results", f"n{n:02d}", "optimum.json"), encoding="utf-8"))
        hist = Fr(o["R_mpmath_full"])
        best = min(vals)
        rows.append({"family": "linear", "n": n, "witness_orders": len(vals),
                     "min_Rfull": f"{float(best):.16f}", "max_Rfull": f"{float(max(vals)):.16f}",
                     "all_in_(L,U]": inside, "Rfull_minus_L": float(best - L), "U_minus_Rfull": float(U - best),
                     "U_minus_maxRfull": float(U - max(vals)),
                     "min_Rfull_minus_historical_R_mpmath": float(best - hist)})
        print(rows[-1], flush=True)
    for n in range(3, 15):
        g = json.load(open(os.path.join(ROOT, "paper_assets", "general_radii", "certificates",
                                        f"quadratic_{n:02d}.json"), encoding="utf-8"))
        L, U = rc.parse_dec(g["lower"]), rc.parse_dec(g["upper"])
        v = rfull(g["order"], L, U)
        inside = L < v <= U
        ok = ok and inside
        rows.append({"family": "square", "n": n, "Rfull": f"{float(v):.14f}", "in_(L,U]": inside,
                     "Rfull_minus_L": float(v - L), "U_minus_Rfull": float(U - v),
                     "ratio_R_over_n^3": float(v) / n ** 3})
        print(rows[-1], flush=True)
    print("ALL_INSIDE", ok)
    json.dump({"rows": rows, "all_inside": ok}, open(OUT, "w"), indent=1)


if __name__ == "__main__":
    main()
