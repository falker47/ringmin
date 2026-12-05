"""Exact check of the example added to Remark 5.5 in revision 4.

mu = 49/100 delta_0 + 1/2 delta_{M/4} + 1/100 delta_M.  Scale M = 4, so the
marks are 0, 1, 4 and every separation sqrt(a_i a_j) is an integer
(0, 1, 2, 4).  Two independent minimizers of the line span b(a):
  (A) minimum over distinct orders of the longest-path recurrence;
  (B) backtracking over integer positions (no recurrence used; with integer
      separations a least span is attained at integer positions).
Then the closed formula for b, the n = 10 quantile sample, and E(mu).
"""
from fractions import Fraction as F
from itertools import permutations
from math import isqrt
import sys

M = 4
SEP = {}
for a in (0, 1, 4):
    for b in (0, 1, 4):
        s = isqrt(a * b)
        assert s * s == a * b
        SEP[a, b] = s


def b_recurrence(marks):
    best = None
    for order in set(permutations(marks)):
        x = []
        for i, w in enumerate(order):
            x.append(max([0] + [x[j] + SEP[order[j], w] for j in range(i)]))
        span = x[-1] if x else 0
        best = span if best is None or span < best else best
    return best


def feasible_within(marks, span):
    """Integer positions in [0, span] satisfying every pair constraint?"""
    marks = sorted(marks, reverse=True)
    pos = []

    def place(i):
        if i == len(marks):
            return True
        start = pos[-1][0] if i and marks[i] == marks[i - 1] else 0  # symmetry break
        for p in range(start, span + 1):
            if all(abs(p - q) >= SEP[marks[i], m] for q, m in pos):
                pos.append((p, marks[i]))
                if place(i + 1):
                    return True
                pos.pop()
        return False

    return place(0)


def b_grid(marks):
    span = 0
    while not feasible_within(marks, span):
        span += 1
    return span


def b_formula(n_q, n_m):
    """Closed form claimed in the task, in units with M = 4 (so M/4 = 1)."""
    if n_m == 0:
        return max(n_q - 1, 0)
    if n_m == 1:
        return n_q + 1 if n_q else 0
    if n_q >= n_m - 1:
        return (n_m - 1) * M + (n_q - n_m + 1) * (M // 4)
    return (n_m - 1) * M


def q_mu(t):
    if t <= F(49, 100):
        return 0
    if t <= F(99, 100):
        return 1
    return 4


def counts(m):
    sample = [q_mu(F(i, m)) for i in range(1, m + 1)]
    return sample.count(0), sample.count(1), sample.count(4)


def main():
    cases = 0
    for n0 in range(0, 3):
        for n_q in range(0, 8):
            for n_m in range(0, 5):
                if n0 + n_q + n_m > 10 or n0 + n_q + n_m == 0:
                    continue
                marks = [0] * n0 + [1] * n_q + [4] * n_m
                b = b_recurrence(marks)
                assert b == b_formula(n_q, n_m), (n0, n_q, n_m, b)
                if n0 + n_q + n_m <= 8:
                    assert b == b_grid(marks), (n0, n_q, n_m)
                cases += 1
    print(f"PASS formula = recurrence minimum on {cases} multisets; = grid search where total <= 8")

    assert counts(10) == (4, 5, 1)
    sample10 = [q_mu(F(i, 10)) for i in range(1, 11)]
    b10 = b_recurrence(sample10)
    assert b10 == 6 == F(3, 2) * M and b_grid(sample10) == 6
    print("PASS n = 10: 4 zeros, 5 marks M/4, one mark M; b_10 = 3M/2 (both minimizers)")

    # E(mu) = lim b_m / m.  Along m = 100 t the counts are (49t, 50t, t) and
    # b_m = (t-1)M + (49t+1)M/4 = M(53t-3)/4.
    assert b_formula(*counts(100)[1:]) == 51  # t = 1: a single mark M
    for t in range(2, 60):
        n0, n_q, n_m = counts(100 * t)
        assert (n0, n_q, n_m) == (49 * t, 50 * t, t)
        assert b_formula(n_q, n_m) * 4 == M * (53 * t - 3)
    E = F(53, 400) * M
    # Lemma 3.1: E = inf_n (b_n + M)/n, so (b_n + M)/n >= E for every n, and
    # b_n - nE >= -M; check both with the formula for 2 <= n <= 5000.
    for n in range(2, 5001):
        _, n_q, n_m = counts(n)
        b = b_formula(n_q, n_m)
        assert F(b + M, n) >= E, n
        diff = b - n * E
        assert diff >= -M
        if n == 10:
            assert diff == F(7, 40) * M
    print("PASS E(mu) = 53M/400; (b_n+M)/n >= E and b_n - nE >= -M for 2 <= n <= 5000")
    print("PASS b_10 - 10 E = 3M/2 - 53M/40 = 7M/40")
    best = max((b_formula(*counts(n)[1:]) - n * E, n) for n in range(2, 5001))
    print(f"INFO largest b_n - nE for 2 <= n <= 5000: {best[0] / M} M at n = {best[1]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
