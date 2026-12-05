"""Exact checks behind the proof of the rate theorem of Paper II (thm:rate).

Standard library only; integers and rationals; no floating point decides
anything. Run with

    python -I -S -B independent_check/p2_rate/check.py

The theorem bounds b_n^Q - nE by M * B(n, kappa, rho), where k = 2^kappa,
r = 2^rho, T = ceil(ceil(n/k) k / r) and

    B(n, kappa, rho) = T r + T r / k + T + (k - 1) rho - 1 - n   (an integer).

The proof needs four arithmetic facts, checked here.

R1  For every triple on a grid: T is the least integer with
    T r / k >= ceil(n/k);  T = ceil(n/r);  n <= T r <= n + r - 1;  and
    B <= r + n/r + n/k + k rho + r/k.
R2  f(L) = (5/2)/sqrt(L) + (3/2) sqrt(1 + 2/L) + 2 sqrt(1 + 2/L) 2^(-L/2)
    satisfies f(11) < 2.44, from rational bounds on the square roots.
R3  n - 1 <= (5/2) sqrt(n log2 n) for 2 <= n <= 33.
R4  For every 34 <= n < 2^11 there are 0 <= kappa <= rho <= 13 with
    B(n, kappa, rho) <= (5/2) sqrt(n log2 n).

For integers B >= 0 and n >= 2 the inequality B <= (5/2) sqrt(n log2 n) is
4 B^2 <= 25 n log2 n, that is 2^(4 B^2) <= n^(25 n). A power of two is at
most a positive integer P exactly when its exponent is at most
floor(log2 P) = P.bit_length() - 1. R3 and R4 use this integer form.

Controls (each must fail as stated): the constant 2 in place of 5/2 fails in
R4; the written argument of R2 does not reach n = 2^10 (f(10) > 5/2); R3
fails at n = 34.

R5 checks the example of the remark after the proof of the corollary. For
mu = 49/100 delta_0 + 1/2 delta_{M/4} + 1/100 delta_M take M = 4, so that
the marks are 0, 1, 4 and every separation sqrt(a_i a_j) is an integer.
With N_q marks M/4 and N_M marks M (zeros impose nothing) the least span is
    (N_q + 1) M/4                              if N_M = 1 <= N_q,
    (N_M - 1) M + (N_q - N_M + 1) M/4          if N_M >= 2, N_q >= N_M - 1.
R5 compares this closed form, and its other cases, with the minimum over
all distinct orders of the longest-path recurrence for every list with at
most 2 zeros, 7 marks M/4, 4 marks M and 10 marks in all. For longer lists
the closed form rests on its hand proof, not on a search. R5 then checks
that the quantile sample of size 10 has 4 zeros, 5 marks M/4 and one mark
M, with least span 3M/2 found by the search. For 2 <= t < 50 the sample of
size 100t has counts (49t, 50t, t), so the closed form gives the span
M(53t - 3)/4; at t = 1 there is a single mark M and the span is 51M/4.
These spans divided by 100t tend to 53M/400, which is therefore E(mu), the
limit of Lemma 3.1; the value 53M/400 is this limit, not a search result.
As the infimum formula of that lemma requires, (b_n + M)/n >= 53M/400 for
every 2 <= n <= 2000, again with the closed form. Finally the difference
at n = 10 is 7M/40. Control: the closed form without the "+ 1" disagrees
with the recurrence.

Origin: written for the independent review of 2026-12-01, without reading
the generator or the verifier in research/fable_sprint_2026-11/rate/. The
assertion T = ceil(n/r) and R5 were added for revision 4 (2026-12-05).
"""
from fractions import Fraction as F
from math import isqrt
import sys

RHO_MAX = 13
N_TRIVIAL = 33
N_ANALYTIC = 2 ** 11


def ceil_div(a, b):
    return -(-a // b)


def t_of(n, kappa, rho):
    k, r = 1 << kappa, 1 << rho
    return ceil_div(ceil_div(n, k), r // k)


def b_of(n, kappa, rho):
    k, r = 1 << kappa, 1 << rho
    t = t_of(n, kappa, rho)
    return t * r + (t * r) // k + t + (k - 1) * rho - 1 - n


def exponent_limit(n, num=5):
    """floor(log2(n^(num^2 n))): 2^e <= n^(num^2 n) exactly when e <= this."""
    return (n ** (num * num * n)).bit_length() - 1


def at_most(b, n, num=5, den=2):
    """Decide b <= (num/den) sqrt(n log2 n) exactly, for integers b >= 0, n >= 2."""
    return den * den * b * b <= exponent_limit(n, num)


def witness(n, num=5, den=2):
    """A pair (kappa, rho) with rho <= RHO_MAX proving the bound at n, or None."""
    limit = exponent_limit(n, num)
    for rho in range(RHO_MAX + 1):
        for kappa in range(rho + 1):
            b = b_of(n, kappa, rho)
            if den * den * b * b <= limit:
                return kappa, rho
    return None


def r1():
    count = 0
    for n in range(2, 700):
        for rho in range(12):
            for kappa in range(rho + 1):
                k, r = 1 << kappa, 1 << rho
                t = t_of(n, kappa, rho)
                need = ceil_div(n, k)
                assert t * (r // k) >= need > (t - 1) * (r // k), (n, kappa, rho)
                assert t == ceil_div(n, r), (n, kappa, rho)
                assert n <= t * r <= n + r - 1, (n, kappa, rho)
                top = r + F(n, r) + F(n, k) + k * rho + F(r, k)
                assert b_of(n, kappa, rho) <= top, (n, kappa, rho)
                count += 1
    return count


def f_bounds():
    # Upper bounds at L = 11.
    s1 = F(10872, 10000)      # > sqrt(13/11)
    s2 = F(30152, 100000)     # > 1/sqrt(11)
    p2 = F(4525, 100)         # < 2^(11/2)
    assert s1 * s1 > F(13, 11) and s2 * s2 > F(1, 11) and p2 * p2 < 2 ** 11
    upper11 = F(5, 2) * s2 + F(3, 2) * s1 + 2 * s1 / p2
    # Lower bounds at L = 10, where 2^(10/2) = 32 exactly.
    t1 = F(10954, 10000)      # < sqrt(12/10)
    t2 = F(31622, 100000)     # < 1/sqrt(10)
    assert t1 * t1 < F(12, 10) and t2 * t2 < F(1, 10)
    lower10 = F(5, 2) * t2 + F(3, 2) * t1 + 2 * t1 / 32
    return upper11, lower10


EXAMPLE_M = 4  # marks 0, M/4, M become 0, 1, 4


def example_quantile(t):
    """Q_mu(t) for mu = 49/100 delta_0 + 1/2 delta_{M/4} + 1/100 delta_M, M = 4."""
    if t <= F(49, 100):
        return 0
    if t <= F(99, 100):
        return 1
    return 4


def example_counts(n):
    sample = [example_quantile(F(i, n)) for i in range(1, n + 1)]
    return sample.count(0), sample.count(1), sample.count(4)


def separation(u, v):
    s = isqrt(u * v)
    assert s * s == u * v
    return s


def line_span(marks):
    """Least span b(marks): minimum over distinct orders of the longest-path recurrence."""
    left = {m: marks.count(m) for m in set(marks)}
    best = [None]

    def extend(order, x):
        if len(order) == len(marks):
            span = x[-1] if x else 0
            if best[0] is None or span < best[0]:
                best[0] = span
            return
        for m in sorted(left):
            if left[m]:
                left[m] -= 1
                xi = max([0] + [xj + separation(w, m) for xj, w in zip(x, order)])
                extend(order + [m], x + [xi])
                left[m] += 1

    extend([], [])
    return best[0]


def example_span(n_q, n_m, plus=1):
    """Closed form of the least span for n_q marks M/4 and n_m marks M, M = 4."""
    quarter = EXAMPLE_M // 4
    if n_m == 0:
        return max(n_q - 1, 0) * quarter
    if n_m == 1:
        return (n_q + 1) * quarter if n_q else 0
    if n_q >= n_m - 1:
        return (n_m - 1) * EXAMPLE_M + (n_q - n_m + plus) * quarter
    return (n_m - 1) * EXAMPLE_M


def r5():
    cases = mismatch = 0
    for n_0 in range(3):
        for n_q in range(8):
            for n_m in range(5):
                if not 0 < n_0 + n_q + n_m <= 10:
                    continue
                b = line_span([0] * n_0 + [1] * n_q + [4] * n_m)
                assert b == example_span(n_q, n_m), (n_0, n_q, n_m, b)
                mismatch += b != example_span(n_q, n_m, plus=0)
                cases += 1
    assert mismatch  # control: the closed form without "+ 1" is wrong

    m = EXAMPLE_M
    assert example_counts(10) == (4, 5, 1)
    b10 = line_span([example_quantile(F(i, 10)) for i in range(1, 11)])
    assert b10 == F(3, 2) * m == example_span(5, 1)
    assert example_counts(100) == (49, 50, 1) and 4 * example_span(50, 1) == 51 * m
    for t in range(2, 50):
        n_0, n_q, n_m = example_counts(100 * t)
        assert (n_0, n_q, n_m) == (49 * t, 50 * t, t)
        assert 4 * example_span(n_q, n_m) == m * (53 * t - 3)
    # b_{100t}/(100t) = M(53t - 3)/(400t) tends to E(mu) = 53M/400 (closed form, t >= 2).
    e = F(53, 400) * m
    for n in range(2, 2001):
        assert F(example_span(*example_counts(n)[1:]) + m, n) >= e, n
    assert b10 - 10 * e == F(7, 40) * m
    return cases


def main():
    count = r1()
    print(f"PASS R1 {count} triples: T minimal, T = ceil(n/r), n <= Tr <= n+r-1, B below its five-term bound")

    upper11, lower10 = f_bounds()
    assert upper11 < F(244, 100)
    print(f"PASS R2 f(11) < {float(upper11):.5f} < 2.44")

    assert all(at_most(n - 1, n) for n in range(2, N_TRIVIAL + 1))
    print(f"PASS R3 n - 1 <= (5/2) sqrt(n log2 n) for 2 <= n <= {N_TRIVIAL}")

    missing = [n for n in range(N_TRIVIAL + 1, N_ANALYTIC) if witness(n) is None]
    assert not missing, missing[:10]
    print(f"PASS R4 a pair kappa <= rho <= {RHO_MAX} for every {N_TRIVIAL + 1} <= n < {N_ANALYTIC}")

    failing = [n for n in range(N_TRIVIAL + 1, N_ANALYTIC) if witness(n, 2, 1) is None]
    assert failing
    print(f"PASS control: the constant 2 fails for {len(failing)} values of n, first {failing[0]}")
    assert lower10 > F(5, 2)
    print(f"PASS control: f(10) > {float(lower10):.5f} > 5/2, so R2 does not cover n = 2^10")
    assert not at_most(N_TRIVIAL, N_TRIVIAL + 1)
    print(f"PASS control: n - 1 > (5/2) sqrt(n log2 n) at n = {N_TRIVIAL + 1}")
    print("PASS rate theorem arithmetic")

    cases = r5()
    print(f"PASS R5 closed form = least span over all orders for {cases} lists; "
          "the form without '+ 1' fails (control)")
    print("PASS R5 n = 10: b = 3M/2 (search); E(mu) = 53M/400 from the closed form, "
          "(b_n+M)/n >= E(mu) for n <= 2000; b_10 - 10 E(mu) = 7M/40")
    return 0


if __name__ == "__main__":
    sys.exit(main())
