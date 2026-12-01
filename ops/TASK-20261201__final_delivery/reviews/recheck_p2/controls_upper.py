"""Negative and semantic controls for check_upper.py (own code; exact arithmetic)."""
import copy, itertools, json, sys
from fractions import Fraction
from check_upper import verify, load, pi_bounds
import flint
flint.ctx.prec = 512

CERTDIR = sys.argv[1]
CASES = {1: ("p1_n03200.json", "m*10^12", 4531424532506678377, "0.140958576058"),
         2: ("p2_n03200.json", "m^2", 9108638531, "0.088581212993")}
m = 3200
allok = True
def expect(name, got, want):
    global allok
    flag = "ok" if got == want else "UNEXPECTED"
    if got != want: allok = False
    print(f"  [{flag}] {name}: verdict={got} (expected {want})")

for p, (fn, Drule, H, B) in CASES.items():
    cert = load(f"{CERTDIR}/{fn}")
    print(f"p={p}")
    v, info = verify(cert, p, m, Drule, H, B)
    expect("baseline", v, True)
    print("     pi bounds vs Arb:", info["pi_bounds_vs_arb"], "| least 12-digit ceiling:", info["B_minus_ulp_fails"])
    X = cert["positions"]
    # (a) close a tight pair by one unit
    i, j = info["min_rel_slack"][1:]
    c = copy.deepcopy(cert)
    lo = i if X[i-1] < X[j-1] else j
    c["positions"][lo-1] += 1
    Hc = max(c["positions"]) - min(c["positions"]); c["span_numerator"] = Hc
    v, inf2 = verify(c, p, m, Drule, Hc, B); expect(f"move label {lo} one unit toward its tight partner", v, False); print("      reason:", inf2.get("reason"))
    # (b) swap positions of the two largest labels' neighbours: swap labels 1 and m
    c = copy.deepcopy(cert); c["positions"][0], c["positions"][m-1] = X[m-1], X[0]
    v, inf2 = verify(c, p, m, Drule, H, B); expect("swap positions of labels 1 and m", v, False); print("      reason:", inf2.get("reason"))
    # (c) shrink the whole placement by 1e-9 relative (floor)
    c = copy.deepcopy(cert); c["positions"] = [x - x // 10**9 for x in X]
    Hc = max(c["positions"]) - min(c["positions"]); c["span_numerator"] = Hc
    v, inf2 = verify(c, p, m, Drule, Hc, B); expect("shrink placement by 1e-9", v, False); print("      reason:", inf2.get("reason"))
    # (d) two labels at the same point
    c = copy.deepcopy(cert); c["positions"][1] = c["positions"][2]
    Hc = max(c["positions"]) - min(c["positions"]); c["span_numerator"] = Hc
    v, inf2 = verify(c, p, m, Drule, Hc, B); expect("coincident labels 2,3", v, False); print("      reason:", inf2.get("reason"))
    # (e) tighten printed ceiling by one unit in the last place
    Bt = "0." + str(int(B[2:]) - 1).zfill(len(B) - 2)
    v, inf2 = verify(cert, p, m, Drule, H, Bt); expect(f"tightened ceiling {Bt}", v, False); print("      reason:", inf2.get("reason"))
    # (f) wrong printed span
    v, inf2 = verify(cert, p, m, Drule, H - 1, B); expect("printed H off by one", v, False); print("      reason:", inf2.get("reason"))
    # (g) wrong denominator rule / wrong power
    v, inf2 = verify(cert, p, m, "m^2" if p == 1 else "m*10^12", H, B); expect("wrong D rule", v, False)
    c = copy.deepcopy(cert); c["power"] = 3 - p
    v, inf2 = verify(c, 3 - p, m, Drule, H, B); # p=1 placement judged as a p=2 placement is legitimately feasible (marks (i/m)^2 <= i/m, and
    # decreasing marks preserves feasibility), so the correct expectation is True for p=1, False for p=2.
    expect("certificate judged under the other profile's separation rule", v, p == 1); print("      reason:", inf2.get("reason"))
    # (h) drop a label (m-1 positions)
    c = copy.deepcopy(cert); c["positions"] = X[:-1]
    v, inf2 = verify(c, p, m, Drule, H, B); expect("missing label", v, False)

# semantic control: small certificates against exhaustive exact minimum (p=2 exact integers in units 1/n^2)
print("semantic control, p=2 small n: certificate span vs exhaustive minimum over all orders (exact)")
for n in (3, 4, 5, 6):
    cert = load(f"{CERTDIR}/p2_n{n:05d}.json")
    best = None
    for perm in itertools.permutations(range(1, n + 1)):
        if perm[0] > perm[-1]: continue
        x = [0]
        for i in range(1, n):
            x.append(max(x[j] + perm[i] * perm[j] for j in range(i)))
        if best is None or x[-1] < best: best = x[-1]
    Hc = max(cert["positions"]) - min(cert["positions"])
    v, _ = verify(cert, 2, n, "m^2", Hc, "0.999999999999")
    print(f"  n={n}: exact b_n = {best}/{n*n}; certificate span {Hc}/{cert['D']}; feasible={v}; cert>=min: {Fraction(Hc, cert['D']) >= Fraction(best, n*n)}; equal: {Fraction(Hc, cert['D']) == Fraction(best, n*n)}")
    if Fraction(Hc, cert['D']) < Fraction(best, n*n): allok = False
print("semantic control, p=1 small n (FLOAT exploration only): certificate span vs exhaustive minimum")
import math
for n in (3, 4, 5, 6):
    cert = load(f"{CERTDIR}/p1_n{n:05d}.json")
    best = None
    for perm in itertools.permutations(range(1, n + 1)):
        if perm[0] > perm[-1]: continue
        x = [0.0]
        for i in range(1, n):
            x.append(max(x[j] + math.sqrt(perm[i] * perm[j]) / n for j in range(i)))
        if best is None or x[-1] < best: best = x[-1]
    Hc = max(cert["positions"]) - min(cert["positions"])
    print(f"  n={n}: float b_n ~ {best:.12f}; certificate span {Hc/cert['D']:.12f}; diff {Hc/cert['D']-best:.3e}")
print("ALL CONTROLS AS EXPECTED" if allok else "SOME CONTROL UNEXPECTED")
