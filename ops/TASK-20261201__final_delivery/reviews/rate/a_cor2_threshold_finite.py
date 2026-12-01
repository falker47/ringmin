"""Referee script A (independent, written from scratch).

Corollary 2 of NOTE_QUANTILE_RATE.md:
  A1  exact identities/inequalities behind (1.2) and (4.1) on a parameter grid
  A2  rigorous threshold: f(11) < 5/2 < f(10)   (rational bounds + Arb cross-check)
  A3  finite range 2 <= n < 2^11: min_{kappa<=rho} B(n,kappa,rho) <= (5/2) sqrt(n log2 n)
      decided by the EXACT integer comparison  n^(25 n) >= 2^(4 B^2)
  A4  trivial range: (n-1) <= (5/2) sqrt(n log2 n)  iff n <= 33  (exact, n<=4096)
  A5  the note's parameter recipe evaluated directly for 2^11 <= n <= 2^17 (Arb, rigorous)
  A6  table of Section 5.1 (Delta_1 exact; ratio and last column with Arb)
  A7  the claims 'max Delta_1^2/(n log2 n) = 5.3333 at n=3 on [2,2^15]' and
      'ratio <= 2.163 at n=13 on [4,2^16]' (Arb, rigorous enclosures)
Standard library + python-flint (Arb) only.  Precision set explicitly.
"""
import sys
from fractions import Fraction as F
from math import isqrt
import flint
from flint import arb, fmpq

flint.ctx.prec = 200  # bits, explicit


def ceil_div(a, b):
    return -(-a // b)


def T_of(n, kappa, rho):
    k, r = 1 << kappa, 1 << rho
    return ceil_div(ceil_div(n, k), r // k)


def B_of(n, kappa, rho):
    """Integer B(n,kappa,rho) = T r (1+1/k) + T + (k-1) rho - 1 - n."""
    k, r = 1 << kappa, 1 << rho
    T = T_of(n, kappa, rho)
    return T * r + (T * r) // k + T + (k - 1) * rho - 1 - n


def best(n, extra=3):
    """min over 0<=kappa<=rho<=bitlen(n)+extra; returns (B,kappa,rho)."""
    bestv = None
    for rho in range(0, n.bit_length() + extra + 1):
        for kappa in range(0, rho + 1):
            b = B_of(n, kappa, rho)
            if bestv is None or b < bestv[0]:
                bestv = (b, kappa, rho)
    return bestv


def le_52_sqrt_nlog2n(Bv, n):
    """Exact decision of  Bv <= (5/2) sqrt(n log2 n)  for integers Bv>=0, n>=2.
    4 Bv^2 <= 25 n log2 n  <=>  2^(4 Bv^2) <= n^(25 n)."""
    if Bv < 0:
        return True
    return (1 << (4 * Bv * Bv)) <= n ** (25 * n)


ok = True


def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)


# ---------------------------------------------------------------- A1
cnt = 0
bad = 0
for n in range(2, 700):
    for rho in range(0, 12):
        for kappa in range(0, rho + 1):
            k, r = 1 << kappa, 1 << rho
            T = T_of(n, kappa, rho)
            cnt += 1
            # T least integer with T*(r/k) >= ceil(n/k)
            if not (T * (r // k) >= ceil_div(n, k) and (T - 1) * (r // k) < ceil_div(n, k)):
                bad += 1
            # n <= T r <= n + r - 1
            if not (n <= T * r <= n + r - 1):
                bad += 1
            # (1.1)-(1.2) with E=M=1:  B <= (r-1) + (n+r-1)/k + (n-1)/r + (k-1) rho
            Bv = B_of(n, kappa, rho)
            mid = (r - 1) + F(n + r - 1, k) + F(n - 1, r) + (k - 1) * rho
            top = r + F(n, r) + F(n, k) + k * rho + F(r, k)
            if not (Bv <= mid < top):
                bad += 1
            # general e in [0,1]: (Tr-n) e + Tr/k + T + (k-1)rho - 1 <= B
            for e in (F(0), F(1, 3), F(1)):
                if not ((T * r - n) * e + F(T * r, k) + T + (k - 1) * rho - 1 <= Bv):
                    bad += 1
check(f"A1 identities for (1.2),(4.1) on {cnt} parameter triples (exact rationals)", bad == 0)

# ---------------------------------------------------------------- A2
# f(L) = (3/2) sqrt(1+2/L) + (5/2)/sqrt(L) + 2 sqrt(1+2/L)/2^(L/2)
# rational upper bounds at L=11
s1 = F(10872, 10000)      # > sqrt(13/11)
s2 = F(30152, 100000)     # > 1/sqrt(11)
p2 = F(4525, 100)         # < 2^(11/2) = 32 sqrt 2
check("A2a 1.0872^2 > 13/11", s1 * s1 > F(13, 11))
check("A2b 0.30152^2 > 1/11", s2 * s2 > F(1, 11))
check("A2c 45.25^2 < 2^11", p2 * p2 < 2 ** 11)
up11 = F(3, 2) * s1 + F(5, 2) * s2 + 2 * s1 / p2
print("    rational upper bound for f(11):", float(up11))
check("A2d f(11) < 5/2 (rational bounds)", up11 < F(5, 2))
# rational lower bounds at L=10
t1 = F(10954, 10000)      # < sqrt(12/10)
t2 = F(31622, 100000)     # < 1/sqrt(10)
check("A2e 1.0954^2 < 12/10", t1 * t1 < F(12, 10))
check("A2f 0.31622^2 < 1/10", t2 * t2 < F(1, 10))
lo10 = F(3, 2) * t1 + F(5, 2) * t2 + 2 * t1 / 32
print("    rational lower bound for f(10):", float(lo10))
check("A2g f(10) > 5/2 (rational bounds): the written argument does need a threshold above 2^10",
      lo10 > F(5, 2))


def f_arb(L):
    L = arb(L)
    return (arb(3) / 2) * (1 + 2 / L).sqrt() + (arb(5) / 2) / L.sqrt() + 2 * (1 + 2 / L).sqrt() / (arb(2) ** (L / 2))


print("    Arb f(11) =", f_arb(11).str(12), "  f(10) =", f_arb(10).str(12))
check("A2h Arb: f(11) < 5/2", f_arb(11) < arb(5) / 2)
# exploration (floating point, NOT part of any verdict): crossing point of f = 5/2
lo, hi = 10.0, 11.0
for _ in range(60):
    mid_ = (lo + hi) / 2
    if float(f_arb(mid_).mid()) > 2.5:
        lo = mid_
    else:
        hi = mid_
print(f"    [exploration, float] f(L)=5/2 at L ~ {hi:.6f}, i.e. n ~ {2**hi:.1f}")

# ---------------------------------------------------------------- A3
N0 = 2 ** 11
fails = []
worst = (F(0), None)
argmins = {}
for n in range(2, N0):
    Bv, kap, rho = best(n)
    argmins[n] = (Bv, kap, rho)
    if not le_52_sqrt_nlog2n(Bv, n):
        fails.append(n)
check(f"A3 for every 2 <= n < 2^11: min B(n,kappa,rho) <= (5/2) sqrt(n log2 n) "
      f"(exact integer test n^(25n) >= 2^(4B^2)); failures={fails[:10]}", not fails)
# tightest case, exact rational ordering of 4B^2/(25 n) relative to log2 n via Arb (reporting only)
rat = []
for n in range(2, N0):
    Bv = argmins[n][0]
    rat.append((float((arb(Bv) / (arb(n) * arb(n).log() / arb(2).log()).sqrt()).mid()), n))
rat.sort(reverse=True)
print("    largest B/sqrt(n log2 n) on [2,2^11): ", [(round(x, 4), n, argmins[n]) for x, n in rat[:5]])

# ---------------------------------------------------------------- A4
triv = [n for n in range(2, 4097) if le_52_sqrt_nlog2n(n - 1, n)]
check(f"A4 (n-1) <= (5/2)sqrt(n log2 n) holds exactly for n in [2,{max(triv)}] and for no other n<=4096",
      triv == list(range(2, 34)))

# ---------------------------------------------------------------- A5
badn = []
tested = 0
half5 = arb(5) / 2
for n in list(range(2 ** 11, 2 ** 15 + 1)) + list(range(2 ** 15, 2 ** 17 + 1, 7)) + [2 ** j for j in range(11, 41)] \
        + [2 ** j + 1 for j in range(11, 41)] + [2 ** j - 1 for j in range(12, 41)] + [10 ** j for j in range(4, 13)]:
    L = arb(n).log() / arb(2).log()
    # rho = ceil(L/2): least rho with 4^rho >= n  (exact integer)
    rho = 0
    while 4 ** rho < n:
        rho += 1
    r = 1 << rho
    # k: power of two with n/(L+2) < k^2 <= 4n/(L+2)
    kap = None
    pow2 = (n & (n - 1)) == 0
    for kk in range(0, rho + 2):
        if pow2:                           # L is an integer: decide exactly
            Lint = n.bit_length() - 1
            a_q = F(n, Lint + 2)
            if a_q < 4 ** kk <= 4 * a_q:
                kap = kk
        else:                              # L irrational: the boundary cannot be hit
            k2 = arb(4 ** kk)
            a = arb(n) / (L + 2)
            if (k2 > a) and (k2 < 4 * a):  # certified strictly inside
                kap = kk
    if kap is None or kap > rho:
        badn.append((n, "k not certified"))
        continue
    k = 1 << kap
    Bv = B_of(n, kap, rho)
    top = r + F(n, r) + F(n, k) + k * rho + F(r, k)
    c1 = Bv < top
    c2 = (r + F(n, r)) ** 2 <= F(25, 4) * n                         # r + n/r <= (5/2) sqrt n, exact
    c3 = arb(fmpq(n, k) + k * rho) < (arb(3) / 2) * (arb(n) * (L + 2)).sqrt()
    c4 = arb(fmpq(r, k)) < 2 * (L + 2).sqrt()
    c5 = arb(Bv) < half5 * (arb(n) * L).sqrt()
    c6 = 1 <= k < r and k * k < n <= r * r
    tested += 1
    if not (c1 and c2 and c3 and c4 and c5 and c6):
        badn.append((n, c1, c2, bool(c3), bool(c4), bool(c5), c6))
check(f"A5 note's recipe (rho=ceil(L/2), k~sqrt(2n/(L+2))) gives B < (5/2)sqrt(n log2 n) and every "
      f"sub-inequality, for {tested} values of n >= 2^11 (Arb certified); bad={badn[:5]}", not badn)

# ---------------------------------------------------------------- A6
print("A6 table of Section 5.1 (recomputed):")
E_UP = F(4428345, 10 ** 7)
pi = arb.pi()
check("A6a E_UP > pi * 0.140958576058 (Arb)", arb(fmpq(4428345, 10 ** 7)) > pi * arb(fmpq(140958576058, 10 ** 12)))
note_table = {
    10 ** 2: ((8, 8, 13), 50, "1.9403", "0.155243991"),
    10 ** 3: ((16, 16, 63), 193, "1.9346", "0.057495688"),
    3200: ((16, 128, 25), 329, "1.7047", "0.032825708"),
    10 ** 4: ((32, 64, 157), 704, "1.9318", "0.021059302"),
    10 ** 5: ((128, 256, 391), 2284, "1.7723", "0.007103124"),
    10 ** 6: ((256, 1024, 977), 7882, "1.7660", "0.002429784"),
    10 ** 7: ((1024, 2048, 4883), 26285, "1.7239", "0.000807393"),
    10 ** 8: ((2048, 32768, 3052), 90524, "1.7565", "0.000274076"),
    10 ** 9: ((8192, 65536, 15259), 282210, "1.6324", "0.000087379"),
    10 ** 10: ((32768, 262144, 38147), 940296, "1.6315", "0.000029804"),
    10 ** 12: ((262144, 1048576, 953675), 10728034, "1.6993", "0.000003288"),
}
tab_ok = True
for n, (krt, D1, ratio_s, last_s) in note_table.items():
    Bv, kap, rho = best(n)
    k, r = 1 << kap, 1 << rho
    T = T_of(n, kap, rho)
    L = arb(n).log() / arb(2).log()
    ratio = arb(Bv) / (arb(n) * L).sqrt()
    # Delta_U: minimise (Tr-n) E_UP + Tr/k + T + (k-1) rho - 1 over pairs (exact rational)
    bu = None
    for rho2 in range(0, n.bit_length() + 4):
        for kap2 in range(0, rho2 + 1):
            k2, r2 = 1 << kap2, 1 << rho2
            T2 = T_of(n, kap2, rho2)
            v = (T2 * r2 - n) * E_UP + F(T2 * r2, k2) + T2 + (k2 - 1) * rho2 - 1
            if bu is None or v < bu:
                bu = v
    last = (arb(fmpq(bu.numerator, bu.denominator)) + 1) / (pi * n)
    row_ok = (Bv == D1) and (B_of(n, krt[0].bit_length() - 1, krt[1].bit_length() - 1) == D1) \
        and (T_of(n, krt[0].bit_length() - 1, krt[1].bit_length() - 1) == krt[2]) \
        and bool(ratio < arb(fmpq(int(ratio_s.replace(".", "")), 10 ** 4))) \
        and bool(ratio > arb(fmpq(int(ratio_s.replace(".", "")) - 20, 10 ** 4))) \
        and bool(last < arb(fmpq(int(last_s.replace(".", "")), 10 ** 9))) \
        and bool(last > arb(fmpq(int(last_s.replace(".", "")) - 1, 10 ** 9)))
    tab_ok = tab_ok and row_ok
    print(f"    n={n:>14} mine: Delta_1={Bv} at (k,r,T)=({k},{r},{T}) ratio={ratio.str(8)} last={last.str(10)} "
          f"| note: {krt} {D1} {ratio_s} {last_s} -> {'match' if row_ok else 'MISMATCH'}")
check("A6b all 11 rows of the Section 5.1 table reproduced: (k,r,T), Delta_1 exact; note's ratio is a valid upper bound within 2e-3; last column an upper bound tight to 1e-9", tab_ok)

# ---------------------------------------------------------------- A7
mx = (None, None)
mx4 = (None, None)
unc = 0
for n in range(2, 2 ** 16 + 1):
    Bv = best(n, extra=2)[0]
    L = arb(n).log() / arb(2).log()
    q = arb(Bv) ** 2 / (arb(n) * L)
    if n <= 2 ** 15:
        if mx[0] is None or q > mx[0]:
            mx = (q, n)
        elif not (q < mx[0]):
            unc += 1
    if n >= 4:
        rr = q.sqrt()
        if mx4[0] is None or rr > mx4[0]:
            mx4 = (rr, n)
        elif not (rr < mx4[0]):
            unc += 1
print(f"A7 max Delta_1^2/(n log2 n) on [2,2^15] = {mx[0].str(8)} at n={mx[1]};  "
      f"max ratio on [4,2^16] = {mx4[0].str(8)} at n={mx4[1]}; undecided comparisons={unc}")
check("A7 note's two descriptive claims (5.3333 at n=3; <= 2.163 at n=13)",
      mx[1] == 3 and bool(mx[0] < arb(fmpq(53334, 10000))) and mx4[1] == 13 and bool(mx4[0] < arb(fmpq(2163, 1000)))
      and unc == 0)

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
