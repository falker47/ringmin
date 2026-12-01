"""Exact (Fraction) re-check of the manuscript's six bridges (A.18), Tables
tab:seam2, tab:seam3, tab:seam4 and (A.19), for k = 1, 2, 3.  Edge order is
the list order of (A.5), built by the referee's own code."""
from fractions import Fraction as Fr
ok = True
def gate(n, c, e=""):
    global ok; ok &= bool(c); print(("PASS " if c else "FAIL ") + n + (f" :: {e}" if e != "" else ""))
def edges_A5(k, n):
    N = n - k + 1; L = k + n; E = [(k, n)]
    if N % 2 == 0:
        h = N // 2; E.append((k + h - 1, k + h))
        E += [(i, L - 1 - i) for i in range(k, k + h - 1)] + [(i, L + 1 - i) for i in range(k + 1, k + h)]
    else:
        h = (N - 1) // 2
        E += [(i, L - 1 - i) for i in range(k, k + h)] + [(i, L + 1 - i) for i in range(k + 1, k + h + 1)]
    return E
rows = [  # (k,n), r, dir, d, numerators, h, v, sq margin, min margin (A.19), table seam4 value
 ((1,7), Fr(6), "upper", 100, [28,27,34,37,37,41,43], Fr(8,7), Fr(4,3), Fr(4,147), Fr(43,30000), Fr(741,250)),
 ((1,8), Fr(51,10), "lower", 1000, [316,466,307,390,428,414,462,487], Fr(3061,2856), Fr(8,7), Fr(47737,8156736), Fr(4333,26270000), Fr(327,100)),
 ((2,12), Fr(17), "upper", 1000, [209,204,236,257,270,276,250,274,291,301,306], Fr(1381,2244), Fr(25,66), Fr(239,5035536), Fr(32,359375), Fr(1457520693,500000000)),
 ((2,13), Fr(14), "lower", 1000, [245,348,240,278,304,320,330,291,320,340,353,361], Fr(643,1092), Fr(9,26), Fr(673,1192464), Fr(3,32500), Fr(373,100)),
 ((3,16), Fr(32), "upper", 100, [17,23,17,19,20,21,22,22,20,21,22,23,24,24], Fr(69,160), Fr(17,90), Fr(671,230400), Fr(23,70000), Fr(14885133,5000000)),
 ((3,17), Fr(32), "lower", 100, [17,16,18,20,21,22,22,22,19,21,22,23,24,24,24], Fr(691,1632), Fr(3,17), Fr(7465,2663424), Fr(1,5625), Fr(63,20)),
]
for (k, n), r, d_, den, nums, h, v, sqm, minm, tot in rows:
    E = edges_A5(k, n)
    al = Fr(1, n) + Fr(1, n - 1); be = Fr(1, n * (n - 1))
    hh = Fr(1, k) + al - 1 / r; vv = 4 * (al / k + be)
    m = (vv - hh * hh) if d_ == "upper" else (hh * hh - vv)
    gate(f"({k},{n}) threshold: h,v,margin as displayed, h>0, margin>0, n>=4k+1", hh == h and vv == v and m == sqm and m > 0 and hh > 0 and n >= 4 * k + 1)
    q = [Fr(x, den) for x in nums]
    z2 = [Fr(a * b) / ((r + a) * (r + b)) for a, b in E]
    mg = [(qi * qi - zi) if d_ == "upper" else (zi - qi * qi) for qi, zi in zip(q, z2)]
    gate(f"({k},{n}) chain: {len(E)} edges = {len(q)} entries, all margins > 0, min = (A.19)", len(E) == len(q) and min(mg) > 0 and min(mg) == minm, min(mg))
    if d_ == "upper":
        if (k, n) == (1, 7):
            t = Fr(6, 5) * sum(q); gate("(1,7) (6/5)sum q = 741/250 < 3, all q<1/2", t == tot and t < 3 and max(q) < Fr(1, 2))
        else:
            t = sum(x + x**3 / 5 for x in q); gate(f"({k},{n}) sum(q+q^3/5) = displayed < 3, all q<1/3", t == tot and t < 3 and max(q) < Fr(1, 3), 3 - t)
    else:
        t = sum(q); gate(f"({k},{n}) sum q = {tot} > 22/7", t == tot and t > Fr(22, 7))
print("ALL GATES PASS" if ok else "SOME GATE FAILED")
