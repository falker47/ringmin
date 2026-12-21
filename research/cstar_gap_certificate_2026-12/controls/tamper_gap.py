"""Negative controls for cert/verify_gap_certificate.py.

Usage:  python -I -B controls/tamper_gap.py cert/CERTIFICATE.json

Each control alters a copy of a passing certificate in memory, or is a small
hand-built file, and the verifier must reject it with the stated reason.  A
control that is accepted, or rejected by another check, is a failure of this
script.  The unaltered certificate must pass.

Where the alteration makes (G) false, the script also looks for a witness
with code of its own (exact rationals): a pair of nodes with K < 0.  The
candidate pair is chosen by a float scan; the value printed is exact.
"witness" in the output means that the rejection was forced.  The controls
without a witness alter the format, a hypothesis that the verifier checks
(monotonicity, the grids), the claim, or the depth, or they make K negative
only between the nodes.

The controls marked [tight] assume that the margin of the certificate is
the smallest that passes: they change K by 1e-8.
"""
import copy
import importlib.util
import math
from fractions import Fraction
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "verify_gap_certificate", HERE.parent / "cert" / "verify_gap_certificate.py")
verifier = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(verifier)

# The start of the reasons given by the verifier
K_FAILS = "K >= 0 not established"
CLAIM_TOO_LARGE = "claim exceeds the certified value"
A_HALF = "the first node of a must be 1/2"
R_HALF = "the last node of R must be 1/2"
A_SIZE = "a must be one integer per node of x_nodes"
R_SIZE = "R must be one integer per node of f_nodes"
R_MONOTONE = "R must be nondecreasing"
R_STARTS_AT_ZERO = "R must vanish at its first node"


def rejected(data):
    try:
        verifier.verify(data)
    except (ValueError, KeyError, TypeError, IndexError) as error:
        return str(error)
    return None


# ------------------------------------------------------- independent witness
def interpolate(nodes, values, t):
    """Exact value at t of the piecewise-linear function through the nodes."""
    lo, hi = 0, len(nodes) - 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if nodes[mid] <= t:
            lo = mid
        else:
            hi = mid
    return values[lo] + (values[hi] - values[lo]) * (t - nodes[lo]) / (nodes[hi] - nodes[lo])


class Potentials:
    """The functions of a file as exact rationals, with float copies for scans.

    x, a, f, R are indexed as in the file.  R is extended by zero below its
    first node: fe, Re (and the float copies ff, Rf) have the node 0 in front.
    """

    def __init__(self, data):
        self.D = data["D"]
        self.x = [Fraction(v, data["QX"]) for v in data["x_nodes"]]
        self.a = [Fraction(v, self.D) for v in data["a"]]
        self.f = [Fraction(v, data["QF"]) for v in data["f_nodes"]]
        self.R = [Fraction(v, self.D) for v in data["R"]]
        if len(self.x) != len(self.a) or len(self.f) != len(self.R):
            raise ValueError("sizes")
        self.fe, self.Re = [Fraction(0)] + self.f, [Fraction(0)] + self.R
        self.xf, self.af = [float(v) for v in self.x], [float(v) for v in self.a]
        self.ff, self.Rf = [float(v) for v in self.fe], [float(v) for v in self.Re]

    def K(self, i, k):
        """K at the pair of nodes (x_i, x_k), exact."""
        th = self.x[i] * self.x[k] / (self.x[i] + self.x[k])
        if not 0 <= th <= self.fe[-1]:
            raise ValueError("capacity outside the grid of R")
        return self.x[i] * self.x[k] - self.a[i] - self.a[k] - interpolate(self.fe, self.Re, th)

    def float_row(self, i, start=0):
        """Float values of K(x_i, x_k) for k >= start."""
        xi, ai, j, ff, Rf = self.xf[i], self.af[i], 0, self.ff, self.Rf
        row = []
        for k in range(start, len(self.xf)):
            th = xi * self.xf[k] / (xi + self.xf[k])
            while j + 2 < len(ff) and ff[j + 1] < th:
                j += 1
            row.append(xi * self.xf[k] - ai - self.af[k]
                       - (Rf[j] + (Rf[j + 1] - Rf[j]) * (th - ff[j]) / (ff[j + 1] - ff[j])))
        return row

    def tightest_partner(self, i):
        """The node k with the smallest float K(x_i, x_k), and the exact value there."""
        row = self.float_row(i)
        k = min(range(len(row)), key=row.__getitem__)
        return k, self.K(i, k)

    def past_slack(self, i, factor=1):
        """Integer to add to a_i so that K < 0 at the tightest pair of the node
        i (factor >= 1 overshoots): the rejection of the raised file is forced."""
        k, slack = self.tightest_partner(i)
        return math.floor(slack * self.D * factor / (2 if k == i else 1)) + 1


def witness(data):
    """A pair of nodes (x_i, x_k) with K < 0, exactly, or None."""
    try:
        pot = Potentials(data)
        best, where = 0.0, None
        for i in range(len(pot.x)):
            row = pot.float_row(i, i)
            k = min(range(len(row)), key=row.__getitem__)
            if row[k] < best:
                best, where = row[k], (i, i + k)
        if where is None:
            return None
        exact = pot.K(*where)
    except (KeyError, TypeError, ValueError, ZeroDivisionError, IndexError):
        return None
    return (where[0], where[1], exact) if exact < 0 else None


# ------------------------------------------------------------------ controls
def controls(base):
    """The list of (name, altered file, start of the expected reason)."""
    D, QX, QF = base["D"], base["QX"], base["QF"]
    a, R = base["a"], base["R"]
    N, M = len(a) - 1, len(R) - 1
    j0 = max(j for j in range(M + 1) if R[j] == 0)

    def edit(fn):
        data = copy.deepcopy(base)
        fn(data)
        return data

    def set_(path, value):
        def fn(data):
            obj = data
            for key in path[:-1]:
                obj = obj[key]
            obj[path[-1]] = value
        return fn

    def lift(key, amount, start=0):
        def fn(data):
            data[key] = [v + amount if j >= start else v for j, v in enumerate(data[key])]
        return fn

    def shift_down(key):
        def fn(data):
            data[key] = data[key][1:] + data[key][-1:]
        return fn

    def swap(key, i):
        def fn(data):
            data[key][i], data[key][i + 1] = data[key][i + 1], data[key][i]
        return fn

    def exchange(data):
        data["a"], data["R"] = data["R"], data["a"]

    def positive_below(data):
        data["R"] = [0] + [max(v, 1) for v in data["R"][1:]]

    def bump_claim(units):
        def fn(data):
            data["claim"] = [data["claim"][0] * 10 ** 12 + units * data["claim"][1],
                             data["claim"][1] * 10 ** 12]
        return fn

    unit = D // 10 ** 9                      # 1e-9
    pot = Potentials(base)

    def past_slack_a(i):
        return set_(["a", i], a[i] + pot.past_slack(i))

    def past_slack_R(j, i):
        """Raise R at node j, where f_j is the capacity of (x_i, x_i), past K(x_i, x_i)."""
        return set_(["R", j], R[j] + math.floor(pot.K(i, i) * D) + 1)

    # A node of R, near the middle of the positive ones, that is the capacity
    # x_i/2 of a node of a.  The grids of another generator may have none.
    index_of = {v: i for i, v in enumerate(pot.x)}
    mid_j = min((j for j in range(j0 + 1, M) if 2 * pot.f[j] in index_of),
                key=lambda j: abs(j - (j0 + M) // 2), default=None)
    middle_R = [] if mid_j is None else [
        ("R raised at a middle node past the slack of its pair",
         edit(past_slack_R(mid_j, index_of[2 * pot.f[mid_j]])), K_FAILS)]

    def hand(QF, D, a, f_nodes, R):
        """A file with one cell of a.  Each is fine for the checks before the one it aims at."""
        return {"schema": base["schema"], "QX": 2, "QF": QF, "D": D, "max_depth": 8,
                "x_nodes": [1, 2], "a": a, "f_nodes": f_nodes, "R": R, "claim": [141, 1000]}

    # (1) a = 0;  R = 0 up to 3/10, then linear to 1 at 1/2.
    #     K = (s - 2)(s - 3)/4 >= 0 with s = x + y, but a hosted sign 1/2 between
    #     two signs 1/2 has span 1/2 < R = 1: only V4 can reject.
    above = hand(10, 1, [0, 0], [3, 5], [0, 1])
    # (2) a = 0;  R = 0 at 3/10, 3/10 from 31/100 on.  (G) holds for at most one
    #     hosted sign; two hosted signs 31/100 between two signs 1/2 have span
    #     0.4061 < 0.6: only V5 can reject.
    two = hand(100, 10, [0, 0], [30, 31, 50], [0, 3, 3])
    # (3) a(1/2) = 0, a(1) = 3/10;  R = 0 at 3/10, 3/10 from 7/20 on.
    #     K >= 0 at the four corners of the only cell and K(7/10, 7/10) = -1/20.
    inside = hand(20, 10, [0, 3], [6, 7, 10], [0, 3, 3])

    return [
        ("hand-built: K >= 0 everywhere, false above the capacity", above,
         "a hosted sign above the capacity violates (G)"),
        ("hand-built: fine for one hosted sign, false for two", two, "S_int is negative"),
        ("hand-built: K >= 0 at the corners, negative inside", inside, K_FAILS),
        ("a raised everywhere by 1e-6", edit(lift("a", 1000 * unit)), K_FAILS),
        ("a raised everywhere by 5e-8", edit(lift("a", 50 * unit)), K_FAILS),
        ("a raised everywhere by 5e-9 [tight]", edit(lift("a", 5 * unit)), K_FAILS),
        ("a raised at the first node past its slack", edit(past_slack_a(0)), K_FAILS),
        ("a raised at a middle node past its slack", edit(past_slack_a(N // 2)), K_FAILS),
        ("a raised at the last node past its slack", edit(past_slack_a(N)), K_FAILS),
        ("a multiplied by 1.00001", edit(set_(["a"], [v * 100001 // 100000 for v in a])), K_FAILS),
        ("a moved by one node towards smaller signs", edit(shift_down("a")), K_FAILS),
        ("R raised by 1e-6 where it is positive", edit(lift("R", 1000 * unit, j0 + 1)), K_FAILS),
        ("R raised by 1e-8 where it is positive [tight]", edit(lift("R", 10 * unit, j0 + 1)), K_FAILS),
        ("R raised at the last node past the slack of K(1, 1)", edit(past_slack_R(M, N)), K_FAILS),
        *middle_R,
        ("R moved by one node towards smaller signs", edit(shift_down("R")), K_FAILS),
        ("R positive (one unit) below its first positive node", edit(positive_below),
         "S_int < 2 D_end"),
        ("R not zero at its first node", edit(set_(["R", 0], 1)), R_STARTS_AT_ZERO),
        ("R negative at a node", edit(set_(["R", 1], -1)), R_MONOTONE),
        ("R lowered at one node below its left neighbour",
         edit(set_(["R", M - 1], R[M - 2] - 1)), R_MONOTONE),
        ("a and R exchanged", edit(exchange), R_STARTS_AT_ZERO),
        ("max_depth forced to 0", edit(set_(["max_depth"], 0)), K_FAILS),
        ("max_depth above the allowed cap", edit(set_(["max_depth"], 40)), "invalid max_depth"),
        ("denominator D halved", edit(set_(["D"], D // 2)), K_FAILS),
        ("denominator D doubled", edit(set_(["D"], 2 * D)), CLAIM_TOO_LARGE),
        ("grid denominator QX changed", edit(set_(["QX"], QX + 2)), A_HALF),
        ("grid denominator QF changed", edit(set_(["QF"], QF + 2)), R_HALF),
        ("two nodes of a swapped", edit(swap("x_nodes", 3)), "x_nodes must increase strictly"),
        ("first node of a above 1/2", edit(set_(["x_nodes", 0], base["x_nodes"][0] + 1)), A_HALF),
        ("last node of a below 1", edit(set_(["x_nodes", N], base["x_nodes"][N] - 1)),
         "the last node of a must be 1"),
        ("two nodes of R swapped", edit(swap("f_nodes", 3)), "f_nodes must increase strictly"),
        ("last node of R below 1/2", edit(set_(["f_nodes", M], base["f_nodes"][M] - 1)), R_HALF),
        ("first node of R set to 0", edit(set_(["f_nodes", 0], 0)),
         "the first node of R must be positive"),
        ("claim raised by 1e-9", edit(bump_claim(1000)), CLAIM_TOO_LARGE),
        ("claim raised by 1e-6", edit(bump_claim(10 ** 6)), CLAIM_TOO_LARGE),
        ("claim replaced by C_1 = 0.140861936783",
         edit(set_(["claim"], [140861936783, 10 ** 12])), CLAIM_TOO_LARGE),
        ("claim replaced by the certified upper endpoint",
         edit(set_(["claim"], [140862974434, 10 ** 12])), CLAIM_TOO_LARGE),
        ("claim lowered to the certified lower endpoint",
         edit(set_(["claim"], [140859570128, 10 ** 12])),
         "claim does not exceed the certified lower endpoint"),
        ("a truncated", edit(set_(["a"], a[:-1])), A_SIZE),
        ("R truncated", edit(set_(["R"], R[:-1])), R_SIZE),
        ("float entry in a", edit(set_(["a", 0], float(a[0]))), A_SIZE),
        ("boolean entry in R", edit(set_(["R", 0], False)), R_SIZE),
        ("unknown schema", edit(set_(["schema"], "ringmin-cstar-m2-v1")), "unknown schema"),
    ]


def main(argv):
    if len(argv) != 2:
        print("usage: tamper_gap.py CERTIFICATE.json")
        return 2
    base = verifier.load(argv[1])
    failures = 0
    reason = rejected(base)
    print("%-58s %s" % ("positive control (unaltered)",
                        "accepted" if reason is None else "REJECTED: " + reason))
    failures += reason is not None
    if witness(base) is not None:
        print("the witness search finds K < 0 on the unaltered file  <-- control failed")
        failures += 1
    cases = controls(base)
    forced = 0
    for name, data, expected in cases:
        reason = rejected(data)
        found = witness(data)
        note = ""
        if found is not None:
            forced += 1
            note = "; witness K(x_%d, x_%d) = %.3e" % (found[0], found[1], float(found[2]))
        if reason is None:
            print("%-58s ACCEPTED  <-- control failed" % name)
            failures += 1
        elif not reason.startswith(expected):
            print("%-58s rejected for another reason: %s  <-- control failed" % (name, reason))
            failures += 1
        else:
            print("%-58s rejected: %s%s" % (name, reason, note))
    print("%d negative controls, %d with an exact witness of K < 0, %d failures"
          % (len(cases), forced, failures))
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
