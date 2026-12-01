"""Independent from-scratch check of Proposition 'cert-upper' (main.tex, Section 'Upper bounds
from finite line placements').

Statement used (Lemma profile-copy + Corollary profile-powers, M = 1, Q_p(t) = t^p):
    pi * C_p = inf_{m>=2} (b_m^{Q_p} + 1)/m,
    b_m^{Q_p} = least span of points x_1..x_m with |x_i - x_j| >= sqrt((i/m)^p (j/m)^p), all i != j.
So ANY placement X_i/D (i = 1..m) meeting all pair constraints gives
    C_p <= (H/D + 1)/(pi m),  H = max X - min X.

Everything supporting a verdict is exact integer / Fraction arithmetic.  Arb is used only to
print a margin (precision set explicitly here).

usage: check_upper.py <certificate.json> <power> <m> <D-rule> <printed H> <printed B>
"""
import json
import sys
from fractions import Fraction

import flint

flint.ctx.prec = 512  # explicit; only used for the reported margin and the pi cross-check


def pi_bounds(terms=40):
    """Rational lo < pi < hi from Machin: pi = 16 atan(1/5) - 4 atan(1/239).
    atan(x) = sum_{k>=0} (-1)^k x^(2k+1)/(2k+1), alternating with strictly decreasing terms for
    0 < x < 1, so a partial sum ending on a + term is an upper bound and ending on a - term is a
    lower bound."""
    def atan_inv(q, nterms):
        s = Fraction(0)
        for k in range(nterms):
            s += Fraction((-1) ** k, (2 * k + 1) * q ** (2 * k + 1))
        return s
    a5_lo, a5_hi = atan_inv(5, 2 * terms), atan_inv(5, 2 * terms + 1)
    a239_lo, a239_hi = atan_inv(239, 2 * terms), atan_inv(239, 2 * terms + 1)
    assert a5_lo < a5_hi and a239_lo < a239_hi
    lo = 16 * a5_lo - 4 * a239_hi
    hi = 16 * a5_hi - 4 * a239_lo
    assert lo < hi
    return lo, hi


def load(path):
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def check_pairs(X, m, D, p):
    """All i<j (labels 1..m).  Returns (ok, npairs, ntight, first_violation, min_slack_fraction).
    p=1: (X_i-X_j)^2/D^2 >= (i/m)(j/m)   <=>  m^2 (X_i-X_j)^2 >= i j D^2
    p=2: |X_i-X_j|/D   >= (i/m)(j/m)     <=>  m^2 |X_i-X_j|   >= i j D
    (general p handled as p=1 with marks i^p, only for p in {1,2} here)."""
    m2 = m * m
    D2 = D * D
    npairs = 0
    ntight = 0
    viol = None
    min_rel = None  # smallest (lhs - rhs)/rhs as Fraction, tracked cheaply via cross-multiplication
    for i in range(1, m + 1):
        xi = X[i - 1]
        for j in range(i + 1, m + 1):
            d = xi - X[j - 1]
            if p == 1:
                lhs = m2 * d * d
                rhs = i * j * D2
            else:
                lhs = m2 * (d if d >= 0 else -d)
                rhs = i * j * D
            npairs += 1
            if lhs < rhs:
                if viol is None:
                    viol = (i, j, lhs - rhs)
            elif lhs == rhs:
                ntight += 1
            if min_rel is None or (lhs - rhs) * min_rel[1] < min_rel[0] * rhs:
                min_rel = (lhs - rhs, rhs, i, j)
    return viol is None, npairs, ntight, viol, min_rel


def decimal_fraction(s):
    assert s.startswith("0.")
    digits = s[2:]
    return Fraction(int(digits), 10 ** len(digits)), len(digits)


def verify(cert, p, m, Drule, H_printed, B_printed, quiet=False):
    """Returns (verdict, info).  verdict True only if every hypothesis of the proposition holds."""
    info = {}
    X = cert["positions"]
    D = cert["D"]
    # --- structural hypotheses
    if cert.get("power") != p or cert.get("n") != m:
        return False, {"reason": "power/n mismatch"}
    if m < 2:
        return False, {"reason": "m < 2"}
    if not (isinstance(X, list) and len(X) == m and all(type(v) is int for v in X)):
        return False, {"reason": "positions is not a list of m integers"}
    if type(D) is not int or D <= 0:
        return False, {"reason": "bad D"}
    D_expected = m * 10 ** 12 if Drule == "m*10^12" else m ** 2
    if D != D_expected:
        return False, {"reason": f"D {D} != printed rule {Drule} = {D_expected}"}
    H = max(X) - min(X)
    info["H"] = H
    if H != H_printed:
        return False, {"reason": f"span numerator {H} != printed {H_printed}"}
    if cert.get("span_numerator") != H:
        return False, {"reason": "artifact span_numerator inconsistent with positions"}
    # order field: must be the labels sorted by position (consistency only; not needed by the math)
    order = cert.get("order")
    by_pos = sorted(range(1, m + 1), key=lambda lab: X[lab - 1])
    info["order_is_permutation"] = sorted(order) == list(range(1, m + 1))
    info["order_matches_positions"] = (order == by_pos) or (order == by_pos[::-1])
    info["distinct_positions"] = len(set(X)) == m
    # --- all pairs
    ok, npairs, ntight, viol, min_rel = check_pairs(X, m, D, p)
    info.update(npairs=npairs, ntight=ntight, violation=viol)
    if min_rel is not None:
        info["min_rel_slack"] = (float(Fraction(min_rel[0], min_rel[1])), min_rel[2], min_rel[3])
    if npairs != m * (m - 1) // 2:
        return False, {"reason": "pair count"}
    if not ok:
        info["reason"] = f"pair constraint violated at labels {viol[:2]} (lhs-rhs={viol[2]})"
        return False, info
    # --- strict ceiling with rational pi bounds
    B, ndig = decimal_fraction(B_printed)
    pi_lo, pi_hi = pi_bounds()
    val_num = Fraction(H, D) + 1  # b_m + 1 upper bound
    strict = val_num < B * m * pi_lo  # => (H/D+1)/(pi m) < B
    info["strict_ceiling"] = strict
    # is B the least ndig-digit decimal strictly above the value?  (informational: 'strict decimal ceiling')
    Bm = B - Fraction(1, 10 ** ndig)
    info["B_minus_ulp_fails"] = val_num > Bm * m * pi_hi  # => value > B - ulp
    # artifact B field
    Bart = cert.get("B")
    info["artifact_B_matches_printed"] = (Fraction(Bart[0], Bart[1]) == B) if Bart else None
    # margin (Arb, reporting only)
    v = (flint.arb(H) / flint.arb(D) + 1) / (flint.arb.pi() * m)
    info["value_arb"] = v.str(30)
    info["margin_arb"] = (flint.arb(B.numerator) / flint.arb(B.denominator) - v).str(8)
    # cross-check own pi bounds against Arb
    pl = flint.arb(pi_lo.numerator) / flint.arb(pi_lo.denominator)
    ph = flint.arb(pi_hi.numerator) / flint.arb(pi_hi.denominator)
    info["pi_bounds_vs_arb"] = bool(pl < flint.arb.pi()) and bool(flint.arb.pi() < ph)
    info["pi_bounds_width"] = float(pi_hi - pi_lo)
    if not strict:
        info["reason"] = "ceiling not certified"
        return False, info
    return True, info


if __name__ == "__main__":
    path, p, m, Drule, Hs, Bs = sys.argv[1:7]
    cert = load(path)
    verdict, info = verify(cert, int(p), int(m), Drule, int(Hs), Bs)
    print("certificate:", path)
    for k, v in info.items():
        print(f"  {k}: {v}")
    print("VERDICT:", "PASS" if verdict else "FAIL")
    sys.exit(0 if verdict else 1)
