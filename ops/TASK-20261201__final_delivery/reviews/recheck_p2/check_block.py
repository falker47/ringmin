"""From-scratch enclosure of the four-block cost quoted in the Remark after Proposition 'cert-upper'
(main.tex): alpha = 0.1093, slab lengths (0.31903, 0.0437, 0.0058, 0.00005),
"their cost lies in [0.14191330499527, 0.14191330499528]".

Definition (NOT in the SIDMA manuscript; taken from the earlier article in the repository,
paper_assets/paper_ii_journal/main.tex, eq. (blockcost)):
   A = 1+alpha, t_j = cumulative slab lengths, total T < 1-alpha;
   on slab [t_{j-1},t_j]:  X = A+t, Y = A+t_{j-1}+t_j-t  (and its transpose, same integrand);
   after T:  X = Y = 1 + frac(t+alpha);
   C(mu) = (1/(4 pi)) int_0^1 max{ sqrt(t)(sqrt X + sqrt Y), sqrt(XY) } dt.
What is checked here: the enclosure of this integral.  What is NOT checked: the transfer theorem
C_* <= C(mu) of the cited paper.

Rigour: on each piece t/X and t/Y are increasing, so s(t)=sqrt(t/X)+sqrt(t/Y)-1 is increasing and
the active branch switches at most once; the switch is isolated by bisection with certified Arb
signs; the strip around it contributes an amount in [0, 3*width] (0 <= integrand < 3).  Off the
strip the integrand is one analytic branch, integrated by two independent rigorous methods:
  (T) own Taylor model: sum of exact Taylor polynomial integrals + Lagrange remainder bounded by
      the degree-N coefficient evaluated on the whole subinterval ball (arb_series);
  (P) acb.integral (Petras' algorithm in Arb) with the analytic flag forwarded to every sqrt.
"""
import sys
from fractions import Fraction as Fr

import flint
from flint import acb, arb, arb_series, fmpq

PREC = 256
flint.ctx.prec = PREC  # explicit
NORD = 24
flint.ctx.cap = NORD + 1

alpha = Fr(1093, 10000)
lengths = [Fr(31903, 100000), Fr(437, 10000), Fr(58, 10000), Fr(5, 100000)]
A = 1 + alpha
T = sum(lengths)
assert T == Fr(36858, 100000) and T < 1 - alpha


def q2arb(q):
    return arb(fmpq(q.numerator, q.denominator))


# pieces: (a, b, X = x0 + x1 t, Y = y0 + y1 t) with rational coefficients
pieces = []
t0 = Fr(0)
for L in lengths:
    t1 = t0 + L
    pieces.append((t0, t1, (A, Fr(1)), (A + t0 + t1, Fr(-1))))
    t0 = t1
pieces.append((T, 1 - alpha, (1 + alpha, Fr(1)), (1 + alpha, Fr(1))))  # frac(t+alpha) = t+alpha
pieces.append((1 - alpha, Fr(1), (alpha, Fr(1)), (alpha, Fr(1))))      # frac(t+alpha) = t+alpha-1
assert pieces[-1][1] == 1 and all(pieces[i][1] == pieces[i + 1][0] for i in range(len(pieces) - 1))
# X, Y stay in [1,2] and intercepts are positive (monotonicity of t/X, t/Y)
for a, b, (x0, x1), (y0, y1) in pieces:
    for tt in (a, b):
        assert 1 <= x0 + x1 * tt <= 2 and 1 <= y0 + y1 * tt <= 2
    assert x0 > 0 and y0 > 0


def s_sign(tq, X, Y):
    """certified sign of sqrt(t/X)+sqrt(t/Y)-1 at rational t (None if undecided)."""
    t = q2arb(tq)
    x = q2arb(X[0] + X[1] * tq)
    y = q2arb(Y[0] + Y[1] * tq)
    v = (t / x).sqrt() + (t / y).sqrt() - 1
    if v > 0:
        return 1
    if v < 0:
        return -1
    return None


def taylor_integral(a, b, X, Y, branch, nsub):
    """rigorous enclosure of int_a^b f_branch dt (a<b rationals) by Taylor models."""
    total = arb(0)
    h = (b - a) / nsub
    for i in range(nsub):
        lo, hi = a + i * h, a + (i + 1) * h
        c = (lo + hi) / 2
        rho = (hi - lo) / 2
        cb, rb = q2arb(c), q2arb(rho)
        ball = q2arb(lo).union(q2arb(hi))  # contains [lo,hi]

        def f(tc):
            t = arb_series([tc, 1])
            x = arb_series([q2arb(X[0]) + q2arb(X[1]) * tc, q2arb(X[1])])
            y = arb_series([q2arb(Y[0]) + q2arb(Y[1]) * tc, q2arb(Y[1])])
            if branch == 1:
                return t.sqrt() * (x.sqrt() + y.sqrt())
            return (x * y).sqrt()

        sc = f(cb)
        sI = f(ball)
        part = arb(0)
        for k in range(0, NORD, 2):  # odd powers integrate to zero on a symmetric interval
            part += sc[k] * 2 * rb ** (k + 1) / (k + 1)
        rem = abs(sI[NORD]) * 2 * rb ** (NORD + 1) / (NORD + 1)
        assert rem.is_finite()
        total += part + arb(0, rem.upper() if hasattr(rem, "upper") else rem)
    return total


def petras_integral(a, b, X, Y, branch):
    def func(z, analytic):
        x = acb(q2arb(X[0])) + acb(q2arb(X[1])) * z
        y = acb(q2arb(Y[0])) + acb(q2arb(Y[1])) * z
        if branch == 1:
            return z.sqrt(analytic=analytic) * (x.sqrt(analytic=analytic) + y.sqrt(analytic=analytic))
        return (x * y).sqrt(analytic=analytic)
    return acb.integral(func, acb(q2arb(a)), acb(q2arb(b)), rel_tol=arb(2) ** (-150), abs_tol=arb(2) ** (-150)).real


def pm(radius_arb):
    """ball [-r, r] for a nonnegative arb r"""
    return arb(0, radius_arb.abs_upper()) if hasattr(radius_arb, "abs_upper") else arb(0, radius_arb)


totT = arb(0)
totP = arb(0)
for idx, (a, b, X, Y) in enumerate(pieces):
    sa, sb = s_sign(a, X, Y) if a > 0 else -1, s_sign(b, X, Y)
    assert sa is not None and sb is not None
    segs = []
    if sa > 0:
        segs.append((a, b, 1))
        note = "branch sqrt(t)(sqrt X+sqrt Y) on the whole piece"
        strip = Fr(0)
    elif sb < 0:
        segs.append((a, b, 2))
        note = "branch sqrt(XY) on the whole piece"
        strip = Fr(0)
    else:
        lo, hi = a, b
        for _ in range(120):
            mid = (lo + hi) / 2
            sg = s_sign(mid, X, Y)
            if sg is None:
                break
            if sg > 0:
                hi = mid
            else:
                lo = mid
        strip = hi - lo
        segs.append((a, lo, 2))
        segs.append((hi, b, 1))
        note = f"switch isolated in [{float(lo):.15f}, +{float(strip):.2e}]"
    pT = arb(0)
    pP = arb(0)
    for (u, v, br) in segs:
        if u == v:
            continue
        nsub = max(4, int((v - u) * 256) + 1)
        pT += taylor_integral(u, v, X, Y, br, nsub)
        pP += petras_integral(u, v, X, Y, br)
    if strip > 0:
        sball = q2arb(strip * 3 / 2).union(arb(0))  # contribution in [0, 3*strip] subset of this ball
        hull = arb(0).union(q2arb(3 * strip))
        pT += hull
        pP += hull
    print(f"piece {idx} [{float(a):.5f},{float(b):.5f}]: {note}")
    print(f"     Taylor  {pT.str(30)}  rad {float(pT.rad()):.2e}")
    print(f"     Petras  {pP.str(30)}  rad {float(pP.rad()):.2e}   overlap: {pT.overlaps(pP)}")
    totT += pT
    totP += pP

CT = totT / (4 * arb.pi())
CP = totP / (4 * arb.pi())
lo_p, hi_p = arb("0.14191330499527"), arb("0.14191330499528")
print("C(mu) Taylor :", CT.str(35))
print("C(mu) Petras :", CP.str(35))
okT = bool(lo_p < CT) and bool(CT < hi_p)
okP = bool(lo_p < CP) and bool(CP < hi_p)
print("printed interval [0.14191330499527, 0.14191330499528] contains C(mu):  Taylor", okT, "| Petras", okP)
print("methods overlap:", CT.overlaps(CP))
line = arb("0.140958576058")
print("line-witness ceiling 0.140958576058 < C(mu) (the certificate 'improves this value'):", bool(line < CT))
print("gain C(mu) - 0.140958576058 =", (CT - line).str(8))
print("radii: Taylor %.2e, Petras %.2e" % (float(CT.rad()), float(CP.rad())))
# negative control: the printed interval shifted by one unit in the last place must be rejected
for lo_s, hi_s in (("0.14191330499528", "0.14191330499529"), ("0.14191330499526", "0.14191330499527")):
    inside = bool(arb(lo_s) < CT) and bool(CT < arb(hi_s))
    print(f"control: C(mu) in [{lo_s}, {hi_s}]? {inside} (expected False)")
    assert not inside
ok = okT and okP and CT.overlaps(CP) and bool(line < CT)
print("OVERALL:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
