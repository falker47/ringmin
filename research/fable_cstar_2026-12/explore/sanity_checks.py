"""Float sanity checks of the argument (tests of the proof, not premises).

Numbering as in NOTE.md.
S1  Lemma 4 on random words:  ell(w) >= ell(kept) >= r1 r2 + sum psi.
S2  Remark 7: for s0 >= sqrt(2) - 1 the second-neighbour value equals
    ell(kept).
S3  Proposition 3, C_term as a special case: with alpha' = sigma,
    sigma(s) = sqrt(c - s^2), c = 1 + a0,
    int_{s0}^{1} 2 alpha(s) 2 s ds = int_{a0}^{1} sqrt(a (c - a)) da,
    the pair inequality s u >= alpha(s) + alpha(u), and the maximum over a0.
S4  Theorem 5, the telescoped certificate inequality on actual words:
        ell(w) >= r1 r2 + sum_{p>=3} phi(r_p) + h(r1,r2) - h(r_{M-1}, r_M),
    on random permutations of the marks i/n and on the n = 3200 witness.

Usage:  python explore/sanity_checks.py cert/CERTIFICATE.json
"""
import json
import math
from pathlib import Path
import random
import sys

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar

from g0_reformulation_check import ell_recursion_np as ell, load_witness


def second_neighbour_sum(r):
    """r1 r2 + sum of psi over consecutive triples (0 for fewer than 2 signs)."""
    r = np.asarray(r, dtype=float)
    return (float(np.sum(r[:-1] * r[1:]))
            + float(np.sum(np.maximum(0.0, r[:-2] * r[2:] - r[1:-1] * (r[:-2] + r[2:])))))


class Certificate:
    def __init__(self, path):
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        self.x = np.array(data["nodes"], dtype=float) / data["Q"]
        self.phi = np.array(data["phi"], dtype=float) / data["D"]
        self.h = np.array(data["h"], dtype=float) / data["D"]
        self.s0 = self.x[0]
        self.claim = data["claim"][0] / data["claim"][1]

    def phi_at(self, u):
        return np.interp(u, self.x, self.phi)

    def h_at(self, t, s):
        k = len(self.x) - 1
        i = min(max(int(np.searchsorted(self.x, t, side="right")) - 1, 0), k - 1)
        j = min(max(int(np.searchsorted(self.x, s, side="right")) - 1, 0), k - 1)
        a = (t - self.x[i]) / (self.x[i + 1] - self.x[i])
        b = (s - self.x[j]) / (self.x[j + 1] - self.x[j])
        return ((1 - a) * (1 - b) * self.h[i, j] + (1 - a) * b * self.h[i, j + 1]
                + a * (1 - b) * self.h[i + 1, j] + a * b * self.h[i + 1, j + 1])

    def lower_bound(self, signs):
        r = [s for s in signs if s >= self.s0]
        if len(r) < 3:
            return 0.0
        return (r[0] * r[1] + float(np.sum(self.phi_at(np.array(r[2:]))))
                + self.h_at(r[0], r[1]) - self.h_at(r[-2], r[-1]))


def main(argv):
    if len(argv) != 2:
        print("usage: sanity_checks.py CERTIFICATE.json")
        return 2
    rng = random.Random(1218)
    out = {}

    # S1, S2
    worst1 = worst2 = math.inf
    gap2 = 0.0
    for _ in range(300):
        n = rng.randint(3, 120)
        signs = [math.sqrt(rng.random()) for _ in range(n)]
        s0 = rng.choice([0.0, 0.2, 0.35, 0.4, math.sqrt(2) - 1, 0.45, 0.6])
        kept = [s for s in signs if s >= s0]
        full, sub, two = ell(signs), ell(kept), second_neighbour_sum(kept)
        worst1 = min(worst1, full - sub)
        worst2 = min(worst2, sub - two)
        if s0 >= math.sqrt(2) - 1:
            gap2 = max(gap2, abs(sub - two))
    out["S1_min_ell_minus_ell_kept"] = worst1
    out["S1_min_ell_kept_minus_second_neighbour_sum"] = worst2
    out["S2_max_gap_when_s0_ge_sqrt2_minus_1"] = gap2

    # S3
    tau = brentq(lambda t: t - math.cos(t), 0.0, 1.5, xtol=1e-15, rtol=8.9e-16)
    c_term = tau / (math.pi * (1 + math.sin(tau)))

    def chain_value(a0):
        return quad(lambda a: math.sqrt(a * (1 + a0 - a)), a0, 1.0)[0]

    def alpha(s, a0):
        c = 1 + a0
        prim = lambda z: 0.5 * (z * math.sqrt(c - z * z) + c * math.asin(z / math.sqrt(c)))
        fixed = math.sqrt(c / 2)                    # sigma(fixed) = fixed
        return prim(s) - prim(fixed) + 0.5 * fixed * fixed

    best = minimize_scalar(lambda a0: -chain_value(a0), bounds=(0.05, 0.5), method="bounded",
                           options={"xatol": 1e-13})
    a0 = best.x
    out["S3_argmax_a0"] = a0
    out["S3_max_chain_value_over_pi"] = chain_value(a0) / math.pi
    out["S3_C_term_closed_form"] = c_term
    dual = quad(lambda s: 2 * alpha(s, a0) * 2 * s, math.sqrt(a0), 1.0)[0]
    out["S3_dual_integral_over_pi"] = dual / math.pi
    grid = np.linspace(math.sqrt(a0), 1.0, 401)
    al = np.array([alpha(s, a0) for s in grid])
    out["S3_min_pair_slack_su_minus_alpha_alpha"] = float(
        np.min(grid[:, None] * grid[None, :] - al[:, None] - al[None, :]))

    # S4
    cert = Certificate(argv[1])
    out["S4_certificate_claim"] = cert.claim
    worst = math.inf
    for _ in range(200):
        n = rng.choice([30, 60, 120, 250, 400])
        marks = [i / n for i in range(1, n + 1)]
        rng.shuffle(marks)
        signs = [math.sqrt(a) for a in marks]
        worst = min(worst, ell(signs) - cert.lower_bound(signs))
    out["S4_min_slack_random_permutations"] = worst
    wit = load_witness()
    n = wit["n"]
    signs = [math.sqrt(k / n) for k in wit["order"]]
    full = ell(signs)
    lb = cert.lower_bound(signs)
    out["S4_witness_ell"] = full
    out["S4_witness_certificate_lower_bound"] = lb
    out["S4_witness_slack"] = full - lb
    out["S4_witness_slack_per_point"] = (full - lb) / n
    out["S4_n_times_pi_claim"] = n * math.pi * cert.claim

    print(json.dumps(out, indent=1))
    ok = (worst1 > -1e-9 and worst2 > -1e-9 and gap2 < 1e-9
          and abs(out["S3_max_chain_value_over_pi"] - c_term) < 1e-12
          and abs(out["S3_dual_integral_over_pi"] - c_term) < 1e-10
          and out["S3_min_pair_slack_su_minus_alpha_alpha"] > -1e-12
          and worst > -1e-9 and full - lb > -1e-9)
    print("SANITY", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
