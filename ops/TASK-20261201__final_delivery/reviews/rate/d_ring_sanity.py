"""Referee script D (independent): sanity test of Corollary 4 (p = 1) and of the
imported comparison (F4) against the certified brackets L_n < R*(n) < U_n,
3 <= n <= 14, of the repository (reproducibility/global_brackets, width 1e-11;
cross-checked against results/highprec.csv).

Rigorous in the following sense: every comparison is made with Arb balls at an
explicit precision and only accepted when certified, and C_* is replaced by the
endpoint of the manuscript's enclosure 0.1405694688 < C_* < 0.140958576058 that
is WORST for the inequality tested.  The brackets and the enclosure of C_* are
imported, not re-verified here.
Usage: python -I d_ring_sanity.py <path to p2 checkout>
"""
import csv
import json
import sys
from fractions import Fraction as F
from pathlib import Path
import flint
from flint import arb, fmpq

flint.ctx.prec = 200
root = Path(sys.argv[1])
cand = json.loads((root / "reproducibility/global_brackets/originals/source/ringmin_global_interval_candidate.json").read_text())
rows = {int(r["n"]): (F(r["L"]), F(r["U"])) for r in cand["certificate"]["cases"]}
hp = {int(r["n"]): F(r["R_mpmath_30"]) for r in csv.DictReader(open(root / "results/highprec.csv"))}
CL, CU = F("0.1405694688"), F("0.140958576058")
pi = arb.pi()
ok = True


def A(q):
    return arb(fmpq(q.numerator, q.denominator))


print(" n   R*(n) in [L,U]                 lower margin   upper margin   (R-C n^2)/n in")
for n in range(3, 15):
    L, U = rows[n]
    assert L < hp[n] < U and U - L == F(1, 10 ** 11), "results/highprec.csv value must lie in the bracket"
    log2n = arb(n).log() / arb(2).log()
    lower_bound = -(1 + 1 / pi) * n                       # claimed <= R - C n^2
    upper_bound = ((arb(5) / 2) * (arb(n) * log2n).sqrt() + 1) * n / pi
    m_lo = A(L - CU * n * n) - lower_bound                # worst case C = C_U, R = L
    m_up = upper_bound - A(U - CL * n * n)                # worst case C = C_L, R = U
    good = bool(m_lo > 0) and bool(m_up > 0)
    ok &= good
    print(f"{n:>2}   [{float(L):.11f}, {float(U):.11f}]   {float(m_lo.mid()):>10.6f}   {float(m_up.mid()):>12.6f}   "
          f"[{float((L - CU*n*n)/n):.5f}, {float((U - CL*n*n)/n):.5f}]  {'ok' if good else 'VIOLATED'}")
print("Corollary 4 (p=1), 3<=n<=14:", "PASS (all margins certified positive)" if ok else "FAIL")

# (F4) itself, with my own enclosures of b_n for the uniform template (script C), 3 <= n <= 10
enc = json.loads(Path("uniform_b_enclosures.json").read_text())
ok4 = True
print("\n(F4) n(b_n/pi - 1) <= R*(n) <= n(b_n+1)/pi with my own b_n enclosures:")
for n in range(3, 11):
    blo, bup = F(enc[str(n)][0]), F(enc[str(n)][1])
    L, U = rows[n]
    lhs = n * (A(bup) / pi - 1)          # largest possible left side
    rhs = n * (A(blo) + 1) / pi          # smallest possible right side
    g = bool(lhs < A(L)) and bool(A(U) < rhs)
    ok4 &= g
    print(f"{n:>2}   {float(lhs.mid()):>10.6f} <= R* ~ {float(hp[n]):.6f} <= {float(rhs.mid()):.6f}   {'ok' if g else 'VIOLATED'}")
print("(F4) for consecutive radii, 3<=n<=10:", "PASS" if ok4 else "FAIL")
sys.exit(0 if (ok and ok4) else 1)
