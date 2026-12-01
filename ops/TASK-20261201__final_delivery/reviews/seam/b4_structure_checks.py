"""Structural cross-checks (rigorous at the tested indices, Arb 128 bits /
certified float enclosures from a1_full.json):

 (i)   manuscript Lemma A.1: R_{k,n+1} > R_{k,n}  (certified: hi(n) < lo(n+1));
 (ii)  manuscript A.5: D_{k,n} = R - T strictly increasing in n on n >= 4k+1;
 (iii) identity (5) of SUPNICK_SEAM_SEQUENCES.md:
       S = w_0 + sum_{x half-integer} [g_x(-1/2)+g_x(1/2)]/2 - eps_N,
       for both parities (checked as ball containment with radius < 1e-25);
 (iv)  the edge-list formula (A.5) against the rank rule for EVERY cycle size
       3 <= N <= 16000 (the rank cycle depends on N only);
 (v)   T_{k,n+1} < T_{k,n} and kappa_{k,4k} <= 0 < kappa_{k,4k+1} on a range.
"""
import json, sys
from flint import arb, ctx
import seamlib as L
ctx.prec = 128

data = json.load(open(sys.argv[1]))
byk = {}
for r in data["records"]:
    byk.setdefault(r["k"], []).append(r)
nR = nD = 0
badR, badD = [], []
for k, rs in byk.items():
    rs.sort(key=lambda r: r["n"])
    for r0, r1 in zip(rs, rs[1:]):
        if r1["n"] != r0["n"] + 1:
            continue
        nR += 1
        if not (float.fromhex(r0["hi"]) < float.fromhex(r1["lo"])):
            badR.append((k, r0["n"]))
        if "D_hi" in r0 and "D_lo" in r1:
            nD += 1
            if not (r0["D_hi"] < r1["D_lo"]):
                badD.append((k, r0["n"]))
print(f"(i)  R_(k,n) < R_(k,n+1): {nR} consecutive pairs, violations: {badR[:5]}")
print(f"(ii) D_(k,n) < D_(k,n+1) on n>=4k+1: {nD} consecutive pairs, violations: {badD[:5]}")

bad5 = []
cnt = 0
for k in list(range(1, 80)) + [100, 101, 997, 998, 4999, 5000]:
    for c in (5, 6):
        n = 4 * k + c; Lg = n + k; N = n - k + 1
        E = L.checked_edges(k, n)
        S = sum(((arb(a * b)).sqrt() for a, b in E), arb(0))
        rhs = arb(k * n).sqrt()
        for i in range(k, n):                      # x = i + 1/2
            rhs += (arb(i * (Lg - 1 - i)).sqrt() + arb((i + 1) * (Lg - i)).sqrt()) / 2
        if N % 2 == 0:
            rhs -= (Lg - arb(Lg * Lg - 1).sqrt()) / 2
        diff = S - rhs
        cnt += 1
        if not (diff.contains(0) and float(diff.rad()) < 1e-25 and abs(float(diff.mid())) < 1e-25):
            bad5.append((k, c, str(diff)))
print(f"(iii) identity (5): {cnt} cases (both parities), violations: {bad5[:5]}")

badN = []
for N in range(3, 16001):
    try:
        L.checked_edges(1, N)
    except AssertionError as e:
        badN.append(N)
print(f"(iv) rank rule vs (A.5) for all 3 <= N <= 16000: violations: {badN[:5]}")

badT = []
for k in range(1, 400):
    k0 = L.kappa_arb(k, 4 * k)
    if not (k0 < 0 or k0.contains(0)):
        badT.append(("kappa_4k", k))
    prev = None
    for n in range(4 * k + 1, 4 * k + 40):
        kap = L.kappa_arb(k, n)
        if not kap > 0:
            badT.append(("pos", k, n))
        if prev is not None and not (kap > prev):
            badT.append(("mono", k, n))
        prev = kap
# exact: kappa_{k,4k} < 0 strictly?  sign of (1/k+alpha)^2 - 4(alpha/k+beta) with 1/k+alpha>0 -> sign of kappa
from fractions import Fraction as Fr
neg = all((Fr(1, k) + Fr(1, 4 * k) + Fr(1, 4 * k - 1)) ** 2 < 4 * Fr(9 * k - 1, k * 4 * k * (4 * k - 1)) for k in range(1, 2000))
print(f"(v) kappa_(k,n) positive and increasing in n for 4k+1 <= n < 4k+40, k < 400: violations {badT[:5]};"
      f" kappa_(k,4k) < 0 exactly for k < 2000: {neg}")
