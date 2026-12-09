"""Section 3 of Paper I: the Supnick tour and Theorem 3.2 (chain optimization).

Until revision 2 the paper imported Supnick's extreme-tour theorem; from
revision 3 its Appendix D proves the maximum tour by the cut-counting
argument below.  The checks do not rely on any citation.  P1-S8 to P1-S10
follow Appendix D step by step: its hypothesis is the four-point condition
on distinct indices, and its first step chooses a diagonal.

For a symmetric matrix c with Monge second differences
D[p][q] = c[p][q] + c[p+1][q+1] - c[p][q+1] - c[p+1][q] <= 0 one has, for
every tour t,

    cost(t) = const + sum_{p<q} (-D[p][q]) X_t(p,q) + sum_p (-D[p][p]) X_t(p,p)/2,

where X_t(p,q) counts the tour edges joining {1..p} to {q+1..N}.  Degree and
forest counting give X_t(p,q) <= min(2p, 2(N-q), p+N-q-1) for p<q and
X_t(p,p) <= 2 min(p, N-p).  A tour attaining every bound simultaneously is
therefore a maximum-cost tour for every symmetric Monge matrix, i.e. a
minimum-angle tour for the anti-Monge kernel.
"""

from __future__ import annotations

import itertools
import random
from fractions import Fraction

from p1_base import (chain_sum, check, cycle_edges, need, rank_cycle, theta,
                    tours, undirected)


def zigzag(N: int) -> list[int]:
    """<N,2,N-2,4,N-4,...,5,N-3,3,N-1,1>, built without the threshold H."""
    used = {N, 1}
    left, right = [N], [1]
    t = 1
    while len(used) < N:
        cand_left = t + 1 if t % 2 else N - t          # 2, N-2, 4, N-4, ...
        cand_right = N - t if t % 2 else t + 1         # N-1, 3, N-3, 5, ...
        if cand_left not in used and 1 <= cand_left <= N:
            left.append(cand_left)
            used.add(cand_left)
        if cand_right not in used and 1 <= cand_right <= N:
            right.append(cand_right)
            used.add(cand_right)
        t += 1
        need(t <= 2 * N + 2, "zigzag did not terminate")
    return left + right[::-1]


def cut_counts(cycle, N):
    """X[p][q] = number of edges {i,j} with min <= p and max > q (p <= q)."""
    grid = [[0] * (N + 2) for _ in range(N + 2)]
    for u, v in cycle_edges(cycle):
        grid[min(u, v)][max(u, v)] += 1
    # prefix over low endpoint, suffix over high endpoint
    X = [[0] * (N + 1) for _ in range(N + 1)]
    for p in range(1, N):
        running = [0] * (N + 2)
        for hi in range(N, 0, -1):
            running[hi] = running[hi + 1] + sum(grid[lo][hi] for lo in range(1, p + 1))
        for q in range(p, N):
            X[p][q] = running[q + 1]
    return X


def cut_bound(N, p, q):
    if p == q:
        return 2 * min(p, N - p)
    return min(2 * p, 2 * (N - q), p + N - q - 1)


@check("P1-S1", "exact", "Section 3: rank rule yields a Hamiltonian cycle; printed examples")
def rank_rule():
    need(rank_cycle(4) == [1, 3, 2, 4])
    need(rank_cycle(7) == [1, 6, 3, 4, 5, 2, 7])
    need(rank_cycle(3) == [1, 2, 3])
    for N in range(3, 601):
        cyc = rank_cycle(N)
        need(sorted(cyc) == list(range(1, N + 1)), "N=%d is not a permutation" % N)
        if N >= 4:
            need(cyc[0] == 1 and cyc[1] == N - 1 and cyc[-1] == N)
    return "N=3..600"


@check("P1-S2", "exact", "Section 3: rank cycle = Supnick zigzag <N,2,N-2,...,3,N-1,1>")
def equals_zigzag():
    for N in range(3, 601):
        need(undirected(cycle_edges(rank_cycle(N))) == undirected(cycle_edges(zigzag(N))),
             "N=%d differs from the zigzag tour" % N)
    return "edge sets equal for N=3..600"


@check("P1-S3", "exact", "Theorem 3.2: rank cycle attains every cut bound (optimal for all Monge matrices)")
def attains_cut_bounds():
    for N in range(3, 161):
        X = cut_counts(rank_cycle(N), N)
        for p in range(1, N):
            for q in range(p, N):
                need(X[p][q] == cut_bound(N, p, q), "N=%d p=%d q=%d" % (N, p, q))
    return "all (p,q), N=3..160"


@check("P1-S4", "exact", "Theorem 3.2: cut bounds are valid and tight; uniqueness (all tours, N<=9)")
def brute_force_cuts():
    total = 0
    for N in range(3, 10):
        best = cut_counts(rank_cycle(N), N)
        star = undirected(cycle_edges(rank_cycle(N)))
        attained_by = 0
        for tour in tours(N):
            X = cut_counts(tour, N)
            equal = True
            for p in range(1, N):
                for q in range(p, N):
                    need(X[p][q] <= best[p][q], "N=%d: a tour beats the rank cycle" % N)
                    equal = equal and X[p][q] == best[p][q]
            attained_by += equal
            need(equal == (undirected(cycle_edges(tour)) == star))
            total += 1
        need(attained_by == 1)
    return "%d tours; the rank cycle is the unique simultaneous maximizer" % total


@check("P1-S5", "exact", "Theorem 3.2: cut-count cost formula and max tour on random integer Monge matrices")
def monge_matrices():
    rng = random.Random(20261124)
    trials = 0
    for N in range(4, 9):
        star = rank_cycle(N)
        for _ in range(12):
            first = [rng.randint(-50, 50) for _ in range(N + 1)]
            D = [[0] * (N + 1) for _ in range(N + 1)]
            for p in range(1, N):
                for q in range(p, N):
                    D[p][q] = D[q][p] = -rng.randint(0, 9)
            c = [[0] * (N + 1) for _ in range(N + 1)]
            for i in range(1, N + 1):
                for j in range(1, N + 1):
                    c[i][j] = first[i] + first[j] - first[1] + sum(
                        D[p][q] for p in range(1, i) for q in range(1, j))
            for i, r in itertools.combinations(range(1, N + 1), 2):
                need(all(c[i][j] == c[j][i] for j in range(1, N + 1)))
                for j, s in itertools.combinations(range(1, N + 1), 2):
                    need(c[i][j] + c[r][s] <= c[i][s] + c[r][j])  # Monge, diagonal included
            const = 2 * sum(first[1:]) - N * first[1]

            def formula(tour):
                X = cut_counts(tour, N)
                value = Fraction(const)
                for p in range(1, N):
                    for q in range(p, N):
                        if p == q:
                            value += D[p][p] * (N - p - Fraction(X[p][p], 2))
                        else:
                            value += D[p][q] * (2 * (N - q) - X[p][q])
                return value

            def cost(tour):
                return sum(c[u][v] for u, v in cycle_edges(tour))

            top = cost(star)
            for tour in tours(N):
                need(cost(tour) == formula(tour))
                need(cost(tour) <= top)
            trials += 1
    return "%d random symmetric Monge matrices, all tours" % trials


@check("P1-S6", "interval", "Theorem 3.2: minimum angle sum at fixed R for the actual kernel (all tours)")
def kernel_optimality():
    rng = random.Random(7)
    cases = 0
    for N in range(4, 9):
        for _ in range(3):
            pool = rng.sample(range(1, 400), N)
            radii = sorted(Fraction(v, rng.choice([1, 2, 3, 7])) for v in pool)
            need(len(set(radii)) == N)
            star = [radii[i - 1] for i in rank_cycle(N)]
            star_set = undirected(cycle_edges(star))
            for R in (Fraction(1, 9), Fraction(4), Fraction(250)):
                best = chain_sum(cycle_edges(star), R)
                for tour in tours(N):
                    other = [radii[i - 1] for i in tour]
                    if undirected(cycle_edges(other)) == star_set:
                        continue
                    need(chain_sum(cycle_edges(other), R) > best)
                cases += 1
    return "%d (radii, R) cases with arbitrary distinct rational radii" % cases


@check("P1-S7", "interval", "Theorem 3.2: chain root of the Supnick order is minimal (all tours, N<=7)")
def root_optimality():
    from p1_base import root_bracket, two_pi

    rng = random.Random(11)
    cases = 0
    for N in range(4, 8):
        radii = sorted(rng.sample(range(1, 60), N))
        star = [radii[i - 1] for i in rank_cycle(N)]
        lo, hi = root_bracket(cycle_edges(star))
        for tour in tours(N):
            other = [radii[i - 1] for i in tour]
            if undirected(cycle_edges(other)) == undirected(cycle_edges(star)):
                continue
            # C_other(hi) > 2 pi  =>  Rchain(other) > hi > Rchain(star)
            need(chain_sum(cycle_edges(other), hi) > two_pi())
            cases += 1
        need(theta(lo, 1, 1) > 0)
    return "%d competing orders have a strictly larger chain root" % cases


# ---- Appendix D (revision 3): the hypothesis without a diagonal ----

def four_point(c, N) -> bool:
    """(D.1): c_ij + c_kl <= c_ik + c_jl <= c_il + c_jk for all i<j<k<l."""
    return all(c[i][j] + c[k][l] <= c[i][k] + c[j][l] <= c[i][l] + c[j][k]
               for i, j, k, l in itertools.combinations(range(1, N + 1), 4))


def completed(c, N):
    """A copy of c with the diagonal chosen in the first step of the proof."""
    c = [row[:] for row in c]
    for m in range(2, N):
        c[m][m] = c[m - 1][m] + c[m][m + 1] - c[m - 1][m + 1]
    c[1][1] = 2 * c[1][2] - c[2][2]
    c[N][N] = 2 * c[N - 1][N] - c[N - 1][N - 1]
    return c


def second_differences(c, N):
    D = [[0] * (N + 1) for _ in range(N + 1)]
    for p in range(1, N):
        for q in range(1, N):
            D[p][q] = c[p][q] + c[p + 1][q + 1] - c[p][q + 1] - c[p + 1][q]
    return D


def cut_formula(c, D, tour, N):
    """Right side of (D.3), with the constant 2 sum_v c_v1 - N c_11."""
    X = cut_counts(tour, N)
    value = Fraction(2 * sum(c[v][1] for v in range(1, N + 1)) - N * c[1][1])
    for p in range(1, N):
        value += D[p][p] * (N - p - Fraction(X[p][p], 2))
        for q in range(p + 1, N):
            value += D[p][q] * (2 * (N - q) - X[p][q])
    return value


def tour_cost(c, tour):
    return sum(c[u][v] for u, v in cycle_edges(tour))


def symmetric(N, entry):
    """Symmetric (N+1)x(N+1) list, 1-based, zero diagonal, entry(i, j) for i<j."""
    c = [[0] * (N + 1) for _ in range(N + 1)]
    for i, j in itertools.combinations(range(1, N + 1), 2):
        c[i][j] = c[j][i] = entry(i, j)
    return c


def audit_four_point_matrix(c, N):
    """Every step of the proof of Proposition D.1 on one matrix."""
    need(four_point(c, N), "sample does not satisfy (D.1)")
    full = completed(c, N)
    for i, j in itertools.combinations(range(1, N + 1), 2):
        need(full[i][j] == c[i][j] == full[j][i], "completion changed an off-diagonal entry")
    D = second_differences(full, N)
    for p in range(1, N):
        for q in range(1, N):
            need(D[p][q] <= 0, "second difference D[%d][%d] > 0 after completion" % (p, q))
            need(D[p][q] == D[q][p])
    top = tour_cost(c, rank_cycle(N))
    for tour in tours(N):
        cost = tour_cost(c, tour)
        need(cost == cut_formula(full, D, tour, N), "cost formula (D.3) fails")
        need(cost <= top, "a tour beats the rank cycle")


@check("P1-S8", "exact", "Appendix D: cost formula (D.3) is an identity for every symmetric matrix")
def cost_identity():
    rng = random.Random(20261209)
    samples = 0
    for N in range(3, 9):
        for _ in range(6):
            c = symmetric(N, lambda i, j: rng.randint(-40, 40))
            for v in range(1, N + 1):
                c[v][v] = rng.randint(-40, 40)        # arbitrary diagonal, no sign condition
            D = second_differences(c, N)
            for i in range(1, N + 1):
                for j in range(1, N + 1):
                    need(c[i][j] == c[i][1] + c[1][j] - c[1][1]
                         + sum(D[p][q] for p in range(1, i) for q in range(1, j)))
            for tour in tours(N):
                need(tour_cost(c, tour) == cut_formula(c, D, tour, N))
            samples += 1
    return "%d arbitrary symmetric integer matrices, all tours, N=3..8" % samples


@check("P1-S9", "exact", "Appendix D: (D.1) on distinct indices => completed diagonal is Monge => rank cycle is a maximum tour")
def four_point_hypothesis():
    rng = random.Random(1957)
    uniform = walked = boundary = 0
    # (a) unconditioned samples: uniform integer entries, kept when (D.1) holds
    for N, wanted in ((3, 40), (4, 200), (5, 60)):
        found = 0
        while found < wanted:
            c = symmetric(N, lambda i, j: rng.randint(-6, 6))
            if four_point(c, N):
                audit_four_point_matrix(c, N)
                found += 1
        uniform += found
    # (b) a walk inside the cone (D.1), started at the strictly interior point
    #     c_ij = 7 (j-i)^2; each accepted step changes one entry by at most 3
    for N in range(6, 9):
        c = symmetric(N, lambda i, j: 7 * (j - i) ** 2)
        need(four_point(c, N))
        for step in range(1, 2401):
            i, j = rng.sample(range(1, N + 1), 2)
            change = rng.choice((-3, -2, -1, 1, 2, 3))
            c[i][j] += change
            c[j][i] += change
            if not four_point(c, N):
                c[i][j] -= change
                c[j][i] -= change
            if step % 200 == 0:
                audit_four_point_matrix(c, N)
                walked += 1
    # (c) boundary cases: points on a line (equality in the second inequality)
    #     and the constant matrix (equality everywhere)
    for N in range(4, 9):
        xs = sorted(rng.sample(range(100), N))
        audit_four_point_matrix(symmetric(N, lambda i, j: xs[j - 1] - xs[i - 1]), N)
        audit_four_point_matrix(symmetric(N, lambda i, j: 5), N)
        boundary += 2
    return "%d uniform, %d walk and %d boundary matrices; no diagonal is given" % (uniform, walked, boundary)


@check("P1-S10", "exact", "Appendix D: edge sums of the rank cycle and the four closed forms of X(p,q)")
def closed_form_cuts():
    for N in range(3, 601):
        edges = undirected(cycle_edges(rank_cycle(N)))
        need(all(N <= sum(e) <= N + 2 for e in edges), "N=%d: an edge sum leaves {N,N+1,N+2}" % N)
        for p in range(1, N):
            if 2 * p < N:
                need(frozenset((p, N - p)) in edges, "N=%d: {p,N-p} missing for p=%d" % (N, p))
    for N in range(3, 161):
        X = cut_counts(rank_cycle(N), N)
        for p in range(1, N):
            for q in range(p, N):
                if p + q < N:
                    value = 2 * p
                elif p + q > N:
                    value = 2 * (N - q)
                elif p < q:
                    value = 2 * p - 1
                else:
                    value = N
                need(X[p][q] == value == cut_bound(N, p, q), "N=%d p=%d q=%d" % (N, p, q))
    return "edge sums for N=3..600; X(p,q) in closed form for N=3..160"


@check("P1-S11", "interval", "Section 3: the matrix -theta_R on distinct radii satisfies (D.1) strictly")
def kernel_four_point():
    rng = random.Random(3)
    count = 0
    for _ in range(40):
        radii = sorted(Fraction(v, rng.choice([1, 2, 3, 7])) for v in rng.sample(range(1, 500), 4))
        need(len(set(radii)) == 4)
        ri, rj, rk, rl = radii
        for R in (Fraction(1, 9), Fraction(4), Fraction(250)):
            t = lambda a, b: theta(R, a, b)
            # c = -theta: c_ij + c_kl < c_ik + c_jl < c_il + c_jk
            need(t(ri, rj) + t(rk, rl) > t(ri, rk) + t(rj, rl))
            need(t(ri, rk) + t(rj, rl) > t(ri, rl) + t(rj, rk))
            count += 1
    return "%d (radii, R) cases, both inequalities strict" % count
