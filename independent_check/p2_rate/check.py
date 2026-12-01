"""Exact checks behind the proof of the rate theorem of Paper II (thm:rate).

Standard library only; integers and rationals; no floating point decides
anything. Run with

    python -I -S -B independent_check/p2_rate/check.py

The theorem bounds b_n^Q - nE by M * B(n, kappa, rho), where k = 2^kappa,
r = 2^rho, T = ceil(ceil(n/k) k / r) and

    B(n, kappa, rho) = T r + T r / k + T + (k - 1) rho - 1 - n   (an integer).

The proof needs four arithmetic facts, checked here.

R1  For every triple on a grid: T is the least integer with
    T r / k >= ceil(n/k);  n <= T r <= n + r - 1;  and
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

Origin: written for the independent review of 2026-12-01, without reading
the generator or the verifier in research/fable_sprint_2026-11/rate/.
"""
from fractions import Fraction as F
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


def main():
    count = r1()
    print(f"PASS R1 {count} triples: T minimal, n <= Tr <= n+r-1, B below its five-term bound")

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
    return 0


if __name__ == "__main__":
    sys.exit(main())
