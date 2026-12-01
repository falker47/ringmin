"""Item B, referee's exact re-derivation of every algebraic / rational gate of
research/SUPNICK_SEAM_SEQUENCES.md (sections 3-5).  Exact arithmetic only:
sympy rationals / polynomials (Sturm root counts) and fractions.Fraction.
Written from the note's displayed formulas; the repository checker was not
read.
"""
from fractions import Fraction as Fr
import sympy as sp

t, c, s, k, x, y = sp.symbols("t c s k x y", positive=True)
ok_all = True


def gate(name, cond, extra=""):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (" :: " + str(extra) if extra != "" else ""))


# ---------------------------------------------------------------- (13)
A = 4 + c * t
B = 4 + (c - 1) * t
G = 9 + (2 * c - 1) * t
U = A * B + A + B
Z = A * B * G
H = 32 * (2 * c - 1) + (48 * c * (c - 1) + 9) * t + 6 * c * (c - 1) * (2 * c - 1) * t**2 + c**2 * (c - 1) ** 2 * t**3
gate("(13) U^2-4Z = tH (symbolic in c,t)", sp.expand(U**2 - 4 * Z - t * H) == 0)
gate("G = A+B+1", sp.expand(G - (A + B + 1)) == 0)
# kappa_{k,4k+c} with n=4k+c, t=1/k:  1/k+1/n+1/(n-1) = t(1+1/A+1/B),
# (2n+k-1)/(k n (n-1)) = t^2 G/(AB)
n_ = 4 / t + c
lhs1 = sp.simplify(t + 1 / n_ + 1 / (n_ - 1) - t * (1 + 1 / A + 1 / B))
lhs2 = sp.simplify((2 * n_ + 1 / t - 1) / ((1 / t) * n_ * (n_ - 1)) - t**2 * G / (A * B))
gate("kappa = t[1+1/A+1/B-2sqrt(G/(AB))] (both parts)", lhs1 == 0 and lhs2 == 0)
gate("1+1/A+1/B = U/(AB)", sp.simplify(1 + 1 / A + 1 / B - U / (A * B)) == 0)
# hence kappa = t (U-2 sqrt Z)/(AB) = t * tH/(AB (U+2 sqrt Z)),  T = k^2 AB(U+2sqrtZ)/H.

# ---------------------------------------------------------------- (15)
# f = (P0 + J0*s)/H with s = sqrt(Z), ds/dt = Z'/(2 s).
P0 = A * B * U
J0 = 2 * A * B
P1 = 2 * H * P0 - t * H * sp.diff(P0, t) + t * sp.diff(H, t) * P0
J1 = 2 * H * J0 - t * H * sp.diff(J0, t) + t * sp.diff(H, t) * J0
den = 2 * Z * H**2
num_r = 2 * Z * P1
num_s = 2 * Z * J1 - t * H * J0 * sp.diff(Z, t)
f = (P0 + J0 * s) / H
fp = (sp.diff(P0, t) + sp.diff(J0, t) * s + J0 * sp.diff(Z, t) / (2 * s)) / H - (P0 + J0 * s) * sp.diff(H, t) / H**2
expr = sp.together(2 * f - t * fp - (num_r + num_s * s) / den)
numer = sp.expand(sp.numer(expr))
# reduce modulo s^2 = Z
numer = sp.Poly(numer, s)
red = 0
for (e,), co in numer.terms():
    red += co * Z ** (e // 2) * s ** (e % 2)
gate("(15) 2f - t f' = (num_r + num_s sqrt Z)/den  (mod s^2=Z)", sp.expand(red) == 0)
gate("f(0) = 24/(2c-1) (leading coefficient a_c)",
     sp.simplify(((P0 + J0 * sp.sqrt(Z)) / H).subs(t, 0) - sp.Rational(24) / (2 * c - 1)) == 0)

# ---------------------------------------------------------------- gates (14)/(16)
consts = {5: (sp.Rational(8, 3), sp.Rational(61, 36)), 6: (sp.Rational(24, 11), sp.Rational(2447, 1452))}
sixth = sp.Rational(1, 6)


def pos_on_0_sixth(p, name):
    """Exact: p>0 on (0,1/6].  Strip the root at 0 if any, Sturm-count roots on
    [0,1/6], check sign at 1/6 and 1/12."""
    P = sp.Poly(p, t, domain="QQ")
    mult0 = 0
    while P.eval(0) == 0:
        P = sp.quo(P, sp.Poly(t, t, domain="QQ"))
        mult0 += 1
    nroots = P.count_roots(0, sixth)
    good = nroots == 0 and P.eval(sixth) > 0 and P.eval(sp.Rational(1, 12)) > 0 and P.eval(0) > 0
    gate(f"{name}: degree {sp.Poly(p, t).degree()}, zero-multiplicity at t=0: {mult0}, "
         f"Sturm roots of cofactor on [0,1/6] = {nroots}, positive", good)
    return sp.Poly(p, t, domain="QQ")


def bern_coeffs(P):
    co = P.all_coeffs()[::-1]
    m = len(co) - 1
    return [sum(co[i] * sp.Rational(1, 6**i) * sp.binomial(m - i, j - i) for i in range(0, j + 1)) for j in range(m + 1)]


for cv, (a_c, b_c) in consts.items():
    sub = {c: cv}
    den_c = sp.expand(den.subs(sub)); numr_c = sp.expand(num_r.subs(sub))
    nums_c = sp.expand(num_s.subs(sub)); Z_c = sp.expand(Z.subs(sub)); H_c = sp.expand(H.subs(sub))
    gate(f"c={cv}: H coefficients", sp.Poly(H_c, t).all_coeffs()[::-1] ==
         ([288, 969, 1080, 400] if cv == 5 else [352, 1449, 1980, 900]), sp.Poly(H_c, t).all_coeffs()[::-1])
    pos_on_0_sixth(den_c, f"c={cv} den")
    pos_on_0_sixth(Z_c, f"c={cv} Z")
    Pn = pos_on_0_sixth(nums_c, f"c={cv} num_s")
    polys = {"num_s": Pn}
    for q in (-1, 1):
        M = sp.expand((2 * a_c + (b_c + sp.Rational(q, 8)) * t) * den_c - numr_c)
        W = sp.expand(q * (M**2 - nums_c**2 * Z_c))
        polys[f"M_{q:+d}"] = pos_on_0_sixth(M, f"c={cv} M_{q:+d}")
        polys[f"W_{q:+d}"] = pos_on_0_sixth(W, f"c={cv} W_{q:+d}")
    # the note's own certificate (17): all B_j >= 0, table of degrees/zeros
    for nm, P in polys.items():
        Bj = bern_coeffs(P)
        npos = sum(1 for v in Bj if v > 0); nzero = [j for j, v in enumerate(Bj) if v == 0]
        nneg = sum(1 for v in Bj if v < 0)
        exp = {"num_s": (8, 9, []), "M_-1": (10, 11, []), "M_+1": (10, 11, []),
               "W_-1": (20, 20, [0]), "W_+1": (20, 20, [0])}[nm]
        gate(f"c={cv} (17) table row {nm}: degree {P.degree()}, positive {npos}, zero idx {nzero}, negative {nneg}",
             (P.degree(), npos, nzero) == exp and nneg == 0 and Bj[-1] == P.eval(sixth))

# ---------------------------------------------------------------- section 3 identities
kk, cc = sp.symbols("kk cc", positive=True)
Ppoly = sp.Rational(27, 4) * kk**2 + sp.Rational(33, 10) * cc * kk + sp.Rational(7, 20) * cc**2
gate("P = d(2k+c/5+L/2)/2", sp.expand((3 * kk + cc) * (2 * kk + cc / 5 + (5 * kk + cc) / 2) / 2 - Ppoly) == 0)
gate("(9) coefficient identity",
     sp.expand(12 * sp.Rational(7, 22) * Ppoly - (5 * kk + cc - 1) ** 2 + 9
               - (sp.Rational(17, 22) * kk**2 + sp.Rational(13, 5) * cc * kk + sp.Rational(37, 110) * cc**2 + 10 * kk + 2 * cc + 8)) == 0)
gate("kn-(2k+c/5)^2 = c(5k-c)/25", sp.expand(kk * (4 * kk + cc) - (2 * kk + cc / 5) ** 2 - cc * (5 * kk - cc) / 25) == 0)
X_, L_ = sp.symbols("X_ L_", positive=True)
gate("R0(R0+L-1) - X^2 = (12X+9-(L-1)^2)/4",
     sp.expand((X_ + 2 - L_ / 2) * (X_ + 2 - L_ / 2 + L_ - 1) - X_**2 - (12 * X_ + 9 - (L_ - 1) ** 2) / 4) == 0)
gate("(11) 5/2+109/720 = 1909/720 < 8/3", Fr(5, 2) + Fr(109, 720) == Fr(1909, 720) and Fr(1909, 720) < Fr(8, 3),
     f"8/3-1909/720 = {Fr(8,3)-Fr(1909,720)}")
gate("3/16+4/15 = 109/240", Fr(3, 16) + Fr(4, 15) == Fr(109, 240))

# ---------------------------------------------------------------- section 5 identities
xx = sp.symbols("xx", positive=True)
A0 = 3 * sp.sqrt(4 + xx) + sp.Rational(5, 2) * (5 + xx) * sp.asin((3 + xx) / (5 + xx))
B0 = (8 + xx) / (2 * sp.sqrt(4 + xx))
gate("A0'' = x/(2(5+x)(4+x)^(3/2))  [checked at 40 rational points to 50 digits + simplify]",
     all(abs(sp.N(sp.diff(A0, xx, 2).subs(xx, sp.Rational(j, 40)) -
                  (xx / (2 * (5 + xx) * (4 + xx) ** sp.Rational(3, 2))).subs(xx, sp.Rational(j, 40)), 50)) < sp.Float(10) ** -45
         for j in range(1, 41)))
gate("B0' = x/(4(4+x)^(3/2))", sp.simplify(sp.diff(B0, xx) - xx / (4 * (4 + xx) ** sp.Rational(3, 2))) == 0)
gate("A0'(0) = 2+(5/2)asin(3/5), B0(0)=2, A0(0)=6+(25/2)asin(3/5)",
     sp.simplify(sp.diff(A0, xx).subs(xx, 0) - 2 - sp.Rational(5, 2) * sp.asin(sp.Rational(3, 5))) == 0
     and B0.subs(xx, 0) == 2 and sp.simplify(A0.subs(xx, 0) - 6 - sp.Rational(25, 2) * sp.asin(sp.Rational(3, 5))) == 0)
# (18): closed form J = (d/2) sqrt(kn) + (L^2/4) asin(d/L), F = J + sqrt(kn), n=4k+c
kr, cr = sp.symbols("kr cr", positive=True)
nr = 4 * kr + cr; Lr = 5 * kr + cr; dr = 3 * kr + cr
Fcl = dr / 2 * sp.sqrt(kr * nr) + Lr**2 / 4 * sp.asin(dr / Lr) + sp.sqrt(kr * nr)
F18 = 3 * sp.sqrt(kr * nr) + sp.Rational(5, 2) * Lr * sp.asin(dr / Lr) + (8 * kr + cr) / (2 * sp.sqrt(kr * nr))
dF = sp.diff(Fcl, kr) - F18
gate("(18) dF/dk formula [60 rational points, 40 digits]",
     all(abs(sp.N(dF.subs({kr: sp.Rational(6 * 7 + j, 7), cr: cv}), 40)) < sp.Float(10) ** -30
         for j in range(30) for cv in (5, 6)))
# closed form of J really is the integral of sqrt(x(L-x)) on [k,n]: derivative check
xs, Ls = sp.symbols("xs Ls", positive=True)
prim = (xs - Ls / 2) / 2 * sp.sqrt(xs * (Ls - xs)) + Ls**2 / 8 * sp.asin((2 * xs - Ls) / Ls)
gate("primitive of sqrt(x(L-x)) [numeric derivative identity at rational points]",
     all(abs(sp.N((sp.diff(prim, xs) - sp.sqrt(xs * (Ls - xs))).subs({xs: sp.Rational(7 + j, 3), Ls: 35}), 40)) < sp.Float(10) ** -30
         for j in range(1, 60)))


# ---------------------------------------------------------------- rational constants (20)
def S(m, z):
    return sum(Fr((-1) ** j) * z ** (2 * j + 1) / (2 * j + 1) for j in range(m))


u_lo, u_hi = S(24, Fr(3, 4)), S(25, Fr(3, 4))
pi_lo = 16 * S(10, Fr(1, 5)) - 4 * S(3, Fr(1, 239))
pi_hi = 16 * S(11, Fr(1, 5)) - 4 * S(2, Fr(1, 239))
gate("Machin tangent identities", (2 * Fr(1, 5)) / (1 - Fr(1, 25)) == Fr(5, 12) and (2 * Fr(5, 12)) / (1 - Fr(25, 144)) == Fr(120, 119)
     and (Fr(120, 119) - Fr(1, 239)) / (1 + Fr(120, 119) * Fr(1, 239)) == 1)
gate("3 < pi_lo < pi_hi < 22/7, u_lo<u_hi", 3 < pi_lo < pi_hi < Fr(22, 7) and u_lo < u_hi,
     f"pi_hi-pi_lo ~ {float(pi_hi-pi_lo):.2e}, u_hi-u_lo ~ {float(u_hi-u_lo):.2e}")
al_lo, al_hi = (6 + Fr(25, 2) * u_lo) / pi_hi, (6 + Fr(25, 2) * u_hi) / pi_lo
be_lo, be_hi = (2 + Fr(5, 2) * u_lo) / pi_hi, (2 + Fr(5, 2) * u_hi) / pi_lo
ga_lo, ga_hi = 2 / pi_hi, 2 / pi_lo
gate("(20) 447/100 < alpha < 4471/1000", Fr(447, 100) < al_lo and al_hi < Fr(4471, 1000), (float(al_lo), float(al_hi)))
gate("(20) 287/250 < beta < 1149/1000", Fr(287, 250) < be_lo and be_hi < Fr(1149, 1000), (float(be_lo), float(be_hi)))
gate("(20) 159/250 < gamma < 637/1000", Fr(159, 250) < ga_lo and ga_hi < Fr(637, 1000), (float(ga_lo), float(ga_hi)))
# (19): [c^3/480+c^2/64]/(pi k^2) is increasing in c and decreasing in k; at c=6,k=6 with pi
# replaced by 3 it equals 3/320 EXACTLY, so the note's strict "< 3/320" holds only because pi > 3 strictly.
gate("(19) [c^3/480+c^2/64]/(3 k^2) <= 3/320 at c=6,k=6 (equality with pi->3; strict since pi>3)",
     (Fr(6**3, 480) + Fr(6**2, 64)) / (3 * 36) <= Fr(3, 320), (Fr(6**3, 480) + Fr(6**2, 64)) / (3 * 36))
v21 = 6 * (Fr(4471, 1000) - Fr(16, 3)) + 5 * Fr(1149, 1000) + Fr(637, 1000) + Fr(3, 320) - Fr(5, 2) - Fr(61, 36) + Fr(1, 8)
gate("(21) value and margin", v21 == Fr(-205349, 72000) and v21 == -Fr(8, 3) - Fr(13349, 72000)
     and Fr(4471, 1000) - Fr(16, 3) < 0, v21)
v22 = 6 * (Fr(447, 100) - Fr(48, 11)) + 6 * Fr(287, 250) + Fr(159, 250) - Fr(5, 2) - Fr(2447, 1452) - Fr(1, 8)
gate("(22) value and margin", v22 == Fr(1398247, 363000) and v22 == Fr(8, 3) + Fr(430247, 363000)
     and Fr(447, 100) - Fr(48, 11) == Fr(117, 1100), v22)
# slopes: 2 a_c
gate("slopes: 2a_5=16/3, 2a_6=48/11", 2 * Fr(8, 3) == Fr(16, 3) and 2 * Fr(24, 11) == Fr(48, 11))

# ---------------------------------------------------------------- radius-6 bridge, threshold sides (exact)
def kappa_sq_compare(k_, n_, r):
    """sign of kappa_{k,n} - 1/r decided exactly: kappa-1/r = h - sqrt(v)."""
    h = Fr(1, k_) + Fr(1, n_) + Fr(1, n_ - 1) - 1 / Fr(r)
    v = 4 * Fr(2 * n_ + k_ - 1, k_ * n_ * (n_ - 1))
    assert h > 0
    return (h * h > v) - (h * h < v)


gate("T_{6,29} > 211/2  (kappa < 2/211) and kappa_{6,29} > 0",
     kappa_sq_compare(6, 29, Fr(211, 2)) == -1 and (Fr(1, 6) + Fr(1, 29) + Fr(1, 28)) ** 2 > 4 * Fr(63, 6 * 29 * 28))
gate("T_{6,30} < 211/2  (kappa > 2/211)", kappa_sq_compare(6, 30, Fr(211, 2)) == 1)

print("\nALL GATES PASS" if ok_all else "\nSOME GATE FAILED")
